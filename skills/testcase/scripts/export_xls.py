"""
Export test case markdown to Excel.

Usage:
    python export_xls.py \
        --input docs/specs/{spec}/testcases/{name}.md \
        --output docs/specs/{spec}/testcases/{name}-{version}.xlsx

Requirements:
    pip install openpyxl
"""

import argparse
import re
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.cell.rich_text import CellRichText, TextBlock
    from openpyxl.cell.text import InlineFont
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    print("ERROR: openpyxl is required. Install with: pip install openpyxl")
    sys.exit(1)


# --- Constants ---

MAX_COL_WIDTH = 50

STATUS_VALUES = ["Not Run", "Passed", "Failed", "Blocked", "Skipped", "In Progress"]

TC_HEADERS = [
    "No", "Test Case ID", "Platform", "Category", "Title", "Priority", "Test Type",
    "Design Method", "Requirement", "Precondition", "Test Steps",
    "Test Data", "Expected Results", "Notes", "Status", "Actual Result", "Tester",
]

PRIORITY_FILLS = {
    "P0": PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid"),
    "P1": PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid"),
    "P2": PatternFill(start_color="92D050", end_color="92D050", fill_type="solid"),
    "P3": PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid"),
}

PRIORITY_FONTS = {
    "P0": Font(bold=True, color="C00000"),  # dark red
    "P1": Font(bold=True, color="FF8C00"),  # amber
    "P2": Font(bold=True, color="0070C0"),  # blue
    "P3": Font(bold=True, color="7F7F7F"),  # gray
}

GROUP_FILL = PatternFill(start_color="95B3D7", end_color="95B3D7", fill_type="solid")
GROUP_FONT = Font(bold=True, color="000000", size=11)

HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
TABLE_HEADER_FONT = Font(bold=True, size=10)
TABLE_HEADER_FILL = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
SUB_HEADING_FONT = Font(bold=True, size=11.5)
SECTION_TITLE_FONT = Font(bold=True, size=12)
SECTION_TITLE_RED_FONT = Font(bold=True, size=12, color="FF0000")
DOC_TITLE_FONT = Font(bold=True, size=14)
METADATA_FONT = Font(italic=True, size=10, color="555555")

THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
WRAP_ALIGNMENT = Alignment(wrap_text=True, vertical="top")
NO_WRAP_ALIGNMENT = Alignment(wrap_text=False, vertical="top")
CENTER_ALIGNMENT = Alignment(horizontal="center", vertical="center")


# --- Utility Helpers ---

def clamp_width(width: int) -> int:
    """Clamp column width between 12 and MAX_COL_WIDTH."""
    return max(min(width, MAX_COL_WIDTH), 12)


def grow_column_width(ws, col_idx: int, desired_width: int):
    """Set column width only if new value is larger (never shrink)."""
    col_letter = get_column_letter(col_idx)
    current = ws.column_dimensions[col_letter].width or 0
    clamped = clamp_width(desired_width)
    if clamped > current:
        ws.column_dimensions[col_letter].width = clamped


def auto_size_columns(ws, start_row: int = 1, end_row: int = None, max_col: int = None):
    """Scan cells and grow column widths to fit content (never shrink)."""
    end_row = end_row or ws.max_row or 1
    max_col = max_col or ws.max_column or 1
    for col_idx in range(1, max_col + 1):
        max_len = 0
        for r in range(start_row, end_row + 1):
            cell_val = ws.cell(row=r, column=col_idx).value
            if cell_val:
                cell_str = str(cell_val)
                longest_line = max((len(line) for line in cell_str.split('\n')), default=0)
                max_len = max(max_len, min(longest_line, MAX_COL_WIDTH))
        grow_column_width(ws, col_idx, max_len + 3)


def strip_blank_lines(lines: list[str]) -> list[str]:
    """Strip leading and trailing blank lines from a list of strings."""
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


# --- Rich Text Helpers ---

