"""
Validate test case files: format, IDs and coverage.

Usage (from project root):
    python validate_testcase.py docs/features/{feature}           # every file in testcases/, coverage against srs.md
    python validate_testcase.py docs/testing/suites/e2e --ids SRS-A#FR-01 SRD-NFR-003

Exit code 0 = no errors. Prints errors, then info (priority counts, next ID per module, coverage).
- Requirement IDs are the first cells of table rows in srs.md; rows marked [REMOVED] are ignored.
  Each one must be cited by an active TC, or listed in `## Not Covered` or `## Open Questions`.
- --ids: IDs from other documents to check the same way (e.g. CR-018#D-02).
A TC this script cannot parse is a TC the Excel export would lose.
"""

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from testcase_parser import parse_markdown  # noqa: E402

TEST_TYPES = {
    "Functional", "Negative", "Boundary", "Validation", "UI", "Permission", "Workflow",
    "Security", "Performance", "Compatibility", "Usability", "Data Persistence",
}
STATUSES = {"Not Run", "Passed", "Failed", "Blocked", "Skipped", "In Progress"}
HEADING_RE = re.compile(r"^### \[P\d\] (TC-[\w-]+-\d+):", re.MULTILINE)
ID_RE = re.compile(r"^TC-([\w-]+)-(\d+)$")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
PLACEHOLDER_RE = re.compile(r"\{[^}]+\}")
REQ = r"(?:BR|FR|ERR|PERF|SEC|LOG|MON|AVL|CMP)-\d+"
SOURCE_ID_RE = re.compile(rf"^\|\s*({REQ})\s*\|(?!.*\[REMOVED\])", re.MULTILINE)
# Short IDs belong to the SRS of the same feature; IDs of other documents have a "DOC#" prefix.
SHORT_REF_RE = re.compile(rf"(?<![\w#-]){REQ}(?!\w)")
EXCLUDED_RE = re.compile(r"^## (?:Not Covered|Open Questions)\n(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def count_lines(text: str) -> int:
    return len([line for line in text.split("\n") if line.strip()])


def is_removed(case: dict) -> bool:
    return case["title"].startswith("[REMOVED]")


def cites(text: str, item: str) -> bool:
    return bool(re.search(rf"(?<![\w#-]){re.escape(item)}(?![\w-])", text))


def check_coverage(contents: list[str], cases: list[dict], required: list[str]) -> tuple[list[str], str]:
    cited = "\n".join(c["requirement"] for c in cases if not is_removed(c))
    excluded = "\n".join(m for content in contents for m in EXCLUDED_RE.findall(content))
    required = list(dict.fromkeys(required))
    covered = [r for r in required if cites(cited, r)]
    listed = [r for r in required if r not in covered and cites(excluded, r)]
    errors = [
        f"{r}: no active TC, not in Not Covered or Open Questions"
        for r in required if r not in covered and r not in listed
    ]
    return errors, f"Coverage: {len(covered)}/{len(required)} requirements, in Not Covered or Open Questions: {', '.join(listed) or 'none'}"


def check_case(case: dict) -> list[str]:
    tc_id, errors = case["id"], []
    if case["test_type"] not in TEST_TYPES:
        errors.append(f"{tc_id}: Test Type '{case['test_type']}' is not one of the 12 types")
    if case["status"] not in STATUSES:
        errors.append(f"{tc_id}: invalid Status '{case['status']}'")
    if placeholder := PLACEHOLDER_RE.search(INLINE_CODE_RE.sub("", case["test_data"])):
        errors.append(f"{tc_id}: Test Data has placeholder {placeholder.group(0)}")
    steps, expected = count_lines(case["test_steps"]), count_lines(case["expected_results"])
    if steps != expected:
        errors.append(f"{tc_id}: {steps} Test Steps but {expected} Expected Results")
    return errors


def validate(contents: list[str], srs: str = "", ids: "list[str] | None" = None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    cases = [c for content in contents for c in parse_markdown(content)[3]]

    heading_ids = [i for content in contents for i in HEADING_RE.findall(content)]
    parsed_ids = {c["id"] for c in cases}
    for tc_id, n in Counter(heading_ids).items():
        if tc_id not in parsed_ids:
            errors.append(f"{tc_id}: malformed, cannot be parsed (Excel export would drop it), check field order and names against the template")
        if n > 1:
            errors.append(f"{tc_id}: duplicate ID ({n} times)")

    max_number = defaultdict(int)
    for case in cases:
        errors += check_case(case)
        if m := ID_RE.match(case["id"]):
            max_number[m.group(1)] = max(max_number[m.group(1)], int(m.group(2)))

    active = [c for c in cases if not is_removed(c)]
    for category, n in Counter(c["category"] for c in active).items():
        if n < 2 and ">" in category:
            errors.append(f"Category '{category}' has only 1 test case, merge into the parent level")

    priorities = Counter(c["priority"] for c in active)
    info = [
        f"{len(active)} active TC, {len(cases) - len(active)} removed",
        "Priority: " + ", ".join(f"{p}={priorities.get(p, 0)}" for p in ("P0", "P1", "P2", "P3")),
        "Next ID: " + ", ".join(f"TC-{mod}-{n + 1:03d}" for mod, n in sorted(max_number.items())),
    ]
    in_srs = SOURCE_ID_RE.findall(srs)
    if srs:
        for case in active:
            for ref in sorted(set(SHORT_REF_RE.findall(case["requirement"])) - set(in_srs)):
                errors.append(f"{case['id']}: {ref} is not defined (or is removed) in srs.md")
    if in_srs or ids:
        coverage_errors, coverage_info = check_coverage(contents, cases, in_srs + (ids or []))
        errors += coverage_errors
        info.append(coverage_info)
    return errors, info


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path")
    parser.add_argument("--ids", nargs="+", default=[])
    args = parser.parse_args()
    path = Path(args.path)
    folder = path / "testcases" if path.parent.name == "features" else path
    files = sorted(folder.glob("*.md"))
    if not files:
        print(f"ERROR no test case file in {folder}")
        return 1
    srs = path / "srs.md"
    errors, info = validate(
        [f.read_text(encoding="utf-8") for f in files],
        srs.read_text(encoding="utf-8") if srs.is_file() else "",
        args.ids,
    )
    for line in errors:
        print(f"ERROR {line}")
    for line in info:
        print(f"INFO  {line}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
