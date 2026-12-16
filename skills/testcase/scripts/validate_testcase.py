"""
Validate a test case markdown file against the Test Case Contract (SKILL.md).

Usage:
    python validate_testcase.py docs/specs/{spec}/testcases/{name}.md [--source FILE ...] [--ids ID ...]

Exit code 0 = no errors. Prints errors, then info (priority counts, next ID per module, coverage).
--source: requirement files to check coverage against. Requirement IDs are read from table rows
(`| FR-01 |`, `| BR-001 |`, NFR IDs) and headings `### Requirement N:`. Each one must be referenced by an
active TC (`Requirement 2.3` covers `Requirement 2`) or mentioned in the test case file's `## Open Questions`.
--ids: extra requirement IDs to check (e.g. base-on IDs listed in the scope slice of a delta requirements.md).
Only pass the requirements in the test case file's scope — an SRS for a detail-scoped file reports other details' FRs.
Parses with export_xls.parse_markdown, so a TC this script cannot read is a TC the Excel export would lose.

Requirements:
    pip install openpyxl   (needed by export_xls)
"""

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_xls import parse_markdown  # noqa: E402

TEST_TYPES = {
    "Functional", "Negative", "Boundary", "Validation", "UI", "Permission", "Workflow",
    "Security", "Performance", "Compatibility", "Usability", "Data Persistence",
}
STATUSES = {"Not Run", "Passed", "Failed", "Blocked", "Skipped", "In Progress"}
HEADING_RE = re.compile(r"^### \[P\d\] (TC-[\w-]+-\d+):", re.MULTILINE)
ID_RE = re.compile(r"^TC-([\w-]+)-(\d+)$")
PLACEHOLDER_RE = re.compile(r"\{[^}]+\}")
REQ_PREFIXES = "BR|FR|PERF|SEC|LOG|MON|AVL|CMP"
SOURCE_ID_RE = re.compile(rf"^\|\s*((?:{REQ_PREFIXES})-\d+)\s*\|", re.MULTILINE)
SOURCE_REQ_RE = re.compile(r"^#+\s*(Requirement \d+):(?!.*\[REMOVED\])", re.MULTILINE)
REF_RE = re.compile(rf"\b(?:{REQ_PREFIXES})-\d+\b|\bRequirement \d+")
OPEN_QUESTIONS_RE = re.compile(r"^## Open Questions\n(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def count_lines(text: str) -> int:
    return len([line for line in text.split("\n") if line.strip()])


def requirement_ids(source: str) -> list[str]:
    return SOURCE_ID_RE.findall(source) + SOURCE_REQ_RE.findall(source)


def check_coverage(content: str, cases: list[dict], sources: list[str], ids: list[str]) -> tuple[list[str], str]:
    required = list(dict.fromkeys([i for s in sources for i in requirement_ids(s)] + ids))
    covered = {r for c in cases if not c["title"].startswith("[REMOVED]") for r in REF_RE.findall(c["requirement"])}
    oq = OPEN_QUESTIONS_RE.search(content)
    in_oq = set(REF_RE.findall(oq.group(1))) if oq else set()
    missing = [r for r in required if r not in covered and r not in in_oq]
    errors = [f"{r}: not covered by any active TC and not in Open Questions" for r in missing]
    done = len([r for r in required if r in covered])
    return errors, f"Coverage: {done}/{len(required)} requirements, {len([r for r in required if r in in_oq and r not in covered])} in Open Questions"


def validate(content: str, sources: "list[str] | None" = None, ids: "list[str] | None" = None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    _, _, _, cases = parse_markdown(content)

    heading_ids = HEADING_RE.findall(content)
    parsed_ids = {c["id"] for c in cases}
    for tc_id in heading_ids:
        if tc_id not in parsed_ids:
            errors.append(f"{tc_id}: malformed, cannot be parsed (Excel export would drop it) — check field order and names against the Test Case Contract")

    for tc_id, n in Counter(heading_ids).items():
        if n > 1:
            errors.append(f"{tc_id}: duplicate ID ({n} times)")

    category_count = Counter()
    max_number = defaultdict(int)
    for c in cases:
        tc_id = c["id"]
        removed = c["title"].startswith("[REMOVED]")
        m = ID_RE.match(tc_id)
        if m:
            max_number[m.group(1)] = max(max_number[m.group(1)], int(m.group(2)))
        if c["test_type"] not in TEST_TYPES:
            errors.append(f"{tc_id}: Test Type '{c['test_type']}' is not one of the 12 types")
        if c["status"] not in STATUSES:
            errors.append(f"{tc_id}: invalid Status '{c['status']}'")
        if not c["requirement"]:
            errors.append(f"{tc_id}: missing Requirement")
        if PLACEHOLDER_RE.search(c["test_data"]):
            errors.append(f"{tc_id}: Test Data has placeholder {PLACEHOLDER_RE.search(c['test_data']).group(0)}")
        steps, expected = count_lines(c["test_steps"]), count_lines(c["expected_results"])
        if steps != expected:
            errors.append(f"{tc_id}: {steps} Test Steps but {expected} Expected Results")
        if not removed:
            category_count[c["category"]] += 1

    for category, n in category_count.items():
        if n < 2:
            errors.append(f"Category '{category}' has only 1 test case — merge into the parent level")

    active = [c for c in cases if not c["title"].startswith("[REMOVED]")]
    priorities = Counter(c["priority"] for c in active)
    info = [
        f"{len(active)} active TC, {len(cases) - len(active)} removed",
        "Priority: " + ", ".join(f"{p}={priorities.get(p, 0)}" for p in ("P0", "P1", "P2", "P3")),
        "Next ID: " + ", ".join(f"TC-{mod}-{n + 1:03d}" for mod, n in sorted(max_number.items())),
    ]
    if sources or ids:
        coverage_errors, coverage_info = check_coverage(content, cases, sources or [], ids or [])
        errors += coverage_errors
        info.append(coverage_info)
    return errors, info


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--source", nargs="+", default=[])
    parser.add_argument("--ids", nargs="+", default=[])
    args = parser.parse_args()
    sources = [Path(s).read_text(encoding="utf-8") for s in args.source]
    errors, info = validate(Path(args.file).read_text(encoding="utf-8"), sources, args.ids)
    for line in errors:
        print(f"ERROR {line}")
    for line in info:
        print(f"INFO  {line}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