def parse_markdown_styles(text: str):
    """
    Parse markdown formatting and return CellRichText or plain string.

    Supported: **bold**, *italic*, __underline__, ~~strikethrough~~, ***bold+italic***
    """
    if not text:
        return text

    if not re.search(r'\*{1,3}[^*]+\*{1,3}|__[^_]+__|_[^_]+_|~~[^~]+~~', text):
        return text

    pattern = r'(\*\*\*.*?\*\*\*|\*\*.*?\*\*|\*[^*]+?\*|__.*?__|_[^_]+?_|~~.*?~~)'
    parts = re.split(pattern, text)

    if len(parts) == 1:
        return text

    # Mapping: (prefix, suffix) -> InlineFont kwargs
    style_map = [
        ("***", "***", {"b": True, "i": True}),
        ("**", "**", {"b": True}),
        ("__", "__", {"u": "single"}),
        ("~~", "~~", {"strike": True}),
        ("*", "*", {"i": True}),
        ("_", "_", {"i": True}),
    ]

    blocks = []
    normal_inline = InlineFont()

    for part in parts:
        if not part:
            continue

        matched = False
        for prefix, suffix, kwargs in style_map:
            if part.startswith(prefix) and part.endswith(suffix) and len(part) > len(prefix) + len(suffix):
                # Avoid matching ** when checking for *
                if prefix == "*" and part.startswith("**"):
                    continue
                if prefix == "_" and part.startswith("__"):
                    continue
                inner = part[len(prefix):-len(suffix)]
                if inner:
                    blocks.append(TextBlock(InlineFont(**kwargs), inner))
                matched = True
                break

        if not matched:
            blocks.append(TextBlock(normal_inline, part))

    return CellRichText(*blocks) if blocks else text


def write_styled_cell(ws, row: int, col: int, text, font=None, alignment=None):
    """Write a cell converting markdown styles to Excel rich text."""
    cell = ws.cell(row=row, column=col)

    if not text:
        cell.value = ""
    else:
        rich = parse_markdown_styles(str(text))
        if isinstance(rich, CellRichText):
            cell.value = rich
        else:
            cell.value = rich
            if font:
                cell.font = font

    if alignment:
        cell.alignment = alignment
    return cell


# --- Markdown Table Parsing ---

def parse_markdown_table(text: str):
    """
    Parse a markdown table into headers and rows.
    Returns (headers, rows) or (None, None) if not a table.
    """
    lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
    if len(lines) < 2:
        return None, None

    if '|' not in lines[0]:
        return None, None

    def parse_row(line):
        cells = line.split('|')
        if cells and cells[0].strip() == '':
            cells = cells[1:]
        if cells and cells[-1].strip() == '':
            cells = cells[:-1]
        return [c.strip() for c in cells]

    headers = parse_row(lines[0])

    # Skip separator line (---|---|---)
    data_start = 2 if (len(lines) > 1 and re.match(r'^[\s|:-]+$', lines[1])) else 1

    rows = [parse_row(line) for line in lines[data_start:] if '|' in line]
    return headers, rows


def is_table_section(body: str) -> bool:
    """Check if the section body is primarily a markdown table."""
    lines = [line.strip() for line in body.strip().split('\n') if line.strip()]
    if len(lines) < 3:
        return False
    pipe_lines = sum(1 for line in lines if '|' in line)
    return pipe_lines >= len(lines) * 0.6


# --- Parsing ---

def parse_metadata(text: str) -> list[str]:
    """Parse YAML frontmatter or legacy blockquote metadata."""
    metadata = []
    frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)

    if frontmatter_match:
        for line in frontmatter_match.group(1).strip().split('\n'):
            line = line.strip()
            if line and ':' in line:
                key, _, value = line.partition(':')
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


# --- Excel Sheet Writers ---

def write_table_to_sheet(ws, start_row: int, headers: list, rows: list) -> int:
    """Write markdown table as formatted Excel table. Returns next row."""
    num_cols = len(headers)

    # Header row
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=start_row, column=col_idx)
        rich = parse_markdown_styles(header)
        cell.value = rich if isinstance(rich, CellRichText) else header
        cell.font = TABLE_HEADER_FONT
        cell.fill = TABLE_HEADER_FILL
        cell.alignment = CENTER_ALIGNMENT
        cell.border = THIN_BORDER

    # Data rows
    current_row = start_row + 1
    for row_data in rows:
        for col_idx in range(num_cols):
            cell_value = row_data[col_idx] if col_idx < len(row_data) else ""
            cell = ws.cell(row=current_row, column=col_idx + 1)
            rich = parse_markdown_styles(cell_value)
            cell.value = rich if isinstance(rich, CellRichText) else cell_value
            cell.alignment = WRAP_ALIGNMENT
            cell.border = THIN_BORDER
        current_row += 1

    # Auto-size table columns (grow only)
    for col_idx in range(1, num_cols + 1):
        max_len = len(str(headers[col_idx - 1])) if col_idx <= len(headers) else 10
        for r in range(start_row, current_row):
            cell_val = ws.cell(row=r, column=col_idx).value
            if cell_val:
                max_len = max(max_len, min(len(str(cell_val)), MAX_COL_WIDTH))
        grow_column_width(ws, col_idx, max_len + 2)

    return current_row


