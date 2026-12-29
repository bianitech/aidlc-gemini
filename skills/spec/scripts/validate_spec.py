"""
Validate the IDs of one feature folder.

srs.md:
- ID format matches DIGITS below (BR-NNN, FR-NN...)
- every referenced ID is defined (first cell of a table row, or the heading of a screen), no ID defined twice
- every BR is referenced at least once outside its own row
bd.md, when present:
- every SRS ID it references is defined in srs.md
- every FR of srs.md is referenced

Usage:
    python validate_spec.py docs/features/{feature}

Exit code 0 = no errors. HTML comments, fenced code, frontmatter, rows marked [REMOVED]
and IDs of other documents (SRS-X#FR-03) are ignored.
"""

import re
import sys
from collections import Counter
from pathlib import Path

# Number of digits per prefix, matching the SRS templates.
DIGITS = {
    "BR": 3, "ERR": 3, "WF": 2, "UI": 2, "FR": 2, "OQ": 2,
    "PERF": 2, "SEC": 2, "LOG": 2, "MON": 2, "AVL": 2, "CMP": 2,
}
ID_RE = re.compile(r"(?<![\w#-])(" + "|".join(DIGITS) + r")-(\d+)(?![\w-])")
DEF_RE = re.compile(r"^\|\s*(" + "|".join(DIGITS) + r")-(\d+)\s*\|", re.MULTILINE)
# A screen without a wireframe file has no WF row; its heading defines the ID.
SCREEN_RE = re.compile(r"^#+ .*?(WF-\d+):", re.MULTILINE)
NOISE_RE = re.compile(r"\A---\n.*?\n---\n|<!--.*?-->|^```.*?^```", re.DOTALL | re.MULTILINE)


def strip_noise(text: str) -> str:
    return NOISE_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def validate(content: str) -> list[str]:
    text = strip_noise(content)
    errors = []
    for prefix, num in sorted(set(ID_RE.findall(text))):
        if len(num) != DIGITS[prefix]:
            errors.append(f"{prefix}-{num}: wrong format, expected {prefix}-{'N' * DIGITS[prefix]}")

    defined = Counter(f"{p}-{n}" for p, n in DEF_RE.findall(text))
    for id_, n in sorted(defined.items()):
        if n > 1:
            errors.append(f"{id_}: defined {n} times")

    refs = Counter()
    for line in text.split("\n"):
        own = DEF_RE.match(line)
        for p, n in ID_RE.findall(line):
            if not (own and (p, n) == own.groups() and line.count(f"{p}-{n}") == 1):
                refs[f"{p}-{n}"] += 1
    for id_ in sorted(set(refs) - set(defined) - set(SCREEN_RE.findall(text))):
        errors.append(f"{id_}: referenced but not defined")
    active = active_ids(text)
    for id_ in sorted(i for i in active if i.startswith("BR-") and not refs[i]):
        errors.append(f"{id_}: not referenced by any FR or Validation")
    return errors


def active_ids(text: str) -> set[str]:
    rows = (line for line in text.split("\n") if "[REMOVED]" not in line)
    return {"-".join(m.groups()) for m in map(DEF_RE.match, rows) if m}


def validate_bd(bd: str, srs: str) -> list[str]:
    srs = strip_noise(srs)
    defined = {f"{p}-{n}" for p, n in DEF_RE.findall(srs)} | set(SCREEN_RE.findall(srs))
    # OQ is numbered per document, so an OQ in the BD is the BD's own.
    refs = {f"{p}-{n}" for p, n in ID_RE.findall(strip_noise(bd)) if p != "OQ"}
    errors = [f"{i}: not defined in srs.md" for i in sorted(refs - defined)]
    missing = {i for i in active_ids(srs) if i.startswith("FR-")} - refs
    return errors + [f"{i}: not covered by any flow" for i in sorted(missing)]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    if not (folder / "srs.md").exists():
        print(f"ERROR srs.md: not found in {folder}")
        return 1
    srs = (folder / "srs.md").read_text(encoding="utf-8")
    errors = [f"srs.md: {e}" for e in validate(srs)]
    if (folder / "bd.md").exists():
        errors += [f"bd.md: {e}" for e in validate_bd((folder / "bd.md").read_text(encoding="utf-8"), srs)]
    for line in errors:
        print(f"ERROR {line}")
    print(f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
