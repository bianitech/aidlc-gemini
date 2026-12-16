---
name: testcase
version: 8.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generate QA test cases (executed manually by testers) from requirements/specs, mockups or a prompt description (EP/BVA/ST/EG, requirement ↔ test case traceability) and export them to Excel.
  Keywords: "QA test case", "gen/generate test case", "write test cases for testers", "test case from SRS/spec/mockup",
  "test scenario", "test case for the just-fixed bug", "export test cases to Excel", "xlsx test case".
---

# aidlc test case

## Overview

Generates test cases in 8 groups, records the design method (EP/BVA/ST/EG), bidirectional requirement ↔ test case traceability, a quality gate with a format-checking script, deduplication, and Excel export (with or without template). Inputs: spec markdown, spreadsheet, mockup URL, screenshot, wireframe, or requirements written directly in the prompt.

**Do not use when** (often confused): writing unit/integration/e2e tests in code (Jest, pytest, Playwright…) or fixing failing tests → handle it as regular coding work (skill `aidlc:develop` when following the AIDLC process). This skill only generates test cases as documents for testers to execute.

## Read config

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{spec_dir}` (reads SRS/BD, `details/*/requirements.md`; writes `testcases/`), `{detail_dir}` (reads Quick Flow files: `fixbug_*.md`, `cr_*.md`, `plan_*.md`), `{template_dir}` and `{perspective_dir}`. Editing an existing test case file in place, overwriting an xlsx file, installing packages for scripts → per `shared/conventions.md` § Actions requiring confirmation.

---

## Scope

Test cases are always tied to one spec (determined per `shared/conventions.md` § Determine `{spec}`), output at:

```
{spec_dir}/testcases/{name}.md               ← single source of truth, edited in place when updating
{spec_dir}/testcases/{name}-{version}.xlsx    ← snapshot sent to testers (when exported)
```

- `{name}` — kebab-case file name, decided by the tester/agent based on the request: the whole spec (default `{spec}`), per detail (e.g.: `android`, `web_comment`), or per business group (e.g.: `article-publish`). Tell the user which split was chosen.
- `{version}` — `version` in the markdown file's frontmatter: inherited from the template when creating new (e.g.: `1.0.0`), incremented on update. The markdown file name does **not** contain the version — each scope has only one file, so the AI and readers don't open an outdated copy by mistake. Change history is available via git and each TC's Notes `Added/Updated/Removed in v{version}`.

**When updating:** follow `update-flow.md` — edit `{name}.md` in place, do not create a new file.

**Legacy-style files `{name}-{version}.md`** (from skill < 5.0.0): pick the latest one by comparing semver numerically part by part (`1.10.0` > `1.9.0`; not string comparison), rename it to `{name}.md`, then update on top of it. The remaining old copies: report to the user, delete only when the user confirms.

## Input

### Required

- Spec/feature name — inferred from the file name, requirement content, or context provided by the user. **Only ask again if it cannot be determined.**
- Requirement source (at least 1 of the following forms):
  - SRS, Basic Design, BRD, user story, acceptance criteria, high-level requirement, or any input containing requirements
  - If the user only enters the spec name → search in `{spec_dir}/` (SRS, BD) and `{spec_dir}/details/*/requirements.md`

### Optional

- `{perspective_dir}/testcase.md` — the project's shared test perspective; apply it additionally but **personalize it for the current spec** (don't copy verbatim; if it conflicts with the requirement → the requirement wins)
- Live mockup/prototype URL, screenshot, wireframe, UI mockup (image)

## Core Principles

### Independent from Code

The test perspective **must be independent of the implementation**. Test cases are based on requirements and expected behavior, not on how the code is written. Code may be wrong — test cases are the yardstick of right/wrong based on the spec.

*(Do not apply this principle if the user says to generate test cases based on the code.)*

### Gap Policy — applies to all input types

When a gap is detected in **any input source** (requirement, spec, user story, mockup, screenshot, prompt):

**Small, isolated gap** (does not affect other parts) → record it in `## Open Questions`, continue generating test cases for the remaining parts.

**Large or widespread gap** (affects many requirements, unclear scope) → stop, report the complete list of gaps to the user in one go, do not write the file until clarified.

After the user answers → continue. Gaps the user cannot answer → record in `## Open Questions`, do not write test cases for those parts.

**Gaps include:** unclear requirements, conflicts between sources, insufficient information to write a test case, unconfirmed sub-requirements.

Apart from large gaps, do not ask the user; combine all questions into one ask.

## Design method

The **Design Method** field records the method used: **EP** (equivalence partitioning), **BVA** (boundary values), **ST** (scenario/flow), **EG** (error guessing) or a combination.

## Workflow

