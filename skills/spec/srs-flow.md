# SRS Flow — SRS Creation and Update Workflow

> This file contains the complete SRS process. Read by `SKILL.md` when routing into SRS mode.
> **Paths:** `{spec_dir}` = `{specs_dir}/{spec}` — see `shared/conventions.md` § Spec directory structure.

## Automatic mode detection — DO NOT ASK the user

When SRS mode activates, **automatically** determine create vs edit:

1. Determine `{spec}` (kebab-case slug) from the screen/feature name.
2. Check whether the `{spec_dir}/` directory contains a `SRS.md` file.
   - If it **doesn't exist** → **Create** mode → § Workflow — 4 steps (STEP 0 → STEP 3)
   - If it **already exists** → **Edit Mode** → § Edit Mode — Edit an existing SRS. Do not run the 4-step workflow.

DO NOT ASK the user "create new or edit". Auto-detect. If the user explicitly requests otherwise (e.g. "recreate from scratch") → follow the user's request (overwrite, run the 4-step workflow; before overwriting, follow `shared/conventions.md` § Actions requiring confirmation).

## When to ask the user

By default infer on your own, do not ask the user about each point: domain, scope, unclear points → mark them per STEP 1 and add them to Open Questions. Ask only in two cases, batching all questions into a single turn:

1. The screen/feature name cannot be determined from the input.
2. The input is insufficient to infer any business logic (e.g. only one vague sentence "make a management screen") — do not generate an SRS from such input.

The remaining sections (principles, mandatory rules, content partitioning, quality checklist…) are rules that the STEPs and Edit Mode point to.

---

## Scope

- **Input:** URD, mockup/wireframe, user story, ticket, or a business description from the user.
- **Output:** File `{spec_dir}/SRS.md` for 1 screen/feature.
- **Unit:** Each run = 1 SRS file for 1 screen/feature.

---

## Workflow — 4 steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(context + (analysis  (SRS has   (checklist
 customer   + req.     all 7      pass +
 req.)      grouping)  sections)  user approves)
