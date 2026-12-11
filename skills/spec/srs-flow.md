# SRS Flow — SRS Creation and Update Workflow

> This file contains the complete SRS process. Read by `SKILL.md` when routing into SRS mode.
> **Paths:** `{spec_dir}` = `{specs_dir}/{spec}` — see `shared/conventions.md` § Spec directory structure.

## Automatic mode detection — DO NOT ASK the user

When SRS mode activates, **automatically** determine create vs edit:

1. Determine `{spec}` (kebab-case slug) from the screen/feature name.
2. Check whether the `{spec_dir}/` directory contains a `SRS.md` file.
   - If it **doesn't exist** → **Create** mode → § Workflow — 5 steps (STEP 0 → STEP 4)
   - If it **already exists** → **Edit Mode** → § Edit Mode — Edit an existing SRS. Do not run the 5-step workflow.

DO NOT ASK the user "create new or edit". Auto-detect. If the user explicitly requests otherwise (e.g. "recreate from scratch") → follow the user's request (overwrite, run the 5-step workflow).

The remaining sections (principles, Red Flags, content partitioning, quality checklist…) are rules that the STEPs and Edit Mode point to.

---

## Scope

- **Input:** URD, mockup/wireframe, user story, ticket, or a business description from the user.
- **Output:** File `{spec_dir}/SRS.md` for 1 screen/feature.
- **Unit:** Each run = 1 SRS file for 1 screen/feature.

---

## Workflow — 5 steps

```
STEP 0 ──→ STEP 1 ──────────────→ STEP 2 ──→ STEP 3 ──→ STEP 4
  │           │                      │           │           │
GATE 0     GATE 1                 GATE 2     GATE 3     GATE 4
(context + (brainstorm +          (outline   (SRS has   (checklist
 customer    req.consol.)          ready)     all 7      pass +
 req.)                                        sections)  user approves)
```

---

### STEP 0: Receive input & Determine context

> **MANDATORY.** Read `./references/srs-extended-flows/elicit-flow.md` Phase 1 to perform structured context extraction.

- Read and classify the input (Rich / Medium / Lean / Insufficient — see elicit-flow Phase 1.1).
- **Screen/feature name:** Infer from the input → notify the user. If it cannot be determined → this is the **ONLY question** allowed to ask.
- **Domain:** Detect from the input → only notify, do not ask for confirmation. Cannot detect → use `general`.
- **Scope:** Infer the in-scope/out-of-scope boundary. Ambiguous points → `[ASSUMPTION]` + OQ. Do not ask the user.
- **Customer Request:** Identify the core need or change the customer is requesting. Use business language — not implementation detail.
- **Requirement Candidates:** Create a preliminary list of the main requirements from the input. **Do not classify BR/FR yet** at this step — only list what is being requested.
- **Source conflicts:** When source code, wireframes, designs and documents contradict each other → determine the source of truth according to the project context. Cannot determine it → prefer the behavior backed by evidence from multiple sources, mark it `[PROVISIONAL]`, add it to OQ. Do not automatically prefer source code just because you are reverse-engineering. An SRS describing current behavior → reflect the actual behavior; an SRS describing target requirements → reflect the target (state this clearly in 1.2 Scope).
- **Context Ledger:** Initialize the trace table per elicit-flow Phase 1.2. Feeds into the `Source` field of BR/FR.
- **Perspective:** After reading the input, read `{perspective_dir}/SRS.md` (if present) and apply it to STEP 1–3 per `shared/conventions.md` § Perspective. Do not use the perspective as a source of BR/FR.
- **Viewpoint and readers:**
  - Written from the viewpoint of: a BA on the user's side; the system is a black box.
  - Primary readers: BrSE, customer, leader. Secondary: QA, designer, dev.
  - Used to: BrSE relays and translates for the customer; the customer confirms the need and approves; the leader knows the scope to estimate, assign work and control changes.
  - Already know: the business; not technical (checked by RG-06); do not know the solution.
  - Write to be easy to translate: short sentences, explicit subject, one term per concept, no idioms or internal shorthand.

**GATE 0:** Screen name determined. Domain = detected or `general`. Customer Request clear. Requirement Candidates exist. Scope = inferred. Ledger initialized.

---