Each step below has a detailed section with the same number.

```
0. Determine mode → Create new (step 1) · Update (`update-flow.md`) · Excel export only (step 7)
1. Prepare — read input, apply Gap Policy
   - Large gap → ask user → STOP until clarified
2. Generate test cases by 8 groups
3. Assign priority
4. Deduplicate
5. Quality Gate
6. Write file
7. Export Excel                (only when the user requests — export-flow.md)
8. Report results              (once, at the end of the run)

U. Update existing test cases (update-flow.md) → step 5 → 6 → 7 (if requested) → 8
```

### 0. Determine mode

Determine `{spec}` from context (file name, content, or user-provided) and `{name}` per § Scope. Then:

| Situation | Mode |
|------------|------|
| `{spec_dir}/testcases/{name}.md` does not exist yet, or the user explicitly asks to "recreate from scratch" | **Create new** → step 1 |
| File exists + the user asks to update/supplement, the source requirement has changed, the user answers Open Questions, or TCs need to be added for a just-fixed bug | **Update** → `update-flow.md` |
| File exists + the user only asks to export Excel | **Excel export only** → step 7 (`export-flow.md`) → 8. Do not re-read the requirements, do not regenerate test cases |

A legacy-style file `{name}-{version}.md` still exists → handle it per § Scope (rename to `{name}.md`) first, then choose the mode per the table above.

The user asks for both generating/updating and exporting Excel in the same run → run the corresponding mode, step 7 is part of that run.

### 1. Prepare — Read input and context

Perform before generating any test case:

1. Read **all** available requirement sources, in priority order:
   `{spec_dir}/SRS.md` → `{spec_dir}/BD.md` → `{spec_dir}/details/{detail}/requirements.md` (testing a specific detail, or a spec without SRS/BD) → direct input from the user.
   Conflicting sources → the earlier source wins; record the conflict in `## Open Questions`. Exception: a `requirements.md` with a base-on document only records what is added/different from the base-on — a requirement marked `Differs {ID}` wins over the base-on for that detail (not a conflict); base-on is not SRS/BD → also read the base-on part within the scope slice.
