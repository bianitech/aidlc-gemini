# Skill usage guide

[← README](../../README.md) | [Document types](documents.md) | [Process](process.md)

## Table of contents

- [1. General principles](#1-general-principles)
- [2. Foundation documents: foundation](#2-foundation-documents-foundation)
- [3. Feature specification: spec](#3-feature-specification-spec)
- [4. Test cases, test plan: testcase](#4-test-cases-test-plan-testcase)
- [5. Development: develop](#5-development-develop)
- [6. Review: review](#6-review-review)
- [7. Technical decisions: decision](#7-technical-decisions-decision)
- [8. Improvement: retro](#8-improvement-retro)

## 1. General principles

- Gemini stops after each document and before coding for your approval. A document becomes `approved` only when you explicitly say so; silence or moving on to another topic does not count as approval.
- Before approving, read the **Open Questions**: these are the points Gemini has no basis for yet.
- If an earlier document is missing (e.g. writing the SAD without an SRD), Gemini tells you once and asks whether you want to write it first or continue.
- To change something, say what needs changing; you do not have to edit the file by hand. If you do edit by hand, tell Gemini to read it again.
- The names in the examples (`leave-approval`, `api`) are feature and service directory names. If you do not give a name, Gemini finds it and tells you which one it chose.

## 2. Foundation documents: `foundation`

Run by: BrSE / BA (SRD), Tech Lead (the rest). Do it once per project and update it when the project changes.

```text
Use the foundation skill: initialize docs for this project
Use the foundation skill: write the SRD from the HLR in docs/system/brd/
Use the foundation skill: write the TDD for the api service
Use the foundation skill: add a convention: the api service must not call repositories from controllers
```

- "Initialize docs": Gemini proposes a list of documents, you choose, then Gemini writes them one by one.
- Recommended order: SRD → SAD → TDD for each service → playbook → deployment, runbook.
- A project that already has code should have at least a TDD for each service, because that is where Gemini reads the coding conventions.
- The SRD needs the customer's confirmation before it becomes `approved`.

## 3. Feature specification: `spec`

Run by: BrSE / BA (SRS, common spec), Dev (BD, API, DB). Use it for features that have **not been coded yet**; for features already running, use `develop`.

```text
Use the spec skill: write the SRS for request approval, wireframes are in docs/interfaces/ui/
Use the spec skill: SRS approved, write the BD for leave-approval
Use the spec skill: edit the leave-approval SRS: the rejection reason is at most 500 characters
Use the spec skill: design the API for creating a leave request for the api service
Use the spec skill: export the leave-approval SRS to Word
```

- For an SRS closer to what you have in mind, write `features/{feature}/brief.md` first with what you know about the feature.
- The BD is written only after the SRS is approved. The API contract and DB design are created in the same pass as the BD and approved together.
- Export to DOCX only after the document is approved, otherwise the two versions will drift apart.

## 4. Test cases, test plan: `testcase`

Run by: Tester, QA Lead.

```text
Use the testcase skill: write test cases for leave-approval
Use the testcase skill: update the leave-approval test cases: OQ-02 has been answered
Use the testcase skill: write e2e tests for the flow from requesting leave to deducting leave
Use the testcase skill: write the test plan for the project
Use the testcase skill: export the leave-approval test cases to Excel
```

- Test cases are written from the SRS, not from the code, so they can be written before the code is done.
- A script checks that every requirement in the SRS has a test case, or a reason for not being tested.
- After a bug fix: "add test cases for the bug just fixed".
- To export to Excel with the project's own template, put it at `.aidlc/templates/testcase.xlsx`.
- Automated tests in code belong to `develop`.

## 5. Development: `develop`

Run by: Dev. DD approver: Tech Lead.

**New feature**

```text
Use the develop skill: implement leave-approval
```

Gemini writes `scope.md` and the DD, waits for approval → writes `tasks.md`, waits for approval → codes and runs the tests.

**Requirement changes, bug fixes, refactoring**

```text
fix bug: approving a request twice deducts leave twice
CR: allow same-day leave requests
```

Gemini chooses the approach based on the actual size of the change:

| Type | When | Where Gemini stops for approval |
| --- | --- | --- |
| Direct edit | Wording or one config value; at most 2 files and about 20 lines, not touching API, DB or business flows | Nowhere, and no record is created |
| Clear bug | The SRS already defines the correct behavior, the cause is certain, and API, DB and permissions are not touched | Before closing the change |
| Small change | Other bugs, small CRs, small refactoring | After `scope.md`; before closing the change |
| Large change | New features; changes to an API that already has callers, to architecture or to permissions; code in two or more services | After scope and DD; after `tasks.md`; before closing the change |

**Closing the change**

```text
Use the develop skill: close the change
```

Gemini checks the code against `scope.md`, updates the SRS, BD, API and tables, then moves the record to `changes/archive/`. Do this **before merging**. If you skip it, Gemini will read outdated information next time.

## 6. Review: `review`

Run by: Dev. Preferably in a **new session**, because the session that wrote the code has trouble seeing its own mistakes.

```text
Use the review skill: review change cr-018
Use the review skill: review this branch
Use the develop skill: fix the issues in the review report
Use the review skill: review again
```

- Code that belongs to a change: creates a 3-part report in that change's `reviews/`. Code that belongs to no change: answers in chat without creating a file.
- Fix all ❌ items, tick the Domain Review part, then close the change and merge.
- To have every review analyze the impact scope, set `review_impact_analysis: true` in `.aidlc/config.yml`.

## 7. Technical decisions: `decision`

Run by: Tech Lead, or whoever makes the proposal.

```text
Use the decision skill: compare the options for sending email and write a document so we can decide
Use the decision skill: write an RFC to drop API v1, the mobile and web teams need to agree
Use the decision skill: record feedback on RFC-0002: the mobile team needs 2 more weeks
Use the decision skill: write an ADR: use RabbitMQ to send events between services
Use the decision skill: approve ADR-0001
```

- Do not know what to choose yet: SDD. Have a proposal that several parties must agree to: RFC. Already decided: ADR.
- When you choose an option in an SDD or conclude an RFC, Gemini writes the ADR and waits for your approval.
- After you approve an ADR, Gemini lists the documents and code that need to be updated accordingly, with the matching skill for each.
- If you just ask a quick "should we use A or B", Gemini answers in chat without creating a file.

## 8. Improvement: `retro`

When you correct or criticize a skill's output, Gemini writes a log to `.aidlc/retro/` by itself. Run periodically:

```text
Use the retro skill
Use the retro skill: feedback: the testcase skill should support Gherkin
Use the retro skill: clean up perspectives
```

- Project-specific lessons go into `.aidlc/perspectives/`, and Gemini reads them before writing that type of document.
- Shortcomings of the skill itself are recorded in `.aidlc/retro/feedback.md`, with project data hidden, to be sent to the plugin owner.
