# Skill Usage Guide

[← README](../../README.md) | [Document Types](documents.md) | [Process](process.md)

## Table of contents

- [1. General rules](#1-general-rules)
- [2. Foundation docs: foundation](#2-foundation-docs-foundation)
- [3. Feature specs: spec](#3-feature-specs-spec)
- [4. Test cases and test plan: testcase](#4-test-cases-and-test-plan-testcase)
- [5. Development: develop](#5-development-develop)
- [6. Code review: review](#6-code-review-review)
- [7. Technical decisions: decision](#7-technical-decisions-decision)
- [8. Process improvement: retro](#8-process-improvement-retro)

## 1. General rules

- Gemini stops after every document and before editing code to wait for your approval. A document moves to `approved` only when you explicitly approve it; silence or switching topics does not count as approval.
- Before approving any document, read its **Open Questions** section — those are the gaps where Gemini had to make temporary assumptions.
- If you run a downstream step while an upstream document is missing (for example, writing a SAD without an SRD), Gemini warns you once and asks whether to create the upstream doc first or continue anyway.
- To request edits to a document, just tell Gemini what to change instead of editing the file manually. If you do edit a file by hand, let Gemini know so it reloads it.
- In the examples below, `leave-approval` is a feature folder name and `api` is a service name. If you omit names, Gemini finds the right one in the project and tells you what it picked.

## 2. Foundation docs: `foundation`

Who runs it: BrSE / BA (SRD), Tech Lead (everything else). Run once at project setup, and update whenever architecture or conventions change.

```text
Use the foundation skill: initialize docs for this project
Use the foundation skill: write SRD from HLR in docs/system/brd/
Use the foundation skill: write TDD for service api
Use the foundation skill: add convention: service api must not call repositories from controllers
```

- When you run "initialize docs", Gemini proposes a list of foundation docs for you to choose from before drafting them one by one.
- Recommended order: SRD → SAD → per-service TDD → playbook → deployment and runbook.
- For an existing codebase, create at least a TDD for each service so Gemini follows your coding conventions.
- Get client confirmation on the SRD before marking it `approved`.

## 3. Feature specs: `spec`

Who runs it: BrSE / BA (SRS, common spec), Dev (BD, API, DB). Use this skill only for features **not yet coded**; for changes to live features, use `develop`.

```text
Use the spec skill: write SRS for leave approval, wireframe is in docs/interfaces/ui/
Use the spec skill: approve SRS, write BD for leave-approval
Use the spec skill: update SRS leave-approval: rejection reason max 500 characters
Use the spec skill: design create leave request API for service api
Use the spec skill: export SRS leave-approval to Word
```

- To make the first SRS draft closer to your intent, write a short `features/{feature}/brief.md` beforehand (see how to keep it concise in [Document Types — Brief](documents.md#32-brief)).
- Draft the BD only after the SRS is approved. API contracts and DB design are generated alongside the BD and approved together.
- Export to Word (DOCX) only after the Markdown doc is approved so the two versions do not drift apart.

## 4. Test cases and test plan: `testcase`

Who runs it: Tester, QA Lead.

```text
Use the testcase skill: write test cases for leave-approval
Use the testcase skill: update test cases for leave-approval: OQ-02 has been answered
Use the testcase skill: write E2E tests for the leave request to balance deduction flow
Use the testcase skill: write test plan for this project
Use the testcase skill: export test cases for leave-approval to Excel
```

- Test cases are derived from the SRS rather than from code, so testers can write them as soon as the SRS is approved without waiting for implementation.
- The validation script checks that every requirement in the SRS has a matching test case (or an explicit reason for skipping it).
- After a bug fix, prompt: "add test cases for the bug we just fixed".
- To export Excel using your project's layout, place your template at `.aidlc/templates/testcase.xlsx`.
- Note: this skill is for manual test cases; unit tests and automated tests in code belong to `develop`.

## 5. Development: `develop`

Who runs it: Dev. Who approves Detail Design (DD): Tech Lead.

**Implementing a new feature:**

```text
Use the develop skill: implement leave-approval
```

Gemini drafts `scope.md` and DD, waits for approval → drafts `tasks.md`, waits for approval → writes code and runs tests.

**Change requests (CR), bug fixes, or refactoring:**

```text
fix bug: approving a leave request twice deducts leave balance twice
CR: allow same-day leave requests
```

Gemini chooses the workflow weight based on the real size and risk of the change:

| Size | When it applies | Where Gemini pauses for approval |
| --- | --- | --- |
| Direct edit | Copy tweak or single config line; at most 2 files, ~20 lines, no API, DB, or business flow changes | Does not pause; no change record created |
| Clear bug | SRS already defines the expected behavior, root cause is confirmed, no API, DB, or permission changes | Before closing the change |
| Small change | Other bugs, small CRs, small refactors | After `scope.md`, and before closing the change |
| Large change | New features; changes to live APIs with callers, architecture, or permissions; code changes across 2 or more services | After `scope.md` and DD; after `tasks.md`; and before closing the change |

**Closing a change:**

```text
Use the develop skill: close change
```

Gemini compares the actual code against `scope.md`, updates SRS, BD, API contracts, and DB design to match, and moves the change record to `changes/archive/`. Always run this **before merging**, otherwise Gemini will read stale docs in future sessions.

## 6. Code review: `review`

Who runs it: Dev. Run this in a **fresh chat session**, since the session that wrote the code easily overlooks its own mistakes.

```text
Use the review skill: review change cr-018
Use the review skill: review this branch
Use the develop skill: fix issues from the review report
Use the review skill: re-review
```

- When code belongs to an active change, Gemini saves a 3-part review report under that change's `reviews/` folder. Otherwise, it replies in chat without creating a file.
- After receiving the report: fix all ❌ items, check off the Domain Review section, then close the change and merge.
- To include impact analysis in every review automatically, set `review_impact_analysis: true` in `.aidlc/config.yml`.

## 7. Technical decisions: `decision`

Who runs it: Tech Lead, or whoever proposes the change.

```text
Use the decision skill: compare options for sending email, write a doc to decide
Use the decision skill: write an RFC to deprecate API v1, need mobile and web teams to sign off
Use the decision skill: record feedback on RFC-0002: mobile team needs 2 more weeks
Use the decision skill: write ADR: use RabbitMQ for inter-service events
Use the decision skill: approve ADR-0001
```

- Picking the right doc: unsure which option to pick → SDD; have a concrete proposal needing cross-team sign-off → RFC; decision is made and you want to record why → ADR.
- When you pick an option from an SDD or finalize an RFC, Gemini drafts the corresponding ADR and waits for your approval.
- Once the ADR is approved, Gemini lists the documents and code areas that need updating, along with which skill to use for each.
- For quick "should we use A or B?" questions, Gemini answers in chat without creating a file.

## 8. Process improvement: `retro`

Whenever you edit or push back on a skill's output, Gemini logs it in `.aidlc/retro/`. Periodically run:

```text
Use the retro skill
Use the retro skill: feedback: testcase skill should support Gherkin
Use the retro skill: clean up perspectives
```

- Project-specific lessons are added to `.aidlc/perspectives/`, which Gemini reads before drafting that document type.
- Gaps in the skill itself are written to `.aidlc/retro/feedback.md` (with project data stripped) so you can share them with the plugin maintainer.