def write_mixed_content(ws, start_row: int, body: str) -> int:
    """
    Render mixed content (### headings, tables, text) to sheet.
    Returns next available row.
    """
    row = start_row
    blocks = _split_into_blocks(body)

    for i, (block_type, content) in enumerate(blocks):
        if block_type == 'heading':
            # Add spacing before heading (except the first block)
            if i > 0:
                row += 1
            cell = ws.cell(row=row, column=1, value=content)
            cell.font = SUB_HEADING_FONT
            row += 1

        elif block_type == 'table':
            headers, table_rows = parse_markdown_table(content)
            if headers and table_rows is not None:
                row = write_table_to_sheet(ws, row, headers, table_rows)
            else:
                row = _write_text_lines(ws, row, content.split('\n'))

        elif block_type == 'text':
            lines = strip_blank_lines(content.split('\n'))
            row = _write_text_lines(ws, row, lines)

    return row


def _split_into_blocks(body: str) -> list[tuple[str, str]]:
    """Split markdown body into typed blocks: heading, table, or text."""
    lines = body.split('\n')
    blocks = []
    current_lines = []

    i = 0
    while i < len(lines):
        stripped = lines[i].strip()

        # Sub-heading
        if stripped.startswith('### '):
            if current_lines:
                blocks.append(('text', '\n'.join(current_lines)))
                current_lines = []
            blocks.append(('heading', stripped[4:].strip()))
            i += 1
            continue

        # Table detection
        if '|' in stripped and not stripped.startswith('#'):
            table_lines = []
            j = i
            while j < len(lines) and ('|' in lines[j].strip() or re.match(r'^[\s|:-]+$', lines[j].strip())):
                table_lines.append(lines[j].strip())
                j += 1
            if len(table_lines) >= 2:
                if current_lines:
                    blocks.append(('text', '\n'.join(current_lines)))
                    current_lines = []
                blocks.append(('table', '\n'.join(table_lines)))
                i = j
                continue

        current_lines.append(lines[i])
        i += 1

    if current_lines:
        blocks.append(('text', '\n'.join(current_lines)))

    return blocks


def _write_text_lines(ws, row: int, lines: list[str]) -> int:
    """Write non-empty, non-separator text lines to column A. Returns next row."""
    for line in lines:
        text = line.strip()
        if not text or re.match(r'^[\s|:-]+$', text):
            continue
        write_styled_cell(ws, row, 1, text, alignment=NO_WRAP_ALIGNMENT)
        row += 1
    return row


def create_overview_sheet(wb: Workbook, doc_title: str, metadata: list, sections: list):
    """Create the Overview sheet with all non-testcase content."""
    ws = wb.active
    ws.title = "Overview"

    # Document title
    ws.cell(row=1, column=1, value=doc_title).font = DOC_TITLE_FONT
    row = 2

    # Metadata
    if metadata:
        row += 1
        for meta_line in metadata:
            ws.cell(row=row, column=1, value=meta_line).font = METADATA_FONT
            row += 1
        row += 1
    else:
        row = 3

    # Sections
    for section in sections:
        title = section["title"]
        body = section["body"]

        # Section title with optional red highlight
        is_warning = "Missing" in title or "Unclear" in title
        cell = ws.cell(row=row, column=1, value=title)
        cell.font = SECTION_TITLE_RED_FONT if is_warning else SECTION_TITLE_FONT
        row += 1

        if not body:
            row += 1
            continue

        # Pure table section
        if is_table_section(body):
            headers, table_rows = parse_markdown_table(body)
            if headers and table_rows is not None:
                row = write_table_to_sheet(ws, row, headers, table_rows)
                row += 1
                continue

        # Mixed content
        row = write_mixed_content(ws, row, body)
        row += 1

    # Final auto-size all columns
    auto_size_columns(ws)


