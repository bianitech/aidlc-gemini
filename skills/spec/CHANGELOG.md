# Changelog

## [8.0.0]

### Added

- **API contract and DB design** (`interface-flow.md`, `templates/interfaces/`): one file per API and per table in `interfaces/`, with `index.md` and `erd.md`. Done together with the BD or independently.
- **Common spec** (`common-flow.md`, `templates/system/common-spec/`): screenflow, messages, error codes, code master, validation and internationalization used by two or more features.
- **Compact SRS** (`templates/features/_feature/srs-lite.md`): user stories with acceptance criteria, used when the user asks for it.
- **Input `brief.md`, HLR, SRD** (`srs-flow.md`): the brief is written by the dev, the skill only reads it. If there is no brief yet, ask a single round of at most 5 questions when the input is still ambiguous.
- **`update-flow.md`**: one common editing process for every document, with a table of affected places. If an `implemented` part needs a behavior change, switch to `aidlc:develop`.
- **Checking the BD against the SRS** (`scripts/validate_spec.py`): IDs that do not exist in the SRS, FRs not yet covered in the BD.

### Changed

- **BREAKING — File locations and names** (whole skill): `docs/specs/{spec}/SRS.md`, `BD.md` become `docs/features/{feature}/srs.md`, `bd.md`; wireframe images go to `assets/`.
- **BREAKING — Frontmatter, config and writing style follow `shared/docs-conventions.md`** (whole skill): uses `id`, `status`, `traces`, `read_when`; removes `name`, `based-on`, `srs-ref`.
- **BREAKING — BD layout** (`bd-flow.md`, `templates/features/_feature/bd.md`): removed Layer Architecture (belongs to the TDD) and the embedded schema (belongs to `interfaces/`); added Changed components, Changes to live interfaces, Solutions for NFRs; `BD-OI` IDs become `OQ-NN`, `BD-RISK` becomes `RISK-NN`.
- **BREAKING — Assumptions in the SRS** (`srs-flow.md`, `references/br-fr-guidelines.md`): `[ASSUMPTION]`, `[PROVISIONAL]` are replaced with an `OQ-NN` ID in the Source column.
- **`scripts/validate_srs.py` renamed to `scripts/validate_spec.py`**: takes the feature directory instead of a file path.
- **Wireframe marking** (`references/wireframe-marking-flow.md`): moved directly into `references/`, removing a subdirectory that held only one file.
- **DOCX** (`scripts/export_doc.py`): the metadata table shows `Traces` instead of `Based-on`, `SRS Ref`.

### Fixed

- **IDs of other documents counted as IDs of the SRS** (`scripts/validate_spec.py`): ignores the `SRS-X#FR-03` form and rows marked `[REMOVED]`.

### Removed

- **`README.md`**: duplicated the content of `SKILL.md`.
- **`references/srs-examples.md`**: the examples duplicated the guidance in the template and in `references/br-fr-guidelines.md`.

## [7.0.0]

### Added

- **"Do not use when" section** (`SKILL.md` § Purpose): technical/detailed design and `design.md` belong to `aidlc:develop`; exporting Word files other than SRS/BD is not part of this skill.
- **`scripts/validate_srs.py`** (`srs-flow.md` § Quality checklist, Edit Mode step 5): checks ID format per § ID Convention, IDs referenced but not defined, duplicate ID definitions, BRs not yet referenced by any FR/Validation. Comes with `scripts/test_validate_srs.py`.
- **`OQ-NN` in § ID Convention** (`SKILL.md`).
- **§ When to ask the user** (`srs-flow.md`): a single place for the two cases where asking is allowed (the screen name cannot be determined; the input is insufficient to infer business logic).

### Changed

