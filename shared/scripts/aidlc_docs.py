"""
Build "when to read" indexes and check the AIDLC docs tree.

Usage (from project root):
    python aidlc_docs.py index DOCS_DIR   # rewrite index blocks (README.md, index.md, erd.md)
    python aidlc_docs.py check DOCS_DIR   # exit code 1 if there are errors

Conventions: shared/docs-conventions.md.
"""

import re
import sys
from pathlib import Path

README_MAX_LINES = 100
REQUIRED = ("id", "type", "version", "status", "traces", "read_when")
STATUSES = ("draft", "approved", "implemented")
DECISION_TYPES = ("sdd", "rfc", "adr")
DECISION_STATUSES = ("Proposed", "Accepted", "Deprecated", "Superseded")
# Customer/dev-owned input, closed changes and Q&A logs do not follow the frontmatter conventions.
SKIP_DIRS = ("system/brd/", "interfaces/ui/", "changes/archive/")
SKIP_FILES = ("CHANGELOG.md", "brief.md", "qa.md")
ITEM_FILES = {
    "SRD-FN": "system/srd/function-list.md",
    "SRD-ACT": "system/srd/actors-permissions.md",
    "SRD-EXT": "system/srd/external-systems.md",
    "SRD-NFR": "system/srd/nfr.md",
    "GBR": "system/srd/domain-model.md",
    "SCR": "system/common-spec/screenflow.md",
    "MSG": "system/common-spec/messages.md",
    "VAL": "system/common-spec/validation-rules.md",
}
# Files that may hold an index block for the folder they are in.
INDEX_FILES = ("README.md", "index.md", "erd.md")
ITEM = r"(?:SRD-(?:FN|ACT|EXT|NFR)|GBR|SCR|MSG|VAL)-\d{3,}"
ITEM_RE = re.compile(rf"(?<![\w-])({ITEM})(?!\w)")
ITEM_DEF_RE = re.compile(rf"^\|\s*({ITEM})\s*\|", re.MULTILINE)
# Item of a specific document: SRS-LEAVE-REQUEST#FR-03, SRD#OQ-14.
DOC_ITEM_RE = re.compile(r"(?<![\w#/.-])([A-Z][A-Z0-9-]*)#([A-Z]+-\d+)(?!\w)")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FENCE_RE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
PLACEHOLDER_RE = re.compile(r"<!--(?!\s*index:(?:start|end)\s*-->).*?-->|\{[^{}\n]+\}", re.DOTALL)
INDEX_RE = re.compile(r"(<!-- index:start -->\n).*?(<!-- index:end -->)", re.DOTALL)
INDEX_HEADER = "| File | When to read |"
INDEX_HEADER_RE = re.compile(r"<!-- index:start -->\n(\|[^|\n]+\|[^|\n]+\|)\n")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def blank(pattern: re.Pattern, text: str) -> str:
    """Replace matches with spaces, keeping newlines so line numbers stay correct."""
    return pattern.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def frontmatter(text: str) -> dict:
    """Parse the YAML subset used in docs: scalars, [a, b] lists and '- item' lists."""
    match = FRONTMATTER_RE.match(text)
    data, key = {}, None
    for line in match.group(1).split("\n") if match else []:
        line = re.sub(r"\s+#.*$", "", line).rstrip()
        if item := re.match(r"\s*-\s+(.+)$", line):
            if key:
                data[key] = (data[key] or []) + [item.group(1).strip("\"'")]
        elif pair := re.match(r"([\w-]+):\s*(.*)$", line):
            key, value = pair.groups()
            if value.startswith("["):
                data[key] = [v.strip().strip("\"'") for v in value.strip("[]").split(",") if v.strip()]
            else:
                data[key] = value.strip("\"'")
    return data


def as_list(value) -> list[str]:
    return value if isinstance(value, list) else [value] if value else []


def defines(text: str, item: str) -> bool:
    """An item is defined by the first cell of a table row, or by the heading of a screen."""
    item = re.escape(item)
    return bool(re.search(rf"^\|\s*{item}\s*\||^#+ .*?{item}:", text, re.MULTILINE))


def docs_files(docs: Path) -> list[Path]:
    return [
        p for p in sorted(docs.rglob("*.md"))
        if p.name not in SKIP_FILES and p.parent.name != "reviews"
        and not p.relative_to(docs).as_posix().startswith(SKIP_DIRS)
    ]


def with_index(readme: Path, text: str) -> str:
    folder = readme.parent
    # Keep an existing header, so plugins in different languages do not rewrite the same docs back and forth.
    header = INDEX_HEADER_RE.search(text)
    rows = [header.group(1) if header else INDEX_HEADER, "|---|---|"]
    for path in docs_files(folder):
        meta = frontmatter(read(path))
        if path != readme and meta.get("status") not in ("Superseded", "Deprecated"):
            rel = path.relative_to(folder).as_posix()
            when = "; ".join(as_list(meta.get("read_when"))).replace("|", "\\|")
            if meta.get("status") == "Proposed":
                when = "(Proposed) " + when
            rows.append(f"| [{rel}]({rel}) | {when} |")
    block = "\n".join(rows) + "\n"
    return INDEX_RE.sub(lambda m: m.group(1) + block + m.group(2), text)