```

---

### STEP 0: Receive input & Determine context

- **Screen/feature name:** Infer from the input → notify the user. Cannot be determined → ask per § When to ask the user.
- **Scope:** Infer the in-scope/out-of-scope boundary. Ambiguous points → `[ASSUMPTION]` + OQ.
- **Customer Request:** Identify the core need or change the customer is requesting. Use business language — not implementation detail.
- **Requirement Candidates:** Create a preliminary list of the main requirements from the input. **Do not classify BR/FR yet** at this step — only list what is being requested.
- **Source conflicts:** When source code, wireframes, designs and documents contradict each other → determine the source of truth according to the project context. Cannot determine it → prefer the behavior backed by evidence from multiple sources, mark it `[PROVISIONAL]`, add it to OQ. Do not automatically prefer source code just because you are reverse-engineering. An SRS describing current behavior → reflect the actual behavior; an SRS describing target requirements → reflect the target (state this clearly in 1.2 Scope).
- **Perspective:** After reading the input, read `{perspective_dir}/SRS.md` (if present) and apply it to STEP 1–2 per `shared/conventions.md` § Perspective. Do not use the perspective as a source of BR/FR.
- **Viewpoint and readers:**
  - Written from the viewpoint of: a BA on the user's side; the system is a black box.
  - Primary readers: BrSE, customer, leader. Secondary: QA, designer, dev.
  - Used to: BrSE relays and translates for the customer; the customer confirms the need and approves; the leader knows the scope to estimate, assign work and control changes.
  - Already know: the business; not technical (checked by RG-06); do not know the solution.
  - Write to be easy to translate: short sentences, explicit subject, one term per concept, no idioms or internal shorthand.

**GATE 0:** Screen name determined. Customer Request clear. Requirement Candidates exist, and the source of each candidate is known (feeds into the `Source` field). Scope = inferred.

---

### STEP 1: Analysis & Requirement Grouping

Done internally, not presented to the user. Before writing the SRS, the result must meet:

- **Actors, entities, glossary** determined from the input. The glossary feeds into section 1.3: write in the SRS language; keep the text displayed on the UI as-is even if it is in a different language; one business concept has only one name.
- **Unclear points are marked** (§ When to ask the user):
  - `[ASSUMPTION]` — a grounded inference, with the reason.
  - `[PROVISIONAL]` — a default value or behavior not yet confirmed.
  - `Missing - OQ-NN` — not enough data to guess.

  Every marked point has a corresponding OQ in section 7.
- **Requirements grouped by business goal** before writing BRs (`./references/br-fr-guidelines.md`):
  - Multiple requirements serving one goal → one major function in 1.2 Scope / Impact.
  - Business constraints (policies, thresholds, formulas, exceptions) → BR; a group that is only a capability → no BR, goes straight into FR.
  - Multiple options/states of the same setting → one rule, details go down to FR/UI.
  - Each business value has exactly one place of definition.

**GATE 1:** Actors, glossary determined. Every unclear point is marked and has an OQ. Requirements are grouped.

---

### STEP 2: Generate SRS

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT.

> All definitions, grouping rules, examples and checklists for BR/FR are in `./references/br-fr-guidelines.md`. Read this file before writing BR/FR. Do not repeat that content in the SRS flow.

Read the template `./templates/SRS.md` → generate content following its 7-section structure exactly:

#### Section 1 — Overview

**1.1 Customer Request:**
- The core wish or change the customer is requesting.
- The business problem or goal to be solved.
- The affected objects or functions.
- Use business language, easy to understand for non-technical people.
- Do not turn each UI detail or each handling case into a separate customer request.
- **Do not repeat this content in every following section** — only reference it when truly needed.

**1.2 Scope / Impact:**
- Affected screens, functions or modules.
- Related data objects or user groups.
- Existing functions that need adjustment; new functions to be added — only at the **major function** level. Do not list each case, sub-step or individual operation — those details belong in FR, BR, or UI > Behavior.
- Related systems / modules that the screen/feature depends on or interacts with (if any).
- What is out of scope, if anything.
- Describe only scope and impact, do not write handling details.

**1.3 Definitions:**
- Only define terms, keywords and abbreviations that need explanation.
- Do not put business logic, FRs, handling conditions or validation rules into Definitions.
- Keep keywords from the input as-is — do not replace, translate or rename them without a basis.
- Only create an entry when truly needed; do not create entries for common words.

**1.4 Navigation:**
- URL (if web), menu path.
- **Screen Flow:** only describe navigation between screens/pages — do not describe UI interaction inside a screen.

**1.5 Access Control:**
- Authentication + authorization. Describe only access conditions, do not repeat detailed business logic.

**1.6 References:**
- Links to related documents.

#### Section 2 — Business Rules

Render as a **markdown table**: `ID | Rule | Source | Note`

- Write per `./references/br-fr-guidelines.md` §2 and §4.
- Source: state the origin clearly (URD section X, ticket #Y, user request, or `[ASSUMPTION]`).
- No business constraints → write "None", do not create BRs just to fill the section.

#### Section 3 — Screen Specification

Specify **per screen**: each wireframe gets a sub-section `### 3.N WF-NN: {Screen name}`, inside which the order is **Wireframe → UI Components → Functional Requirements** for that screen. The reader finishes one screen (image → components → processing) before moving on to the next screen.

- **Wireframe:** `ID | Desc | Version | Format | Reference / Image | Note` — one row for the sub-section's WF.
  - The user provides wireframe files (HTML, Excalidraw, image, Figma, PDF) → run `./references/srs-extended-flows/wireframe-marking-flow.md` right after assigning the WF-ID, **before** building the UI Components table — the UI-NN in the table must match the order assigned on the wireframe.
