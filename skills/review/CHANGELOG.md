# Changelog

Notable changes to the `aidlc-review` skill. Format based on [Keep a Changelog](https://keepachangelog.com/), versioned with [Semantic Versioning](https://semver.org/).

## [11.0.0]

### Added

- **Checking code against documents** (`references/doc-check.md`): compares with the SRS, API contract, table design, DD and the `D-NN` of the change; the report has a Checked against line.
- **Answering in the chat** (`SKILL.md` § Output): when the code does not belong to any change, no file is created.

### Changed

- **BREAKING — Report location** (`report-flow.md`): `docs/changes/active/{change}/reviews/{scope}-{YYMMDD-HHmm}.md`.
- **BREAKING — No longer fixes issues in the report by itself** (`SKILL.md` step 5): fixing moves to `aidlc:develop`, and only a re-review confirms that they are resolved.
- **BREAKING — Reads TDD and playbook instead of steering**; config per `shared/docs-conventions.md` (whole skill).
- **`SKILL.md` only orchestrates now**: how to write the report moves to `report-flow.md`.
- **Impact scope analysis cut from 573 to about 30 lines** (`references/impact-analysis.md`): keeps the evidence rules and the table format; runs when enabled in the config or when the user asks.

## [10.0.1]

### Fixed

- **Duplicate `## Overview` heading** (`SKILL.md`): renamed the second heading to `## Report structure`.

## [10.0.0]

### Added

- **"Do not use when" section** (`SKILL.md` § Overview): reporting/fixing bugs belongs to `aidlc:develop`; questions asking to explain code are answered directly.
- **`re-review-flow.md`:** step R (Re-review) split out of `SKILL.md`.

### Changed

- **BREAKING — The report is stored in `{report_dir}`** (`SKILL.md` § Creating the report file, steps 0, 1, § Output writing rules): repo has `{specs_dir}/` → `{detail_dir}/reviews/` as before; repo not using AIDLC → ask the user where to save it (suggest `docs/reviews/`), do not create a spec/detail on your own.
- **The gate in `references/architecture-review-guide.md` §0 is for the reviewer only:** states explicitly that the AI does not use this gate to stop (when the AI generates the Architecture Review part, the dev has not done the Domain Review yet).
- **`references/domain-review-guide.md` points to `SKILL.md` § 5** instead of copying the group filtering rules and dynamic items.
- **Fewer generic questions** (`references/code-review-criteria.md` §5, §7, §8; `references/architecture-review-guide.md`): keep the "Where AI often goes wrong" lines and questions tied to steering/design; drop the OWASP list, version pinning, generic log levels.
- **Trigger keywords moved into `description` and made more specific** (`SKILL.md`, `hooks/session-context.md`): dropped "check code", "có lỗi gì không?", "fix xong rồi" because they overlap with bug-fix requests.

## [9.0.0]

### Changed

- **Links to code computed with `os.path.relpath`** (`SKILL.md` § Output writing rules): replaces manual segment counting.

### Removed

- **BREAKING — Converting old-version reports on re-review** (`SKILL.md` step R.1): dropped the heading renaming (version < 6.0) and the finding format conversion (version < 3.0).

## [8.0.0]

### Changed

- **BREAKING — Report name for a Quick Flow plan includes the plan name** (`SKILL.md` § Determine `{task}`): the plan file changed `plan.md` → `plan_{plan}.md` (skill `develop` 9.0.0), so `{task}` changes `plan` → `plan-{plan}` (e.g. `plan-export-csv-260920-1435.md`). Old `plan-YYMMDD-HHmm.md` reports are no longer found on re-review.

### Added

- **Cross-project documents** (`shared/conventions.md` § Determine `{detail}`, § Cross-project documents): code belonging to a document that a pointer file `ref_*.md` points to → the report goes in `reviews/` of the detail containing the main document (per the `ref` field; several documents → pick the one matching the code under review, unclear → ask the user), and spec documents are also read from that detail. Directories containing only pointer files are not chosen as the detail.

## [7.0.0]

### Changed

- **BREAKING — Report file name drops the `report-` prefix:** `{detail_dir}/reviews/report-{task}-YYMMDD-HHmm.md` → `{detail_dir}/reviews/{task}-YYMMDD-HHmm.md`. Old reports with the prefix are no longer found on re-review.

## [6.0.0]

### Changed

- **BREAKING — Rename the 3 report parts by what is reviewed, not by who does it** (in projects without MRs the dev does both parts 2 and 3): AI Review → **Code Review**, Dev Self-Review → **Domain Review**, Tech Review → **Architecture Review**. File renames: `references/ai-review-criteria.md` → `code-review-criteria.md`, `dev-review-guide.md` → `domain-review-guide.md`, `tech-review-guide.md` → `architecture-review-guide.md`. Re-reviewing an old report: rename the headings to the new names.
- **Architecture Review uses checkboxes** like Code Review and Domain Review: `- [ ] #{n}: {question}` + **Action**, numbering continues. The reviewer (tech lead or dev) ticks `[x]` instead of only commenting on the MR.
- **Architecture Review is not tied to the tech lead / MR:** the description, reader table, guide and Gate line are written for "the reviewer" — the tech lead on the MR, or the dev when the project does not use MRs.
- **Domain Review is not tied to MRs:** the completion condition is "before creating the MR or merging" instead of "to create the MR".

## [5.4.0]

### Changed

- **Step 3.4 — Verify and calibrate:** every finding must pass 3 questions (Evidence, Real risk, Worth the reader's time); failing → drop, lower the severity, or move to Dev Self-Review / Tech Review. Reduces unimportant or mis-rated findings.
- **Step 3.5:** severity is assigned by the real consequence; at most 5 ⚠️ findings (Consider + Nit + FYI).

### Fixed

- **Re-review raising finding severity:** existing findings keep their severity, changed only with new evidence and the reason recorded in History; ⚠️ findings the dev declined with a reasonable justification → count as passed, not re-raised; new findings must pass the 3 questions in step 3.4.

## [5.3.0]

### Changed

- **Light review on user request:** the user specifies Light review → run Light review, do not check the light change criteria. Previously the skill relied only on the criteria, so it could switch to Full review on its own and still generate Dev Self-Review / Tech Review.

### Fixed

- **Re-review of a Light report:** step 0 no longer treats Light review placeholders as "still has a placeholder"; step R.5 keeps the flow per the **Flow** line in the report and does not generate Dev Self-Review / Tech Review for a Light report.

## [5.2.1]

### Changed

- **Test files/code are not counted** when choosing Light review (`shared/light-change.md`) and in the > ~1000-line diff threshold for proposing to split the change.

## [5.2.0]

### Added

- **`references/writing-principles.md` § 2:** a table of readers for each report part (AI Review, Dev Self-Review, Tech Review): whose viewpoint, who reads it, what for, what they already know.

## [5.1.0]

### Changed

- **Read steering per project:** `overview.md` + the steering of `{project}` (`shared/conventions.md` § Read steering) instead of all of `{steering_dir}/`. Detail name changed `{platform}[_{subspec}]` → `{project}[_{subspec}]`.

## [5.0.0]

### Changed

- **BREAKING — Report location:** `{detail_dir}/review/` → `{detail_dir}/reviews/` (default `docs/specs/{spec}/details/{detail}/reviews/`). Old reports in `review/` must be moved to `reviews/` for re-review to find them.

## [4.1.0]

### Added

- **Step 1.7 — Expected load:** determine the load level (one person running a script, or many users/processes) from steering/README/deploy config, and record it in the **Assumed load** line of the report header. Performance/concurrency findings are judged against this load level.
- **Step 3.3 — Grep callers:** a change that alters a function's signature, return value or behavior → grep every caller, including those outside the scope; fixing one caller while the shared function is still wrong → finding.
- **`Not checked` line** in the report: something important that could not be checked (code outside the workspace, missing environment…). Updated on re-review, mentioned in the results announcement.
- **`ai-review-criteria.md`:** §3 adds questions about the standard library/platform and functions doing several things; §6 adds check-then-write races, work repeated on every process, per-process state / memory that only grows, and the rule for severity based on the assumed load.

### Changed

- **Step 3.4 — A ❌ finding must have a concrete scenario** (which input/state → which wrong result). A question without enough evidence is not recorded as a finding but moved to a dynamic Dev Self-Review item or to Tech Review. `writing-principles.md` §5 updated accordingly.

## [4.0.2]

### Changed

- **Renamed the shared file `shared/config.md` → `shared/conventions.md`** (the file contains config, spec directory structure and perspective rules, not only config). Content unchanged.

## [4.0.1]

### Fixed

- **Step 0 — Determine mode:** determine `{spec}`, `{detail}`, `{task}` (steps 1.2–1.3) before looking for the report. Previously step 0 looked for `{detail_dir}/review/report-{task}-*.md` before these two variables were set → it could miss the old report and create a new report instead of re-reviewing. Step 1 reuses the determined values.

## [4.0.0]

Workflow revised per `audits/aidlc-review-skill-discussion.md` section 9.

### Added

- **§ Process:** a single navigation section (steps 0–7 + R); detailed sections numbered by step.
- **Step 0 — Determine mode:** find the latest report with the same `{task}`; ❌ still unresolved or the Dev/Tech part still has a placeholder, and the user asks for a re-review → Re-review.
- **Config `review_impact_analysis`** (default `false`): enables/disables impact scope analysis, the "Impact scope" table and the dev confirmation item.
- **`Commit` line** in the report header — re-review reads the diff from this commit to HEAD.
- **Change size check:** diff > ~1000 lines → ⚠️ Consider finding proposing a split.
- **Convert old report format** (< 3.0) to the new format on re-review, keeping Action/History/status/sequence number.

### Changed

- **BREAKING — Renamed Peer Review → Tech Review:** report part, SKILL.md section, `references/peer-review-guide.md` → `references/tech-review-guide.md`. Dropped the "Step 1/2/3" naming; use the part names AI Review / Dev Self-Review / Tech Review.
- **AI fix branch:** fix → ask before deleting code no longer used → re-run test/lint → update each finding (Action, History `AI fix`, resolve) → if ❌ remains, ask again.
- **Dev self-fix branch:** once re-review clears all ❌, generate the Dev Self-Review / Tech Review parts that still have placeholders.
- **Light review:** still goes through the ❌ finding handling step, only skips generating the two later parts.
- **Re-review:** checks unresolved ❌ findings, ⚠️ findings that already have an Action, and new code in the diff; updates Commit/Verification/summary.
- **Design drift:** moved from a separate item in re-review to a code inspection question in §1 (`ai-review-criteria.md`) — checked on the first review too; deviation → ❌ Required.
- **Results announcement:** once at the end of the run; recommend re-review in a new session when the AI has fixed a ❌ Critical finding.
- **Merged "Before you start" and the "Understand intent" step** into step 1. Placeholders are defined only in § Creating the report file; the template points there.

## [3.0.0]

Adjusted the investigation and phrasing approach, with reference to `agent-skills:code-review-and-quality`. The workflow (fix branches, re-review) is unchanged — see `audits/aidlc-review-skill-discussion.md`.

### Changed

- **BREAKING — Report format:**
  - Severity ❌ Fail / ⚠️ Warning / N/A → ❌ **Critical**, ❌ **Required** (fix before merge); ⚠️ **Consider**, ⚠️ **Nit**, ⚠️ **FYI** (optional).
  - 5-field finding (Current state / Issue–Risk / Location / Suggestion / Action) → a title stating the issue + one link + 1–3 explanation sentences + **Fix** + **Action**.
  - Removed the per-criterion count table; the summary line counts findings by severity.
  - Added the **Verification** line (test/lint results).
  - Header drops the file list, replaced by one Scope line; added the **Flow** line.
- **AI Review — investigation sequence:** understand intent → read tests and run test/lint → analyze impact scope → inspect code by perspective → verify each finding against callers/guards/tests → classify and sort (important first) → write report. Pre-existing bugs are tagged `[pre-existing]`. Having no findings is a valid result.
- **Links to code:** short display text (`file.ext:line`, `Class.method`), URL relative from the report; each finding links only where the issue originates. Dropped the rule requiring the full path in the text.
- **`references/ai-review-criteria.md`:** checklist of ~30 coded criteria (`CONV-01`…) → suggested questions across 8 perspectives, each with "Where AI often goes wrong". Added the Performance perspective. Format/style is recorded as ⚠️ Nit only when the repo has no linter.
- **`references/writing-principles.md`:** 533 → ~80 lines. Removed duplicated parts (finding structure, title/summary, self-check) and the format parts already in `SKILL.md`; added a list of concrete restructuring approaches for fix suggestions; examples rewritten in the new format.
- **`references/impact-analysis-strategy.md`:** the `Refer` column uses short link text per the common link rule.
- **Dev Self-Review:** compact format — item to confirm + one paragraph of observation/risk/how to verify + Action.
- **Re-review:** updated for the new finding format (resolve → `[x]` and icon ✅).

## [2.1.0]

### Changed

- **Light review criteria:** replaced the criteria list and judgment principles with a reference to `shared/light-change.md` (shared with the `workflow` skill). Criteria content unchanged.

## [2.0.0]

### Changed

- **BREAKING — Moved into the `aidlc` plugin:** skill renamed `aidlc-review` → `review`, located at `source/plugins/aidlc/skills/review/`, invoked with `/aidlc:review`.
- **BREAKING — Report location:** `{reviews_dir}/{scope-name}/review-report-YYMMDD-HHmm.md` → `{detail_dir}/review/report-{task}-YYMMDD-HHmm.md` (default `docs/specs/{spec}/details/{detail}/review/`). The report is always tied to a spec and a detail; if no matching spec exists, create a new one.
- **BREAKING — Report naming:** dropped `scope-name` (taken from the spec / PR / branch name), replaced with `{task}`: feature name, `full`, `plan`, `cr-{cr}` or `fixbug-{bug}`.
- **Reading config:** uses the shared file `../../shared/config.md` instead of the skill's own `aidlc.config.yml` reading section. Flat config keys: `specs_dir`, `steering_dir`, `perspective_dir` (dropped the `aidlc-` prefix and per-skill sections).
- **Default values:** `steering_dir` changed from `context/steering` → `docs/steering`.
- **Markdown links in the report:** prefix out to the project root computed from `{specs_dir}/{spec}/details/{detail}/review` (6 levels with the defaults); ID links point relatively to `../requirements.md` or `../../../SRS.md`.
- **Review inputs:** also reads `{spec_dir}/SRS.md`, `{spec_dir}/BD.md` in addition to the detail's `requirements.md`, `design.md`; gets the file list from `tasks.md` / `plan.md` / `cr_*.md` / `fixbug_*.md`.
- **`templates/review-report.md`:** title changed to `Review Report — {spec} / {detail} — {task}`.

### Added

- **Perspective:** step 6 in "Before you start" — read `{perspective_dir}/review.md` (if any) before AI Review; the checklist in the perspective supplements the AI Review checklist.

### Removed

- **Key `reviews_dir`** — the report always lives in the spec's detail directory.

## [1.5.0]

### Changed

- **❌/⚠️ entry format** — removed criterion IDs (`[CORR-03 (edge cases)]`) from the header, replaced with sequence numbers `#{n}`. Entries are now a checkbox list `- [ ] #{n} {❌/⚠️}: {Criterion name}` instead of `####` headings.
- **Entry fields** — renamed `Issue` → `Current state` (fact only), `Consequence` → `Issue / Risk` (inference only), `Fix suggestion` → `Suggestion`; added two new fields `Feedback` and `Action` for the dev/agent to fill in when fixing.
- **Location field** — must use the full path from the project root as a markdown link with a line number (e.g. `[src/file.go:42](src/file.go#L42)`).
- **Dev Self-Review format** — checklist items use `- [ ] #{n}: {criterion}` instead of `- [ ] [DEV-A01] ...`.
- **Re-review flow** — update entries by ticking `[x]` and recording the result in Feedback/Action; removed the `Re-review history` field.
- **Output writing rules** — updated the ID citation examples (kept BR-xxx, removed SCOPE-01/DEV-A03); updated the entry structure description.

## [1.3.0]

### Added

- **"Output writing rules" section** — rules for voice, citing IDs with a description, and a 3-field separated entry structure (Issue / Consequence / Fix suggestion).

### Changed

- **Instruction to hide passing groups** — changed from "no need to record" (soft) to "DO NOT print any group or criterion with a ✅ Pass result" (hard) so the AI does not output redundant content.
- **❌/⚠️ entry format** — split `Note` into two separate fields: `Consequence` and `Fix suggestion`, preventing the AI from packing issue + consequence + fix into a single sentence.
- **Template review-report.md** — updated the entry template to match the new entry format.

## [1.2.0]

### Changed

- **Light review — Step 2 & 3 in the report** — when running a Light review, the Step 2 and Step 3 sections in the report file are now replaced with a note clearly explaining why they were skipped instead of being left empty, so members do not mistake it for the AI forgetting to fill them in.
- **Template review-report.md** — added placeholder instructions for the Light review case to both Step 2 and Step 3.

### Fixed

- **Missing "Review flow classification" section** in all dict platforms (claude/cursor/codex/kiro) — fully backfilled in this sync.

## [1.1.0]

### Added

- **Light review flow** — review flow classification table: Full review (Step 1 → 2 → 3) vs Light review (Step 1 only). Includes criteria for the nature of the change and the impact scope.
- **`aidlc-review-trigger.md` rule** — always-on rule that suggests using `aidlc-review` after any meaningful code change, independent of any workflow.
- **Re-review flow** — guidance for re-reviewing after a fix: only re-check ❌ Fail criteria, update the original report file, detect design drift.
- **Impact analysis strategy** — extracted into `references/impact-analysis-strategy.md`, using `git diff` + `grep` to trace instead of scanning the whole source.