def build_index(docs: Path) -> list[Path]:
    changed = []
    for readme in docs_files(docs):
        text = read(readme)
        if readme.name in INDEX_FILES and (new := with_index(readme, text)) != text:
            readme.write_text(new, encoding="utf-8", newline="\n")
            changed.append(readme)
    return changed


def check_decision(rel: str, metas: dict, ids: dict) -> list[str]:
    meta, errors = metas[rel], []
    doc_id, status = meta.get("id") or "", meta.get("status")
    if status and status not in DECISION_STATUSES:
        errors.append(f"{rel}: invalid status {status}")
    if doc_id and not Path(rel).name.startswith(doc_id.lower() + "-"):
        errors.append(f"{rel}: file name does not start with id {doc_id}")
    newer = meta.get("superseded-by")
    if (status == "Superseded") != bool(newer):
        errors.append(f"{rel}: status Superseded and superseded-by must go together")
    elif newer and doc_id not in as_list(metas.get(ids.get(newer), {}).get("supersedes")):
        errors.append(f"{rel}: superseded-by {newer}, but {newer} does not list {doc_id} in supersedes")
    for older in as_list(meta.get("supersedes")):
        if older not in ids:
            errors.append(f"{rel}: supersedes {older} not found")
        elif status == "Accepted" and metas[ids[older]].get("superseded-by") != doc_id:
            errors.append(f"{rel}: supersedes {older}, but {older} does not have superseded-by {doc_id}")
    return errors


def check(docs: Path) -> list[str]:
    errors = []
    texts = {p.relative_to(docs).as_posix(): read(p) for p in docs_files(docs)}
    metas = {rel: frontmatter(text) for rel, text in texts.items()}

    ids = {}
    for rel, meta in metas.items():
        if meta.get("id"):
            if meta["id"] in ids:
                errors.append(f"{rel}: id {meta['id']} already used by {ids[meta['id']]}")
            ids.setdefault(meta["id"], rel)

    items = set()
    for prefix, rel in ITEM_FILES.items():
        for item in ITEM_DEF_RE.findall(texts.get(rel, "")):
            if item.startswith(prefix + "-"):
                if item in items:
                    errors.append(f"{rel}: {item} defined twice")
                items.add(item)

    for rel, text in texts.items():
        meta = metas[rel]
        for key in REQUIRED:
            if not meta.get(key) and not (key == "read_when" and rel.startswith("changes/")):
                errors.append(f"{rel}: frontmatter missing {key}")
        status = meta.get("status")
        if rel.startswith("decisions/") and meta.get("type") in DECISION_TYPES:
            errors += check_decision(rel, metas, ids)
        elif status:
            if status not in STATUSES:
                errors.append(f"{rel}: invalid status {status}")
            elif status == "implemented" and not rel.startswith(("features/", "interfaces/", "changes/")):
                errors.append(f"{rel}: status implemented is only for features/, interfaces/ and changes/")

        for trace in as_list(meta.get("traces")):
            target, _, item = trace.partition("#")
            if target in ids:
                if item and not defines(texts[ids[target]], item):
                    errors.append(f"{rel}: trace {trace}: {item} is not defined in {ids[target]}")
                continue
            known = trace in items or trace == "user prompt" or "://" in trace
            if not known and not ITEM_RE.fullmatch(trace) and not Path(target).exists():
                errors.append(f"{rel}: trace {trace} not found")

        no_fence = blank(FENCE_RE, text)
        for item in sorted(set(ITEM_RE.findall(no_fence)) - items):
            errors.append(f"{rel}: {item} is not defined")
        scanned = blank(INLINE_CODE_RE, no_fence)
        body = blank(FRONTMATTER_RE, scanned)
        for target, item in sorted(set(DOC_ITEM_RE.findall(body))):
            if target not in ids:
                errors.append(f"{rel}: {target}#{item}: document {target} not found")
            elif not defines(texts[ids[target]], item):
                errors.append(f"{rel}: {target}#{item} is not defined in {ids[target]}")
        for m in PLACEHOLDER_RE.finditer(scanned):
            line = scanned.count("\n", 0, m.start()) + 1
            errors.append(f"{rel}:{line}: placeholder {text[m.start():m.end()].splitlines()[0][:60]}")

        if Path(rel).name in INDEX_FILES and with_index(docs / rel, text) != text:
            errors.append(f"{rel}: index is outdated, run the index command")
        lines = len(text.rstrip("\n").split("\n"))
        if rel == "README.md" and lines >= README_MAX_LINES:
            errors.append(f"{rel}: {lines} lines, must be under {README_MAX_LINES}")
    return errors


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) != 2 or argv[0] not in ("index", "check"):
        print(__doc__)
        return 2
    docs = Path(argv[1])
    if not docs.is_dir():
        print(f"ERROR {docs} is not a directory")
        return 2
    if argv[0] == "index":
        for path in build_index(docs):
            print(f"UPDATED {path.as_posix()}")
        return 0
    errors = check(docs)
    for line in errors:
        print(f"ERROR {line}")
    print(f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