- **UI Components:** `ID | Desc | Label | Value | Control type | Format | Validation | Behavior | Note`
  - Granularity: A sub-element with its own Desc/Format/Behavior → must be a separate UI-NN row.
  - Format: Describe only the **data** format. Do not write CSS/visual style.
  - Validation: input constraints of the control, one rule per line `{Trigger}: {Condition} → ERR-xxx`, separated by `<br>`. Control with no constraints → leave empty.
- **Functional Requirements:** `ID | Trigger | Main Flow | Alternative / Error | Source | Note`
  - Write per `./references/br-fr-guidelines.md` §3 and §4.
  - The Main Flow column uses `<br>` between numbered steps.
  - An FR is placed under the screen where its trigger occurs (even when the result moves to another screen).

General rules:
- UI-NN and FR-NN are numbered **continuously across screens** — do not restart from 01 for each WF.
- No wireframe → each screen is still a sub-section `### 3.N {Screen name}`, without the Wireframe table.
- FRs not attached to any screen (timer, batch, system event) → final sub-section `### 3.N Common Processing`, containing only the FR table.

#### Section 4 — Error Messages

Render as a **markdown table**: `ID | Message | Note` — the list of messages shared by all screens, placed after all FRs. The Validation column and FRs only reference the ERR-ID.

#### Section 5 — Non-functional Requirements (optional)

- Write only when the input contains a specific NFR requirement. None → omit Section 5, do not add NFRs just to fill the section.
- Each NFR has a metric (ms, %, times...), a measurement context and a verification method; only use metrics the user can perceive. No metric yet → OQ.
- Render: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility.

#### Section 6 — Appendix

- Contains only truly necessary supplementary information: supplementary reference, mapping, Technical Appendix.
- **Do not repeat, restate or copy BRs/FRs already complete in the main sections.**
- May be left empty if there is no suitable supplementary content.

#### Section 7 — Open Questions

- List of unanswered questions + proposals requiring user confirmation.
- Each item: `ID | Question / Proposal | Related to | Answer`
- The SRS is **not considered complete** while there are unanswered Open Questions.

**GATE 2:** The SRS has been generated with all 7 sections per the template. Quality checks are performed in STEP 3.

---

### STEP 3: Verify & Review

Run the § Quality checklist (Content + Output) on the generated SRS. Any issue → fix → re-run. Pass → present the output to the user.

**GATE 3:** User approved.

---

## Core Principles — SRS is a product specification with a reading flow

**Invariant throughout the entire SRS:**

> SRS describes WHAT the product provides for users and HOW users experience it.
> Only Source / Technical Appendix describes WHERE/WHY in the code for traceability.

**SRS is not a collection of independent tables.** SRS is a product specification with a flow that explains from business need to user experience and system behavior. The reader must be able to follow a requirement from Customer Request → Scope → BR → screen (UI → FR) without needing to jump back to multiple sections.

### Standard reading flow

SRS is organized from overview to detail, allowing readers to answer questions in natural order:

```
Customer Request        ← What does the customer want?
      ↓
Scope / Impact          ← What is affected? What are the main functions?
      ↓
Supporting Information  ← How to access and background conditions?
(Navigation, Auth, Definitions...)
      ↓
Business Rules          ← What business rules govern?
      ↓
Screen Specification    ← Each screen: Wireframe → UI Components → FR
      ↓
Error Messages          ← Messages displayed to the user
      ↓
NFR / Appendix / Open Questions
```

### Required content partitioning

**User-facing sections** — Rule / Main Flow / Behavior / Value / Desc / Note / Expected Result / Acceptance Criteria / Definitions
→ Describe only product behavior, business meaning, and information users need to understand.

**Traceability sections** — Source / Code Reference / Technical Appendix / Message Catalog / Resource Mapping
→ May contain code references, resource keys, API names, implementation details for developers.

**Mandatory rule:** Code references may only appear in the `Source` field and technical appendices. All other user-facing fields must be clean of implementation detail.

### Conversion rules when reverse-engineering

When extracting information from source code, the mandatory internal process is:

```
implementation → behavior → user-facing requirement
```

Do not copy directly:

| Implementation detail | Convert to |
|----------------------|--------------|
| Class / method / variable / constant name | Behavior or result observed by the user |
| Internal enum / state (`ON_AIR`, `ACTIVE`...) | Actual label/state displayed in the UI |
| Data field name (`userId`, `roomName`...) | Data meaning (User ID, Room Name) |
| Technical term (`debounce`, `FIFO`, `optimistic update`, `pagination`...) | Observable behavior ("only processes after the user stops interacting", "when the limit is exceeded, the oldest item is removed first", "the change is displayed immediately after the action", "the user can load more data") |
| Config value (`afterglowBuffer`, timeout...) | Actual value if it affects behavior ("10 minutes"; adjustable by business/admin → "10 minutes (adjustable)") |
| Analytics event / API endpoint / config key / resource key name | Business purpose or the actual displayed text, or omit |
| Implementation differences between platforms | The different experience the user on each platform sees |
| Wireframe element not yet implemented (code commented out…) | Actual state: "not displayed in this phase" |

Only keep a technical term when the business truly needs to know it, when it is a common term that cannot be replaced while keeping the full meaning, or when it is already defined in 1.3 Definitions — do not keep it just because the code uses it.

Requirements are written from the actual behavior read in the code, not assumed. Class/method/module/file names go only in the `Source` field (enough for tracing, do not copy code). Behavior that cannot be determined from code → `[PROVISIONAL]` + OQ.

---

## Supporting Flow Files

| File | Purpose | Read when |
|------|----------|---------|
| `./references/br-fr-guidelines.md` | Definitions, writing rules and checklist for BR/FR — the single source on BR/FR | Always read — before STEP 1 and STEP 2 |
| `./references/srs-extended-flows/wireframe-marking-flow.md` | Process for injecting `data-component-id` and marking UI Component IDs into wireframes | User provides an HTML, image, Figma or PDF wireframe file — runs in STEP 2, Section 3 |

---

## Template

Use the template at `./templates/SRS.md` (relative path from SKILL.md) in this skill's directory.

### Frontmatter

When creating the output file, replace the frontmatter placeholders following the conventions at `shared/output-conventions.md` §1.
- `name`: `srs-{spec}` (kebab-case)

---

## Mandatory rules

SRS content is checked against § Quality checklist and `./references/br-fr-guidelines.md` §6. In addition:

**File & ID:**
- The Wireframe's `Reference / Image` is a markdown link/image pointing to the file copied into `{spec_dir}/wireframes/`.
- An HTML/Excalidraw wireframe is provided → copy it into `{spec_dir}/wireframes/` with the `[{WF_ID}]_` prefix in the file name, inject component IDs and run the marking script on the copy. Do not edit the original file.
- UI Component IDs are assigned sequentially from top to bottom, in a single pass.
- Deleting an item with an ID → delete every reference to that ID, do not leave "orphan" IDs.

---

## Content Partitioning — Single Source of Truth

Each piece of information must have one primary location in the SRS. Other sections may only reference or use that information when truly needed.

**Before writing any content, determine:** "Is this information about purpose, scope, business rules, interface, processing, or supplementary information?" → Place it in the right section.

### Partitioning matrix

| Content | Primary location | Do not repeat in |
|----------|--------------|---------------------|
| The customer's wish | 1.1 Customer Request | Every BR, UI, FR |
| Impact scope, major functions, related systems | 1.2 Scope / Impact | Each FR's details, re-listing all cases |
| Navigation between screens | 1.4 Navigation / Screen Flow | UI Behavior |
| Login conditions, access permissions | 1.5 Access Control | Repeated in every FR if not needed |
| Terms | 1.3 Definitions | Repeated definitions in each section |
| Business policies, constraints, thresholds, formulas | 2. Business Rules | Copying values/conditions into UI (including Validation), FR |
| How it is presented on the UI | 3. Screen Specification > UI Components | Repeating the whole UI in BRs |
| Detailed processing flow | 3. Screen Specification > Functional Requirements | Copying it verbatim into BRs |
| Input constraints of a control | Validation column of UI Components | Repeated in Main Flow, UI Format if not needed |
| Error message | 4. Error Messages | Copying it multiple times instead of referencing the ID |
| Technical mapping | Source / Technical Appendix | User-facing fields |
| Unclear points | 7. Open Questions | Scattering assumptions unsystematically |