- **BREAKING — Frontmatter/versioning uses the shared `shared/output-conventions.md`** (`srs-flow.md`, `bd-flow.md`): removed the skill's own `references/output-conventions.md`.
- **BREAKING — SRS checklist renumbered 1–25** (`srs-flow.md`): dropped numbering starting at 6 and the missing number 23; `#13` (ID format) → `#8`, `#21` (cross-ref) → `#23`.
- **Ask the user before installing packages, overwriting or editing SRS/BD in place** (`SKILL.md` step 3, `srs-flow.md`, `bd-flow.md` Edit Mode, `references/srs-extended-flows/wireframe-marking-flow.md`): per `shared/conventions.md` § Actions requiring confirmation, no automatic `pip install`.
- **Requirement language now lives only in `references/br-fr-guidelines.md` §5** (`SKILL.md` § Requirement Language points to it): sentences describing system behavior (FR, NFR) do not use "must"/"shall", consistent with `requirements.md` of the `develop` skill; BRs still state "what must hold". The vague-word list is merged into §5.
- **Trigger keywords moved into `description`** (`SKILL.md`): removed the generic keywords "technical design", "thiết kế kỹ thuật", "system design", "spec kỹ thuật" because they overlap with `design.md` of the `develop` skill.

### Fixed

- **Routing sent "thiết kế", "technical design" to BD mode** (`SKILL.md` § 0. Routing): only "viết/sửa BD", "basic design" remain; Detailed Design requests no longer generate `BD.md` by mistake.
- **SRS marked missing data with a BD ID** (`srs-flow.md` STEP 1): `Missing - OI-###` → `Missing - OQ-NN`.
- **Two conflicting rules on asking the user** (`srs-flow.md`): "the ONLY question" in STEP 0 and "ask for clarification" in Additional rules are merged into § When to ask the user.
- **BR-C4 still mentioned `VAL`** (`references/br-fr-guidelines.md`): changed to the Validation column.

### Removed

- **BREAKING — `references/output-conventions.md`:** replaced by `shared/output-conventions.md`.
- **Repeated rules** (`srs-flow.md`): "do not ask the user" (4 places), "one screen per file" (3 places) now appear in one place only.

## [6.0.0]

### Changed

- **BREAKING — The SRS flow now has 4 steps** (`srs-flow.md`, `SKILL.md`, `README.md`, `references/br-fr-guidelines.md`): Brainstorm (STEP 1) and Outline (STEP 2) are merged into STEP 1 "Analysis & requirement grouping", which only locks the required results (actors/glossary, marking `[ASSUMPTION]`/`[PROVISIONAL]`/`Missing - OI-###` with an OQ, grouping requirements before writing BRs) without forcing each reasoning step. Generate → STEP 2, Verify → STEP 3; the SRS approval gate is GATE 3.
- **BREAKING — The BD flow now has 3 steps** (`bd-flow.md`, `SKILL.md`, `README.md`): removed STEP 1 Brainstorm; Generate → STEP 1, Verify → STEP 2; the BD approval gate is GATE 2.
- **Leaner SRS guardrails** (`srs-flow.md`): Red Flags (~45 items) replaced by § Mandatory rules (process + file & ID); content already covered by § Quality checklist and `br-fr-guidelines.md` §6 is not repeated. Added to the checklist/conversion table the points not yet covered: Validation not empty when a field has a range, do not rename keywords in Definitions, platform difference, wireframe elements not yet implemented. Shortened "8 steps for writing a requirement from source code" to one paragraph.
- **NFRs are written only when the input requires them** (`srs-flow.md` Section 5): each NFR has a metric, a measurement context and a verification method; no NFRs are added on your own based on the domain.

### Removed

