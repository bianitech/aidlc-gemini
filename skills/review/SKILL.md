---
name: review
version: 8.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Reviews code and generates a 3-part report (Code Review, Domain Review, Architecture Review); use when the user asks for a review or implies one before merging.
---

# aidlc:review

## When to use

The report contains: (1) Code Review — the AI reads tests, runs test/lint, inspects code from each perspective, reports only verified findings, classifies them as Critical/Required/Consider/Nit/FYI, and can analyze the impact scope (enabled via config); (2) Domain Review — a checklist for the dev to verify points AI often misses or gets wrong; (3) Architecture Review — a checklist of system-level questions for the reviewer (the tech lead on the merge request, or the dev when the project does not use MRs). Supports re-review after fixes (updates the same report, keeps history). Works with any codebase — does not require the AIDLC process. Output is a `{task}-YYMMDD-HHmm.md` file in `{detail_dir}/reviews/`.

Use when the user mentions: "review code", "quality gate", "kiểm tra code", "báo cáo review", "aidlc review", "code review", "verify output", "gen review report", "review PR", "review feature", "review lại", "fix xong rồi" — even when phrased briefly like "review đi", "check code", "kiểm tra đi", "cho tôi xem kết quả review"; or when a review is implied: "code này có ổn không?", "có lỗi gì không?", "nhìn qua code này giúp tôi", "chuẩn bị merge/ship/push".

## Path variables

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{steering_dir}`, `{spec_dir}`, `{detail_dir}`, `{perspective_dir}` and `{review_impact_analysis}`. The report always lives in `{detail_dir}/reviews/`.

---

## Overview

The report has 3 parts. The AI generates all 3 parts in a single run; humans handle them afterwards:

| Report part | AI does | Humans do |
|-------------|---------|-----------|
| **Code Review** | Reviews code, records findings | Dev/agent fixes ❌ findings, records **Action** |
| **Domain Review** | Generates a checklist of points only a human can confirm | Dev ticks `[x]` and records **Action** — required before creating the MR or merging |
| **Architecture Review** | Generates a checklist of 2–4 system-level questions | The reviewer (tech lead on the MR, or the dev when the project does not use MRs) ticks `[x]` and records **Action** |

Any code can be reviewed, but the report is always tied to a spec and a detail (find a matching spec; if none exists, create one — see `shared/conventions.md`).

---

## Process

Each step below has a detailed section with the same number.

```
0. Determine mode → New review (step 1) or Re-review (step R)
1. Gather context and understand intent
2. Choose Full / Light review
3. Code Review → create report
4. Handle ❌ findings            (also applies to Light review)
   - Dev fixes themselves → step 7 → STOP
   - AI fixes / no ❌ → step 5
5. Light → step 7 · Full → generate the Domain Review part
6. Generate the Architecture Review part
7. Announce results              (once, at the end of the run)