### Reference rules

When sections need to be connected, use explicit IDs:
- FR / Validation → BR (write "per BR-xxx" at the step where the rule applies)
- UI Behavior → FR (FR-ID)
- Validation (column in UI Components) → Error Message (ERR-ID)
- OQ → related BR, FR or UI

References go in **one direction only** — do not write a reverse list of FRs in a BR, do not generate a BR → FR traceability matrix. Details: `./references/br-fr-guidelines.md` §4.

References do not replace the mandatory content of an FR. An FR must still describe the cases and behavior clearly enough to be read on its own.

---

## Quality checklist

Used in STEP 3 (the entire SRS) and Edit Mode (the edited parts + the affected parts). Run the script first, then review the remaining items manually:

```bash
python3 <skill-dir>/scripts/validate_srs.py {spec_dir}/SRS.md
```

The script checks #8 (ID format) and #23 (IDs referenced but not defined, duplicate ID definitions) across the whole file. Non-zero exit code → fix per the error list and run again.

### Content

**Artifact Quality**

| # | Criterion |
|---|----------|
| 1 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 2 | **UI Granularity:** A sub-element with its own Desc/Format/Behavior → a separate UI-NN row |
| 3 | **UI Format used correctly:** Format only contains data format, no CSS/visual style |
| 4 | **Each rule in the Validation column has:** Trigger, Condition, Error Message ID. A UI field with a range/limit does not have an empty Validation column |
| 5 | **BR/FR checklist** — Pass the BR and FR groups in the §6 checklist of `./references/br-fr-guidelines.md` |
| 6 | **Testable requirements** — Every FR/Behavior can be tested through action and observation. QA can answer "what do I do and what do I see to know this requirement is correct?" A BR is verified through the FRs referencing it. |
| 7 | **Consistent cross-references** — FR↔BR, Validation↔ERR, UI Behavior↔FR |
| 8 | **Consistent ID format** — per `SKILL.md` § ID Convention (checked by `scripts/validate_srs.py`) |
| 9 | **Consistency** — Pass the Consistency group (CS-1 → CS-5) in the §6 checklist of `./references/br-fr-guidelines.md` |
| 10 | **NFRs have concrete metrics** — Each NFR has a measurable number (ms, %, times...) |
| 11 | **Complete Open Questions** — Every `[ASSUMPTION]` and unclear point must have a corresponding OQ |
| 12 | **Source traceability** — Each BR and FR must have a Source field stating its origin clearly |
| 13 | **WHAT not HOW** — FR/BR describe system behavior, contain no implementation detail |
| 14 | **User-facing cleanliness** — No class/method/variable/enum/internal state names in Rule/Behavior/Value/Desc/Note/Main Flow. Technical field names → business meaning. |
| 15 | **Code references correctly partitioned** — Code references only appear in the `Source` field. |
| 16 | **Config values and metrics** — Timeouts/thresholds/limits affecting behavior are expressed as actual values. NFRs only contain metrics the user can perceive. |
| 17 | **Scope granularity** — 1.2 Scope / Impact only lists major functions, not sub-steps or individual operations. |
| 18 | **Definitions purity** — Contains only definitions of terms/keywords/abbreviations. No business logic or validation rules. Keywords from the input are not renamed. |
| 19 | **Screen Flow scope** — Only describes navigation between screens/pages. No UI interaction inside a screen. |
| 20 | **Appendix non-redundancy** — The Appendix does not repeat or restate FRs/BRs from the main sections. |

**Requirement Grouping Quality**