def create_testcases_sheet(wb: Workbook, test_cases: list):
    """Create the Testcases sheet."""
    ws = wb.create_sheet(title="Testcases")

    # Header row
    for col, header in enumerate(TC_HEADERS, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER_ALIGNMENT
        cell.border = THIN_BORDER

    # Data rows
    field_order = [
        "id", "platform", "category", "title", "priority", "test_type", "design_method",
        "requirement", "precondition", "test_steps", "test_data",
        "expected_results", "notes", "status", "actual_result", "tester",
    ]

    current_group = None
    row = 2
    visible_no = 1
    tc_rows = []

    for tc in test_cases:
        group = tc.get("group", "")
        if group != current_group:
            current_group = group
            if group:
                # Group header row — fill all cells gray, write name in col 1
                for col in range(1, len(TC_HEADERS) + 1):
                    cell = ws.cell(row=row, column=col)
                    cell.fill = GROUP_FILL
                    cell.border = THIN_BORDER
                first = ws.cell(row=row, column=1, value=group.upper())
                first.font = GROUP_FONT
                first.alignment = Alignment(horizontal="left", vertical="center", indent=1)
                ws.row_dimensions[row].height = 22
                row += 1

        # TC data row
        tc_rows.append(row)
        values = [visible_no] + [tc[field] for field in field_order]
        for col, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=col)
            if isinstance(val, str) and "**" in val:
                rich = parse_markdown_styles(val)
                cell.value = rich if isinstance(rich, CellRichText) else val
            else:
                cell.value = val
            cell.alignment = WRAP_ALIGNMENT
            cell.border = THIN_BORDER

        # Priority color (column 6)
        p_cell = ws.cell(row=row, column=6)
        p = tc.get("priority", "")
        if p in PRIORITY_FONTS:
            p_cell.font = PRIORITY_FONTS[p]
            p_cell.alignment = Alignment(horizontal="center", vertical="top")

        row += 1
        visible_no += 1

    # Status dropdown — only on TC data rows
    if tc_rows:
        status_dv = DataValidation(
            type="list",
            formula1=f'"{",".join(STATUS_VALUES)}"',
            allow_blank=True,
        )
        status_dv.error = "Please select a valid status"
        status_dv.errorTitle = "Invalid Status"
        status_dv.prompt = "Select test execution status"
        status_dv.promptTitle = "Status"
        ws.add_data_validation(status_dv)
        for r in tc_rows:
            status_dv.add(ws.cell(row=r, column=15))

    # Column widths
    col_widths = [5, 18, 15, 30, 50, 8, 14, 14, 20, 45, 55, 50, 55, 40, 12, 40, 12]
    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Hide columns beyond TC table
    for col_idx in range(len(TC_HEADERS) + 1, len(TC_HEADERS) + 100):
        ws.column_dimensions[get_column_letter(col_idx)].hidden = True

    last_row = row - 1
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(TC_HEADERS))}{last_row}"


# --- Main ---

def generate_excel(input_path: str, output_path: str):
    """Parse markdown and generate Excel file."""
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)

    content = input_file.read_text(encoding="utf-8")
    doc_title, metadata, overview_sections, test_cases = parse_markdown(content)

    if not test_cases:
        print(f"WARNING: No test cases found in {input_path}")
        print("  Expected format: ### [P{0-3}] TC-{MODULE}-{NNN}: {Title}")

    wb = Workbook()
    create_overview_sheet(wb, doc_title, metadata, overview_sections)
    create_testcases_sheet(wb, test_cases)

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_file))

    print(f"Done! Generated {len(test_cases)} test cases")
    print(f"  Overview sections: {len(overview_sections)}")
    print(f"  Output: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate Excel file from aidlc-testcase markdown output"
    )
    parser.add_argument("--input", "-i", required=True,
                        help="Path to input markdown file")
    parser.add_argument("--output", "-o", required=True,
                        help="Path to output Excel file")
    args = parser.parse_args()
    generate_excel(args.input, args.output)


if __name__ == "__main__":
    main()