2. **Testing a just-fixed bug / CR / small plan** (skill `develop` — Quick Flow): also read `{detail_dir}/fixbug_{bug}.md`, `cr_{cr}.md` or `plan_{plan}.md`. Take the **expected behavior**, reproduction steps and impact scope recorded in the file (fixbug: § Symptoms, § Post-Fix Verification; cr: § Change Request, § Impact Analysis) — not from the fixed code (§ Independent from Code). Requirement ID uses the no-code document form, e.g.: `"fixbug_login-timeout.md" > "Symptoms"`. Generate TCs reproducing the bug (regression) + TCs for the impact scope; write them into the test case file of the scope containing that function (usually Update mode — `update-flow.md`).
3. If `{perspective_dir}/testcase.md` exists → read it right before step 2 and apply it per `shared/conventions.md` § Perspective (the project's test perspective: prioritized case groups, step detail level, test data conventions)
4. If there is a mockup URL / screenshot / wireframe → review it to understand the UI flow and screen states
5. Apply Gap Policy: classify small gaps (record in Open Questions, continue) vs large gaps (stop, ask the user)

---

### 2. Generate test cases (in 8-group order)

Before writing the first case: read `references/writing-principles.md` (once), apply it throughout this step.

Test cases are organized in the output in this group order:

```
1. Navigation          (if applicable)  — menu, tab, breadcrumb, deep link, direct URL access
2. Permission          (if applicable)  — authentication, authorization by role / workflow stage / resource
3. UI                  (if applicable)  — 1 test case / (element × state)
4. State / Flow        (if applicable)  — state before/after an action, transitions, data retained/reset
5. Logic
   ├─ Invalid cases    — 1 case per invalid class; boundaries min-1, max+1; exception cases
   ├─ Error cases      — blocking/flow-breaking errors (network loss, timeout, double submit, concurrent edit…)
   └─ Happy cases      — combination of valid inputs, full flow; boundaries min, max
6. Performance         (if applicable)
7. Security            (if applicable)
8. Impact              (if applicable)  — effects on other modules/features
```

Each group applies only when the spec is relevant — record the reason for skipping in Test Coverage Strategy. Several happy cases differ only in the value of 1 field → only record the change to that field.

### 3. Assign priority

Load `references/test-priority.md` (once after all cases have been generated), assign P0/P1/P2/P3 to all cases in 1 pass.

Priority is assigned by each case's actual risk (P0–P3 definitions and raise/lower rules in `references/test-priority.md`), not adjusted to match a distribution ratio.

### 4. Deduplicate

Deduplicate per `references/deduplication-rules.md`. Three areas that often overlap because of the 8-group structure:

- **EP ↔ BVA** (Logic > Invalid cases): an "outside range" class and min-1/max+1 cases for the same field → keep BVA (has a concrete value).
- **Permission ↔ Security**: same session expired/IDOR → keep both if the angles differ (valid user is denied vs attacker tries to bypass), merge if the same.
- **Happy case ↔ Impact**: only merge when the expected results are identical.

### 5. Quality Gate (internal — not written to the output)

Go through the checklist in `references/quality-gate.md` (coverage, content, dedup). The format part is checked by the script in step 6 — do not check it by hand. Issues found → fix them before writing.

### 6. Write file

Save `{spec_dir}/testcases/{name}.md` per § Output Structure. Update mode: edit that file in place, do not create a new file.

After writing, run the format and coverage check script — the script reads the file with the same parser as `export_xls.py`, so wrongly formatted TCs (that the export would skip) are also caught:

```bash
python3 <skill-dir>/scripts/validate_testcase.py "{spec_dir}/testcases/{name}.md" [--source FILE ...] [--ids ID ...]
```

- Only pass the requirements within the scope of `{name}` (§ Scope) — passing the whole SRS for a test case file of one detail will report missing FRs of other details:

  | Scope of `{name}` | Arguments |
  |------------------|---------|
  | Whole spec | `--source {spec_dir}/SRS.md` (plus the details' `requirements.md` if they have `Added` requirements) |
  | One detail | `--source {detail_dir}/requirements.md`; delta-form `requirements.md` → add `--ids` for the base-on IDs in the scope slice |
  | Business group, or a source without IDs (Quick Flow file, prompt) | `--ids` for the group's IDs; no IDs → drop both, check coverage by hand per `references/quality-gate.md` A |
- Non-zero exit code → fix per the error list and run again. The script also prints coverage and the next ID of each module (used in `update-flow.md` U.1). The script needs `openpyxl` (§ Read config).

### 7. Export Excel (only when the user requests)

Not requested → skip this step. Requested → follow `export-flow.md`.

### 8. Report results

A short report, once at the end of the run:

1. Path of the markdown file (and the xlsx file if exported). State the `{name}` split chosen (§ Scope).
2. Create new mode: number of TCs per group and per priority; requirements not yet covered (if any).
3. Update mode: TCs added (ID), TCs modified (ID + summary of changes), TCs marked removed (ID + reason), new version.
4. Open Questions newly opened or closed. Open Questions remain → remind the user to answer; when the user answers → add TCs per `update-flow.md`.

---

## Reference rules

Format, traceability, metadata and file structure that steps 2–6 of § Workflow point to.

### Test Case Contract

Each test case must follow this format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

- **Platform:** {Optional — omit if the spec has no multi-platform requirement}
- **Category:** {Test case classification — see the Category rules below}
- **Test Type:** {1 of 12 types}
- **Design Method:** {EP|BVA|ST|EG or a combination}
- **Requirement:** {Source requirement reference — see the Requirement ID rules}
- **Precondition:** {prerequisite condition, or "None"}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
  ...
- **Test Data:** {concrete data, no placeholders}
- **Expected Results:**
  1. {Result for step 1}
  2. {Result for step 2}
  ...
- **Notes:** {Source tag, assumption, dependency}
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
```

#### Test Type (12 types)

Functional · Negative · Boundary · Validation · UI · Permission · Workflow · Security · Performance · Compatibility · Usability · Data Persistence

#### Category (Test case classification)

Category is used to group related test cases of the same function/area, making review and test execution easier.

**Structure:** `{Level 1} > {Level 2} > {Level 3}` (separated by `>`)
- Level 1 (required): Main functional group (e.g.: Login Form, Shopping Cart)
- Level 2 (optional): More detailed subgroup (e.g.: Email Field, Save Button)
- Level 3 (optional): Only use when a level-2 group has >10 cases and needs splitting further for easier review

**Assignment rules:**
1. Group by the function/UI component the test case checks
2. Consistent within the same spec — the same component must use the same Category
3. Names in **English**, concise, Title Case
4. Each test case has **exactly 1 Category**
5. A Category must group **≥2 test cases** — if only 1 case → merge up to the parent level
6. Do not repeat the test case title content — Category is the group, the title is the specific description
7. **Level 1 must not match a test group name** (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) — these are technical group names, not function names

**Cross-category** (test case involving multiple components): assign by **primary purpose (action under test)**.
- E.g.: "Enter invalid email + short password + click Save → 3 errors" → `Login Form > Form Submission`
- E.g.: "Enter email in wrong format" → `Login Form > Email Field`

**Order in output:**
1. Same Category placed adjacent
2. Within the same Category: main case → variation cases → by frequency → by natural flow
3. Child Category placed right after the parent Category
4. Order between Level 1 Categories follows the natural usage flow

#### Writing rules

Title, Test Steps, Expected Results, Test Data, Precondition: per `references/writing-principles.md`. Steps and Expected Results numbered from 1, consecutive, equal in count.

#### Execution Fields

| Field | Default when generating | Tester fills |
|-------|-------------------|-------------|
| **Status** | `Not Run` | Update based on actual results |
| **Actual Result** | _(empty)_ | Record the observed actual result |
| **Tester** | _(empty)_ | Name/ID of the person executing the test |

**Status values:**

| Status | Meaning | When to use |
|--------|----------|--------------|
| `Not Run` | Not executed | Default when generating test cases |
| `Passed` | Passed | Actual result matches expected |
| `Failed` | Failed | Actual result differs from expected |
| `Blocked` | Blocked | Cannot execute (dependency/environment not ready) |
| `Skipped` | Skipped | Not needed this round (out of scope, deprioritized) |
| `In Progress` | In progress | Tester is testing, no conclusion yet |

### Requirement ↔ Test Case Traceability

#### Bidirectional traceability

- **Requirement → Test Cases**: each requirement ID maps to a list of test case IDs
- **Test Case → Requirement**: each test case clearly states which requirement it covers

#### Requirement ID

| Case | Format | Example |
|------------|--------|-------|
| Document has clear codes | Use directly | `FR-001`, `BR-001` |
| Document has no codes | `"Document name" > "Section"` | `"Payment Spec" > "Checkout Rules"` |
| Section too large | Add a line reference | `"Payment Spec" > "Checkout Rules" > Line 45` |
| User enters it directly in the prompt | `[Prompt] > "Requirement summary"` | `[Prompt] > "Cart max 99 items"` |
| High-level requirement | `[High-level] > "Feature" > "Sub-req"` | `[High-level] > "Checkout" > "Validate payment"` |

Sub-requirements from a high-level requirement not yet confirmed by the user → put into **Open Questions**.

**Coverage:** every requirement outside Open Questions has ≥ 1 test case. Requirements for which no test case can be written (missing information, not confirmed) → Open Questions and report the count in step 8. Checked with `scripts/validate_testcase.py --source/--ids` (step 6).

### Metadata Header

Each test case file must have YAML frontmatter at the very top of the file following the conventions in `shared/output-conventions.md`.

```markdown
---
name: test-cases-{spec name, kebab-case}
version: {version from template}
description: {One-sentence summary of which spec/feature is being tested}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Test Cases: {Spec Name}
```

Rules for writing each field and incrementing the version: `shared/output-conventions.md` (when updating: add/modify/remove TC → Minor; wording-only changes → Patch).

### Output Structure

See the full template at `templates/test.md`. If the project has `{template_dir}/testcase.md` → use that file instead of `templates/test.md` (structure, headings, Conventions); the rules in `SKILL.md` (Test Case Contract, traceability, metadata) still apply.

Every generated test case file follows exactly this order:

1. YAML frontmatter
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Open Questions` — **only when there are** unclear requirements, missing information, or sub-requirements not yet confirmed by the user. Each item clearly states: question + related requirement + why a test case cannot be written. Do not write test cases for requirements still in Open Questions.
5. `## Conventions & Terminology` — required for new files; take the structure from `templates/test.md`, **translate it into the same language as the test cases**. Placed before Test Cases so readers grasp the conventions before reading the tests.
6. `## Test Coverage Strategy`
7. `## Test Cases` (subsections by coverage area + category)

---

## Reference documents

> **Do not read by default** — only read per the instructions in each Workflow step.

| File | Used in step | Purpose |
|------|-------------|---------|
| `update-flow.md` | Update mode | Update existing test cases, keeping TC IDs stable |
| `export-flow.md` | 7 | Export Excel (with or without template) |
| `references/writing-principles.md` | **Start of step 2 — once** | Test case writing principles, applied throughout |
| `references/test-priority.md` | 3 | Assign priority P0–P3 |
| `references/deduplication-rules.md` | 4 | Deduplication rules + 5-question quality check |
| `references/quality-gate.md` | 5 | Quality gate checklist |
| `scripts/validate_testcase.py` | 6 | Check format, ID, Category, coverage of the test case file |
| `shared/output-conventions.md` | § Metadata Header | YAML frontmatter and semver versioning conventions |
| `templates/test.md` | 6 | Output template for the test case file |
| `scripts/export_xls.py`, `scripts/export_xls_with_template.py` | 7 | Generate Excel — how to call them in `export-flow.md` |
