"""Parse a test case markdown file (templates/features/_feature/testcases/_name.md)."""

import re

# Frontmatter keys that only help agents find the file; not shown to testers.
AGENT_KEYS = ("type", "read_when")


def parse_metadata(text: str) -> list[str]:
    """Parse YAML frontmatter or legacy blockquote metadata."""
    metadata = []
    frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)

    if frontmatter_match:
        for line in frontmatter_match.group(1).strip().split('\n'):
            line = line.strip()
            if line and ':' in line and not line.startswith('- '):
                key, _, value = line.partition(':')
                if key.strip() in AGENT_KEYS:
                    continue
                metadata.append(f"{key.strip()}: {value.strip()}" if value.strip() else f"{key.strip()}:")
    else:
        for line in text.strip().split('\n'):
            line = line.strip()
            if line.startswith('>'):
                meta = line[1:].strip()
                if meta:
                    metadata.append(meta)
    return metadata


def parse_markdown(content: str):
    """Parse markdown test case file into structured data."""
    metadata_lines = []

    # Extract YAML frontmatter
    frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if frontmatter_match:
        metadata_lines = parse_metadata(content)
        content = content[frontmatter_match.end():]

    # Split by ## headers
    sections = re.split(r'^## ', content, flags=re.MULTILINE)

    # Extract document title
    title_match = re.match(r'#\s+(.+)', sections[0].strip())
    doc_title = title_match.group(1) if title_match else "Test Cases"

    if not metadata_lines:
        metadata_lines = parse_metadata(sections[0])

    overview_sections = []
    test_cases = []
    test_case_section_started = False

    coverage_areas = {
        "Navigation", "Permission", "UI", "State / Flow", "Logic",
        "Performance", "Security", "Impact",
    }

    for section in sections[1:]:
        lines = section.strip().split('\n', 1)
        title = lines[0].strip()
        body = lines[1].strip() if len(lines) > 1 else ""

        if title == "Test Cases":
            test_case_section_started = True
            test_cases = parse_test_cases(body)
        elif test_case_section_started and title in coverage_areas:
            test_cases.extend(parse_test_cases(body, forced_group=title))
        else:
            overview_sections.append({"title": title, "body": body})

    return doc_title, metadata_lines, overview_sections, test_cases


def parse_test_cases(content: str, forced_group: str = None) -> list[dict]:
    """Parse test case blocks from markdown content, tagging each with its group."""
    group_boundaries = []
    for m in re.finditer(r'^### (?!\[P\d\])(.+)$', content, re.MULTILINE):
        group_boundaries.append((m.start(), m.group(1).strip()))

    def find_group(pos: int) -> str:
        if forced_group is not None:
            return forced_group
        current = ""
        for gb_pos, gb_name in group_boundaries:
            if gb_pos <= pos:
                current = gb_name
            else:
                break
        return current

    tc_pattern = re.compile(
        r'### \[P(\d)\] (TC-[\w-]+-\d+): (.+?)\n\n?'
        r'(?:- \*\*Platform:\*\* ([^\n]*?)\n)?'
        r'- \*\*Category:\*\* ([^\n]+?)\n'
        r'- \*\*Test Type:\*\* ([^\n]+?)\n'
        r'- \*\*Design Method:\*\* ([^\n]+?)\n'
        r'- \*\*Requirement:\*\* ([^\n]+?)\n'
        r'- \*\*Precondition:\*\* ([^\n]+?)\n'
        r'- \*\*Test Steps:\*\*\n(.*?)'
        r'- \*\*Test Data:\*\* ([^\n]+?)\n'
        r'- \*\*Expected Results:\*\*\n(.*?)'
        r'- \*\*Notes:\*\*[ \t]*([^\n]*?)\n'
        r'- \*\*Status:\*\* ([^\n]+?)\n'
        r'- \*\*Actual Result:\*\*([^\n]*?)\n'
        r'- \*\*Tester:\*\*([^\n]*?)(?=\n\n|\n###|\Z)',
        re.DOTALL
    )

    def clean_steps(text: str) -> str:
        return '\n'.join(
            line.strip() for line in text.strip().split('\n')
            if re.match(r'^\s*\d+\.', line)
        )

    cases = []
    for m in tc_pattern.finditer(content):
        cases.append({
            "group": find_group(m.start()),
            "priority": f"P{m.group(1)}",
            "id": m.group(2),
            "title": m.group(3).strip(),
            "platform": m.group(4).strip() if m.group(4) else "",
            "category": m.group(5).strip(),
            "test_type": m.group(6).strip(),
            "design_method": m.group(7).strip(),
            "requirement": m.group(8).strip(),
            "precondition": m.group(9).strip(),
            "test_steps": clean_steps(m.group(10)),
            "test_data": m.group(11).strip(),
            "expected_results": clean_steps(m.group(12)),
            "notes": m.group(13).strip(),
            "status": m.group(14).strip(),
            "actual_result": m.group(15).strip(),
            "tester": m.group(16).strip(),
        })
    return cases
