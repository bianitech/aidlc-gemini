# Changelog

Records notable changes to the `aidlc-testcase` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning per [Semantic Versioning](https://semver.org/).

## [9.0.0]

### Added

- **Test plan** (`plan-flow.md`, `templates/testing/test-plan.md`): `docs/testing/test-plan.md` shared by the whole project, covering test levels, environments, data, entry and exit criteria, bug management.
- **Cross-feature test suites** (`suite-flow.md`): `docs/testing/suites/{integration,contract,e2e,performance}/`.
- **Test cases for a change** (`case-flow.md`): written as soon as `scope.md` is approved, citing `CR-018#D-02`; switched to the IDs in the SRS when the change is closed.
- **Not Covered section** (`templates/features/_feature/testcases/_name.md`): requirements not checked in this file, with the reason.

### Changed

- **BREAKING — Location of test case files** (whole skill): `docs/features/{feature}/testcases/{name}.md` replaces `docs/specs/{spec}/testcases/`; IDs `TC-{FEATURE}-{NNN}` are numbered continuously across the whole feature.
- **BREAKING — Frontmatter and config follow `shared/docs-conventions.md`** (whole skill): `traces` replaces `based-on`; project templates are in `.aidlc/templates/`, the perspective is in `.aidlc/perspectives/testcase.md`.
- **BREAKING — How to call the validation script** (`scripts/validate_testcase.py`): pass the feature directory, the script compares with `srs.md` by itself and combines all files in `testcases/`; dropped `--source`. Also checks `ERR` and IDs that are not in the SRS.
- **Validation no longer needs `openpyxl`** (`scripts/testcase_parser.py`): markdown reading split out of the Excel export script, shared by the two export scripts.
- **Four reference files merged into one** (`references/case-guidelines.md`): how to write, priority, removing duplicates.

### Removed

- **`README.md`, `references/quality-gate.md`**: the content still in use is in § Acceptance criteria of each flow file.

## [8.0.1]

### Changed

- **Open Question codes unified as `OQ-NN`** (`templates/test.md`): replaces `[OQ-XXX]`.

## [8.0.0]

### Added

- **"Do not use when" note** (`SKILL.md` § Overview): writing unit/integration/e2e tests in code does not belong to this skill.
- **`--ids` argument and a table for choosing coverage arguments by the scope of `{name}`** (`scripts/validate_testcase.py`, `SKILL.md` step 6): a test case file of one detail only passes the detail's `requirements.md` (+ base-on IDs in the scope slice), avoiding reports of missing FRs from other details.
- **Coverage checked by script** (`scripts/validate_testcase.py --source`, `SKILL.md` step 6): reads requirement IDs from the SRS/`requirements.md`, reports requirements without an active TC that are not in Open Questions; prints a Coverage line. New tests in `scripts/test_validate_testcase.py`.
- **`update-flow.md`, `export-flow.md`:** Update mode (step U) and Excel export (step 7) split out of `SKILL.md`, only read when running that branch.
- **Ask before overwriting an xlsx file of the same version** (`export-flow.md`), installing `openpyxl`, editing a test case file in place (`shared/conventions.md` § Actions requiring confirmation).

### Changed

- **BREAKING — Coverage criterion** (`SKILL.md` § Requirement ID, `references/quality-gate.md` A): dropped "≥ 95%" (uncheckable since uncovered requirements go into Open Questions); replaced by every requirement outside Open Questions having ≥ 1 TC.
- **BREAKING — Frontmatter/versioning uses the shared `shared/output-conventions.md`:** dropped the skill's own `references/output-conventions.md`.
- **`references/writing-principles.md` only keeps the skill's own conventions** (the reader is the tester, field conventions, annotating foreign-language text); dropped standard QA practice for writing step/title/expected result, dropped the repeated "Independent of implementation" part and presentation order (already in `SKILL.md`).
- **`references/quality-gate.md` points to the source instead of copying it** (TC order, 3 dedup overlap zones); dropped the generic items of section C.
- **Merged § Interaction Control into § Gap Policy** (`SKILL.md`).
- **Trigger keywords moved into `description`** (`SKILL.md`): dropped standalone "viết test", "tạo test cho X", "QA" so requests to write unit tests are not picked up by mistake.

### Removed

- **BREAKING — `references/output-conventions.md`:** replaced by `shared/output-conventions.md`.
- **Description of the export scripts' internals** (`SKILL.md` steps 7.3–7.4: sheets, dropdown, priority colors).
- **Regression Test Mapping table** (`references/test-priority.md`): no step used it.

## [7.0.0]

### Added

- **`scripts/validate_testcase.py`** (`SKILL.md` step 6, `references/quality-gate.md`): checks the test case file with the same parser as `export_xls.py` — wrongly formatted TCs (that the export would lose), duplicate IDs, invalid Test Type/Status, missing Requirement, Test Data still containing placeholders, number of Steps ≠ Expected Results, Categories with only 1 case; prints the TC count per priority and the next ID of each module. Comes with `scripts/test_validate_testcase.py`.

### Changed

- **BREAKING — Step 2 only locks the output structure** (`SKILL.md`): keeps the 8-group order and the granularity rules (1 case / element × state, 1 case / invalid class, boundaries min-1/max+1 vs min/max); drops the sequential EP→BVA→ST→EG process and the method roles table.
- **BREAKING — No longer enforces a priority distribution ratio** (`SKILL.md` step 3, U.3, `references/test-priority.md`, `references/quality-gate.md`, `templates/test.md`, `README.md`): priority is assigned by actual risk, not adjusted to match P0 10–15%…
- **Deduplication** (`SKILL.md` step 4): per `deduplication-rules.md`; the 3 overlap areas are now only hints, dropped "do not scan everything".
- **Writing rules** (`SKILL.md` § Test Case Contract): points to `references/writing-principles.md`, no longer repeats it.

### Fixed

- **Excel export swallowed the next TC when `Notes` was empty** (`scripts/export_xls.py`, `scripts/export_xls_with_template.py`): the regex required Notes to have content, so a TC with an empty `- **Notes:**` was merged with the following TC. Empty Notes now parse correctly.

### Removed

- **BREAKING — Generic case suggestion files** (`references/test-design-methods.md`, `boundary-cases.md`, `invalid-cases.md`, `abnormal-cases.md`, `navigation-cases.md`, `permission-cases.md`, `performance-cases.md`, `security-cases.md`, `impact-cases.md`): common QA knowledge.

## [6.0.1]

### Removed

- **Dropped handling of `ref_*.md` pointer files** (`SKILL.md`): `develop` 10.0.0 no longer has pointer files.

## [6.0.0]

### Changed

- **BREAKING — Read the Quick Flow plan file by its new name** (`SKILL.md`, `README.md`): `plan.md` → `plan_{plan}.md` (skill `develop` 9.0.0). Old `plan.md` files are no longer read.

### Added

- **Cross-project documents** (`SKILL.md` step 1, `shared/conventions.md` § Cross-project documents): a detail with only a pointer file `ref_*.md` → read `requirements.md` in the main document's detail (per the `ref` field).

## [5.3.0]

### Added

- **`references/writing-principles.md` § 0:** added the writing viewpoint (a QA designer acting as an end user), what the tester uses the test case for, and secondary readers.

## [5.2.1]

### Changed

- **Renamed the shared file `shared/config.md` → `shared/conventions.md`** (the file holds config, the spec directory structure and the perspective rules, not just config). Content unchanged.

## [5.2.0]

### Changed

- **Step 1.1 — delta-style `requirements.md`:** a requirement marked `Differs {ID}` wins over the base-on document for that detail (not treated as a conflict); base-on is not SRS/BD → also read the base-on part within the scope slice. Follows skill `develop` 5.0.0.
- **Renamed skill reference `workflow` → `develop`.**

## [5.1.1]

### Fixed

- **Step 1.1 — reading requirements:** clarified that "in priority order" means reading every available source, with the earlier source winning on conflict and the conflict recorded in Open Questions. Previously it could be read as "only read the first source found".

## [5.1.0]

### Added

- **§ Workflow — Process block** at the top of Workflow, same shape as skill `review`: steps 0 → 8 and step U, with stop points stated explicitly.
- **Step 0 — Determine mode:** table choosing Create new / Update / Excel export only (previously scattered across § Scope, Prepare step 1 and Excel Export). Excel export only → do not re-read requirements, do not regenerate test cases.
- **Step 1.2 — Testing a just-fixed bug / CR / plan:** read `{detail_dir}/fixbug_*.md`, `cr_*.md`, `plan.md`; take the expected behavior (not from code); generate regression TCs + impact scope TCs. Previously the description triggered for this case but the Workflow had no corresponding input source.
- **Step 8 — Report results:** merged the reports of Create new and Update modes.

### Changed

- **Numbering:** Prepare → step 1; Phase 1–4 → steps 2–5; groups 1–8 → 2.1–2.8; "Step" within Logic → a/b/c/d; Output → step 6; Excel Export → step 7; Update → step U (U.5 points back to steps 5–8 instead of reporting on its own).
- **Section order:** § Workflow placed right after Core Principles / 4 design methods; Test Case Contract, Traceability, Metadata Header, Output Structure gathered under § Reference rules.
- **references/*.md, README:** fixed old "Phase 4.x" references (no longer matching) to the new step numbers.

## [5.0.0]

### Added

- **§ Update existing test cases** (within Workflow) — flow for updating an existing test case file: read the current copy → compare requirements → only generate/modify/mark-removed the affected TCs → keep old TC IDs, continue numbering for new TCs → increment version per `references/output-conventions.md`. Keep execution fields of unchanged TCs; reset modified TCs to `Not Run`; removed TCs are marked `[REMOVED]` + `Status: Skipped` instead of deleted; record `Added/Updated/Removed in v{version}` in Notes. File not in git → ask the user before overwriting.

### Changed

- **BREAKING — Output path:** `{spec_dir}/testcases/{name}-{version}.md` → `{spec_dir}/testcases/{name}.md`, edited in place when updating (version recorded only in frontmatter). Prevents the AI/readers from opening an outdated copy by mistake. The Excel file keeps the name `{name}-{version}.xlsx` since it is a snapshot sent to testers.
- **Legacy-style files `{name}-{version}.md`:** pick the latest copy by semver (compare each numeric part, not strings), rename it to `{name}.md`; remaining old copies are deleted only when the user confirms.
- **README, `docs/excel-template-guide.md`, docstrings of the 2 export scripts, plugin `README.md`, rule `aidlc-testcase-trigger`:** updated the markdown file path.
- **Prepare step 1:** test case file already exists → switch to the update flow, unless the user asks to "recreate from scratch".
- **Output step 3:** adding test cases after the user answers Open Questions goes through the update flow.

## [4.0.0]

### Changed

- **BREAKING — Moved into plugin `aidlc`:** skill renamed `aidlc-testcase` → `testcase`, located at `source/plugins/aidlc/skills/testcase/`, invoked via `/aidlc:testcase`.
- **BREAKING — Output path:** `docs/test/cases/{spec}/{spec}-{version}.md` → `{spec_dir}/testcases/{name}-{version}.md` (default `docs/specs/{spec}/testcases/`). Test cases are always tied to a spec; if no suitable spec exists, create a new one.
- **File name:** `{name}` decided by the tester/agent based on the request — whole spec (default `{spec}`), per detail, or per business group.
- **BREAKING — Perspective:** `{test_dir}/perspective.md` → `{perspective_dir}/testcase.md` (default `docs/perspectives/testcase.md`); read right before Phase 1, applied per `shared/config.md` § Perspective.
- **Requirement reading order:** `{spec_dir}/SRS.md` → `{spec_dir}/BD.md` → `{spec_dir}/details/{detail}/requirements.md` → direct input from the user.
- **Read config:** uses the shared file `../../shared/config.md`. Flat config keys: `specs_dir`, `template_dir`, `perspective_dir`.
- **BREAKING — Template:** `{test_dir}/template.xlsx` → `{template_dir}/testcase.xlsx` (default `docs/templates/`). Added `{template_dir}/testcase.md` (optional) to override the test case file structure.
- **`README.md`, `docs/excel-template-guide.md`, docstrings of the 2 export scripts:** updated example paths to the new structure; fixed the wrong perspective path in README.

### Removed

- **Keys `cases_dir`, `workflow.specs_dir`, `spec.specs_dir`** — replaced by the shared `specs_dir`.

## [3.1.0]

### Removed

- **Step activating `aidlc-checklist`** — removed step 4 that auto-generated `checklists/{spec}/test-{YYMMDD}.md` after test case completion (skill `aidlc-checklist` has been removed from the toolset).

## [3.0.0]

### Added

- **`Platform` field** (optional) — appears before `Category` in the test case contract; omit if the spec has no multi-platform requirement.
- **Group header row in Excel** — each test group (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) gets its own header row inserted into the test case table, background `#95B3D7`, black text, name in UPPERCASE.
- **Blank row between sub-sections** in `{conventions}` when exporting Excel via template (Priority, Status, Design Method no longer stuck together).
- **`## Open Questions` section** — generated only when there are unconfirmed gaps; no test cases generated for requirements still in Open Questions.
- **`### Preparation`** — structured requirement-reading step before generating test cases: determine spec, read requirements in priority order, read `perspective.md`, review mockups, apply Gap Policy.
- **2-tier Gap Policy** — small/isolated gap → continue + record in Open Questions; large/widespread gap → stop + ask the user.

### Changed

- **SKILL.md** completely rewritten (3.0.0): 4-phase workflow, 8 clearly numbered groups (Navigation=1 … Impact=8), `## Conventions & Terminology` section placed before `## Test Coverage Strategy`.
- **Output path** changed to `docs/test/cases/{spec}/{spec}-{version}.md`; version per semver; old files not auto-deleted.
- **`coverage_areas`** in both scripts updated to exactly the 8 new groups: `Navigation`, `Permission`, `UI`, `State / Flow`, `Logic`, `Performance`, `Security`, `Impact`.
- **`SECTION_SHORTCODES`** reduced to the 4 sections actually generated: `{requirement_summary}`, `{open_questions}`, `{coverage_strategy}`, `{conventions}`.
- **Priority styling** in Excel: dropped cell background color, switched to text color — P0 dark red, P1 orange, P2 blue, P3 gray.
- **Hide extra columns** in `export_xls.py`: the Testcases sheet shows exactly the 17 field columns, hiding the remaining empty columns.

### Renamed

- `scripts/generate_excel.py` → `scripts/export_xls.py`
- `scripts/generate_excel_from_template.py` → `scripts/export_xls_with_template.py`

## [1.5.0]

### Added

- **Phase 6 step 5** — After outputting the markdown test case file, automatically activate the
  `aidlc-checklist` skill to generate `checklists/{spec_name}/test-{YYMMDD}.md` for developer/tester review.

## [1.4.0]

### Changed

- **Description** — Expanded trigger keywords (write test case, create test, generate test scenario,
  feature testing, QA, test plan, export Excel) and made it more "pushy" to reduce undertriggering.
  Added short example phrases users commonly say.
- **Deduplication section** (inline SKILL.md) — Shortened to a 5-line summary, removed content
  duplicated in `references/deduplication-rules.md`. Detailed content and examples remain
  in the reference file.
- **Output Versioning section** — Shortened to 2 lines, removed the duplicate table; semver rules still complete.

## [1.3.0]

### Added

- New Requirement ID format for when the user provides a high-level requirement (no document, no fixed code): the AI decomposes it into sub-requirements itself, using the format `[High-level] > "Feature" > "Sub-requirement"`, stating clearly in `Assumptions` that these are AI-decomposed sub-requirements.
- Granularity principle for Category: a category must group ≥2 test cases; do not repeat title content; 2 levels by default, only use level 3 when a level-2 group has >10 cases.

### Changed

- Guidance for assigning Category when a test case involves multiple components (cross-category): assign by **primary purpose (action under test)** instead of by individual inputs.
- Category ordering in output: child category placed right after the parent category.

## [1.2.0]

### Added

- `Category` field (multi-level test case classification, separated by `>`) for each test case, with assignment, ordering and grouped display rules in the output.
- Support for generating Excel from a custom template via `scripts/export_xls_with_template.py`, with a template creation guide at `docs/excel-template-guide.md`.
- Automatic background color for the Priority column (P0–P3) in the exported Excel file.

### Changed

- Renamed the required section `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Renamed frontmatter fields in the template and output file: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