R. Re-review → update report → ❌ remaining: step 4 · no ❌ left: step 5
```

---

## 0. Determine mode

Determine `{spec}`, `{detail}` (step 1.2) and `{task}` (step 1.3) first, then find the latest `{detail_dir}/reviews/{task}-*.md` by the timestamp in the file name.

- The user reports a fix / asks for a re-review, **and** that report still has ❌ findings not `[x]` or the Domain Review / Architecture Review part still has a placeholder (Light review placeholders do not count) → **Re-review** (step R).
- Otherwise → **New review** (step 1).

---

## 1. Gather context and understand intent

Ask the user one short question if information that cannot be determined on your own is missing. Items already determined in step 0 (spec, detail, `{task}`) → reuse them, do not determine them again.

1. **Review scope:** the file/module/PR/feature to review. If the detail has a matching `tasks.md` / `plan_*.md` / `cr_*.md` / `fixbug_*.md` → read it to get the file list. Record the current HEAD commit (the **Commit** line in the report — used when re-reviewing).
2. **Spec and detail** (decide where the report is stored): per `shared/conventions.md` § Determine `{spec}` / § Determine `{detail}`.
3. **`{task}`:** per § Creating the report file.
4. **Steering** (if any): read per `shared/conventions.md` § Read steering (`overview.md` + the steering of `{project}`) to learn conventions, architecture, test/lint commands. None → apply the tech stack's best practices.
5. **Spec documents** (if any): `{detail_dir}/requirements.md`, `{detail_dir}/design.md`, `{spec_dir}/SRS.md`, `{spec_dir}/BD.md`.
6. **Perspective** (if any): `{perspective_dir}/review.md` — what the project prioritizes checking, severity levels, common mistakes. Apply per `shared/conventions.md` § Perspective; the checklist in the perspective supplements the questions in the "Inspect code" step.
7. **Expected load:** from steering `tech.md`, README, deploy config (replica count, cron, serverless…) — one person running a script, or many users/processes running concurrently. Not found → assume based on the type of code. Record it in the **Assumed load** line; performance/concurrency findings are judged against this load level.
8. **Understand intent:** from the sources above plus the PR description and commit messages — what the change aims to do, which spec/task it follows, what the expected behavior is.

---

## 2. Choose Full / Light review

| Flow | When | Report parts |
|------|------|--------------|
| **Full review** | Otherwise | Code Review + Domain Review + Architecture Review |
| **Light review** | The user asks for Light review, or it is a light change | Code Review only; the other two parts get the Light review placeholder |

The user has specified the flow → follow it, do not check the criteria. Not specified → check the **light change criteria**, not met → Full review:

Read `../../shared/light-change.md` (relative to this skill's directory).

---

## 3. Code Review

> **Goal:** the AI reviews the code itself before the dev spends time reading it. Report only verified issues; important issues come first. Having no findings is a valid result — do not create findings just to fill the report.

1. **Read tests and run verification** — are there tests for the change; do the tests check behavior or implementation details; are edge cases covered; if the code were changed incorrectly, would the tests catch it. If the repo has test/lint commands (per steering `tech.md`, `package.json`, `Makefile`…) → run them and record the results in the **Verification** line. Cannot run them (missing environment, too slow) → record the reason.
2. **Analyze the impact scope** — only when `{review_impact_analysis}` = `true`: follow `references/impact-analysis-strategy.md` and fill in the "Impact scope" table. `false` → skip this step and remove the table from the report.
3. **Inspect code** — read each file in scope, using the per-perspective questions in `references/code-review-criteria.md`. Add context-specific questions when needed (e.g. idempotency for payments, rate limiting for a public API, RBAC for authorization). Meaningful diff (excluding test files/code) > ~1000 lines → add a ⚠️ Consider finding proposing to split the change.
   A change that alters a function's signature, return value or behavior → grep every caller, including those outside the scope. Fixing one caller while the shared function is still wrong → record a finding.
4. **Verify and calibrate each finding** — every finding must pass all 3 questions; failing any question → handle per the right column:

   | Question | Fails |
   |----------|-------|
   | **Evidence:** can you point to the code line and a concrete scenario (which input/state → which wrong result)? Do related callers, guards and tests fail to prevent the issue? | Drop the finding. High risk but not enough evidence → turn it into a dynamic item in Domain Review (step 5) or a Architecture Review suggestion (step 6) |
   | **Real risk:** under the **Assumed load** and actual usage, does the issue happen; if not fixed, what is the consequence? | Only happens in theory → lower the severity or drop |
   | **Worth the reader's time:** would a senior on the team want to read and act on this item? | Drop |

   A bug that already existed and was not caused by this change → keep it but tag it `[pre-existing]`.
   Something important that cannot be checked (code outside the workspace, missing environment, missing access) → record it in the **Not checked** line.
5. **Classify and sort** — assign a severity per the table below, based on the consequence from the **Real risk** question. At most **5 ⚠️ findings** (Consider + Nit + FYI); over that → keep the most valuable ones, drop the rest. Order: ❌ Critical → ❌ Required → ⚠️ Consider → ⚠️ Nit → ⚠️ FYI; within the same level, correctness/security first, then structure, then the rest. Number them `#1`, `#2`… in this order.
6. **Create the report** — per § Creating the report file: header + the Code Review part (findings per § Finding format); the Domain Review and Architecture Review parts get the "Not done yet" placeholder (or the Light review placeholder).

