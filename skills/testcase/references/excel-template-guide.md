# Guide to Creating an Excel Template for Test Case Export

## Overview

The Excel template file (`.aidlc/templates/testcase.xlsx`) lets you customize the output format when exporting test cases to Excel. The script reads the template, finds the shortcodes, and replaces them with real data from the markdown test case file.

## Template Structure

The template consists of **2 sheets**:

| Sheet | Required | Description |
|-------|----------|--------|
| **Testcases** | ✅ Required | Test case list table — contains the header row + 1 template row with shortcodes |
| **Overview** | ❌ Optional | Overview information — if missing, the script auto-creates a default layout |

## Sheet "Testcases"

### Structure

The Testcases sheet needs:
1. **Header row**: Column titles (customize names, style, font, color freely)
2. **Template row**: The row right below the header, containing the shortcodes — the script duplicates this row for each test case

### Example layout

| Row | A | B | C | D | E | F | ... |
|-----|---|---|---|---|---|---|-----|
| 1 | No | ID | Platform | Category | Title | Priority | ... |
| 2 | {no} | {id} | {platform} | {category} | {title} | {priority} | ... |

- **Row 1** = Header (any style)
- **Row 2** = Template row (this row's style is copied to every data row)

### Shortcodes for Test Cases

Contract order in the markdown file:

| Shortcode | Description | Notes |
|-----------|--------|---------|
| `{no}` | Auto-incrementing sequence number | `1`, `2`, `3` |
| `{id}` | Test case ID | `TC-LOGIN-001` |
| `{platform}` | Target platform | Empty if the spec has no multi-platform requirement |
| `{category}` | Full category | `Login Form > Email Field` |
| `{category_level1}` | Category level 1 | `Login Form` |
| `{category_level2}` | Category level 2 | `Email Field` |
| `{category_level3}` | Category level 3 | `Validation` |
| `{title}` | Test case title | `Verify login with valid credentials` |
| `{priority}` | Priority level (auto-colored) | `P0`, `P1`, `P2`, `P3` |
| `{test_type}` | Test type | `Functional`, `Boundary`, `Security` |
| `{design_method}` | Design method | `EP`, `BVA`, `ST`, `EG` |
| `{requirement}` | Requirement reference | `FR-001`, `"Spec" > "Section"` |
| `{precondition}` | Prerequisite condition | `User is logged in` |
| `{test_steps}` | Execution steps (multi-line) | `1. Open login page\n2. Enter email` |
| `{test_data}` | Concrete test data | `email: test@example.com` |
| `{expected_results}` | Expected results (multi-line) | `1. Login page is displayed` |
| `{notes}` | Additional notes | `Source: EP, Assumption: ...` |
| `{status}` | Test status (with dropdown) | `Not Run` |
| `{actual_result}` | Actual result (filled by tester) | _(empty)_ |
| `{tester}` | Executor (filled by tester) | _(empty)_ |

### Rules

- No need to use every shortcode — only place shortcodes for the columns you want to show
- Column order is completely up to you — whichever column holds a shortcode is where its data appears
- The template row's style (font, color, border, alignment) is copied to all data rows
- `{priority}` automatically overrides the background color: P0=red, P1=orange, P2=green, P3=blue
- `{status}` automatically adds dropdown validation
- `{platform}` is left empty if the spec has no multi-platform requirement

## Sheet "Overview"

### If present in the template

The script scans all cells and replaces shortcodes with real values. You are free to design the layout.

### If not present in the template

The script automatically creates an Overview sheet with a default layout containing: document title, metadata, test summary (total, P0–P3 counts), and all overview sections from the markdown file.

### Metadata shortcodes

| Shortcode | Description | Example |
|-----------|--------|-------|
| `{doc_title}` | Full document title | `Test Cases: Payment Checkout` |
| `{spec_name}` | Spec/feature name | `Payment Checkout` |
| `{version}` | Version from frontmatter | `1.2.0` |
| `{based_on}` | Source documents (`traces` in the frontmatter) | `SRS-PAYMENT` |
| `{author}` | Author name | `TuyenNV` |
| `{created_at}` | Test case file creation date | `2026-09-19` |
| `{reviewer}` | Reviewer name | _(empty)_ |
| `{reviewed_at}` | Review date | _(empty)_ |
| `{date}` | Export date (date the script runs) | `2026-09-19` |

### Statistics shortcodes

| Shortcode | Description | Example |
|-----------|--------|-------|
| `{total_cases}` | Total number of test cases | `45` |
| `{p0_count}` | Number of P0 | `5` |
| `{p1_count}` | Number of P1 | `18` |
| `{p2_count}` | Number of P2 | `15` |
| `{p3_count}` | Number of P3 | `7` |
| `{p0_percent}` | P0 ratio | `11.1%` |
| `{p1_percent}` | P1 ratio | `40.0%` |
| `{p2_percent}` | P2 ratio | `33.3%` |
| `{p3_percent}` | P3 ratio | `15.6%` |

### Section content shortcodes

Insert the entire content of a section from the markdown file. Corresponds to the sections in the skill's template:

| Shortcode | Source section | Notes |
|-----------|---------------|---------|
| `{requirement_summary}` | Requirement Summary | Always present |
| `{not_covered}` | Not Covered | Only present when some requirements are not checked in this file |
| `{common_test_data}` | Common Test Data | Only present when several cases share data |
| `{open_questions}` | Open Questions | Only present when there are open questions |
| `{coverage_strategy}` | Test Coverage Strategy | Always present |
| `{conventions}` | Conventions & Terminology | Always present |

## How to Use

### Run command

```bash
python3 scripts/export_xls_with_template.py \
    --input "docs/features/{feature}/testcases/{name}.md" \
    --template ".aidlc/templates/testcase.xlsx" \
    --output "docs/features/{feature}/testcases/{name}-{version}.xlsx"
```

### Parameters

| Parameter | Short | Required | Description |
|---------|----------|----------|--------|
| `--input` | `-i` | ✅ | Path to the markdown test case file |
| `--template` | `-t` | ✅ | Path to the Excel template file |
| `--output` | `-o` | ✅ | Path to the output Excel file |

### Processing logic

1. Read and parse the markdown test case file
2. Load the Excel template file
3. Find the "Testcases" sheet → identify the template row (the row containing shortcodes)
4. Duplicate the template row for each test case, replacing shortcodes with real values
5. Process the "Overview" sheet (replace shortcodes, or create it if missing)
6. Apply priority color coding + status dropdown
7. Save the output file

## Example Templates

### Minimal template (Testcases only)

Create an `.xlsx` file with 1 sheet named "Testcases":

| Row 1 (Header) | No | ID | Platform | TC Name | Priority | Steps | Expected Results | Status |
|---|---|---|---|---|---|---|---|---|
| Row 2 (Template) | {no} | {id} | {platform} | {title} | {priority} | {test_steps} | {expected_results} | {status} |

### Full template (both sheets)

**Sheet "Testcases"**: As above but with all columns.

**Sheet "Overview"**:

| Row | A | B |
|-----|---|---|
| 1 | **Test Report** | |
| 2 | Version: | {version} |
| 3 | Based-on: | {based_on} |
| 4 | Author: | {author} |
| 5 | Date: | {created_at} |
| 6 | Export date: | {date} |
| 7 | | |
| 8 | **Summary** | |
| 9 | Total cases: | {total_cases} |
| 10 | P0: | {p0_count} ({p0_percent}) |
| 11 | P1: | {p1_count} ({p1_percent}) |
| 12 | P2: | {p2_count} ({p2_percent}) |
| 13 | P3: | {p3_count} ({p3_percent}) |
| 14 | | |
| 15 | **Requirement Summary** | |
| 16 | {requirement_summary} | |
| 17 | **Open Questions** | |
| 18 | {open_questions} | |

## Combining multiple shortcodes in 1 cell

The script replaces all shortcodes within the same cell sequentially.

| Cell content | Result |
|---------------------|---------|
| `{precondition}{nl}{test_steps}{nl}{test_data}` | 3 fields separated by newlines |
| `[{priority}] {title}` | `[P1] Verify login with valid email` |
| `Steps:{nl}{test_steps}{nl}{hr}{nl}Data: {test_data}` | Steps + separator + Data |
| `{id} - {category}` | `TC-LOGIN-001 - Login Form > Email Field` |

### Utility shortcodes

| Shortcode | Description | Output |
|-----------|--------|--------|
| `{nl}` | Line break | `\n` character in the cell |
| `{hr}` | Horizontal separator line | `───────────` |
| `{tab}` | Tab | Tab character |

## Category Level Shortcodes

Category has a multi-level structure separated by `>`, for example: `Login Form > Email Field > Format Validation`

| Shortcode | Value (for the category above) |
|-----------|----------------------------|
| `{category}` | `Login Form > Email Field > Format Validation` |
| `{category_level1}` | `Login Form` |
| `{category_level2}` | `Email Field` |
| `{category_level3}` | `Format Validation` |
| `{category_level4}` | _(empty — level does not exist)_ |

### Example split-category layout

| Col A | Col B | Col C | Col D |
|-------|-------|-------|-------|
| Module | Feature | Sub-feature | Title |
| {category_level1} | {category_level2} | {category_level3} | {title} |

### Rules

- `{category_levelN}` with N > the actual number of levels → returns an empty string
- Levels are split on the `>` character and whitespace is trimmed
- `{category}` and `{category_levelN}` can be used at the same time in different cells

## Notes

- The template only needs to be created **once**, reused for all specs
- Style/format in the template is preserved — customize the look freely
- If there is no template, use the `export_xls.py` script (exports the default layout)
- Shortcodes must be spelled exactly, surrounded by `{` and `}`
- Shortcodes are case-insensitive but should be kept lowercase
- A cell can contain **multiple shortcodes** combined with static text
