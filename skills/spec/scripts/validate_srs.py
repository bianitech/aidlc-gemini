"""
Validate IDs in an SRS file (srs-flow.md checklist #8, #23 and BR-C4 of br-fr-guidelines.md):
- ID format matches SKILL.md § ID Convention (BR-NNN, FR-NN...)
- every referenced ID is defined (first cell of a table row), no ID defined twice
- every BR is referenced at least once outside its own row

Usage:
    python validate_srs.py docs/specs/{spec}/SRS.md

Exit code 0 = no errors. HTML comments, fenced code and frontmatter are ignored.
"""

import re
import sys
from collections import Counter
from pathlib import Path

# Number of digits per prefix — keep in sync with SKILL.md § ID Convention.
DIGITS = {
    "BR": 3, "ERR": 3, "WF": 2, "UI": 2, "FR": 2, "OQ": 2,
    "PERF": 2, "SEC": 2, "LOG": 2, "MON": 2, "AVL": 2, "CMP": 2,
}
ID_RE = re.compile(r"(?<![\w-])(" + "|".join(DIGITS) + r")-(\d+)(?![\w-])")
DEF_RE = re.compile(r"^\|\s*(" + "|".join(DIGITS) + r")-(\d+)\s*\|", re.MULTILINE)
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
    for id_ in sorted(set(refs) - set(defined)):
        errors.append(f"{id_}: referenced but not defined")
    for id_ in sorted(i for i in defined if i.startswith("BR-") and not refs[i]):
        errors.append(f"{id_}: not referenced by any FR or Validation")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    errors = validate(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for line in errors:
        print(f"ERROR {line}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
