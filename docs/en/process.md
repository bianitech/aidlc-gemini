# AI-DLC process

[← README](../../README.md) | [Document types](documents.md) | [Skill usage guide](usage.md)

## Table of contents

- [1. How we use AI](#1-how-we-use-ai)
- [2. Roles](#2-roles)
- [3. Four phases](#3-four-phases)
- [4. Code quality control: 3 gates](#4-code-quality-control-3-gates)
- [5. Q&A](#5-qa)
- [6. Traceability and change management](#6-traceability-and-change-management)

## 1. How we use AI

- Whatever AI can do is given to AI: analysis, writing documents, coding, writing tests, preliminary review.
- People coordinate, following the HITL (Human-in-the-loop) model:
  - **Before AI works:** give direction through skills, prompts and approved documents. For example, a Detail Design or `scope.md` must exist before coding.
  - **After AI works:** every output must be approved by a person.

```mermaid
flowchart LR
  N0["Person gives direction"] --> N1["AI executes"] --> N2["Person approves (gate)"] --> N3["Approved output"]
  N2 -- "Not good enough" --> N1
```

## 2. Roles

The table below assumes a project with every role filled. In a small project, one person takes several roles and does the work of each.

| Role | Responsibilities |
| --- | --- |
| **Customer** | Provides the BRD; confirms the SRD, SRS and UI; answers business questions; performs acceptance |
| **PM** | Scope, planning, assignment; decides the scope when requirements change; decides on releases |
| **BrSE / BA** | Bridge to the customer; writes the SRD and SRS; clarifies business questions |
| **Tech Lead** | Writes the SAD, TDD and playbook; makes technical decisions (ADR); approves BD, API, DB, DD; peer-reviews PRs |
| **Dev** | Writes BD, API, DB, DD; codes, self-reviews, self-tests, fixes bugs; closes the change |
| **Designer** | Design system, wireframes and mockups in `docs/interfaces/ui/` |
| **QA Lead** | Writes the test plan; confirms test cases; reports on testing |
| **Tester** | Writes test cases, runs tests, checks evidence, does exploratory testing, reports bugs |

Peer review is not a separate role: the reviewer is a team member with the same expertise who is not the author.

## 3. Four phases

Each phase ends with output approved by a person. Each document type is described in [Document types](documents.md).

| Phase | Output | Done by | Skill |
| --- | --- | --- | --- |
| **1. Architecture and foundation** | BRD, SRD, SAD, TDD; Data Migration Plan if there is an old system | Customer (BRD), BrSE / BA (SRD), Tech Lead | `foundation` |
| **2. Specification and design** | Common Spec, SRS, BD, UI, API, DB, Test Plan, Test Case | BrSE / BA, Dev, Designer, Tester | `spec`, `testcase` |
| **3. Development** | DD, code, automated tests, review report; change closed, PR merged | Dev | `develop`, `review` |
| **4. Testing and release** | Test results, fixed bugs, Deployment, Runbook, release | Tester, Dev, Tech Lead, PM | `develop`, `testcase`, `foundation` |

SDD, RFC and ADR (`decision`) are used in any phase when a decision has to be made.

**Phase 2: specification**

```mermaid
flowchart LR
  N0["Approved SRD, SAD"] --> N1["AI: write SRS"] --> N2["Self-review, peer review"] --> N3["Approve SRS"]
  N3 --> N4["AI: write BD, API, DB"] --> N5["Tech Lead approves"]
  N3 --> N6["AI: write test cases"] --> N7["QA Lead confirms"]
```

**Phase 3: development**

```mermaid
flowchart LR
  N0["Approved specification"] --> N1["AI: scope, DD"] --> N2["Tech Lead approves"] --> N3["AI: tasks"] --> N4["Dev approves"]
  N4 --> N5["AI: code, test"] --> N6["Review: 3 gates"] --> N7["Close the change"] --> N8["Merge"]
```

**Phase 4: testing and release.** Run tests → the tester checks the evidence → the QA Lead confirms → devs fix bugs with `develop` → test report → the PM releases → customer acceptance. Do not rely entirely on automated tests: testers still run the important cases manually and do exploratory testing.

## 4. Code quality control: 3 gates

Code written by AI must pass 3 gates before merging, and each gate catches a different kind of problem.

| Gate | Done by | Focuses on |
| --- | --- | --- |
| 1. AI review | `review` in a new session | Logic, security and performance issues; code matches the SRS, API contract and DB design |
| 2. Dev self-review | Dev | The Domain Review part of the report: real integration, implicit business rules, impact on other teams |
| 3. Peer review | Tech Lead or another dev | The Architecture Review part of the report: system-level risks |

`review` does not fix code itself. Fix the issues in the report with `develop`, then review again.

## 5. Q&A

Resolve questions at the lowest level possible: look it up in the documents → ask another team member → ask the Tech Lead or QA Lead. For business questions, ask the BrSE / BA, who asks the customer when needed.

Questions and answers are stored next to the related content so that Gemini can reuse them:

- Questions about a document: the **Open Questions** section (`OQ-NN`) of that document.
- Questions that come up during a large change: `changes/active/{change}/qa.md`.

When you have the answer, tell Gemini, e.g. `OQ-03 of the leave-approval SRS: the customer decided on 30 days`.

## 6. Traceability and change management

Every document has frontmatter:

```yaml
---
id: SRS-LEAVE-APPROVAL
type: srs
version: 1.0.0
status: approved
traces: [SRD-FN-012]
author: tuyennv
created-at: 2026-01-01
reviewer:
reviewed-at:
---
```

- **`traces`** records the sources of the document, forming the chain BRD → SRD → SRS → BD → DD → code. A script checks that the sources exist.
- **`status`** tells whether the document can be used yet:

| `status` | Meaning |
| --- | --- |
| `draft` | Being written or just edited; not to be used as input for the next step yet |
| `approved` | Confirmed by the approver |
| `implemented` | Already coded; used only for `features/`, `interfaces/`, `changes/` |

Documents in `decisions/` use `Proposed`, `Accepted`, `Superseded`, `Deprecated`.

- Every document change is recorded as one line in `docs/CHANGELOG.md`.

**When requirements change:**

| Situation | Action |
| --- | --- |
| The feature has not been coded yet | Edit the SRS with `spec`, then update the BD and test cases to match |
| The feature is already running | Open a CR with `develop`. SRS, API and DB change only when the change is closed, because documents must match the running code |
| The code differs from the documents | Gemini stops, presents the evidence on both sides and asks which side is right |
| A technical decision changes | Write a new ADR to replace it with `decision` |

The PM decides the scope after the Tech Lead assesses the impact. Close the change before merging so that documents and code reach the main branch together.