### STEP 1: Brainstorm, Clarify & Requirement Consolidation

> **MANDATORY.** Do not skip even if the input is "clear enough". Read `./references/srs-extended-flows/elicit-flow.md` Phase 2.

#### 1A — Structured analysis

- **Actors** (Phase 2.1): Classify as Primary / Secondary / External system / Timer + source traceability.
- **Entities & Data** (Phase 2.2): CRUD behavior for each entity. If ≥ 3 entities have a state machine, or the user requests it → activate `./references/srs-extended-flows/data-model-flow.md`.
- **Uncertainty** (Phase 2.3): Classify as `assumption` / `provisional` / `missing`. Mark `[ASSUMPTION]`/`[PROVISIONAL]`. `missing` → placeholder `Missing - OI-###` + mandatory OQ.
- **Glossary** (Phase 2.4): Feeds directly into section 1.3 Definitions. Write terms in the language of the SRS being created; keep the actual text displayed on the UI as-is even if it differs from the SRS language. Do not translate mechanically if it makes a term harder to understand. One business concept uses only one name throughout the document.
- **Pre-generation Checklist** (Phase 3): Verify the conditions are met → fill gaps by inference if anything is missing.
- **Rare exception:** The input is insufficient to infer any business logic → asking for clarification is allowed.

#### 1B — Requirement Consolidation

**Mandatory before writing BRs.** Collect and group all requirement candidates from STEP 0:

1. Collect all requirements from the user request, URD, ticket, mockup and related sources.
2. Identify the business goal or main change of each requirement.
3. Group details that serve the same goal into the same requirement group.
4. Identify the options, states, cases and conditions belonging to each requirement group.
5. Extract the **business constraints** of the group (policies, thresholds, formulas, exceptions) → BR, per `./references/br-fr-guidelines.md` §2.
6. Identify which details must be specified in FR or UI (including the Validation column), and which screen they belong to.
7. Only create a separate requirement group when it is truly an independent business requirement.

**Internal output (not written into the SRS):**

| Requirement Group | Main Goal | Business Rules | Included Details | Will go to |
|-------------------|-----------|----------------|------------------|------------|
| RG-001 | | (business constraints, or "None") | (options, cases, states) | FR/UI |

**Principles:**
- Multiple requirements serving one goal → 1 group → 1 major function in 1.2 Scope / Impact.
- A group with business constraints → BR; a group that is only a capability → no BR, goes straight into FR.
- Multiple options/states of the same setting → 1 group, 1 rule, details go down to FR.
- Only split a group when there is a truly distinct business goal.

> Done internally — do not present the Requirement Group table to the user. Move to STEP 2 immediately once the groups are determined.

**GATE 1:** Actors, entities, glossary determined. Uncertainty classified; every `[ASSUMPTION]` has an OQ. Requirement Groups exist. No main requirement is split into multiple groups without a reason. Checklist passed.

---

### STEP 2: SRS Flow Design

**Mandatory.** Build the SRS outline before writing content. Purpose: ensure a coherent reading flow and that no content is repeated across sections.

Create the outline following the standard flow:

1. **Customer Request** — The core need or change (1-3 sentences).
2. **Scope / Impact** — Affected screens/modules/data, major functions (not detailed cases), related systems/modules.
3. **Supporting Information** — Navigation, auth, required definitions.
4. **Business Rules (preliminary)** — Business constraints identified in STEP 1B.
5. **Screen Specification (scope)** — List of screens (WF); for each screen: what needs to be specified on the interface + preliminary FRs (trigger, main flow, which BRs the FR enforces) attached to that screen.
6. **Error Messages / NFR / OQ** — Shared messages, unclear points and constraints.

Check the outline before moving to STEP 3:
- BRs are not split by option/case; each BR has at least 1 FR expected to enforce it.
- Each business value (threshold, limit, formula) is defined in exactly one place.
- The flow Customer Request → function in Scope → FR (and the BRs the FR enforces) has no gaps.

> Done internally — do not present the outline to the user. Move to STEP 3 immediately once the outline is complete.

**GATE 2:** Outline complete. A preliminary traceability map Customer Request → function in Scope → FR (and the BRs enforced) has been built.

---

### STEP 3: Generate SRS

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