**Severity:**

| Label | When | What the dev must do |
|-------|------|----------------------|
| ❌ **Critical** | Security vulnerability, data loss/corruption, broken functionality | Fix before merge — blocks merge |
| ❌ **Required** | Wrong logic, missing error path, deviation from spec/design, violation of an established convention | Fix before merge |
| ⚠️ **Consider** | A suggestion worth weighing (simplification, better structure, splitting a large change) | Optional |
| ⚠️ **Nit** | Minor, presentation-related | Can be ignored |
| ⚠️ **FYI** | Information for awareness | No action needed |

### Finding format

```
- [ ] #{n} {❌|⚠️} **{Critical|Required|Consider|Nit|FYI}** — {issue / consequence} · [{file}:{line}]({url})
  {1–3 sentences: what the code does → why it is a problem, what the consequence is (with numbers if possible).}
  **Fix:** {concrete fix}
  **Action:** _(dev/agent records: action — reason)_
```

- **Title** states the issue or consequence; it does not repeat the question/perspective name. Pre-existing bug → `**Required** [pre-existing] — …`.
- **Link** points to only one location: where the issue originates. Other locations are mentioned in the sentence only when needed for understanding. How to write links: § Output writing rules.
- **Explanation sentences** are written per `references/writing-principles.md` (facts stated firmly, inferences stated conditionally, uncertain → a question to confirm).
- **Fix:** structural issue → state a concrete restructuring, not just "complex". Unsure how to fix → `Needs dev confirmation: {what to confirm}`.
- ⚠️ **FYI** omits the **Fix** and **Action** lines.
- A dev or agent who fixes must record **Action**; the reviewer only changes `[ ]` → `[x]` after verifying.
- **History** (added only when a finding is fixed or re-reviewed) — append, do not delete old lines:

```
  **History:**
  - Round 1 (YYYY-MM-DD HH:mm, AI fix): {short result}
  - Round 2 (YYYY-MM-DD HH:mm): {short result}
```

Resolved finding: `[ ]` → `[x]`, icon → ✅, keep the label and content unchanged.

**Summary line** (at the top of the Review results section): number of unresolved findings per level, omitting levels with zero — e.g. `❌ 1 Critical · ❌ 2 Required · ⚠️ 3 Consider`. No findings → `✅ No issues found.` and write nothing more.

---

## 4. Handle ❌ findings

- **No unresolved ❌ findings** → step 5.
- **There are some** → ask the dev: _"There are {N} issues to fix before merging. Do you want me to fix them now, or will you fix them yourself?"_
  - **Dev fixes themselves:** the Domain Review and Architecture Review parts keep the "dev is fixing" placeholder → step 7 → stop.
  - **AI fixes:**
    1. Fix the ❌ findings. Code that becomes unused (functions, variables, files) → list it and **ask the user before deleting**.
    2. Re-run test/lint as in step 3.1, update the **Verification** line.
    3. Update each fixed finding: record **Action**, add **History** `Round {N} (…, AI fix)`, resolve it if test/lint pass and the issue is gone. A fix that introduces a new bug → new finding, next sequence number.
    4. Unresolved ❌ findings remain → ask the dev again as above. None left → step 5.

---

## 5. Domain Review

Light review → write the Light review placeholder for this part and the Architecture Review part → step 7.

> **Goal:** a checklist for the dev to verify points that **only a human can confirm** — especially points AI often misses or gets wrong.