| # | Criterion |
|---|----------|
| RG-01 | **Requirement grouping** — Each main requirement is consolidated into a requirement group before creating BRs. |
| RG-02 | **Detailed cases in the right place** — Detailed cases are in the appropriate FR or UI (including the Validation column). |
| RG-03 | **SRS has a reading flow** — The SRS flows from Customer Request → Scope → Supporting Info → BR → each screen (Wireframe → UI → FR) → Error Messages. |
| RG-04 | **Clear section ownership** — Each section has clear ownership; requirements already fully specified are not repeated. |
| RG-05 | **Meaningful cross-references** — Sections are linked through IDs and meaningful references. |
| RG-06 | **Low-tech readable** — A non-technical reader can understand the product's goal, scope, functions and behavior. |

### Output

| # | Criterion |
|---|----------|
| 21 | **Template match** — Output matches the 7-section structure exactly |
| 22 | **No placeholders left** — No `[TODO]`, `«...»`, `[TBD]` in the final output |
| 23 | **Cross-ref integrity** — Every referenced ID exists, no "orphan" IDs (checked by `scripts/validate_srs.py`) |
| 24 | **Readability** — Tables do not scroll horizontally; the Main Flow column uses `<br>`. Sentences no longer than 40 words |
| 25 | **No generic phrases** — e.g. "to ensure", "optimize the experience", "improve efficiency", "quickly" without a metric. Replace with specific behavior, conditions and numbers |

---

## Additional rules

1. **Assumptions must be transparent.** Every `[ASSUMPTION]` must explain the reason for the assumption.
2. **Cross-references between SRSs:** When referencing another screen/feature → write `[CROSS-REF: {screen name}]`.

---

## Examples — Good vs Bad

See `./references/srs-examples.md` for complete examples for BR, FR, UI Component, and NFR.

Read when: you need to check the output format, or when unsure how to write a certain type of artifact correctly.

---

## Edit Mode — Edit an existing SRS

When the skill detects that `{spec_dir}/SRS.md` already exists, or the user asks to edit/update the SRS. How to write content comes from STEP 2; check criteria come from § Quality checklist.

### Edit process

1. **Read context** — `{spec_dir}/SRS.md`, `{perspective_dir}/SRS.md` (if present — apply per `shared/conventions.md` § Perspective), `./references/br-fr-guidelines.md`.
2. **Identify changes** — compare the user's request / new input with the current SRS. Classify each point: edit an existing item · add a new requirement · delete an item. Unclear points → mark them per STEP 1 (§ When to ask the user).
3. **Impact analysis** — from each change, list the affected items:
   - Edit a BR → every FR/Validation referencing that BR-ID
   - Edit a business value (threshold, limit, formula) → its single place of definition + ERR text containing the old value
   - Edit UI → Validation (same UI-NN row) and related FRs
   - Edit an FR → UI Behaviors pointing to that FR
   - Add/remove a field → UI (including Validation) + corresponding ERR
   - Add a new requirement → run STEP 1 only for the added part, to determine the BR/FR/UI to create and the screen (WF sub-section) to place it in
4. **Edit** — edit `SRS.md` directly (do not create a new file unless the user asks; before the first write, follow `shared/conventions.md` § Actions requiring confirmation), only the items from steps 2–3, written per the STEP 2 guidance for the corresponding section.
   - IDs: keep old IDs; new items continue the numbering; deleting an item → delete every reference to that ID, do not leave "orphan" IDs.
   - An SRS in the old structure (separate `VAL-NN` Validations table, UI/FR not split per screen) → keep the old structure, only convert to the current template structure when the user asks.
   - Open Questions: new unclear points → add an OQ; an OQ that has been answered → fill in the Answer column and update the related content.
5. **Check** — run § Quality checklist for the edited items and the affected items; `scripts/validate_srs.py` (#8, #23) alone runs on the whole file. Any item fails → go back to step 4.
6. **Bump version** — update `version` in the frontmatter per `shared/output-conventions.md` §2.
7. **Present to the user** — list the edited items, the affected items updated accordingly, new / closed OQs.

**GATE Edit:** User approved.
