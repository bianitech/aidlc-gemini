---
name: develop
version: 13.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Detailed design and coding: implement features from SRS/BD, handle CRs, fix bugs, refactor; manage change records from opening to closing and update documents to match the code.
  Keywords: "detail design", "technical design", "DD", "chia task", "làm theo tasks.md" / "follow tasks.md", "triển khai/code feature" / "implement feature", "dựng màn hình theo mockup" / "build screen from mockup",
  "viết migration", "thêm/sửa cột" / "add/edit column", "viết/sửa test tự động (unit, E2E)" / "automated tests", "fix bug", "sửa lỗi", "crash", "hotfix", "sửa theo report review" / "fix review findings", "CR", "đổi yêu cầu" / "change request", "refactor",
  "nâng version thư viện" / "upgrade library", "đóng change" / "close change".
  Do not use to write SRS, BD, API contracts, new table designs, foundation documents or test cases for testers; do not use when only a code review is requested.
---

# aidlc:develop

Turn approved specifications into code, and keep the documents always matching the code. Each piece of work is a **change** with its own record, because one CR or bug can touch several features, and because documents may change only when the code has changed.

**Do not use when** (often confused):

- Writing SRS, BD, API contracts or table designs for a feature that is not coded yet: `aidlc:spec`.
- The project's code conventions, architecture, glossary: `aidlc:foundation`.
- Only a review is requested: `aidlc:review`. Test cases for testers: `aidlc:testcase`.
- The user asks how the code works and does not ask for an edit: answer directly.

## Documents

| Document | Location in `{docs_dir}/` | Question it answers | Read when writing |
|---|---|---|---|
| Scope | `changes/active/{change}/scope.md` | What does this change do, and which documents must change? | `plan-flow.md` |
| Tasks | `changes/active/{change}/tasks.md` | In what order is it done? | `plan-flow.md` |
| Q&A | `changes/active/{change}/qa.md` | What has been asked and decided? | `plan-flow.md` |
| Detail Design | `features/{feature}/dd/{service}.md` | How is it coded within one service? | `dd-flow.md` |

`templates/` has the same directory tree as `{docs_dir}/`; `_change`, `_feature`, `_service` stand for the real names.

## Process

### 1. Prepare

Read `../../shared/docs-conventions.md` (relative to this skill's directory) and the context per § 7 of that file. Check `changes/active/`: if there is already a change for this work, continue it; do not open a new change.

If `{docs_dir}/services/{service}/` does not exist yet: follow the conventions already present in the code, and suggest in one line of the first report that a TDD should be created with `aidlc:foundation`. Do not stop because of this.

Read the related code before choosing an approach, because the real size of a change often differs from the user's description.

### 2. Choose an approach

Take the first matching row. When unsure between two rows, choose the heavier one.

| Situation | Action |
|---|---|
| The user asks to close a change | `close-flow.md` |
| Fixing from a report in `reviews/` | `implement-flow.md` § Fixing from a review report |
| `tasks.md` or `scope.md` is already approved and the user asks to code | `implement-flow.md` |
| Meets `../../shared/light-change.md` | § Light change |
| A new feature, or a new part of a feature that is not `implemented` yet, and `srs.md` has not been approved yet | Tell the user and switch to `aidlc:spec`. If the user wants to code right away: open a **large** or **small change** and write the requirements in `scope.md` |
| Touches any item in § Signs of a large change | **Large change**: `plan-flow.md` |
| **Clear bug**: the SRS already specifies the correct behavior, the bug has been reproduced and the root cause is certain, and it does not touch API, DB or permissions | **Small change, no waiting for approval**: `plan-flow.md` |
| Everything else (other bugs, small CRs, small refactors) | **Small change**: `plan-flow.md` |

**Signs of a large change:**

- Implementing a new feature from SRS, BD; adding a workflow or a screen with data operations.
- Changing an existing API that other parties call, or a migration that must convert existing data.
- Changing the architecture, permissions or an external system integration.
- Editing more than about 30% of the logic of a function, or having to code in two or more services.
- There are still unknowns that must be researched, or a choice to make among several options.

If the root cause of a bug is not clear yet: find the cause first, and only then classify it.

### 3. Run the flow

A change goes through the statuses of `scope.md`: `draft` → `approved` (may be coded) → `implemented` (coding done, documents not updated yet) → moved to `changes/archive/` when closed.

| Type | Sequence | Stop and wait for the user's approval |
|---|---|---|
| Large | scope + DD → tasks → code → close | After scope + DD; after tasks; before closing |
| Small | scope (including the design and the steps) → code → close | After scope; before closing |
| Clear bug | short scope, set to `approved` → code → close | Before closing |

- Code only when the user has explicitly confirmed. Silence or changing the subject is not approval.
- The user clearly says that no approval is needed ("làm luôn" / "just do it", "không cần anh xem" / "no need for me to review"; "sửa giúp" / "please fix this" does not count): still create `scope.md`, set it to `approved` and continue to code. If you meet a point that changes behavior and that the user has not mentioned, finish all the parts that are clear, then stop and ask the user everything in one go.
- The user approves and also adds work or answers questions: update the scope, then code right away without presenting it again, unless the added part turns a small change into a large change.
- The user asks for an edit after approving: edit the documents first, the code after. If a finished task is affected, untick it and record the reason.

### 4. Check the documents

Before each time you present to the user: run `index` and `check` (`docs-conventions.md` § 6), then check against § Acceptance criteria of the flow file. If the script cannot be run, tell the user; do not treat it as passed.

### 5. Report

Each time you stop, report briefly to the user: files created or edited, points the user needs to decide, test results (the commands run, the number of passes and fails), parts that could not be checked, the next step.

## Light change

1. Edit per the service's conventions, run lint and the related tests.
2. If the content just edited appears in a document (e.g. a message in the SRS): edit the document right away to match.
3. Tell the user in 2–3 lines. Do not create a change.

If, while editing, you see that it is no longer a light change, stop and go back to step 2 of the process.

## Safety

You must have the user's consent before: running a migration or a data-writing script on a database that is not local, calling the real API of an external system, deploying, adding a library, deleting data or files. Except that code files made redundant by this very change may be deleted if that is already recorded in the scope or tasks. Do not write git state (commit, push, switch branches) when the user has not asked for it. If you find a secret in the code, tell the user; do not copy its value into documents or answers.
