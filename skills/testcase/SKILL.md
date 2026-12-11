---
name: testcase
version: 6.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generate test cases from requirements/specs, mockups or a prompt description (EP/BVA/ST/EG, requirement ↔ test case traceability) and export them to Excel.
---

# aidlc test case

## When to use

Applies 4 design methods (EP/BVA/ST/EG) following an 8-group flow, bidirectional requirement ↔ test case traceability, a self-checking quality gate, deduplication, and Excel export (with or without template). Inputs: spec markdown, spreadsheet, mockup URL, screenshot, wireframe, or requirements written directly in the prompt.

Use when the user mentions: writing test cases, creating tests, generating test scenarios, testing a feature, QA for a spec/feature, creating a test plan, exporting test cases to Excel — even when the user says only something short like "tạo test cho X", "gen test case", "viết test", "kiểm thử". Also use on: "test case", "sinh test case", "test plan", "QA", "export excel", "xuất excel", "tạo excel", "xlsx" for test cases; after a bug fix (create test cases for the just-fixed bug).

## Read config

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{spec_dir}` (reads SRS/BD, `details/*/requirements.md`; writes `testcases/`), `{detail_dir}` (reads Quick Flow files: `fixbug_*.md`, `cr_*.md`, `plan_*.md`), `{template_dir}` and `{perspective_dir}`.

---

## Scope

Test cases are always tied to one spec (determined per `shared/conventions.md` § Determine `{spec}`), output at:

```
{spec_dir}/testcases/{name}.md               ← single source of truth, edited in place when updating
{spec_dir}/testcases/{name}-{version}.xlsx    ← snapshot sent to testers (when exported)
```

- `{name}` — kebab-case file name, decided by the tester/agent based on the request: the whole spec (default `{spec}`), per detail (e.g.: `android`, `web_comment`), or per business group (e.g.: `article-publish`). Tell the user which split was chosen.
- `{version}` — `version` in the markdown file's frontmatter: inherited from the template when creating new (e.g.: `1.0.0`), incremented on update. The markdown file name does **not** contain the version — each scope has only one file, so the AI and readers don't open an outdated copy by mistake. Change history is available via git and each TC's Notes `Added/Updated/Removed in v{version}`.

**When updating:** follow § Workflow step U — edit `{name}.md` in place, do not create a new file.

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

After the user answers → continue, record the items still open in `## Open Questions`.

**Gaps include:** unclear requirements, conflicts between sources, insufficient information to write a test case, unconfirmed sub-requirements.

### Interaction Control

- Only ask when a gap or blocking issue prevents continuing
- Combine all questions into one ask, avoid asking them one by one
- Gaps the user cannot answer → record in `## Open Questions`, do not write test cases for those parts

## Role of the 4 Design Methods

| Method | Question answered | Output |
|--------|----------------|--------|
| **EP** | *"What input classes does this requirement have?"* | List of valid + invalid classes (requirement-specific) |
| **BVA** | *"At each class boundary, which specific values need testing?"* | Boundary points: min-1, min, max, max+1 |
| **ST** | *"Which flows will real users go through?"* | Step-by-step scenario: precondition → steps → expected |
| **EG** | *"Based on experience, where is it likely to break that the 3 methods above didn't think of?"* | Supplementary cases beyond EP/BVA/ST |

**Principles:**
- EP and BVA are a pair: EP determines the boundary → BVA tests the points at that boundary
- EP and ST are a pair: EP counts the valid classes → ST writes a scenario for each class
- EG **does not replace** EP/BVA/ST — it only supplements after the other 3 methods have run

## Workflow

Each step below has a detailed section with the same number.

```
0. Determine mode → Create new (step 1) · Update (step U) · Excel export only (step 7)
1. Prepare — read input, apply Gap Policy
   - Large gap → ask user → STOP until clarified
2. Generate test cases by 8 groups
3. Assign priority
4. Deduplicate
5. Quality Gate
6. Write file
7. Export Excel                (only when the user requests)
8. Report results              (once, at the end of the run)

U. Update existing test cases (read input per step 1) → step 5 → 6 → 7 (if requested) → 8
```

### 0. Determine mode

Determine `{spec}` from context (file name, content, or user-provided) and `{name}` per § Scope. Then:

| Situation | Mode |
|------------|------|
| `{spec_dir}/testcases/{name}.md` does not exist yet, or the user explicitly asks to "recreate from scratch" | **Create new** → step 1 |
| File exists + the user asks to update/supplement, the source requirement has changed, the user answers Open Questions, or TCs need to be added for a just-fixed bug | **Update** → step U |
| File exists + the user only asks to export Excel | **Excel export only** → step 7 → 8. Do not re-read the requirements, do not regenerate test cases |

A legacy-style file `{name}-{version}.md` still exists → handle it per § Scope (rename to `{name}.md`) first, then choose the mode per the table above.

The user asks for both generating/updating and exporting Excel in the same run → run the corresponding mode, step 7 is part of that run.

### 1. Prepare — Read input and context

Perform before generating any test case:

1. Read **all** available requirement sources, in priority order:
   `{spec_dir}/SRS.md` → `{spec_dir}/BD.md` → `{spec_dir}/details/{detail}/requirements.md` (testing a specific detail, or a spec without SRS/BD) → direct input from the user.
   Conflicting sources → the earlier source wins; record the conflict in `## Open Questions`. Exception: a `requirements.md` with a base-on document only records what is added/different from the base-on — a requirement marked `Differs {ID}` wins over the base-on for that detail (not a conflict); base-on is not SRS/BD → also read the base-on part within the scope slice.
2. **Testing a just-fixed bug / CR / small plan** (skill `develop` — Quick Flow): also read `{detail_dir}/fixbug_{bug}.md`, `cr_{cr}.md` or `plan_{plan}.md`. Take the **expected behavior**, reproduction steps and impact scope recorded in the file (fixbug: § Symptoms, § Post-Fix Verification; cr: § Change Request, § Impact Analysis) — not from the fixed code (§ Independent from Code). Requirement ID uses the no-code document form, e.g.: `"fixbug_login-timeout.md" > "Symptoms"`. Generate TCs reproducing the bug (regression) + TCs for the impact scope; write them into the test case file of the scope containing that function (usually step U).
3. If `{perspective_dir}/testcase.md` exists → read it right before step 2 and apply it per `shared/conventions.md` § Perspective (the project's test perspective: prioritized case groups, step detail level, test data conventions)
4. If there is a mockup URL / screenshot / wireframe → review it to understand the UI flow and screen states
5. Apply Gap Policy: classify small gaps (record in Open Questions, continue) vs large gaps (stop, ask the user)

---

### 2. Generate test cases (in 8-group order)

Before writing the first case: read `references/writing-principles.md` (once), apply it throughout this step.

Test cases are generated and organized in this order:

```
1. Navigation          (if applicable)
2. Permission          (if applicable)
3. UI                  (if applicable)
4. State / Flow        (if applicable)
5. Logic
   ├─ Invalid cases    (invalid classes + boundary cases + exception cases)
   ├─ Error cases      (blocking / flow-breaking errors)
   └─ Happy cases      (combination of valid inputs, full flow)
6. Performance         (if applicable)
7. Security            (if applicable)
8. Impact              (if applicable)
```

Each group applies only when the spec is relevant — state the reason clearly if skipped.

---

#### 2.1 Navigation

Refer to `references/navigation-cases.md` — pick the cases that fit the spec's navigation structure (menu, tab, breadcrumb, deep link, routing).

---

#### 2.2 Permission

Refer to `references/permission-cases.md` — pick cases by the spec's role/workflow (authentication, role-based access, workflow stage permission, resource-level permission).

---

#### 2.3 UI

**1 test case / (element × state)** — each different state or variation of 1 element is a separate test case.

- **Test step**: open the screen / trigger the correct state → observe the element
- **Expected result**: list each applicable item: type, text/default value, style, state, animation, display condition, hint/tooltip, datalist, responsive

---

#### 2.4 State / Flow

Read the requirement/mockup, determine:
- State before/after each action (e.g.: select radio "Yes" → additional input appears; "No" → hidden)
- Transitions between states (e.g.: Submit button only enabled when the form is valid; status Draft → Pending → Approved)
- Data retained/reset when changing state or going back to a previous step

No suggestion file — depends entirely on the requirement's business flow.

---

#### 2.5 Logic

##### Invalid cases

**a. EP: determine invalid classes (requirement-specific)**

For each input field, classify:
- Empty / missing (if required)
- Wrong data type
- Wrong format (email, phone, date...)
- Outside the allowed range (< min or > max)
- Violates a specific business rule of the requirement

Each invalid class → 1 separate test case (isolate the cause).

**b. Suggestion file as completeness check**

After EP, compare against `references/invalid-cases.md`: "Is there a common invalid type that EP hasn't caught?" → Add it if missing, skip if already covered.

**c. BVA: boundary cases for each class with a range**

Take boundary values from `references/boundary-cases.md` by field type → 4 points: min-1, min, max, max+1:
- min-1 and max+1 → Invalid boundary cases
- min and max → Happy case (valid)

**d. EG: exception cases**

Add after EP+BVA, only cases that experience says break easily: injection (SQL, XSS), unicode/emoji, extremely long strings, precision errors, overflow. Refer to the "Case Exception" sections in `references/invalid-cases.md`.

---

##### Error cases

Refer to `references/abnormal-cases.md`. Classify cases:

- **ST exception flow** (clear step order): refresh/back mid-form, session timeout, slow network, skipping a workflow step, invalid transition
- **EG single trigger** (no sequential steps): double-click submit, concurrent edit, disabled JavaScript

---

##### Happy cases

**a. EP: determine valid classes per flow**

Determine the flows — each flow is a different input set:
- Flow 1 (basic): standard input set
- Flow 2 (alternate): replace ≥1 input with another choice (if the requirement has branches)

For each flow, for each input, determine the valid classes: representative class, special class that is still valid, min boundary, max boundary.

EP result: list of combinations (valid class₁ × valid class₂ × ...). Each combination = 1 happy case.

**b. ST: write a scenario for each happy case**

Each happy case is a complete scenario:
- Precondition: initial state
- Steps: enter the inputs with representative values of the chosen valid class
- Expected result: verify the result per the test scope (UI, DB, API response...)

If several happy cases only change the value of 1 field → only record the change to that field, do not repeat the other fields.

---

#### 2.6 Performance

Refer to `references/performance-cases.md` — load time, response time, concurrent users, large dataset.

---

#### 2.7 Security

Refer to `references/security-cases.md` — authentication, injection, XSS, CSRF, IDOR, data exposure.

---

#### 2.8 Impact

Refer to `references/impact-cases.md` — data propagation, permission propagation, config & cache, side effects.

---

### 3. Assign priority

Load `references/test-priority.md` (once after all cases have been generated), assign P0/P1/P2/P3 to all cases in 1 pass.

Default priority by method:
- ST basic flow → P0
- EP valid core → P0/P1
- BVA (min, max valid) → P1; ST alternate flow → P1
- ST/EP invalid class → P1/P2; BVA (min-1, max+1 invalid) → P1/P2
- ST exception flow → P2; EG common → P2
- EG edge → P3

Check the distribution: P0 10–15%, P1 30–40%, P2 30–40%, P3 10–15%.

### 4. Deduplicate

Do not scan everything — only check at the **3 known overlap areas**:

- **Area 1 — EP ↔ BVA** (within Logic > Invalid cases): EP "invalid class outside range" vs BVA "min-1/max+1" for the same field → if duplicated: keep BVA (has a concrete value), drop the generic EP class
- **Area 2 — Permission ↔ Security**: session expired/IDOR appears in both groups → check the angle (Permission = valid user is denied; Security = attacker tries to bypass) → if the angles differ: keep both; if the same: merge
- **Area 3 — Happy case ↔ Impact**: "save succeeds → displayed correctly on the result screen" vs "save succeeds → module B reflects the new data" → different scope → usually keep both; only merge if the expected results are identical

After handling the 3 areas, apply the 5-question Quality Check to all remaining cases (see `references/deduplication-rules.md`).

### 5. Quality Gate (internal — not written to the output)

Run the entire checklist in `references/quality-gate.md`. If issues are found → fix them before output.

### 6. Write file

Save `{spec_dir}/testcases/{name}.md` per § Output Structure. Update mode: edit that file in place, do not create a new file.

### 7. Export Excel (only when the user requests)

Not requested → skip this step.


1. Identify the source markdown file: `{spec_dir}/testcases/{name}.md`. The `{version}` in the xlsx file name comes from this file's frontmatter — the xlsx file is a snapshot sent to testers, so keep the version in the name to tell sent copies apart
2. **Check template**: does `{template_dir}/testcase.xlsx` exist

   **Case A — TEMPLATE EXISTS**:
   ```bash
   python3 scripts/export_xls_with_template.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --template "{template_dir}/testcase.xlsx" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

   **Case B — NO TEMPLATE**:
   ```bash
   python3 scripts/export_xls.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

3. The Excel file has **2 sheets**:
   - **Overview**: Requirement Summary, Open Questions, Test Coverage Strategy, Conventions & Terminology
   - **Testcases**: Test case table with all columns

4. Special formatting:
   - "Status" column has a **dropdown**: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles → corresponding font style: `**bold**`, `*italic*`, `__underline__`, `~~strikethrough~~`
   - Tables (Traceability Matrix) → bordered table, header bold + centered
   - Priority cell background color: P0=red, P1=orange, P2=green, P3=blue

See details in `docs/excel-template-guide.md`.


### 8. Report results

A short report, once at the end of the run:

1. Path of the markdown file (and the xlsx file if exported). State the `{name}` split chosen (§ Scope).
2. Create new mode: number of TCs per group and per priority; requirements not yet covered (if any).
3. Update mode: TCs added (ID), TCs modified (ID + summary of changes), TCs marked removed (ID + reason), new version.
4. Open Questions newly opened or closed. Open Questions remain → remind the user to answer; when the user answers → add TCs per step U.

### U. Update existing test cases

Applies when step 0 chooses Update mode. Read input per step 1 (requirements, Quick Flow files, perspective, Gap Policy) before U.2.

**Goal:** keep TC IDs and executed test results stable. Testers compare across versions by TC ID — renumbering or regenerating everything makes the old results meaningless.

1. **Read the current copy** — `{name}.md` (legacy-style file → handle per § Scope first). File not in git (`git ls-files` returns nothing) → ask the user before editing, since editing in place loses the old copy; suggest committing first. Do not create backup files in `testcases/` (they would become outdated copies easily read by mistake). Collect: the TC list (ID, Requirement, Category), the highest sequence number of each `{MODULE}` (including removed TCs), Open Questions still open, `based-on`.
2. **Compare requirements** — compare the current requirements with the source used for the old copy (`based-on`; if the source file is in git, use git history to see the changes). Classify each requirement: added / modified / deleted / unchanged. An old Open Question that now has an answer → treat it as an added requirement. Changes cannot be determined (source no longer exists, no history) → compare each TC against the current requirements. From the classification, determine the new version per `references/output-conventions.md` §2 (add/modify/remove TC → Minor; wording-only changes → Patch).
3. **Modify affected TCs** — edit `{name}.md` in place. Run step 2 (only the relevant groups), step 3 and step 4 for added/modified requirements:

   | Requirement | TC handling |
   |-------------|----------|
   | Added | Generate new TCs |
   | Modified | Modify related TCs in place; generate more if the change creates new cases; mark TCs that are no longer valid as removed |
   | Deleted / out of scope | Mark related TCs as removed |
   | Unchanged | Keep everything as-is, including execution fields |

   Rules applied when modifying:
   - **ID:** old TCs keep their ID even when their content, priority or Category changes. New TCs continue numbering from the module's highest number found in U.1. Do not fill gaps, do not reuse IDs of removed TCs.
   - **Modified TC:** reset `Status: Not Run`, clear `Actual Result` and `Tester` (old results no longer apply to the new case); add to Notes `Updated in v{new version} — {what changed}`.
   - **New TC:** default execution fields; add to Notes `Added in v{new version}`.
   - **Removed TC** (not deleted from the file): prefix the title with `[REMOVED]`, set `Status: Skipped`, add to Notes `Removed in v{new version} — {reason + related requirement}`. Keep its position. TCs removed in a previous version stay as-is and are not counted toward coverage.
   - **Step 3:** only assign priority to new/modified TCs. Skewed distribution → report to the user, do not change old TCs' priority to rebalance.
   - **Step 4:** dedup new/modified TCs against old TCs in the same Category.
4. **Update the shared sections** — Requirement Summary, Open Questions, Test Coverage Strategy match the current requirements; frontmatter: new `version` (U.2), `based-on` if the source changed.
5. **Check and finish** — run step 5 (Quality Gate) for the whole file; issues found → go back to U.3 or U.4. Then step 6 → 7 (if requested) → 8.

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

- **Title**: Specific behavior. Forbidden vague words: "correct", "normal", "valid" without details
- **Test Steps**: Each step has only 1 action. No combining ("enter username and click login" → split into 2 steps). Steps contain only actions, no "verify/check"
- **Expected Results**: Must be observable + verifiable. Forbidden: "system processes correctly", "displays normally"
- **Test Data**: Concrete data (e.g.: `email: test@example.com`). Forbidden: `{email}`, `{username}`. For data that depends on another creation source (e.g.: an account to log in with) → clearly state the type of data to prepare (e.g.: admin role account)
- **Numbering**: Steps and Expected Results numbered from 1, consecutive, equal in count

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

**Coverage target: ≥ 95%** — Requirements not covered → put into Open Questions.

### Metadata Header

Each test case file must have YAML frontmatter at the very top of the file following the conventions in `references/output-conventions.md`.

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

See `references/output-conventions.md` for the complete rules for writing each field and the version increment rules (semver).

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
| `references/writing-principles.md` | **Start of step 2 — once** | Test case writing principles, applied throughout |
| `references/test-design-methods.md` | Step 2 when needed | Definitions + detailed examples of the 4 methods |
| `references/navigation-cases.md` | 2.1 Navigation | Navigation cases |
| `references/permission-cases.md` | 2.2 Permission | Permission cases |
| `references/invalid-cases.md` | 2.5 Logic > Invalid cases | EP completeness check + EG exception |
| `references/boundary-cases.md` | 2.5 Logic > Invalid cases | BVA value lookup by field type |
| `references/abnormal-cases.md` | 2.5 Logic > Error cases | Suggestion cases for Logic > Error cases |
| `references/performance-cases.md` | 2.6 Performance | Performance cases |
| `references/security-cases.md` | 2.7 Security | Security cases |
| `references/impact-cases.md` | 2.8 Impact | Impact cross-module cases |
| `references/test-priority.md` | 3 | Assign priority P0–P3 |
| `references/deduplication-rules.md` | 4 | Deduplication rules + 5-question quality check |
| `references/quality-gate.md` | 5 | Quality gate checklist |
| `references/output-conventions.md` | § Metadata Header | YAML frontmatter and semver versioning conventions |
| `templates/test.md` | 6 | Output template for the test case file |
| `scripts/export_xls.py` | 7 | Generate Excel with the default layout |
| `scripts/export_xls_with_template.py` | 7 | Generate Excel from a custom template |
| `docs/excel-template-guide.md` | 7 | Guide to creating an Excel template |