Read `references/domain-review-guide.md`. Include only items relevant to the scope:

| Group | Include only when |
|-------|-------------------|
| Confirm impact scope | `{review_impact_analysis}` = `true` |
| A — Business correctness & integration | Always |
| B — Data & Database | There is a DB migration, query, or schema change |
| C — Naming & readability | Always |

- **At most 10 items** (static and dynamic combined). Over 10 → keep the highest-risk items, drop items AI is least likely to get wrong for this feature.
- **Dynamic items:** add only when budget remains; prioritize concrete risks observed in step 3 (including questions without enough evidence moved over from step 3.4); do not add generic items already covered by the static groups.
- Sequence numbers continue from the Code Review part (do not reset to #1).

```
- [ ] #{n}: {what the dev needs to confirm}
  {What the AI saw in the code related to this item, and the risk if it is not satisfied. Suggest how to verify.} · [{file}:{line}]({url})
  **Action:** _(dev records: action — reason)_
```

Link only when a specific location can be identified.

---

## 6. Architecture Review

> **Goal:** suggest system-level focus points for the reviewer (the tech lead on the MR, or the dev when the project does not use MRs) — what is easy to miss when looking only within the task scope, not re-confirming what was already done in the Domain Review part.

Read `references/architecture-review-guide.md`. Read the diff → choose **2–4 specific questions** from the lenses relevant to the actual change; do not pick evenly across all lenses. Numbering continues from the Domain Review part.

```
- [ ] #{n}: {specific question}
  {What the AI saw in the diff that makes this question worth asking.} · [{file}:{line}]({url})
  **Action:** _(reviewer records: conclusion — reason)_
```

Link only when a specific location can be identified.

---

## 7. Announce results

A short announcement, once at the end of the run:

1. Path of the report file. Re-review → state clearly which report was updated.
2. The summary line (number of unresolved findings per level), the verification result (test/lint) and the **Not checked** line if any.
3. Unresolved ❌ findings: list briefly (`#{n}` + title). Dev is fixing themselves → add _"Once you've fixed them, run the review again."_
4. ⚠️ Consider: list briefly (`#{n}` + title) and **suggest the user re-evaluate each item to decide whether to fix it before merging**. ⚠️ Nit/FYI: state only the count.
5. Full review: remind the dev to tick `[x]` and record **Action** for each item in the Domain Review part — **only once all are done may the MR be created or the change merged**.
6. The AI fixed a ❌ **Critical** finding in this run → recommend running the re-review in **a new session** for an independent check.

---

## R. Re-review

1. **Read the report** selected in step 0. Report using the old part names (skill version < 6.0) → rename the headings: AI Review → Code Review, Dev Self-Review → Domain Review, Tech Review → Architecture Review; keep bullet-style Architecture Review suggestions as they are. Old report format (skill version < 3.0: labels ❌ Fail / ⚠️ Warning, 5-field entries) → convert the entries to § Finding format first:

   | Old format | New format |
   |------------|------------|
   | ❌ Fail | ❌ Required (or ❌ Critical if it is security / data loss / broken functionality) |
   | ⚠️ Warning | ⚠️ Consider |
   | Criterion name | Title stating the issue / consequence |
   | Current state + Issue / Risk | Explanation sentences |
   | Location | One link — where the issue originates |
   | Suggestion | **Fix** |
   | Action, History, `[ ]`/`[x]` status, sequence number | Keep unchanged |

   Add to the History of each converted entry: `Round {N} (…): converted to format 3.0`. Old criteria count table → replace with the summary line.
2. **Determine what to check** — the diff from the commit recorded in the **Commit** line to HEAD. Report has no Commit line → ask the user for the scope of code that changed.
3. **Re-check:**
   - ❌ findings not yet `[x]`, and ⚠️ findings that already have an **Action**.
   - Existing findings keep their severity. Change it only with new evidence (code changed, a new concrete scenario found) — record the reason in History.
   - ⚠️ findings whose **Action** declines with a reasonable justification → count as passed; do not raise the severity, do not re-raise them as new findings.
   - New code in the diff: re-run step 3.1 (test/lint), 3.3–3.5 for this part only — new findings must also pass the 3 questions in step 3.4.
   - Resolved findings and findings unrelated to the diff stay unchanged, not re-checked.
4. **Update the report** (same file, do not create a new file):
   - Passed → resolve + History `Round {N} (…): passed`. Not passed → History `Round {N} (…): not passed — {reason}`.
   - New bug → new finding, next sequence number.
   - Update the **Commit**, **Verification**, **Not checked** lines and the summary line.
5. Unresolved ❌ findings remain → step 4. None left → step 5 (generate the Domain Review / Architecture Review parts if they still have placeholders; if already present, keep them unchanged) → step 7. Keep the flow per the **Flow** line in the report: Light review → keep the Light review placeholders, do not generate these two parts.

---

## Output writing rules

Applies to all content in the report — Code Review findings, the Domain Review checklist, Architecture Review suggestions.

**Phrasing:** per `references/writing-principles.md`. The voice of a colleague explaining to another: direct, not downplaying real problems, not exaggerating without evidence.

**Links to code:**

- **Short display text:** `order_service.go:42`, or `OrderService.Create` when talking about a method. Same file name in two directories → add one parent directory level (`services/order.go:42`). Do not write the full path in the text.
- **URL relative from the report's location** (`{detail_dir}/reviews/`) out to the project root and then to the file: count the segments of `{specs_dir}/{spec}/details/{detail}/reviews`. Default `docs/specs/{spec}/details/{detail}/reviews/` → 6 segments → `../../../../../..`.
- **Link only where the issue originates** — do not list every related file.

```
✅ [order_service.go:42](../../../../../../src/services/order_service.go#L42)
❌ [`src/services/order_service.go:42`](../../../../../../src/services/order_service.go#L42)   — text too long
❌ [order_service.go:42](src/services/order_service.go#L42)                                   — URL missing the prefix, broken link
```

**IDs in the spec** (BR-014, FR-02…): always add a short summary; link to the line if it can be found (grep the ID in `{detail_dir}/requirements.md`, `{detail_dir}/design.md`, `{spec_dir}/SRS.md`, `{spec_dir}/BD.md`) — e.g. `[BR-014](../requirements.md#L45) (tối đa 99 sản phẩm mỗi đơn)`. Never write an ID on its own.

---

## Creating the report file

**Template:** `templates/review-report.md`

**Location:** `{detail_dir}/reviews/{task}-YYMMDD-HHmm.md` — create the directory if it does not exist.

**Determine `{task}`** (kebab-case). Scope unclear → ask one short question.

| Review scope | `{task}` | Example file name |
|--------------|----------|-------------------|
| One specific feature | Feature name | `comment-moderation-260920-1435.md` |
| The whole detail | `full` | `full-260920-1435.md` |
| Code per `plan_{plan}.md` | `plan-{plan}` | `plan-export-csv-260920-1435.md` |
| Code per `cr_{cr}.md` | `cr-{cr}` | `cr-add-tag-filter-260920-1435.md` |
| Code per `fixbug_{bug}.md` | `fixbug-{bug}` | `fixbug-login-timeout-260920-1435.md` |

**Placeholders** for the Domain Review and Architecture Review parts (replace the whole content of that part):

| When | Content |
|------|---------|
| Report just created in step 3, steps 5–6 not reached yet | `_(Not done yet.)_` |
| Dev fixes themselves (step 4) | `_(Not done yet — dev is fixing. Run the review again once the fix is done.)_` |
| Light review | `_(Skipped — Light review: small change, low risk. Code Review alone is sufficient to merge.)_` |

Before announcing (step 7), every part of the report must have real content or one of the placeholders in the table above.