- Write only when there is a specific requirement or the domain mandates it.
- If a domain is detected → read `./references/domains/{domain}.md` → inject with the tag `[DOMAIN-DEFAULT]`.
- Critical path or domain compliance → activate `./references/srs-extended-flows/nfr-flow.md`.
- Each NFR must have a concrete metric (ms, %, times...). An NFR without a metric → put into OQ.
- Render: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility.

#### Section 6 — Appendix

- Contains only truly necessary supplementary information: supplementary reference, mapping, Technical Appendix.
- **Do not repeat, restate or copy BRs/FRs already complete in the main sections.**
- May be left empty if there is no suitable supplementary content.

#### Section 7 — Open Questions

- List of unanswered questions + proposals requiring user confirmation.
- Each item: `ID | Question / Proposal | Related to | Answer`
- The SRS is **not considered complete** while there are unanswered Open Questions.

**GATE 3:** The SRS has been generated with all 7 sections per the template. Quality checks are performed in STEP 4.

---

### STEP 4: Verify & Review

> **MANDATORY.** Do not present output to the user before passing all checks.

Run the entire § Quality checklist (Content + Output) on the generated SRS, along with the Flow Coherence Audit below.

**Flow Coherence Audit — ask yourself:**
- Does the reader understand what the customer wants?
- Do they see the impact scope before reading the details?
- Do they understand the main functions before getting into the BRs?
- Do they know how to access the function?
- Can they follow from BR to UI and FR?
- When a rule changes, does searching for the BR-ID find every place that needs editing?
- Do they have to go back to multiple sections to understand a simple requirement?

If there are issues → fix → re-run the checks. If PASS → present the output to the user.

**GATE 4:** User approved.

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
| Analytics event / API endpoint / config key name | Business purpose, or omit |

Only keep a technical term when the business truly needs to know it, when it is a common term that cannot be replaced while keeping the full meaning, or when it is already defined in 1.3 Definitions — do not keep it just because the code uses it.

**8 steps when writing a requirement from source code:**

1. Read implementation → identify actual behavior (do not assume)
2. Identify the trigger condition for that behavior
3. Identify the user-observable result
4. Remove all implementation detail
5. Write the requirement in user-facing language
6. Place class/method references in the `Source` field — only class/method/module/file names sufficient for tracing, do not copy signatures or code snippets
7. Verify: all fields except `Source` are free of code terminology
8. If behavior cannot be determined from code → mark `[PROVISIONAL]` + OQ, do not fabricate

### "Can the user understand this?" check

Before inserting information into a user-facing field, ask yourself:

> "Can an ordinary user understand this sentence?"
> "Can the user see, know about, or infer this concept from the product?"

If no → convert it into a behavior/result observed by the user, or remove it if unnecessary.

---

## Supporting Flow Files

This skill has in-depth supporting files, **read when needed**:

| File | Purpose | Triggered when |
|------|----------|---------------|
| `./references/br-fr-guidelines.md` | Definitions, writing rules and checklist for BR/FR — the single source on BR/FR | **Always read** — before STEP 1B and STEP 3 |
| `./references/srs-extended-flows/elicit-flow.md` | Elicitation techniques + context ledger for STEP 0-1 | **Always read** — enriches STEP 0 and STEP 1 |
| `./references/srs-extended-flows/data-model-flow.md` | Detailed data modeling | Per the condition in STEP 1A (Entities & Data) |
| `./references/srs-extended-flows/nfr-flow.md` | Writing detailed NFRs with metrics | The domain requires compliance, the screen is on a critical path, or the user requests it |
| `./references/srs-extended-flows/wireframe-marking-flow.md` | Process for injecting `data-component-id` and marking UI Component IDs into wireframes | User provides an HTML, image, Figma or PDF wireframe file — runs in STEP 3, Section 3 |

**Usage rules:**
- `br-fr-guidelines.md` and `elicit-flow.md` always apply
- `elicit-flow.md` is a mandatory extension of STEP 0 + STEP 1
- `data-model-flow.md`, `nfr-flow.md` and `wireframe-marking-flow.md` are optional — activate only when trigger conditions are met

---

## Template

Use the template at `./templates/SRS.md` (relative path from SKILL.md) in this skill's directory.

