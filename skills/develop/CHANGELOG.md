# Changelog

Records notable changes to the `aidlc-develop` skill (before 5.0.0: `aidlc-workflow`), starting from the current version (`version` in `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [13.0.0]

### Added

- **Change records** (`plan-flow.md`, `templates/changes/`): each feature, CR, bug or refactor has `docs/changes/active/{change}/scope.md`; a large change also has `tasks.md` and `qa.md`. Every document change is recorded as a `D-NN` row.
- **Closing a change** (`close-flow.md`): check against the code, update the SRS, BD, API and tables, set them to `implemented`, write the CHANGELOG and archive the record.
- **Compare the code with the SRS before fixing a bug** (`plan-flow.md` § Clarify): distinguishes bugs, CRs and points the SRS does not mention.
- **Safety section** (`SKILL.md`): actions that require asking the user before running.
- **Fixing from a review report** (`implement-flow.md`): fix ❌ findings, record Action, and leave confirmation to `aidlc:review`.

### Changed

- **BREAKING — `design.md` becomes a Detail Design per service** (`dd-flow.md`, `templates/features/_feature/dd/_service.md`): `docs/features/{feature}/dd/{service}.md`; schema and API contracts refer to `interfaces/` instead of being embedded.
- **BREAKING — Spec Flow and Quick Flow merged into large change and small change** (`SKILL.md`): the `fixbug_*`, `cr_*`, `plan_*` files are replaced with `scope.md`.
- **BREAKING — Frontmatter and config per `shared/docs-conventions.md`** (whole skill).
- **A new feature without an approved SRS is sent to `aidlc:spec`** (`SKILL.md` step 2): the user may still choose to code right away.
- **Scope and DD are presented in the same turn** (`SKILL.md` step 3): one less wait for approval than requirements → design → tasks.
- **Criteria for writing code and for handling deviations from the plan** moved into `implement-flow.md`; document quality criteria are in § Acceptance criteria of each flow file.

### Removed

- **BREAKING — Old conventions and config** (`shared/conventions.md`, `shared/output-conventions.md`, `shared/aidlc.config.yml`): replaced with `shared/docs-conventions.md` and `.aidlc/config.yml`.
- **Hook that reminded about test cases when creating `tasks.md`** (`hooks/hooks.json`): `implement-flow.md` already gives the reminder.
- **BREAKING — Steering Flow** (`steering-flow.md`, `templates/{overview,product,tech,structure}.md`, `templates/details/`): replaced with `aidlc:foundation`.
- **BREAKING — `requirements.md`**: requirements live in the SRS, and the part that changes in each change lives in `scope.md`.
- **`references/`, `scripts/check_doc.py`, `README.md`**: content still in use has moved into the flow files; placeholder checks use `shared/scripts/aidlc_docs.py`.

## [12.0.1]

### Changed

- **Open Question codes unified as `OQ-NN`** (`references/document-conventions.md` § 2, `templates/*.md`): replaces `Q1`, `Q2` in plan/CR/fixbug; steering and spec templates now come with the code instead of an empty bullet.

## [12.0.0]

### Added

- **"Do not use when" section** (`SKILL.md` § Flows): distinguishes this skill from `aidlc:spec` (SRS/BD), `aidlc:review`, `aidlc:testcase` (QA test cases vs test code).
- **Suggest creating steering when the repo has none** (`SKILL.md` step 2.0, Scale table): Spec Flow/Quick Flow ask the user once whether to run Steering Flow first; declined → follow the existing code conventions and record the assumption; Vibe code only mentions the suggestion when reporting results.
- **`scripts/check_doc.py`** (`references/document-conventions.md` §3, `quick-flow.md` Q1, 3 checklists): checks for leftover placeholders outside code blocks and an `overview.md` of 100 lines or more; replaces manually scanning the placeholder list. Comes with `scripts/test_check_doc.py`.
- **Right/Wrong example for § Generalization** (`steering-flow.md`): a pair of `structure.md` examples, listing the current state vs writing it as a rule.
- **Confirm before editing in place** (`SKILL.md` § Setup): Update mode follows `shared/conventions.md` § Actions requiring confirmation (file not tracked in git → ask the user before editing).

### Changed

- **BREAKING — Frontmatter/versioning uses the shared `shared/output-conventions.md`** (`SKILL.md`, `spec-flow.md`, `steering-flow.md`, `quick-flow.md`, `references/plan-quality-checklist.md`): dropped the skill's own `references/output-conventions.md`.
- **BREAKING — Document drafting conventions split out of `SKILL.md`** (`references/document-conventions.md`): § Steering ↔ Spec boundary and § Document conventions moved to the new file, read when drafting/editing steering, spec, plan files; the placeholder list now lives only in that file.
- **Flow-specific branches moved to their flow files** (`SKILL.md` step 2, `steering-flow.md` § Clarify intent, `quick-flow.md` § Clarify and explore by sub-flow): the Steering Flow clarification step and the Quick Flow sub-flow table are no longer in `SKILL.md`.
- **Trigger keywords moved to `description`** (`SKILL.md`): removed the keyword paragraph from the file body (only loaded after the skill has been chosen).

### Removed

- **BREAKING — `references/output-conventions.md`:** replaced by `shared/output-conventions.md`.

## [11.0.0]

### Changed

- **BREAKING — The `tech.md` template keeps only project-specific conventions** (`templates/tech.md`, `steering-flow.md`, `references/steering-quality-checklist.md`): removed all prefilled generic best practices (error handling, logging, async, type safety, comment rules, common forbidden patterns, security, Definition of Done, mock rules). Section numbers and names are unchanged; each section guides recording the project's actual conventions. New steering no longer copies knowledge the AI already has into the context of every session.
- **Leaner `structure.md` template** (`templates/structure.md`): Section 7 (Config) and 9 (Logging) drop prefilled generic content; removed the "Refactor" checklist and Section 11 Quick Reference; Open Questions becomes Section 11.
- **`references/code-criteria.md` keeps only criteria tied to steering/spec/design** (follow steering, stay within spec scope, follow design); removed clean code, hardcoding, version pinning, basic security.
- **`references/writing-principles.md` trimmed to AIDLC-specific conventions** (point to instead of copying, logical flow, fact vs inference, precision, IT terms, avoid academic words, one concept one name).
- **Less duplicated content** (`SKILL.md`, `steering-flow.md`, `spec-flow.md`): the steering/spec directory trees and the steering reading rule only point to `shared/conventions.md`; removed the "Tip — tool order" and the generic exploration steps in § Explore context.

### Added

- **`templates/design.md` takes over the still-valuable parts of `design-criteria.md`:** Section 6 records idempotency/race conditions when there is retry or concurrent processing; Section 7 adds a Logging item; Section 2 adds a Compatibility row.

### Removed

- **BREAKING — `references/design-criteria.md`, `references/task-sequencing.md`:** generic design/task-ordering knowledge; references in `spec-flow.md`, `templates/tasks.md`, `references/spec-quality-checklist.md` removed.

## [10.0.0]

### Changed

- **BREAKING — A document's projects are declared in the `projects` frontmatter field, not inferred from the detail name** (`shared/conventions.md` § Determine `{project}` / § Cross-project documents, `references/output-conventions.md`, `templates/{requirements,design,tasks,plan,cr,fixbug}.md`, `hooks/session-context.md`, `quick-flow.md`, `spec-flow.md`, `SKILL.md`, `README.md`, 2 checklists): every document in `details/` has `projects: [{project}, ...]` right after `description`; the 3-file set declares the same value. Steering reading and `[{project}]` labels follow this field; there is no fallback to the detail name (old documents without `projects` → match by code path or ask the user).
- **`{detail}` naming rules** (`shared/conventions.md` § Determine `{detail}`): a table by project scope (1 project / group / all) × spec scope (whole / part, add `_{subspec}`); dropped the "main project" concept. Group names refer to details of other specs, ask the user if none yet. The agent relies only on `projects`, never infers the project from the directory name.

### Fixed

- **Spec/plan status not moved after coding is done** (`spec-flow.md` B5, `quick-flow.md` Q4, `references/output-conventions.md`, `SKILL.md`): added the `implemented` status; at the end of Phase B (or Q4 of Quick Flow), when every task/step is `[x]` and lint/test/verify pass, the agent sets `status: implemented` on `requirements.md`, `design.md`, `tasks.md` (or the plan file). `SKILL.md` § gating treats `Implemented` like `Approved` when used as input.

### Removed

- **BREAKING — Pointer files `ref_*.md`, the `pointers` field, `templates/ref.md`:** pointer files are no longer created/synced. Find documents by project with a grep for `projects:`. Old specs: delete `ref_*.md`, add `projects` to the main document (drop `pointers`).

## [9.0.0]

### Changed

- **BREAKING — Quick Flow plan file has its own name** (`quick-flow.md`, `SKILL.md`, `README.md`, `shared/conventions.md`): `{detail_dir}/plan.md` → `{detail_dir}/plan_{plan}.md`. Names `{plan}` / `{cr}` / `{bug}` are unique across the whole spec (check `{spec_dir}/details/*/` before creating). Old `plan.md` files: rename to `plan_{plan}.md` so Update Mode, `aidlc:review`, `aidlc:testcase` can find them.

### Added

- **Cross-project documents** (`shared/conventions.md` § Cross-project documents, `templates/ref.md`): a spec set, plan, CR or fixbug touching several projects is still one document, placed in the main project's detail. Every step/subtask is labeled `[{project}]`. Each other affected project has a pointer file in the same spec and subspec, named `ref_` + the main document's file name (`pwa/plan_export-csv.md` → `desktop/ref_plan_export-csv.md`; spec set → `ref_spec.md`), containing only `name`, `ref` frontmatter and links; `ref` is always a list so one pointer file is shared by every main document with the same file name (e.g. `ref_spec.md` when two spec sets in two details touch the same project). The main document lists pointer files in the `pointers` field (the spec set declares it in `design.md`); each create/update syncs pointer files with the affected projects (create pointer file / add to `ref` / remove from `ref`, delete the file when `ref` is empty); read the steering of every affected project (added to `hooks/session-context.md`). § Determine `{detail}`: work belonging to a pointed-to document → use the main document's detail, skip directories containing only pointer files. Updated `quick-flow.md` (Q1, Update Mode, Q5), `spec-flow.md` (Spec and detail names, Update Mode, Result notification), `references/output-conventions.md` (`pointers` field, pointer file frontmatter exception), `references/plan-quality-checklist.md`, `references/spec-quality-checklist.md`, `SKILL.md`, `README.md`.

## [8.0.1]

### Changed

- **Emphasis in Acceptance Criteria is bold only, no capitalization** (`references/requirements-criteria.md` C14): updated the examples in C17, § 2.7 and `templates/requirements.md`.

## [8.0.0]

### Changed

- **BREAKING — Dropped EARS; non-English documents drop the "As a / I want to / so that" template:** User Stories and Acceptance Criteria are written as natural sentences in the document's language, following the new content criteria `references/requirements-criteria.md` (replaces `references/ears-patterns.md`): User Story U1–U5 (actor + what they want + what they achieve, WHY mandatory and self-checkable); Acceptance Criteria C1–C20 (condition → subject → outcome; one condition/subject/outcome; one marker word per condition type, placed per the language's grammar, lowercase; the condition is a full clause; observable outcome; no "PHẢI/SHALL"; emphasize (bold ALL CAPS) only phrases carrying one unit of meaning to verify within the outcome, usually 1–3 phrases, with signs of over-emphasis). Edge case suggestions kept in § 3. Updated `templates/requirements.md`, `references/spec-quality-checklist.md`, `spec-flow.md`, `SKILL.md`.

### Removed

- **BREAKING — EARS keyword set in perspective:** no longer reads/writes the `EARS keywords` section in `{perspective_dir}/spec/requirements.md`; consistency comes from the project's existing `requirements.md` files (criterion C20). Removed the "Perspectives written" item in `spec-flow.md` § Result report, the keyword translation exception in `references/writing-principles.md`, the corresponding example in `shared/conventions.md` and README section 6.

## [7.1.0]

### Added

- **EARS keywords by document language** (`references/ears-patterns.md` § 2): non-English documents translate EARS keywords into the document's language, in ALL CAPS (bold if the language has no letter case), without mixing in English keywords. The keyword set lives in the `EARS keywords` section of `{perspective_dir}/spec/requirements.md`; if missing, take it from the project's existing `requirements.md` files and adjust it per the keyword selection rules, otherwise the AI chooses them; if the user specifies different keywords, follow the user — then write it to the perspective and tell the user in § Report results. Updated `templates/requirements.md`, `references/spec-quality-checklist.md`, `references/writing-principles.md` (exception for EARS keywords), `spec-flow.md` § Report results.

### Changed

- **`shared/conventions.md` § Perspective:** skills may create/edit perspectives when needed (not only `retro`); a new file uses the heading `# Perspective — {artifact}`; after writing, the user must be told. README section 6 updated accordingly.

## [7.0.0]

### Added

- **Generalization is the most important steering criterion** (`steering-flow.md` § Generalization): steering describes rules, not the current state of each case. Test: implementing a new feature by following the steering leaves the steering correct, with no additions needed. Source code structure is seen as a whole, long term — described by module type / layer / placeholder. Added the matching item to `references/steering-quality-checklist.md`.
- **Detailed steering `{project_steering_dir}/details/`:** specific but important cases, catalogs that grow with features, and operational details are split into separate files (one topic per file). Ready-made templates in `templates/details/`: `entity-map.md`, `core-flows.md`, `code-examples.md`, `deployment.md`.

### Changed

- **BREAKING — `product.md` is the steering entry point:** new Section 0 (Steering Map) lists `tech.md`, `structure.md`, every `details/` file with "When to read". The agent always reads `overview.md` + `product.md`; when writing/changing code it always also reads `tech.md` and `structure.md`; `details/` is read only when it matches (`shared/conventions.md` § Read steering, hook `session-context.md`, `spec-flow.md`, `templates/design.md`).
- **BREAKING — Sections moved to `details/`:** `product.md` Entity Map, Core Business Flows; `tech.md` Code Examples; `structure.md` Deployment. Renumbered: `product.md` Global Business Rules 6 → 5, Open Questions → 6; `tech.md` Open Questions → 8; `structure.md` Quick Reference → 11, Open Questions → 12.
- **`templates/product.md` Glossary:** only core terms used across many features; feature-specific terms belong in `requirements.md`.
- **`templates/structure.md`:** Module Responsibilities, Dependency Graph, Dependency Matrix by module type instead of per module; removed the Module ↔ Business Domain table (module name = Glossary term).

## [6.2.1]

### Changed

- **Quick Flow self-review no longer spawns a sub-agent** (`quick-flow.md` § Q1): plan files (fixbug / cr / plan) are checked against `references/plan-quality-checklist.md` in the same session, without going through `references/cross-model-review.md`. Spec Flow and Steering Flow keep the cross-model gate (mandatory for large, recommended for medium).

## [6.2.0]

### Changed

- **Reading steering is a mandatory first step** (step 2 Explore context, step 0): applies to every flow, including light change, following a mockup, Vibe code; do not classify a request as "small" to skip it. Vibe code step 1 reminds to read steering before choosing a solution.

## [6.1.1]

### Changed

- **Test files/code are not counted** (unit, integration, e2e, fixture, mock…) when classifying: the ≤ 2 files / ≤ ~20 lines threshold of the Light change criteria (`shared/light-change.md`), scope estimation in the Context exploration step, and the ~30% CR threshold (decision tree, `quick-flow.md` threshold check).

## [6.1.0]

### Added

- **Viewpoint and readers:** each artifact now states whose viewpoint it is written from, its primary/secondary readers, what they use it for and what they already know — `steering-flow.md` (steering; primary readers are devs), `spec-flow.md` (`requirements.md`, `design.md`, `tasks.md`), `quick-flow.md` § Q1 (`plan`, `fixbug`, `cr`).

## [6.0.0]

### Changed

- **BREAKING — Two-tier steering for multiple projects:** `{steering_dir}/` holds `overview.md` (whole system: project list, code paths, relationships, shared terms and `GBR-XXX` — **under 100 lines**) and `{project}/` with each project's own `product.md`, `tech.md`, `structure.md`. Previously every project shared one set of 3 files. Added template `templates/overview.md`, checklist items for `overview.md` and a right-tier check.
- **BREAKING — `steering_dir` default:** `docs/steering` → `docs/steerings`.
- **BREAKING — Detail name `{platform}[_{subspec}]` → `{project}[_{subspec}]`:** one platform can have several projects. `{project}` matches the steering directory name and is used to pick the right steering when writing specs, implementing, and reviewing.
- **Reading steering:** `overview.md` + `{project_steering_dir}/*.md` per `shared/conventions.md` § Read steering, instead of every file in `{steering_dir}/`. `{project}/` contradicts `overview.md` → `{project}/` wins.
- **Steering Flow:** Phase 0 determines the project list and `{project}`; Phase A adds step 0 for `overview.md` and repeats steps 1–3 per project; added the cases "add a new project" and "move old flat steering into `{project}/`" (only after the user confirms).

## [5.0.2]

### Fixed

- **`templates/tasks.md`:** NFR now points to `requirements.md` Section 5 (previously Section 6 — External Integrations by mistake).
- **`templates/design.md`:** added the missing `> ` on the "Use MUST vs SHOULD" line — the "How to use this file" blockquote is no longer broken.

## [5.0.1]

### Changed

- **Renamed the shared file `shared/config.md` → `shared/conventions.md`** (the file holds config, the spec directory structure and perspective rules, not just config). Content unchanged.

## [5.0.0]

### Changed

- **Renamed skill `workflow` → `develop`** (`/aidlc:develop`, dict version `aidlc-develop`). Rule `aidlc-workflow-trigger` → `aidlc-develop-trigger`. Updated references in `hooks/session-context.md`, `shared/config.md`, the plugin README, skills `spec`, `testcase` and rules `aidlc-testcase-trigger`, `aidlc-review-trigger`. Breaking: the `/aidlc:workflow` command no longer exists.
- **`requirements.md` in delta form when a base-on document exists:** if the project has an SRS/BD or another complete requirement document → `requirements.md` only records requirements not yet in base-on (`Added`) or differing from base-on (`Differs {ID}`); base-on parts that stay unchanged are only listed by ID in the scope slice. The `**Rules:**` line → `**Base-on:**`; Scope, NFR, Integrations also record only the delta. Previously each requirement was still written with a user story, only trimming criteria — the file was long and it was hard to see what was new compared to the SRS.
- **`design.md`, `tasks.md`, Phase B also read the base-on parts in the scope slice** and trace to base-on IDs; the Final Verification Checklist records one line per base-on ID, without copying criteria.
- **`references/writing-principles.md` — added the principle "Short for readability":** brevity is an important criterion; content that already exists in another document is pointed to, not copied.

## [4.4.1]

### Changed

- **Step numbering in flow files now has its own prefix**, to avoid clashing with steps 0–5 of SKILL.md: Quick Flow `Steps 1–5` → `Q1–Q5`; Spec Flow Phase B `1–5` → `B1–B5`. Updated references in SKILL.md step 0 and `references/code-criteria.md`. Removed the note "step 5 of Vibe code" in § Vibe code.

### Fixed

- **Test case suggestion after a bug fix unified to "ask once":** removed the line "Bug fixed → create test cases, no need to ask" in `hooks/session-context.md` — it contradicted SKILL.md step 5 and `quick-flow.md` Q5.

## [4.4.0]

### Changed

- **`steering-flow.md` — Phase B — Maintenance → § Update mode**, same pattern as `spec-flow.md` / `quick-flow.md`: read current state → identify changes → edit in place (keep `GBR-XXX` numbers, mark removed items `[REMOVED]`, bump `version`, `status` back to `draft`) → propagate changes (grep `{specs_dir}/` when renaming/removing a canonical term or `GBR-XXX`, list affected specs) → gate. Previously, updating steering had no gate and did not change `status` — steering is loaded by the hook as a project rule, so an unapproved version affected every later session.
- **The name "Phase B"** is now used only for Spec Flow (implementation); SKILL.md step 0 points to `steering-flow.md` § Update mode.

## [4.3.0]

### Added

- **SKILL.md — § Process (steps 0–5)**, same pattern as skills `review`, `testcase`, `spec`: Determine mode → choose provisional flow → prerequisite steps → confirm flow + scale → run flow → report results. Each step has a section with the same number; replaces § Flow Selection Sequence.
- **SKILL.md — step 0 Determine mode:** Create new · Update existing artifact · Implement from approved artifact. Update / Implement mode skips the flow confirmation step (the flow is already determined by the existing artifact).
- **`spec-flow.md` — § Update mode:** edit in place starting from the earliest file touched, keep `Requirement N` / `GBR-XXX` numbers, mark removed items `[REMOVED]`; affected downstream files go back to `draft`, affected `[x]` tasks are unticked; requirement change mid Phase B → stop coding, update the spec, pass the gate before continuing. Previously Phase A only said "create or update", with no process — after editing requirements, design/tasks still kept the old version's Approved.
- **`quick-flow.md` — § Update mode:** edit the existing plan file in place (changed requirement, fix not yet passing), check the escalation threshold, go back to the approval gate.
- **`spec-flow.md`, `quick-flow.md` — § Report results:** changed files, lint/test results, deviations, suggest `aidlc:review` in a new session and `aidlc:testcase`. Replaces § After completing the workflow — Suggest a review of `spec-flow.md`.
- **`spec-flow.md` — after the `tasks.md` gate:** ask the user whether to start implementation before entering Phase B.

### Changed

- **Clarification / Exploration focus per Quick Flow sub-flow:** moved from `quick-flow.md` (Flows 1–3) up to SKILL.md § Quick Flow by sub-flow — this content is used before the flow is confirmed, so it sits alongside § Prerequisite Steps, saving one file jump.
- **`tasks.md` when Scale Small skips design:** input is only the approved `requirements.md`, and the `Design:` line in Meta records the reason for skipping (`spec-flow.md`, `templates/tasks.md`). Previously Scale allowed skipping design but `tasks.md` still required an approved design.

## [4.2.0]

### Added

- **`steering-flow.md` — Choose phase:** table for choosing Phase A (no steering yet / recreate the whole set / missing files) or Phase B (update existing steering). Previously Phase A said "create/update" so it overlapped with Phase B, making it easy to run all 3 gates just to add one term.
- **`steering-flow.md` — § Report results:** changed files/sections, unresolved Open Questions and mismatches, suggested next step.

## [4.1.0]

### Added

- **§ Flow Selection Sequence** (SKILL.md): a single numbered list — choose provisional flow → run Prerequisite Steps → confirm flow per the Decision Tree → determine Scale → enter the flow. Replaces the "When to apply" blockquotes in Decision Tree, Scale, Prerequisite Steps (which all said "as soon as the request is received").
- **§ Vibe code** (SKILL.md): edit code → run related lint/tests → report to the user in 2–3 lines; if it turns out to no longer be a light change → stop, re-confirm the flow.

### Changed

- **Light Change Criteria:** moved to `shared/light-change.md`, shared with skill `review`.
- **Decision Tree:** removed the "is it steering?" branch (already handled in the choose-provisional-flow step); removed the blockquote about confirming the sub-flow (duplicated Flow Selection Sequence and `quick-flow.md`).
- **Prerequisite Steps:** renamed "Spec Flow & Quick Flow" → "Code requests (Spec Flow, Quick Flow, Vibe code)"; removed the opening blockquote (it referenced a non-existent "Step 0"); Quick Flow takes its clarification content and exploration focus from `quick-flow.md` § corresponding Flow.
- **Gating Principles:** the single place of definition — added "Draft/Reviewed not confirmed → stop and ask" and "user wants to skip a gate → warn, ask". `spec-flow.md`, `steering-flow.md` replace their gating/skip-gate warning passages with a reference.
- **`spec-flow.md`:** removed "Minimum context before drafting" (duplicated § Prerequisite Steps > Clarify requirements).
- **`quick-flow.md`:** shortened "Entry conditions"; "Gather information before drafting" → "Clarify (prerequisite step)"; removed the bullet that self-confirmed escalation in the exploration part of `cr`/`plan` (confirming belongs to the Decision Tree), `cr` keeps the bullet estimating the share of logic changed.
- **Setup:** removed the instruction to read the general perspective (each flow file already states its read step), replaced with a note.
- **README:** Vibe code points to the shared criteria, added the lint/test and reporting step.

## [4.0.0]

### Changed

- **BREAKING — Moved into the `aidlc` plugin:** skill renamed `aidlc-workflow` → `workflow`, located at `source/plugins/aidlc/skills/workflow/`, invoked with `/aidlc:workflow`.
- **BREAKING — Location of specs and quick flow:** `{specs_dir}/<slug>/` → `{detail_dir}/` = `{specs_dir}/{spec}/details/{platform}[_{subspec}]/`. A spec can have multiple details (per platform, or one platform split into several sets for incremental delivery); SRS/BD live at the spec level, shared by all details.
- **BREAKING — Quick flow file names:** `fixbug-{bug}.md` → `fixbug_{bug}.md`, `cr-{cr}.md` → `cr_{cr}.md`.
- **BREAKING — Config keys and defaults:** `aidlc-workflow.steering_dir` / `aidlc-workflow.specs_dir` → `steering_dir` / `specs_dir` (flat keys); defaults changed from `context/steering`, `context/specs` → `docs/steering`, `docs/specs`.
- **Read config:** uses the shared file `../../shared/config.md`; how `{spec}` and `{detail}` are determined follows § Determine `{spec}` / § Determine `{detail}`.
- **Spec flow — `requirements.md` input:** extract BR/FR from `{spec_dir}/SRS.md` / `BD.md` (keeping trace IDs) for the detail's scope; platform-specific technical requirements may be added but must be marked and recorded in Open Questions so the team is told to update the SRS. No SRS/BD → draft directly from the user's request.
- **Templates `requirements.md`, `design.md`, `tasks.md`:** frontmatter `name` changed `{feature-slug}` → `{spec}-{detail}` to avoid collisions when a spec has multiple details.
- **`README.md`, `templates/product.md`, `templates/structure.md`, `references/steering-quality-checklist.md`:** updated paths to the new structure.

### Added

- **Perspective:** read the perspective file right before drafting each artifact — `{perspective_dir}/steering.md` (steering flow), `spec/requirements.md`, `spec/design.md`, `spec/task.md` (spec flow), `spec/plan.md`, `spec/cr.md`, `spec/fixbug.md` (quick flow).

### Fixed

- **`spec-flow.md`, `steering-flow.md`:** reference to the non-existent section `SKILL.md § Read config` → points to the correct path configuration section.
- **`spec-flow.md`:** old SRS path `docs/srs/<feature-slug>/srs.md` and skill name `aidlc-srs` (no longer exists) → `{spec_dir}/SRS.md`, skill `aidlc:spec`.

## [3.7.1]

### Fixed

- **`references/writing-principles.md`** — fixed 2 incorrect expression principles:
  - "Complete but not redundant": previously framed as a trade-off between clarity and completeness ("prioritize understanding over providing more information"); corrected to: the document must be complete for its purpose/scope, only removing redundant/duplicate/irrelevant parts — not cutting necessary content to be brief.
  - "Get to the point" → renamed "Lead into the point, don't go around it": the old principle conflicted with "Follow logical flow" by skipping lead-in/context the content actually needs. Corrected to: skip the lead-in only when the reader already has enough context; if the content depends on background/problem/goal, lead into it first.

## [3.7.0]

### Added

- **Quick Flow** — merged skill `aidlc-plan` into `aidlc-workflow` as a third flow: a single plan file for small tasks with 3 sub-flows `fixbug` / `cr` / `plan`. Added `quick-flow.md` (Steps 1–4: Draft plan → Approval gate → Implement → Final check), 3 templates (`templates/fixbug.md`, `cr.md`, `plan.md`), and `references/plan-quality-checklist.md`. Sub-flow selection (`fixbug`/`cr`/`plan`) and the escalation decision are both handled in SKILL.md § Flow Routing (after Prerequisite Steps); the flow file starts when the flow is already determined — no re-routing/clarifying/exploring.
- **Vibe code** — branch for light changes: edit directly, no documentation files. `SKILL.md` § Flow Routing adds "Light Change Criteria" (change nature + impact scope).
- **Decision tree** in `SKILL.md` § Flow Routing: Steering → Vibe code → Quick Flow → Spec Flow, with "New Feature Classification Criteria" (9 conditions for escalating to Spec Flow, migrated from `aidlc-plan`).

### Changed

- **Description** — expanded: two flows → three flows, added triggers `fix bug`, `small CR`, `add small feature`.
- **`SKILL.md` § Templates & References** — added Quick Flow template group, flow files list, and `references/plan-quality-checklist.md`.
- **`SKILL.md` § Prerequisite Steps** — renamed "Spec Flow" to "Spec Flow & Quick Flow", applies Clarify requirements + Explore context steps to both Quick Flow and Vibe code. Clarified these are prerequisites for confirming routing: actual scope must be estimated before evaluating Light change / new feature classification criteria. Decision tree adds note that initial route is provisional. Added "Tool order tip" (`find/ls → grep → Read`, offset+limit), migrated from old quick-flow.

### Removed

- **Skill `aidlc-plan`** — all content merged into `aidlc-workflow` (Quick Flow). No behavior lost.

## [3.6.0]

### Changed

- **`SKILL.md` — restructured by action category:** Purpose / Setup / Flow Routing / Prerequisite Steps / Principles to Apply / Quality gate / Templates & References. Each principle now has a clear "When to apply:" label so the AI knows when to use it: Scale (when receiving a request), Boundary (when uncertain where content belongs), Gating (at each gate), Conventions (when drafting + before review), Quality gate (after each artifact).

## [3.5.0]

### Changed

- **`SKILL.md` — full restructure** following the flow Problem → Solution → Configuration → Routing → Prerequisites → Boundary → Scale → Gating → Conventions → Quality → Templates. Added a "Problem" section explaining why the pipeline is needed; merged "Cross-model quality gate" with checklist links into one section; added a complete references list at the end.

## [3.4.0]

### Added

- **"Prerequisite Steps — Spec Flow" section** in `SKILL.md` — two mandatory steps before starting any Spec Flow phase (A or B): (1) **Clarify requirements** — ask at most 3–5 questions when the brief lacks context; (2) **Explore code** — read related files/modules, understand actual interfaces/patterns, stop and ask if contradictions are found. Exploration depth increases progressively: overview before requirements → detailed before design → comprehensive before implementation.

### Changed

- **`spec-flow.md` Phase A** — removed Step 0 "Clarify requirements" from the table (moved to `SKILL.md` as a prerequisite step).
- **`spec-flow.md` Phase B** — removed Step 3 "Explore code" (moved to `SKILL.md`); renumbered to 1–5.

## [3.3.0]

### Added

- **"After completing the workflow — Suggest a review" section** in `spec-flow.md` — when Phase A and Phase B are both done, suggests the user run `aidlc-review` (with a reminder to open a fresh session to avoid bias).

### Removed

- **Step to activate `aidlc-checklist`** — removed step 3 from the Quality Gate in `spec-flow.md` and the corresponding checkbox in `spec-quality-checklist.md` (skill `aidlc-checklist` has been removed from the toolset).

### Changed

- **`spec-quality-checklist.md`** — updated reference from `code-checklist.md` → `code-criteria.md`.

## [3.2.0]

### Added

- **`references/design-criteria.md`** — Criteria embedded while drafting `design.md`
  (traceability to requirements, SRP/SoC, explicit contracts, error/retry/concurrency
  strategy, architecture-level security, logging, backward compatibility). "Shift-left":
  applied during design, not discovered at a final gate.
- **`references/code-criteria.md`** — Replaces `code-checklist.md`. Criteria used at two
  points: while writing code (Phase B step 3) and as a final check (step 4). Dropped
  checkboxes, more concise, includes a "Clean code" item (function-level SRP, DRY, KISS/YAGNI).

### Changed

- **`spec-flow.md`** — The `design.md` section references `design-criteria.md`. Phase B step 3
  requires reading `code-criteria.md` and coding to the criteria from the start; step 4 becomes
  a "final check" (final pass), dropping the "rerun the entire checklist" loop.

### Removed

- **`references/code-checklist.md`** — Replaced by the `design-criteria.md` + `code-criteria.md` pair.

## [3.1.0]

### Changed

- **Description** — Expanded to cover more trigger keywords (write requirement,
  create tasks, update steering, follow tasks.md, start a new feature, etc.) and
  increased pushiness to avoid undertriggering.
- **Routing table** — Split the "Spec Flow" row into two separate rows: "Spec Flow — Phase A"
  (drafting spec) and "Spec Flow — Phase B" (implementing from existing tasks.md), helping
  the agent route more accurately when the user only wants to implement without re-drafting the spec.
- **Conventions section** — Clarified the "Upstream document" bullet description to reduce
  ambiguity about the reference document path.

## [3.0.0]

### Changed

- **BREAKING** — `SKILL.md` extracted detailed content (frontmatter/versioning conventions, cross-model
  review process, operation checklists) into new `references/*.md` files; SKILL.md now only serves as
  a routing guide + summary.
- `spec-flow.md` extracted EARS pattern table and task sequencing suggestions into `references/`.
- `templates/design.md` Section 1 changed to decision documentation pattern
  (Context/Options/Decision/Rationale) for important design decisions.
- `templates/tasks.md` extracted the "suggested task order by project type" block into
  `references/task-sequencing.md`.

### Added

- `references/output-conventions.md`, `references/cross-model-review.md`,
  `references/spec-quality-checklist.md`, `references/steering-quality-checklist.md`,
  `references/ears-patterns.md`, `references/task-sequencing.md`,
  `references/troubleshooting.md`.
- Guidance for handling spec-reality divergence or tasks blocked by dependencies
  (`references/troubleshooting.md`), referenced from `templates/tasks.md` § Notes/Deviations.
- Edge case suggestions when writing acceptance criteria (`references/ears-patterns.md`).

### Removed

- No confirmed behavior was removed — all content "removed" from its original location was
  moved intact to new `references/` files (see `design.md` of the spec
  `aidlc-workflow-optimization` for detailed comparison).

## [2.0.0]

### Changed

- **BREAKING — `requirements.md` structure:** Document now focuses solely on requirements.
  - `1. Brief` (with sub-headings Objective / Related Users / Short Description / Constraints) → `1. Introduction` written as continuous prose: objective, layer scope, major constraints. No bullets, no sub-headings.
  - Added `2. Glossary` defining terms and COMPONENT NAMES used throughout the document (e.g., `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) so acceptance criteria can be written concisely without ambiguity. Terms already in `product.md` are not redefined.
  - `3. Scope` now only contains In-scope — everything not listed is considered out-of-scope.
  - `3. User Stories` → `4. Requirements`. Heading for each requirement changed from `### US-XXX: <name>` to `### Requirement N: <title>`; content order: `Rules` (only with upstream) → `User Story` → `Acceptance Criteria`.
  - Acceptance criteria changed from Gherkin `GIVEN/WHEN/THEN` in code blocks to **EARS** as numbered lists, not wrapped in code blocks. Template specifies 5 patterns: Ubiquitous, Event-driven, State-driven, Unwanted event, Optional feature.
- Traceability convention: dropped `US-XXX` and `BR-XXX`; `design.md` / `tasks.md` trace to `Requirement N` (or `Requirement N.M` when pointing to a specific criterion), `GBR-XXX`, or upstream ID (`SRS:FR-XX`, `SRS:BR-XXX`). Template `design.md` `1.2.0`, `tasks.md` `1.2.0`, `product.md` `1.0.1`.
- `**Rules:**` changed role: no longer declares feature-specific `BR-XXX`; only used to reference Business Rule / Functional Requirement / Validation from the parent document when an Upstream source exists. Content already fully specified in the source document is not rewritten into acceptance criteria. Without upstream, this line is omitted entirely.

### Removed

- `BR-XXX` for feature-specific rules — feature-specific rules are now expressed directly as acceptance criteria, eliminating the situation where Rules and Acceptance Criteria say the same thing.
- Sections `Out-of-scope`, `Data Requirements` (including Entities / Validation / Lifecycle), and `Traceability Matrix` from `requirements.md`. Field-level validation is now written directly in acceptance criteria; schema/data design belongs in `design.md`.

## [1.2.0]

### Added

- Quality Gate after coding: agent self-checks code against `references/code-checklist.md`, fixes until all checklist items pass before reporting completion, then activates skill `aidlc-checklist` to generate the review checklist.
- Upstream document reference mechanism (SRS from skill `aidlc-srs` / approved Basic Design) in `requirements.md` via `{SRC}:{ID} (ref)` syntax, avoiding rewriting already-reviewed content.

### Changed

- `design.md` / `tasks.md`: clearly separated 3 verification tiers without content overlap — Verify (each subtask), Checkpoint (each task group, confirming code is written/runnable), Final Verification Checklist (confirming real behavior of the entire feature). Error cases in Section 3/4 only reference Error Codes from Section 6 (single source of truth).
- Traceability convention changed from `FR-XXX` to `US-XXX` when linking `design.md` to requirements.
- Renamed frontmatter fields in templates and output files: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
