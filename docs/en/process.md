# AI-DLC Process

[← README](../../README.md) | [Document Types](documents.md) | [Skill Usage Guide](usage.md)

## Table of contents

- [1. How humans and AI work together](#1-how-humans-and-ai-work-together)
- [2. Project roles](#2-project-roles)
- [3. The four phases](#3-the-four-phases)
- [4. Code quality control across 3 gates](#4-code-quality-control-across-3-gates)
- [5. Handling Q&A](#5-handling-qa)
- [6. Traceability and change management](#6-traceability-and-change-management)

## 1. How humans and AI work together

The core principle is to delegate execution to AI (analysis, drafting docs, coding, writing tests, initial code review), while humans stay in charge of direction and approval (Human-in-the-loop):

- **Before AI acts:** humans set direction through skills, prompts, and approved documents. For example, coding starts only after a Detail Design or `scope.md` is approved.
- **After AI acts:** every AI output must be reviewed and approved by a human before the next step uses it.

```mermaid
flowchart LR
  N0["Human sets direction"] --> N1["AI executes"] --> N2["Human approves (gate)"] --> N3["Approved output"]
  N2 -- "Needs changes" --> N1
```

## 2. Project roles

In a small project, one person can wear several hats and handle the responsibilities of each role they cover.

| Role | Main responsibilities |
| --- | --- |
| **Client** | Provides BRD; confirms SRD, SRS, UI; answers business questions; signs off on acceptance |
| **PM** | Manages scope, schedule, assignments; locks scope on change requests; makes release decisions |
| **BrSE / BA** | Bridges client and dev team; drafts SRD and SRS; clarifies business questions |
| **Tech Lead** | Drafts SAD, TDD, playbook; finalizes technical decisions (ADR); approves BD, API, DB, DD; peer-reviews PRs |
| **Dev** | Drafts BD, API, DB, DD; writes code, self-reviews, tests, fixes bugs; closes changes before merging |
| **Designer** | Creates design system, wireframes, mockups in `docs/interfaces/ui/` |
| **QA Lead** | Drafts test plan; approves test cases; compiles test reports |
| **Tester** | Drafts and executes test cases, verifies test evidence, runs exploratory tests, files bugs |

Peer review is not a separate role: the reviewer simply shares the same discipline and is not the author.

## 3. The four phases

Each phase ends only when its outputs have been approved by the owner. To see what each document is for and where to put information without duplicating it, check [Document Types](documents.md).

> **About required vs optional:** The "Required outputs" column reflects the standard multi-service workflow. If you skip an upstream doc (for example, writing an SRS without an SRD), the plugin warns you once and still lets you proceed if you confirm.

| Phase | Required outputs | Optional outputs (create when needed) | Owner | Skill |
| --- | --- | --- | --- | --- |
| **1. Architecture & foundation** | SRD, TDD (per service) | BRD (if provided by client), SAD (required for multi-service systems), Playbook, Data Migration Plan (when replacing a legacy system) | Client (BRD), BrSE / BA (SRD), Tech Lead | `foundation` |
| **2. Specification & design** | SRS, Test Cases | Common Spec, Brief, UI/UX Design, BD (skip for simple features), API contract (when APIs exist), DB design (when adding/changing tables), Test Plan | BrSE / BA, Dev, Designer, Tester | `spec`, `testcase` |
| **3. Development** | Change record (`scope.md`), code, automated tests, Review report; closed change and merged PR | DD (only for complex new features), `tasks.md` and `qa.md` (only for large changes) | Dev | `develop`, `review` |
| **4. Testing & release** | Test results, fixed bugs, release | Test Suites (integration, contract, E2E, performance), Deployment, Runbook | Tester, Dev, Tech Lead, PM | `develop`, `testcase`, `foundation` |

Technical decision docs (`decision`) are **optional** and can be used in any phase: use SDD and RFC when comparing options or collecting cross-team feedback; write an ADR when locking in a hard-to-reverse decision or one that spans multiple services.

**Phase 2 workflow (Specification & design):**

```mermaid
flowchart LR
  N0["Approved SRD, SAD"] --> N1["AI: draft SRS"] --> N2["Self & peer review"] --> N3["Approve SRS"]
  N3 --> N4["AI: draft BD, API, DB (optional)"] --> N5["Tech Lead approves"]
  N3 --> N6["AI: draft Test Cases"] --> N7["QA Lead approves"]
```

**Phase 3 workflow (Development):**

```mermaid
flowchart LR
  N0["Approved specs"] --> N1["AI: scope.md + DD (optional)"] --> N2["Tech Lead approves"] --> N3["AI: tasks.md (large change)"] --> N4["Dev approves"]
  N4 --> N5["AI: code, tests"] --> N6["Review: 3 gates"] --> N7["Close change"] --> N8["Merge"]
```

*(For trivial edits like a copy tweak or single config line, Phase 3 skips opening a change record — see the change size table in [Skill Usage Guide, section 5](usage.md).)*

**Phase 4 (Testing & release):** Testers run tests and verify evidence → QA Lead signs off → Devs fix bugs with `develop` → compile test report → PM approves release → client accepts. Do not rely solely on automated tests; testers should still run critical scenarios manually and do exploratory testing.

## 4. Code quality control across 3 gates

Before merging, AI-written code passes through 3 review gates, each designed to catch a different class of defects:

| Gate | Owner | Focus |
| --- | --- | --- |
| 1. AI review | `review` (in a fresh session) | Logic, security, and performance bugs; verifying code against SRS, API contracts, and DB design |
| 2. Dev self-review | Dev | The report's Domain Review section: real-world integrations, undocumented domain rules, and impact on other teams |
| 3. Peer review | Tech Lead or another dev | The report's Architecture Review section: system-wide risks |

`review` only reports findings and never edits code. Fix issues with `develop`, then run `review` again.

## 5. Handling Q&A

Resolve questions at the lowest level first before escalating: check the docs, ask a teammate, then ask the Tech Lead or QA Lead. Route business questions to the BrSE / BA, who checks with the client when needed.

Store every question and answer right next to the relevant document so both the team and Gemini can reuse them:

- Questions about a specific document go in that document's **Open Questions** (`OQ-NN`) section.
- Questions raised during a large change go in `changes/active/{change}/qa.md`.

Once you have an answer, tell Gemini so it can update the doc, e.g.: `OQ-03 of SRS leave-approval: client confirmed 30 days`.

## 6. Traceability and change management

Every document starts with YAML frontmatter tracking its status and upstream sources:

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

- **`traces`** links back to upstream documents, forming the chain BRD → SRD → SRS → BD → DD → code. The validation script reports an error if any ID in `traces` does not exist.
- **`status`** shows whether downstream steps may rely on the document:

| `status` | Meaning |
| --- | --- |
| `draft` | Being drafted or recently edited; do not use as input for downstream steps |
| `approved` | Reviewed and confirmed by the approver |
| `implemented` | Code is complete (used only in `features/`, `interfaces/`, and `changes/`) |

Decision docs in `decisions/` use their own statuses: `Proposed`, `Accepted`, `Superseded`, and `Deprecated`.

- Every document update adds a one-line entry to `docs/CHANGELOG.md`.

**Handling changes:**

| Situation | What to do |
| --- | --- |
| Feature is not coded yet | Edit the SRS directly with `spec`, then update BD and test cases to match |
| Feature is already live | Open a CR with `develop`. Leave live SRS, API, and DB docs untouched until you close the change, so docs always match running code |
| Code and docs disagree | Gemini stops, shows evidence from both sides, and asks which one is right |
| Changing a past technical decision | Write a superseding ADR with `decision` |

When requirements change, the Tech Lead assesses impact and the PM locks scope. Always close the change before merging your PR so updated docs and code land on the main branch together.
