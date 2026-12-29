---
name: review
version: 11.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Reviews code: finds verified issues, checks the code against the SRS, API contract and DB design, and lists what a human must confirm before merging; re-reviews after fixes.
  Keywords: "review code", "review đi", "code review", "review PR/MR", "review branch này", "review this branch", "review change", "review lại", "re-review", "quality gate",
  "code này đã ổn để merge chưa", "is this code ready to merge", "code có đúng SRS không", "does the code match the SRS", "chuẩn bị merge/ship", "about to merge/ship", "report review", "review report".
  Do not use to fix issues listed in a report, fix bugs, review documents, or explain code.
---

# aidlc:review

Review code before merging. Report only verified issues, because every false alarm makes the reader trust the rest less. Finding no issues is a valid result.

**Do not use when** (often confused):

- Fixing issues listed in a report, fixing bugs: `aidlc:develop`. This skill does not fix code, so that the one who checks is not the one who wrote it.
- Reviewing an SRS, BD or TDD: the skill that owns that document. The user asks what the code does: answer directly.

## Output

| Code under review | Output |
|---|---|
| Belongs to a change in `{docs_dir}/changes/active/` | Report `changes/active/{change}/reviews/{scope}-{YYMMDD-HHmm}.md`, consisting of Code Review, Domain Review, Architecture Review |
| Does not belong to any change, or the repo does not use AIDLC | Answer in the chat, **do not create a file** |

## Process

### 1. Prepare

1. Read `../../shared/docs-conventions.md` (relative to this skill's directory).
2. **Code scope:** as stated by the user (file, commit, branch, PR). If not stated, take the uncommitted changes; if there are none, take the commits of the current branch compared with the main branch. If there are no changes at all, ask the user. If there is no git, use the patch file or the part of the code the user points to, and state clearly which lines you treated as new. Use only read-only git commands.
3. **Change:** determine `{change}` per `docs-conventions.md` § 2; the branch name and the file lists in `scope.md` and `tasks.md` are also evidence. If only part of the code belongs to a change, it is still a review of that change; examine the extra part from the scope perspective. If no change matches, answer in the chat.
4. **Re-review:** if the user says the issues are fixed or asks for a re-review, and there is already a report in `reviews/`: follow `re-review-flow.md` instead of the steps below. If the previous results are in the chat, re-check exactly those findings and the new code, then answer in the chat.
5. **Context:** the intent of the change (scope, PR description, commits), documents per `docs-conventions.md` § 7 (test commands, coding convention, code structure of the service), the `review` perspective. If the repo has no documents yet, follow the conventions in the code and the README.
6. **Assumed load:** one person running a script, or many users and many instances running at the same time; take it from the NFRs, SAD or deployment config; if there is none, make your own assumption and say so. Judge performance and concurrency issues against this level.

### 2. Choose Full or Light

**Light** (Code Review only) when the user asks for it, or when the change satisfies `../../shared/light-change.md`. Everything else is **Full**.

### 3. Find issues

1. **Run the tests and lint** of the changed part; read the tests to see whether they would catch the error if the code were wrong. If they cannot be run, record the reason.
2. **Check against documents:** if the feature or service has documents in `{docs_dir}`, follow `references/doc-check.md`.
3. **Inspect the code** per `references/code-review-criteria.md`. If the signature, return value or behavior of a function changes, find every caller, even outside the scope.
4. **Impact scope:** only when the config `review_impact_analysis` is `true`, or when the user asks what the change affects: follow `references/impact-analysis.md`.
5. **Verify each issue.** You must be able to answer all three questions:

   | Question | If not satisfied |
   |---|---|
   | Which line of code, and which input or state, leads to which wrong result? Are you sure that callers, guard conditions and tests do not prevent it? | Drop it. If the risk is high but there is not enough evidence, turn it into a question for a human to confirm |
   | With the assumed load and the real usage, does it actually happen? | Lower the severity or drop it |
   | Would a senior on the team want to stop and deal with it? | Drop it |

### 4. Assign severity

| Severity | When | What the dev must do |
|---|---|---|
| ❌ **Critical** | Security hole, data loss or corruption, feature unusable | Fix before merging |
| ❌ **Required** | Wrong logic, missing error handling, deviation from approved documents, violation of a documented convention, missing tests that the service's TDD makes mandatory | Fix before merging |
| ⚠️ **Consider** | A suggestion worth considering, including tests that do not catch errors in new behavior | Decide for themselves |
| ⚠️ **Pre-existing** | An error that existed before this change | Does not block the merge; reported so it can be handled separately |
| ⚠️ **Nit**, ⚠️ **FYI** | Presentation; information to be aware of | May be ignored |

- If an issue matches two levels, choose by the real consequence.
- At most 5 Consider, Nit and FYI findings and 3 Pre-existing findings; keep the most valuable ones.
- An existing error that makes a requirement of the change fail is not Pre-existing: rate it ❌ like a new error.
- Something important that could not be checked: state it in the Not checked part.
- Meaningful diff over about 1000 lines (not counting tests): add one Consider finding suggesting that it be split.

### 5. Deliver the results

**With a change:** read `report-flow.md` and create the report, then report in the chat: the path, the number of findings per severity, one line for each ❌ and Consider finding, the test results, what was not checked.

**Without a change:** write in the chat per `references/writing-principles.md`, including: the conclusion (whether it can be merged yet), the findings in order of severity (severity, issue and consequence, `file:line`, how to fix), tests run, documents checked against, assumed load, what was not checked. For Full, add at most 5 things a human must confirm personally, chosen per `references/domain-review-guide.md` and `references/architecture-review-guide.md`.

Next steps:

- ❌ findings remain: ask the user whether they want to fix them themselves or with `aidlc:develop`; once fixed, re-review. Do not fix them on your own.
- No ❌ findings left: for Full, remind the dev to confirm the Domain Review part. Then close the change with `aidlc:develop` and only after that merge, so that documents and code enter the main branch together.
- Do not post comments on the PR or MR unless the user has asked for it.