### Frontmatter

When creating the output file, replace the frontmatter placeholders following the conventions at `./references/output-conventions.md`.
- `name`: `srs-{spec}` (kebab-case)

---

## Red Flags — STOP IMMEDIATELY if violated

If you're doing ANY of the following → **STOP. Go back to the skipped step.**

**A — Process:**
- Asking the user "create new SRS or edit" — must auto-detect by checking the file system
- Writing SRS content before completing STEP 0 + STEP 1
- Asking the user about domain or scope — auto-determine via detect/default/assumption
- Asking the user about each unclear point in STEP 1 instead of putting it in Open Questions
- Skipping brainstorm because "the input is already clear enough"
- Creating a BR before performing Requirement Consolidation (STEP 1B)
- Skipping STEP 2 — SRS Flow Design — and writing the SRS directly from STEP 1

**B — Content:**
- Filling in information the user has not provided without marking it `[ASSUMPTION]`
- Writing an FR with only a 1-line description, without numbered Main Flow steps
- Writing vague BRs/NFRs without concrete conditions or metrics
- Skipping the error/alternative path for an FR
- A UI Component without a Behavior pointing to an FR-ID
- A rule in the Validation column without an Error Message ID
- Output does not match the template's 7-section structure
- Using banned phrases (anti-slop) without replacing them with a concrete description
- Merging multiple screens/features into 1 SRS file
- Skipping section 7 (Open Questions) while there are still unclear points
- Overwriting an old SRS file without notifying the user
- Writing an FR containing implementation detail (framework name, "use React", "query MySQL", "call function X")
- A UI field has a range/limit but the Validation column of that UI-NN is empty
- UI Components / FRs of multiple screens merged into one table instead of split into sub-sections per WF
- Merging multiple sub-elements (e.g. thumbnail, title, date) into the Value of 1 UI-NN instead of creating a separate UI-NN for each element with its own Desc/Format/Behavior
- The Format field contains CSS/visual style (color, padding, border-radius...) — Format is only for data format
- A BR or FR without a Source
- A user-facing field (Rule, Behavior, Desc, Value, Note, Main Flow) contains class/method/variable/constant/enum/internal state names, API/service names, config keys, or implementation mechanisms
- Value described with a technical field name (`userId`, `roomName`, `artistName`...) instead of its business meaning (User ID, Room Name, Artist Name)
- An internal enum/state used as a business term in a requirement (e.g. state = `ON_AIR`) instead of the label/state the user actually sees (e.g. "on air")
- A timeout/threshold/limit value affecting user behavior described by a variable name instead of the actual value
- An NFR contains internal metrics the user cannot perceive (e.g. "timer runs every 200ms", "audience count updates every 60 seconds")
- Platform differences described as how the implementation differs instead of how the user experience differs
- A code reference appears in a field other than Source (in Main Flow, Rule, Behavior, Desc, Value...)
- A description attached to an ID (ERR-NNN, MSG-xxx...) uses an internal enum/constant name instead of user-facing language (e.g. `NOT_PREMIUM_USER` instead of "The account does not meet the Premium requirement")
- Text displayed on the UI replaced by a resource key name (e.g. `STATUS_ON_AIR` instead of "NOW ON AIR")
- Security/logging/analytics described by implementation mechanism instead of business purpose
- An element present in the wireframe but not yet implemented is explained by an implementation gap ("the code is commented out") instead of its actual state ("not displayed in this phase")
- Turning an implementation detail into a requirement without evidence of actual behavior
- **A BR describes what the system/UI/API does (display, popup, click, save…) or describes a capability, instead of a business policy/constraint**
- A BR lists every detailed case, contains a specific FR trigger/event, or is created only to have a reference code
- **A BR split into multiple BRs just because there are multiple options, states or cases of the same rule**
- **An FR copies a BR's threshold/condition/formula instead of referencing the BR-ID**
- **Repeating a requirement in multiple sections instead of placing it in the right section and referencing it**
- **Putting supporting information (navigation, auth, definitions) into a BR or FR**
- **Putting detailed FRs into 1.2 Scope / Impact instead of listing only high-level functions**
- An FR only says "handle per BR-xxx" without describing the specific cases and behavior
- Definitions contain business logic, FRs, handling conditions or validation rules instead of term definitions
- Definitions replace, translate or rename keywords from the input without a clear basis
- Screen Flow describes UI interaction inside a screen (click a button, select a dropdown, enter data) instead of navigation between screens/pages
- Screen Flow duplicates content belonging to UI > Behavior