- **BREAKING — Domain knowledge and `[DOMAIN-DEFAULT]` injection** (`references/domains/*`, checklist #23): no longer detects the domain and inserts default BRs/NFRs the customer did not request.
- **BREAKING — `references/srs-extended-flows/elicit-flow.md`, `nfr-flow.md`, `data-model-flow.md`:** internal analysis guides; the parts that are a contract (uncertainty marking, NFR requirements) moved into `srs-flow.md`.
- **Anti-rationalization, Anti-slop, Flow Coherence Audit, BD Red Flags** (`srs-flow.md`, `bd-flow.md`): duplicated the checklist; anti-slop condensed into checklist #24.

## [5.5.0]

### Added

- **Viewpoint and readers:** `srs-flow.md` (STEP 0) and `bd-flow.md` (§ BD Mindset) now state whose viewpoint the document is written from, its primary readers (BrSE, customer, leader) and secondary readers, what they use it for, what they already know, and a rule to write for easy translation. `templates/SRS.md`, `templates/BD.md` add an "Intended readers: BrSE, customer, leader" line under the title.

## [5.4.2]

### Fixed

- **`references/srs-extended-flows/elicit-flow.md`:** renamed the old skill name `aidlc-spec` → `aidlc:spec`.

## [5.4.1]

### Changed

- **Renamed the shared file `shared/config.md` → `shared/conventions.md`** (the file holds config, the spec directory structure and the perspective rules, not just config). Content unchanged.

## [5.4.0] — SRS specified per screen

### Changed

- **`templates/SRS.md` — Section 3 "UI Specification" → "Screen Specification":** specified per screen, one sub-section `3.N WF-NN` per wireframe in the order Wireframe → UI Components → Functional Requirements of that screen. UI-NN, FR-NN are numbered continuously across screens. No wireframe → still split into sub-sections per screen; FRs not tied to a screen → sub-section "Common Processing".
- **Removed the Validations table (`VAL-NN`):** merged into the `Validation` column of UI Components, one rule per line `{Trigger}: {Condition} → ERR-xxx`.
- **Error Messages became Section 4**, placed after all FRs. The section count stays at 7 (NFR, Appendix, Open Questions remain 5, 6, 7).
- `srs-flow.md`, `SKILL.md` (ID Convention), `br-fr-guidelines.md`, `srs-examples.md`, `data-model-flow.md`, `elicit-flow.md`, `wireframe-marking-flow.md` updated accordingly. Edit mode: an SRS with the old structure is kept as is, converted only when the user asks.
- **Removed 1.3 Product Perspective and 1.4 Product Functions** (overlapping with 1.2 Scope / Impact, 1.6 Navigation and the FR list). 1.2 Scope / Impact now also covers: high-level functions (no case/sub-step listing) and related systems/modules. Renumbered: Definitions 1.3, Navigation 1.4, Access Control 1.5, References 1.6. Traceability in STEP 2 / GATE 2 / RG-03 reduced to Customer Request → Scope → BR → screen (UI → FR); checklist 18d renamed to "Scope granularity".

### Fixed

- **`scripts/export_doc.py` — image size:** images were always embedded at a fixed 24cm width, overflowing table cells. Images now take 100% of the container width (keeping aspect ratio): inside a table = column width minus cell padding, outside a table = the page's printable width (26.7cm). Images taller than the page are scaled down by height (outside a table ≤ 18cm, inside a table ≤ 16.5cm, leaving room for the header row). The `Reference / Image` (or `Image`) column is 12cm wide so wireframes are readable.

## [5.3.3]

### Changed

- **Renamed skill reference `aidlc:workflow` → `aidlc:develop`.**

## [5.3.2]

### Fixed

- **`srs-flow.md` — NFR:** Anti-rationalization once required injecting `general.md` even when there were no NFR requirements, contradicting STEP 3 Section 5 ("only write when there is a specific requirement or the domain mandates it"). Kept STEP 3; Anti-rationalization and § Domain Knowledge only inject default NFRs when the SRS has Section 5 (`references/domains/INDEX.md` updated accordingly).
- **`srs-flow.md` — non-applicable sections:** Anti-rationalization once required writing N/A, contradicting STEP 3 (1.4, Section 6 are omitted). Now: mandatory sections must be present, optional sections are omitted.
- **`srs-flow.md` — activation condition for `data-model-flow.md`:** two places stated two different conditions; kept only the one in STEP 1A, and the supporting Flow Files table points there.

## [5.3.1]

### Fixed

- **`srs-flow.md`:** "8 sections" → "7 sections" (Workflow diagram, STEP 3, GATE 3, Red Flags, checklist #19) to match `templates/SRS.md` (7 `##`-level sections; the number 8 was the number of subsections in § 1 Overview).

## [5.3.0] — Overall process in SKILL.md, SRS → BD flow, anchored wireframe marking

### Added

- **`SKILL.md` — § Process (steps 0–4)**, following the same pattern as the `review` skill: Routing → run the flow up to the approval GATE → SRS → BD → export DOCX → report.
- **SRS → BD flow:** a request for both SRS and BD, or for BD when `SRS.md` does not exist yet → write the SRS first, and only after the user approves (GATE 4) run `bd-flow.md`. Previously routing went straight into BD and then `bd-flow.md` stopped because the SRS was missing.
- **DOCX-export-only flow:** the `.md` file already exists → export right away, without rerunning the flow.
- **Step 4 — Report results:** file path, still-open OQ/Open Issues, suggested next step (BD, `aidlc:testcase`, `aidlc:workflow`).

### Changed

- **`SKILL.md` — Routing:** replaced the list of 3 rules (rules 1 and 2 overlapped) with a 4-row table, stopping at the first matching row.
- **`SKILL.md` — DOCX export → step 3:** export only after the `.md` has been approved; editing the `.md` after export → export again.
- **`srs-flow.md`:** § Workflow placed right after mode detection and Scope; the principle sections moved below. Removed the `## Rules for writing BR and FR` heading wedged between STEP 2 and STEP 3 (which pushed STEP 3–4 outside § Workflow) — the sentence pointing to `br-fr-guidelines.md` moved to the start of STEP 3.
- **`srs-flow.md` — wireframe marking:** attached to STEP 3, Section 3: run `wireframe-marking-flow.md` right after assigning WF-IDs, before building the UI Components table. Previously there was only an activation condition, not attached to any step.
- **`bd-flow.md`:** § Workflow placed right after mode detection (Red Flags moved after it). Missing `SRS.md` → return to Routing (SRS → BD flow) instead of just stopping.
- **README:** updated the summary Workflow (SRS 5 steps, overall process).

## [5.2.0] — Full Edit mode, merged duplicate checklists, removed `srs-perspectives.md`

### Changed

- **`srs-flow.md` — Edit mode:** rewritten into 7 steps, one task per step: read context (SRS + perspective + `br-fr-guidelines.md`) → determine changes → analyze impact (new requirement added → run STEP 1B + STEP 2 for the added part) → modify → check with § Quality checklist → bump version → present to user + approval GATE. Merged "Edit rules" into the steps.
- **`srs-flow.md` — a single check pass:** GATE 3 is now only the condition "all 8 sections generated"; STEP 4 runs § Quality checklist (Content + Output) instead of an 11-item list repeating Group 4. Deleted Group 1/Group 2 (overlapping GATE 0–2 and the outline check in STEP 2). Group 4 dropped #25–#28 (overlapping #16, #18a/18b, RG-03/RG-06, #10/#14 of Group 3).
- **`srs-flow.md` — navigation:** moved "Automatic mode detection" to the top of the file. Removed "Additional rule #4" (overlapping mode detection).
- **`bd-flow.md`:** "Workflow — 3 steps" → "4 steps" (STEP 0–3). GATE 2 is now only the condition "all sections generated"; the STEP 3 checklist is the single source, adding #31–#33 (SRS coverage, BD-ID format, `srs-ref`) from the detailed table. Deleted "BD Quality Gates — Details". Edit mode rewritten into 7 steps following the same pattern as SRS (added reading perspective, checking with the STEP 3 checklist, bumping version, approval GATE).
- **`SKILL.md`:** removed the general instruction to read perspective (overlapping the specific step in each flow), replaced with a note pointing to the flow file.
- **`references/br-fr-guidelines.md`:** reference now points to `srs-flow.md` § Conversion rules when reverse-engineering; checklist §6 used in STEP 4 and Edit mode.

### Removed

- **`references/srs-perspectives.md`:** its 27 items were almost all already in `srs-flow.md` (Core principles, conversion table, 8 steps, Red Flags B, STEP 0, STEP 1A) and `br-fr-guidelines.md` §3.4; §25 (renumbering IDs) contradicted Edit mode (IDs kept unchanged). The parts not yet covered were moved into `srs-flow.md`: added examples of technical terms and conditions for keeping a term, "(adjustable)" for configuration values, Source records only enough of a name to trace, distinguishing whether the SRS describes current behavior or a target requirement.

---

## [5.1.0] — Split out BR/FR guidance, BR = business constraint, single source for business values

### Added

- **`references/br-fr-guidelines.md` (new):** Single source for BR/FR — definition of BR (policy/constraint) vs FR (system behavior), valid overlap ≠ duplication, BR/FR unit, scope/condition/boundary/exception requirements for BR, FR structure, the one-place-of-definition rule for each business value, one-way FR → BR references, requirement language, BR-C/FR-C/CS checklist.

### Changed

- **`srs-flow.md`:** Replaced the "Business Rules — Grouping" section with a reference to `br-fr-guidelines.md`. STEP 1B separates business constraints into BRs (a group that is only a capability → no BR). STEP 2, GATE 2, G2-02, G2-04 dropped the "1 group → 1 BR" rule. Sections 2 and 4 of STEP 3 shortened, pointing to the guidelines. Gate 10 → BR/FR checklist, gate 11 no longer requires a BR to be testable from the UI, gate 14 → Consistency, merged 18g into the checklist (18h → 18g), merged RG-02/03/09/10 into the checklist (renumbered RG-01 → RG-06), gate 28 → BR/FR audit. Partitioning matrix and reference rules: BR holds the business values, one-way references, no traceability matrix generated. Added red flags for BR describing the system/UI and FR copying BR values; added 3 anti-rationalization entries; Edit mode reviews VAL/ERR when business values change.
- **`templates/SRS.md`:** BR/FR guidance comments follow the new definition; replaced the capability BR example with a constraint example that has a boundary.
- **`references/srs-examples.md`:** Fixed BR examples containing UI/system behavior (BR-001, BR-005 → UI Behavior, BR-010 → FR, BR-011 → retention policy); added a BR + referencing FR pair.
- **`SKILL.md`:** Requirement Language table — dropped "should/may" as valid requirement levels; when uncertain → `[ASSUMPTION]` + OQ.

---

## [5.0.0] — Moved into the `aidlc` plugin, shared spec directory structure

### Changed

- **BREAKING — Moved into the `aidlc` plugin:** skill renamed `aidlc-spec` → `spec`, located at `source/plugins/aidlc/skills/spec/`, invoked with `/aidlc:spec`.
- **BREAKING — Config key:** `aidlc-spec.specs_dir` → `specs_dir` (flat key, shared by every skill in the plugin). Default remains `docs/specs`.
- **Reading config:** uses the shared file `../../shared/config.md` instead of the skill's own section for reading `aidlc.config.yml`.
- **Path variables:** `{specs_dir}/{spec-name}/` → `{spec_dir}/`; `{spec-name}` → `{spec}` throughout SKILL.md, flow files, references and templates.
- **Write scope:** SRS, BD, `wireframes/` are documents shared by every team at the spec layer; the skill does not write into `testcases/` and `details/` (they belong to the testcase and workflow skills).
- **`README.md`:** output tree uses `{specs_dir}/{spec}/`, added `wireframes/`; fixed template names `srs.md`/`bd.md` → `SRS.md`/`BD.md` to match the actual files.

### Added

- **Perspective:** read `{perspective_dir}/SRS.md` at the end of STEP 0 of the SRS flow and `{perspective_dir}/BD.md` in STEP 0 of the BD flow (if present); perspective is not used as a source of BR/FR.

---

## [4.0.0] — SRS flow Requirement-Centric: Customer Request, Scope/Impact, BR Grouping, Single Source of Truth

### Changed

- **`srs-flow.md` — Core principles:** Added the principle "SRS has a reading flow" — an SRS is not a collection of independent tables but a specification that flows from Customer Request → Scope → Functions → BR → UI → FR. Added the standard reading flow diagram.
- **`srs-flow.md` — Workflow 4 steps → 5 steps (STEP 0–4):**
  - STEP 0: Added Customer Request identification and creation of the Requirement Candidates list.
  - STEP 1: Expanded into "Brainstorm, Clarify & Requirement Consolidation". Added STEP 1B — Requirement Consolidation, mandatory before writing BRs (group requirement candidates into groups; the internal output is the Requirement Group table).
  - STEP 2 (new): SRS Flow Design — build the SRS outline and a preliminary traceability map before writing.
  - STEP 3 (was STEP 2): Generate SRS — updated to the new 8-section structure.
  - STEP 4 (was STEP 3): Verify & Review — added checks 9-11 (Requirement Grouping, Content Ownership, Flow Coherence).
- **`srs-flow.md` — STEP 3 Generate SRS section:** Updated from 7 sections → 8 sections. Added detailed descriptions for 1.1 Customer Request and 1.2 Scope/Impact; renumbered 1.1 Product Perspective → 1.3, 1.2 Product Functions → 1.4, 1.3 Definitions → 1.5, 1.4 Navigation → 1.6, 1.5 Access Control → 1.7, 1.6 References → 1.8.
- **`srs-flow.md` — New section "Business Rules — Grouping":** Added the full BR Grouping ruleset: the unit of 1 BR, conditions for creating a separate BR, BR vs FR distinction table, Good/Bad example with the Public On/Off setting.
- **`srs-flow.md` — New section "Content Partitioning — Single Source of Truth":** Added the principle that each piece of information has one primary location in the SRS, a partitioning matrix of 13 content types, ID reference rules.
- **`srs-flow.md` — Quality Gates:** Added criteria 5a, 5b to Group 1 (Customer Request determined, Requirement Consolidation complete). Added RG-01 to RG-10 to Group 2 (requirement grouping, BR not split, section ownership, flow coherence, low-tech readable). Added criteria 27, 28 to Group 3.
- **`srs-flow.md` — Red Flags B:** Added 5 new violations related to splitting BRs unnecessarily, skipping Requirement Grouping, repeating content across sections, placing supporting information in the wrong section, placing detailed FRs in Product Functions.
- **`srs-flow.md` — Anti-rationalization:** Added 5 new entries: "There are 3 options so there must be 3 BRs", "Each important case must have its own BR", "No need for Customer Request", "BR can be repeated in FR", "The STEP 2 outline takes too long".
- **`templates/SRS.md`:** Updated the template structure from 7 sections → 8 sections. Added section 1.1 Customer Request (with writing guidance) and 1.2 Scope/Impact; renumbered subsections 1.3–1.8; updated the description comment in the Business Rules section.

---

## [3.3.0] — Clarify Business Rules criteria: general BRs, not tightly coupled to a specific FR/event

### Changed

- **`srs-flow.md` — STEP 2 Section 2 Business Rules:** Added 3 principles for writing BRs: (1) A BR must be general — applicable to multiple FRs/flows; logic used only in 1 FR goes into that FR. (2) A BR does not contain the triggers, events, or detailed cases of an FR — that content belongs to the FR; the FR only references the BR to show compliance with the principle. (3) An FR must be clear enough to read on its own, not just state "process per BR-xxx".
- **`srs-flow.md` — Red Flags B:** Added 4 new violations: BR tightly coupled to a single event/UI/FR; BR listing all FR cases or containing specific triggers; creating a BR just to have a reference code; FR only stating "process per BR-xxx" without describing the case.
- **`srs-flow.md` — Quality Gates Group 2:** Added criterion `18h` — BR generality: each BR applies to multiple FRs/flows, contains no FR triggers/cases, and FRs are clear enough to read on their own.
- **`srs-flow.md` — Anti-rationalization:** Added 3 new entries on BR scope and FR self-sufficiency.

---

## [3.2.0] — Clarify the rules for Product Functions, Definitions, Screen Flow, Appendix in the SRS flow

### Changed

- **`srs-flow.md` — STEP 2 Section 1 Overview:**
  - **Product Functions:** Detailed description: only list high-level functions, do not list individual sub-steps/cases; the section may be omitted if Product Perspective is sufficient and there is no new content.
  - **Definitions:** Detailed description: only define terms/keywords that need explanation; do not include business logic/FR/validation; keep keywords from the input unchanged; only create when truly needed.
  - **Navigation / Screen Flow:** Clarified that Screen Flow only describes navigation between screens/pages, not UI interactions within a screen.
- **`srs-flow.md` — STEP 2 Section 6 Appendix:** Replaced the "always include this section" rule with the non-redundancy principle: only contains truly necessary supplementary information, does not repeat FRs/BRs already covered in the main sections; content is not mandatory.
- **`srs-flow.md` — Red Flags B:** Added 4 new violations: Definitions containing business logic/FR/validation; Definitions arbitrarily renaming keywords; Screen Flow describing UI interactions instead of navigation; Screen Flow duplicating UI > Behavior content.
- **`srs-flow.md` — Quality Gates Group 2:** Added 4 new criteria (18d–18g): Product Functions scope, Definitions purity, Screen Flow scope, Appendix non-redundancy.

---

## [3.0.0] — Complete rewrite of the BD flow as a solution narrative

### Changed

- **BD mindset:** From "10 independent technical blocks" → "solution narrative": requirements → problems → high-level solution → processing flows → technical design → risks.
- **BD.md structure:** From 10 technical sections (Architecture, Process Flow, Data Design, Transaction, Error Handling...) → 4 narrative parts: I. Overview / II. Solution / III. Design / V. Risks.
- **Transaction, Error Handling, Concurrency:** Moved from standalone chapters (Sections 6, 7) → inside each flow (4.x.6 Transaction Design, 4.x.7 Error Case). Information related to a flow is now placed close to the flow it serves.
- **Each processing flow (4.x):** Unified structure: Purpose → Happy Case → Data → API → Batch → Transaction Design → Error Case.
- **Part I — Overview:** New. Separates "tasks to perform" (by business function) and "problems/challenges" (no solutions). The problems part is conditional — skipped for simple CRUD.
- **Part II.1 — High-level solution:** Elevated to the most important part for the customer and the BrSE. Includes the Solution Overview diagram, the solution description and the flow overview table.
- **Part II.2 — Deployment platform:** Replaces the old Section 1 (System Architecture). Answers "what is needed for this solution to run?" instead of just listing technologies.
- **Part III — Design:** All subsections are conditional — only created when there is content. No empty headings.
- **Red Flags:** Updated — added structural violations (presenting III before II, splitting transactions into a separate chapter) and content violations (solutions mixed into the problems part).
- **Quality Gates:** Restructured into 5 groups: Structure, Understandability, Solution, Data, Error/Transaction, Clarity, Diagram. 30 criteria in total.
- **template/BD.md:** Completely rewritten following the I/II/III/V structure with clear placeholders and conditional guidance for each section.

---

Records notable changes to the `aidlc-spec` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). The format is based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [2.1.0] — Uppercase output filenames + fix generate_doc unknown tables

### Changed

- **Output filenames changed to uppercase:** `srs.md` → `SRS.md`, `bd.md` → `BD.md`, `srs.docx` → `SRS.docx`, `bd.docx` → `BD.docx`. Updated throughout SKILL.md, srs-flow.md, bd-flow.md, templates and README.

### Fixed

- **`generate_doc.py` — converting markdown tables not known in advance:**
  - Extracted `ITEM_ID_PATTERN` into a module-level constant for shared use.
  - Added the function `extract_non_item_lines()` — filters out content outside structured items (free-form markdown tables, paragraphs...).
  - Strategy 1 (`render_section_with_items`): after rendering the item table, also renders the content after the items (post_text) via `render_plain_lines`.
  - Strategy 2: after rendering the item table for a subsection, also renders the non-item lines in the same subsection.
  - `render_plain_lines`: added handling for code blocks (` ``` `), skips mermaid diagrams, renders other code blocks in Consolas.

---

## [2.0.0] — Rename aidlc-srs → aidlc-spec, add BD workflow

### Added

- **BD workflow (`bd-flow.md`):** 3-step Basic Design process with quality gates. BD maps 1:1 to SRS, output at `docs/specs/{spec-name}/bd.md`.
- **BD template (`templates/bd.md`):** Standardized 10-section template: System Architecture, Module Decomposition (optional), Process Flow, Data Design, Interface Design (optional), Transaction Design, Error Handling, Security Solution (optional), Non-functional Solution (optional), Risk & Open Issues.
- **BD ID convention:** `BD-IF-NN`, `BD-RISK-NN`, `BD-OI-NN` — separate from SRS IDs.
- **Routing logic in SKILL.md:** Automatically detects SRS mode vs BD mode from the user's request.

### Changed

- **Renamed skill:** `aidlc-srs` → `aidlc-spec` (reflecting the scope expanded to include BD).
- **SKILL.md restructured into an orchestrator:** Keeps the shared conventions (ID convention, Requirement Language, output location, DOCX export). SRS logic moved to `srs-flow.md`.
- **SRS workflow moved to `srs-flow.md`:** Separated from SKILL.md to keep the orchestrator lean. Content unchanged, only paths updated.
- **Output location changed to `docs/specs/`:** From `docs/srs/{spec-name}/` → `docs/specs/{spec-name}/` to hold both SRS and BD in the same directory.
- **Extended flows moved to `references/srs-extended-flows/`:** `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md` from the root directory → `references/srs-extended-flows/`.
- **Renamed `references/examples.md` → `references/srs-examples.md`:** To distinguish it from BD examples (future).

---

## [1.6.0]

### Changed

- **Extracted examples into a separate file:** Moved the entire "Examples — Good vs Bad" section (~130 lines) into `references/examples.md`. SKILL.md keeps only a short reference link.

## [1.5.0]

### Changed

- **Expanded description:** Added trigger cases — updating an existing SRS, editing FR/BR/UI, providing a wireframe/mockup to specify.
- **Condensed STEP 0 and STEP 1:** Removed content duplicated in `elicit-flow.md`.
- **Red Flags grouped by category:** Split into 3 groups A/B/C (Process / Content / Files & IDs).
- **Renumbered Quality Gates:** Continuous numbering 1–25.
- **Forward reference for Edit mode.**

## [1.4.0]

### Fixed

- **HTML wireframe — only copy `_marked.html`:** Fixed the inject process so the AI overwrites the original file.
- **Sequential UI Component IDs:** Added a mandatory rule to assign them in document order, in a single pass.

## [1.3.0]

### Changed

- **UI Component — Granularity rule:** Sub-elements of a card/list item must be separate UI-NNs.
- **UI Component — Format field:** Clarified that Format only describes data format, not CSS style.

## [1.2.0]

### Added

- Feature for marking UI Component IDs onto wireframes.
- Script `scripts/mark_html.py`.
- Wireframe auto-copy into the output dir.

## [1.0.0]

### Added

- Skill for generating SRS documents following a standardized template.
- Supporting sub-flows: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py`.
