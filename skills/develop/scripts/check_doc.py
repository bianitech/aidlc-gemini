"""
Check AIDLC documents (steering, spec, plan) before review: leftover template placeholders,
and overview.md length (must stay under 100 lines, frontmatter included).

Usage:
    python check_doc.py FILE [FILE ...]

Exit code 0 = no errors. Fenced code blocks and inline code are ignored, so `{spec_dir}` or code samples are not flagged.
"""

import re
import sys
from pathlib import Path

OVERVIEW_MAX_LINES = 100
FENCE_RE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
PLACEHOLDER_RE = re.compile(
    r"<!--.*?-->|\{[^{}\n]+\}|\[path/to/file\]|\[command\]|\[Điền[^\]\n]*\]|\[Tên[^\]\n]*\]",
    re.DOTALL,
)


def blank_code(text: str) -> str:
    """Replace code with spaces, keeping newlines so line numbers stay correct."""
    keep_lines = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    return INLINE_CODE_RE.sub(keep_lines, FENCE_RE.sub(keep_lines, text))


def check(name: str, text: str) -> list[str]:
    errors = []
    scanned = blank_code(text)
    for m in PLACEHOLDER_RE.finditer(scanned):
        line = scanned.count("\n", 0, m.start()) + 1
        snippet = text[m.start():m.end()].split("\n")[0][:60]
        errors.append(f"{name}:{line}: placeholder {snippet}")
    lines = len(text.rstrip("\n").split("\n"))
    if Path(name).name == "overview.md" and lines >= OVERVIEW_MAX_LINES:
        errors.append(f"{name}: {lines} lines, must be under {OVERVIEW_MAX_LINES} — move project details to {{project}}/")
    return errors


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    errors = []
    for arg in sys.argv[1:]:
        errors += check(arg, Path(arg).read_text(encoding="utf-8"))
    for line in errors:
        print(f"ERROR {line}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