**C — File & ID:**
- The Wireframe's `Reference / Image` is not a markdown link/image pointing to the file copied into `{spec_dir}/wireframes/`
- An HTML/Excalidraw wireframe is provided but the AI does not copy it into the output dir, does not inject component IDs and does not run the marking script
- The original file is edited directly instead of injecting into the copy in `{spec_dir}/wireframes/`
- A wireframe file copied into the output dir does not have the `[{WF_ID}]_` prefix in its file name
- UI Component IDs are not continuous — must be assigned sequentially from top to bottom, in a single pass
- Deleting a requirement/item with an ID without updating the cross-references pointing to that ID — do not leave "orphan" IDs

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

Used in STEP 4 (the entire SRS) and Edit Mode (the edited parts + the affected parts). The pass conditions for STEP 0–2 are in GATE 0–2 within each STEP, not repeated here.

### Content

**Artifact Quality**

| # | Criterion |
|---|----------|
| 6 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 7 | **UI Granularity:** A sub-element with its own Desc/Format/Behavior → a separate UI-NN row |
| 8 | **UI Format used correctly:** Format only contains data format, no CSS/visual style |
| 9 | **Each rule in the Validation column has:** Trigger, Condition, Error Message ID |
| 10 | **BR/FR checklist** — Pass the BR and FR groups in the §6 checklist of `./references/br-fr-guidelines.md` |
| 11 | **Testable requirements** — Every FR/Behavior can be tested through action and observation. QA can answer "what do I do and what do I see to know this requirement is correct?" A BR is verified through the FRs referencing it. |
| 12 | **Consistent cross-references** — FR↔BR, Validation↔ERR, UI Behavior↔FR |
| 13 | **Consistent ID format** — BR-NNN, WF-NN, UI-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 14 | **Consistency** — Pass the Consistency group (CS-1 → CS-5) in the §6 checklist of `./references/br-fr-guidelines.md` |
| 15 | **NFRs have concrete metrics** — Each NFR has a measurable number (ms, %, times...) |
| 16 | **Complete Open Questions** — Every `[ASSUMPTION]` and unclear point must have a corresponding OQ |
| 17 | **Source traceability** — Each BR and FR must have a Source field stating its origin clearly |
| 18 | **WHAT not HOW** — FR/BR describe system behavior, contain no implementation detail |
| 18a | **User-facing cleanliness** — No class/method/variable/enum/internal state names in Rule/Behavior/Value/Desc/Note/Main Flow. Technical field names → business meaning. |
| 18b | **Code references correctly partitioned** — Code references only appear in the `Source` field. |
| 18c | **Config values and metrics** — Timeouts/thresholds/limits affecting behavior are expressed as actual values. NFRs only contain metrics the user can perceive. |
| 18d | **Scope granularity** — 1.2 Scope / Impact only lists major functions, not sub-steps or individual operations. |
| 18e | **Definitions purity** — Contains only definitions of terms/keywords/abbreviations. No business logic or validation rules. |
| 18f | **Screen Flow scope** — Only describes navigation between screens/pages. No UI interaction inside a screen. |
| 18g | **Appendix non-redundancy** — The Appendix does not repeat or restate FRs/BRs from the main sections. |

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
| 19 | **Template match** — Output matches the 7-section structure exactly |
| 20 | **No placeholders left** — No `[TODO]`, `«...»`, `[TBD]` in the final output |
| 21 | **Cross-ref integrity** — Every referenced ID exists, no "orphan" IDs |
| 22 | **Readability** — Tables do not scroll horizontally; the Main Flow column uses `<br>`. Sentences no longer than 40 words |
| 23 | **Domain compliance** — If the domain requires it, all mandatory NFRs are present |
| 24 | **Anti-slop** — No generic AI phrases. Every sentence carries specific information |

---

## Anti-slop — Banned Phrases

Do not use the following phrases in SRS output:

- "to ensure", "for the purpose of"
- "optimize the experience"
- "improve efficiency"
- "ensure security"
- "the system will handle it reasonably"
- "quickly", "promptly" (without a metric)
- "appropriate", "corresponding" (without specifying to what)
- "ensure seamless", "leverage", "robust", "scalable" (without a metric)

**Replace with:** specific descriptions of behavior, conditions, and numbers.

---

## Domain Knowledge — Injection mechanism

When a domain is detected in STEP 0:

1. Read the file `./references/domains/{domain}.md`
2. Inject the relevant default BRs into Section 2 with the tag `[DOMAIN-DEFAULT]`. Default NFRs are injected only when the SRS has Section 5 (STEP 3, Section 5 — there is an NFR requirement or the domain mandates it)
3. User reviews → keep / remove / edit the `[DOMAIN-DEFAULT]` items

| Domain | File | Content |
|--------|------|----------|
| General | `general.md` | General defaults: logging, availability, security baseline |
| Finance | `finance.md` | PCI-DSS, SOX, AML, audit trail, transaction atomicity |
| Healthcare | `healthcare.md` | HIPAA, PHI handling, consent, audit logging |
| Retail | `retail.md` | PCI, inventory, POS, consumer data, checkout performance |
| Education | `education.md` | FERPA, COPPA, accessibility, student data |
| Logistics | `logistics.md` | DOT, ISO 28000, tracking, dangerous goods, chain of custody |
| Agriculture | `agriculture.md` | EUDR, GlobalGAP, offline-first, GPS farm data, traceability |
| Automotive | `automotive.md` | OBD-II, VIN, workshop ops, photo evidence, e-invoicing |
| Government | `government.md` | FISMA, NIST, FedRAMP, zero trust, Section 508, data sovereignty |
| Productivity | `productivity.md` | Local-first, WCAG 2.2 AA, privacy-tiered AI, offline operation |

---

## Additional rules

1. **Do not generate an SRS from 1 vague sentence.** Too little input → ask for clarification in STEP 1 (rare exception). Sufficient input → infer + mark `[ASSUMPTION]` + add to Open Questions.
2. **Assumptions must be transparent.** Every `[ASSUMPTION]` must explain the reason for the assumption.
3. **Each run = 1 screen/feature.** Do not merge multiple screens into 1 SRS file.
4. **Cross-references between SRSs:** When referencing another screen/feature → write `[CROSS-REF: {screen name}]`.

---

## Anti-rationalization — Justifications that are NOT acceptable

