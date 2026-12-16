# aidlc:testcase

A skill that generates professional test cases from requirement documents (requirements/specs), applying 4 design methods (EP/BVA/ST/EG) following a structured 8-group flow.

---

## Input

### Required

| Type | Description |
|------|--------|
| Spec/feature name | AI determines it from context; if unclear → asks again |
| Requirement source | At least 1 of: `requirements.md`, `design.md`, BRD, user story, markdown/docx/pdf file |

### Optional

- `{perspective_dir}/testcase.md` (default `docs/perspectives/testcase.md`) — the project's shared test perspective
- Screenshots, wireframes, mockups
- Prototype URL

---

## Output

Markdown file at: `{specs_dir}/{spec}/testcases/{name}.md` (default `specs_dir` = `docs/specs`)

| Section | Description | When present |
|---------|--------|-----------|
| Requirement Summary | 3–6 bullet summary of the main requirements | Always |
| Open Questions | Unconfirmed gaps/questions — no TCs generated for these items | Only when gaps exist |
| Conventions & Terminology | Design Method, Priority, Status tables | Always (static) |
| Test Coverage Strategy | Groups covered, methods used, skipped groups and reasons | Always |
| Test Cases | TC list grouped into the 8 groups below | Always |

**8 test case groups:**

| # | Group | Content |
|---|------|----------|
| 1 | Navigation | Navigation, entry points, redirects |
| 2 | Permission | Access control by role |
| 3 | UI | Display, validation, responsive |
| 4 | State / Flow | Business flow, screen states |
| 5 | Logic | Invalid cases, error cases, happy cases |
| 6 | Performance | Response time, large data loads |
| 7 | Security | Authentication, API authorization, injection |
| 8 | Impact | Impact on related modules/features |

In addition, **Excel (.xlsx)** can be exported on request — see [Excel Export](#excel-export).

---

## How to trigger

**Option 1 — Call directly:**

```text
/aidlc:testcase
Write test cases for the login feature, requirements at: docs/specs/login/details/web/requirements.md
```

**Option 2 — Automatic trigger** via the `aidlc-testcase-trigger` rule when the prompt contains keywords:
`test case`, `viết test`, `sinh test`, `tạo test`, `QA`, `test plan`, `generate test`

```text
Write test cases for the login feature
Create test cases for the user-management spec
```

---

## Workflow overview

```
0. Determine mode → 1. Prepare → 2. Generate TCs → 3. Priority → 4. Deduplicate → 5. Quality Gate → 6. Write file → 7. Export Excel (if requested) → 8. Report
U. Update existing file → 5 → 6 → 7 → 8
```

0. **Determine mode** — Create new, Update (file exists, requirement changed, Open Questions answered, add TCs for a just-fixed bug), or Excel export only
1. **Prepare** — Read requirements in priority order (plus `fixbug_*.md` / `cr_*.md` / `plan_*.md` when testing for Quick Flow), review mockups, apply the Gap Policy
2. **Generate TCs** — 8 groups with 4 design methods (EP/BVA/ST/EG)
3. **Priority** — Assign P0–P3 by impact and frequency
4. **Deduplicate** — Check the 5 quality questions
5. **Quality Gate** — Checklist before writing the file
6. **Write file** → 7. **Export Excel** (only when requested) → 8. **Report results**

---

## Excel Export

```bash
# Default layout
python scripts/export_xls.py \
    --input "docs/specs/{spec}/testcases/{name}.md" \
    --output "docs/specs/{spec}/testcases/{name}-{version}.xlsx"

# Using a custom template
python scripts/export_xls_with_template.py \
    --input "docs/specs/{spec}/testcases/{name}.md" \
    --template "docs/templates/testcase.xlsx" \
    --output "docs/specs/{spec}/testcases/{name}-{version}.xlsx"
```

See the template creation guide at `docs/excel-template-guide.md`.

---

## Usage tips

- Attach **mockup images** so the AI can find more cases from the actual UI
- If there are large gaps in the requirements → the AI will stop and ask before continuing
- Each scope has only one markdown file, edited in place when updating (version recorded in the frontmatter, history via git). Exported Excel files carry the version in their name to tell apart the copies sent to testers