| Justification | Reality |
|----------------|---------|
| "The input is clear, no need to brainstorm" | Brainstorming uncovers gaps that skimming misses. ALWAYS perform STEP 1. |
| "The function is simple so it doesn't need an error path" | Every FR can fail. Write "No exceptions" explicitly if there really are none. |
| "The user wants it fast, skip the verify step" | Skipping verify = errors found late = twice the cost to fix. DO NOT skip STEP 4. |
| "The NFR doesn't need a metric because there's no benchmark yet" | Write an estimated number + add it to Open Questions for the user to confirm. Do not leave it blank. |
| "Only 1 field changed, no need to check cross-refs" | 1 changed field can affect Validation, FR, ERR. ALWAYS check cross-refs. |
| "The template is too detailed for this feature" | Template = CONTRACT. Mandatory sections must be present; only optional sections (STEP 3 states the conditions for omitting them) may be omitted when not applicable. |
| "I can infer it myself, no need to ask the user" | Inference = assumption. MUST mark `[ASSUMPTION]` + add to Open Questions. |
| "There's no NFR requirement but I'll add the domain defaults for completeness" | NFRs are written only when there is a specific requirement or the domain mandates it (STEP 3, Section 5). None → omit Section 5, do not inject NFRs from the domain file to fill the gap. |
| "Write the specific API endpoint in the FR for clarity" | An FR describes WHAT (behavior), not HOW (implementation). Put the API path in Note or a separate tech spec. |
| "Everyone knows this requirement, no need to write the source" | No source = cannot be audited. ALWAYS write the origin. |
| "I'll just copy the variable name from the code into Value for convenience" | Value must describe the data meaning in language the user understands. Technical field names belong in Source or the Technical Appendix. |
| "Everyone understands this enum, no need to convert it" | An internal enum is not business language. Convert it to the label/state the user actually sees on the UI. |
| "Write technical metrics into the NFR for developer reference" | NFRs are requirements QA tests from the user's perspective — only write metrics the user can perceive. |
| "Write the implementation for platform differences to be safe" | A platform difference must answer: what does the user on this platform see differently? Not: how does the code run differently. |
| "I'm reverse-engineering so I must write the function names for clarity" | Reverse-engineering does not mean copying code into the SRS. Process: implementation → behavior → user-facing. Function names go into Source. |
| "There are 3 options so there must be 3 BRs" | The number of BRs does not grow with the number of options. 3 options of the same setting = at most 1 BR (if there is a business constraint) + the cases in the FR. |
| "Each handling case is important, it needs its own BR" | Handling cases belong in FRs. A BR is a business principle, not a case. |
| "No need for the Customer Request because everyone knows the context" | The Customer Request is a mandatory section — it clarifies the purpose for new readers and non-technical people. |
| "I can repeat the BR in the FR for easier reading" | Single Source of Truth. Repetition causes divergence when the BR is edited. The FR describes the behavior + writes "per BR-xxx"; values/conditions live only in the BR. |
| "Only 1 FR uses this rule, I'll write the number directly in the FR to keep it compact" | Business thresholds/limits/formulas may change → put them in a BR so there is one clear place of definition. |
| "Write the BR as 'the system displays…' so it's easier to test" | That is an FR. A BR is a business constraint, verified through the FRs referencing it. |
| "Add a BR → FR traceability matrix for completeness" | The matrix is a second copy of the FR → BR references and will drift when edited. To look up impact → search for the BR-ID. |
| "The STEP 2 outline takes too long for a small feature" | A 5-minute outline saves 30 minutes of fixing duplicate BRs. ALWAYS perform STEP 2 — even if short. |

---

## Examples — Good vs Bad

See `./references/srs-examples.md` for complete examples for BR, FR, UI Component, and NFR.

Read when: you need to check the output format, or when unsure how to write a certain type of artifact correctly.

---

## Edit Mode — Edit an existing SRS

When the skill detects that `{spec_dir}/SRS.md` already exists, or the user asks to edit/update the SRS. How to write content comes from STEP 3; check criteria come from § Quality checklist.

### Edit process

1. **Read context** — `{spec_dir}/SRS.md`, `{perspective_dir}/SRS.md` (if present — apply per `shared/conventions.md` § Perspective), `./references/br-fr-guidelines.md`.
2. **Identify changes** — compare the user's request / new input with the current SRS. Classify each point: edit an existing item · add a new requirement · delete an item. Unclear points → handle per STEP 1A (Uncertainty), do not ask the user about each point.
3. **Impact analysis** — from each change, list the affected items:
   - Edit a BR → every FR/Validation referencing that BR-ID
   - Edit a business value (threshold, limit, formula) → its single place of definition + ERR text containing the old value
   - Edit UI → Validation (same UI-NN row) and related FRs
   - Edit an FR → UI Behaviors pointing to that FR
   - Add/remove a field → UI (including Validation) + corresponding ERR
   - Add a new requirement → run STEP 1B and STEP 2 only for the added part, to determine the BR/FR/UI to create and the screen (WF sub-section) to place it in
4. **Edit** — edit `SRS.md` directly (do not create a new file unless the user asks), only the items from steps 2–3, written per the STEP 3 guidance for the corresponding section.
   - IDs: keep old IDs; new items continue the numbering; deleting an item → delete every reference to that ID, do not leave "orphan" IDs.
   - An SRS in the old structure (separate `VAL-NN` Validations table, UI/FR not split per screen) → keep the old structure, only convert to the current template structure when the user asks.
   - Open Questions: new unclear points → add an OQ; an OQ that has been answered → fill in the Answer column and update the related content.
5. **Check** — run § Quality checklist for the edited items and the affected items; #21 (cross-ref integrity) alone runs on the whole file. Any item fails → go back to step 4.
6. **Bump version** — update `version` in the frontmatter per `./references/output-conventions.md`.
7. **Present to the user** — list the edited items, the affected items updated accordingly, new / closed OQs.

**GATE Edit:** User approved.
