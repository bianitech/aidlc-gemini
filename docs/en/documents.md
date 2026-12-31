# Document Types

[← README](../../README.md) | [Process](process.md) | [Skill Usage Guide](usage.md)

Use this page to decide which documents your project needs, what each type is for, and where to put information so you avoid duplicating it across files. All paths below are relative to `docs/`.

## Table of contents

- [1. Overview](#1-overview)
  - [1.1. Quick reference](#11-quick-reference)
  - [1.2. How documents relate](#12-how-documents-relate)
  - [1.3. Current docs vs change records](#13-current-docs-vs-change-records)
  - [1.4. Where each piece of information goes](#14-where-each-piece-of-information-goes)
- [2. Architecture and foundation](#2-architecture-and-foundation): [BRD](#21-brd-business-requirements-document), [SRD](#22-srd-system-requirements-definition), [SAD](#23-sad-software-architecture-document), [TDD](#24-tdd-technical-design-document), [Playbook](#25-playbook), [Data Migration Plan](#26-data-migration-plan)
- [3. Feature specs and design](#3-feature-specs-and-design): [Common Spec](#31-common-spec), [Brief](#32-brief), [SRS](#33-srs-software-requirements-specification), [BD](#34-bd-basic-design), [UI/UX Design](#35-uiux-design), [API contract](#36-api-contract), [DB design](#37-db-design), [Test Plan](#38-test-plan), [Test Case](#39-test-case), [Test Suite](#310-test-suite)
- [4. Detail design and development](#4-detail-design-and-development): [Change record](#41-change-record), [DD](#42-dd-detail-design), [Review report](#43-review-report)
- [5. Deployment and operations](#5-deployment-and-operations): [Deployment](#51-deployment), [Runbook](#52-runbook)
- [6. Technical decisions](#6-technical-decisions): [SDD](#61-sdd-solution-design-document), [RFC](#62-rfc-request-for-comments), [ADR](#63-adr-architecture-decision-record)

---

## 1. Overview

### 1.1. Quick reference

| Document | Requirement | Scope | Question it answers | Skill |
| --- | --- | --- | --- | --- |
| BRD | Optional (if client provides it) | System-wide | Why build this project and what is the scope? | Client-provided, read-only |
| SRD | Required | System-wide | What features and requirements must the system satisfy? | `foundation` |
| SAD | Optional (required for multi-service systems) | System-wide | How is the system split into components, and why? | `foundation` |
| TDD | Required (per service) | One service | What structure and coding conventions does this service follow? | `foundation` |
| Playbook | Optional | One service | How do we run, test, and scaffold new features in this service? | `foundation` |
| Data Migration Plan | Optional (when replacing a legacy system) | System-wide | How do we move legacy data over safely? | `foundation` |
| Common Spec | Optional (when conventions are shared) | System-wide | What rules are shared across multiple features? | `spec` |
| Brief | Optional | One feature | How does the dev understand this requirement? | Hand-written by dev, read-only |
| SRS | Required (for new features) | One feature | How should this feature behave from the user's perspective? | `spec` |
| BD | Optional (skip for simple features) | One feature | What is the high-level solution? | `spec` |
| UI/UX Design | Optional (when UI exists) | System-wide, screens | How does the interface look and respond? | Designer-provided, read-only |
| API contract | Optional (required when APIs exist) | One API | How do caller and provider exchange data? | `spec` |
| DB design | Optional (required when adding/changing tables) | One database | How is data structured and stored? | `spec` |
| Test Plan | Optional | System-wide | What is the test strategy and release criteria? | `testcase` |
| Test Case | Required (per feature) | One feature | Does this feature match the SRS? | `testcase` |
| Test Suite | Optional | Multiple features, services | Do the pieces work properly when combined? | `testcase` |
| Change record | Required (`scope.md`; `tasks.md` and `qa.md` optional) | One change | What changes in this batch and which docs need updating? | `develop` |
| DD | Optional (needed for complex features) | One feature in one service | How is this implemented in code? | `develop` |
| Review report | Required (when reviewing a change) | One change | Is the code ready to merge? | `review` |
| Deployment, Runbook | Optional (needed once pipelines/ops exist) | System-wide, service | How do we release and handle incidents? | `foundation` |
| SDD | Optional | One problem | What are the options and trade-offs? | `decision` |
| RFC | Optional | One proposal | Do affected teams agree with this proposal? | `decision` |
| ADR | Optional (required for major decisions) | One decision | What did we decide and why? | `decision` |

**Required** reflects the standard `aidlc` workflow. Not every project needs every file up front: small projects often run smoothly with just TDD, SRS, `scope.md`, and Test Cases. If an upstream doc is missing, Gemini warns you once and asks whether to create it first or proceed anyway.

### 1.2. How documents relate

```mermaid
flowchart LR
  BRD --> SRD
  SRD --> SAD
  SRD --> SRS
  SRD --> TP["Test Plan"]
  SAD --> TDD
  CS["Common Spec"] --> SRS
  SRS --> BD
  SRS --> TC["Test Case"]
  SAD --> BD
  BD --> API["API contract"]
  BD --> DB["DB design"]
  BD --> DD
  API --> DD
  DB --> DD
  TDD --> DD
  DD --> Code
```

- **Link back to upstream sources:** downstream docs record upstream IDs in `traces` and reference them instead of copying content.
- **Separate "what" from "how":** BRD, SRD, and SRS define what the system must do. SAD, TDD, BD, and DD define the technical solution.
- **Lock interfaces before coding:** once API contracts and DB design are approved, teams can write DD and code in parallel without blocking each other.

### 1.3. Current docs vs change records

`docs/` is split into three groups by lifecycle. AI-specific config lives separately in `.aidlc/` so you can hand `docs/` directly to a client.

| Group | Folders | Lifecycle |
| --- | --- | --- |
| Current docs | `system/`, `interfaces/`, `services/`, `features/`, `testing/`, `operations/` | Always reflects the live system; updated in place when the system changes |
| Technical decisions | `decisions/` | Kept permanently; new decisions supersede old ones rather than overwriting them |
| Change records | `changes/` | Active during implementation, archived when closed; can be excluded from client handoffs |

For **uncoded** features, docs are written directly into `features/` and `interfaces/`, using `status` to separate drafts from approved specs. For **live** features, keep existing docs untouched, record deltas in the change record, and update the main docs only when closing the change.

### 1.4. Where each piece of information goes

Define each fact in one place only. Common mix-ups:

| Content | Put in | Do not put in |
| --- | --- | --- |
| Business rule for a single feature | SRS (`BR-NNN`) | SRD |
| Business rule shared across 2 or more features | SRD, `domain-model.md` (`GBR-NNN`) | Individual SRS files |
| User message shared across 2 or more features | Common Spec (`MSG-NNN`) | Individual SRS files |
| System-wide performance thresholds | SRD, `nfr.md` | SRS, Test Plan |
| API fields, data types, error codes | API contract | BD, DD |
| Table columns and indexes | DB design | BD, DD |
| Classes, functions, algorithms | DD | BD |
| Coding conventions for all features | TDD, playbook | DD, perspective |
| Current architecture | SAD | ADR (ADRs record the reason) |

---

## 2. Architecture and foundation

### 2.1. BRD (Business Requirements Document)

The client's original document describing the business problem, expected value, and project scope.

- **Location:** `system/brd/` (HLRs and other client requirement docs go here too).
- **Author:** client. The dev team does not edit or add technical content; the plugin only reads it.
- **Used for:** starting input for the SRD.
- **Usually includes:** background, business goals, stakeholders, in/out of scope, current and desired business workflows, constraints, and success criteria.
- **Note:** if the client changes requirements after sending the BRD, record the new decision in the relevant document's Open Questions. Later confirmed decisions override the original BRD.

### 2.2. SRD (System Requirements Definition)

Turns the BRD into a structured requirement set with IDs, giving SAD, SRS, and Test Plan one shared root to link back to.

- **Location:** `system/srd/` · **Skill:** `foundation`
- **When to write:** right after receiving the BRD or HLR, before designing the SAD.
- **Author / readers:** drafted by BrSE / BA; reviewed by client for scope confirmation; read by devs and QA for system context.
- **Input:** BRD, HLR, or requirements discussed in chat.

| File | Contents |
| --- | --- |
| `README.md` | Goals, scope, and Open Questions for the SRD set |
| `glossary.md` | Unified terminology: code names, display names, definitions, and terms to avoid |
| `function-list.md` | Feature list `SRD-FN-NNN`: actor, priority, source, and corresponding feature folder |
| `actors-permissions.md` | Actors `SRD-ACT-NNN` and permission matrix |
| `domain-model.md` | Core entities, state lifecycles, and shared business rules `GBR-NNN` |
| `external-systems.md` | External systems `SRD-EXT-NNN`: role, data exchange direction, and owning team |
| `nfr.md` | Non-functional requirements `SRD-NFR-NNN` with concrete metrics and test conditions |

- **Does not belong in SRD:** screen flows, field validations, or messages for a single feature (SRS); technology choices or service boundaries (SAD).
- **Note:** keep `function-list.md` at the level of features users can name. NFRs must be measurable — write "95% of requests respond under 1 second at 200 concurrent users", not "fast response".

### 2.3. SAD (Software Architecture Document)

Describes the overall system architecture: what components exist, what each owns, how they communicate, and why it is structured that way.

- **Location:** `system/sad/` · **Skill:** `foundation`
- **When to write:** after the SRD and before per-service TDDs.
- **Author / readers:** drafted by Tech Lead / Architect; read by devs and infrastructure engineers.
- **Input:** SRD. Without an SRD, provide at least core features, expected load, external systems, and fixed constraints.

| File | Contents |
| --- | --- |
| `README.md` | High-level diagram, module responsibilities, and Key Decisions table (reason, rejected options, ADR links) |
| `infrastructure.md` | Environments, infrastructure components, and protocols between them |
| `data-flows.md` | Key cross-service data flows and failure handling |
| `security.md` | Authentication, authorization, service-to-service security, secrets, and sensitive data |
| `observability.md` | Logging, tracing, metrics, and alerting conventions |

- **Does not belong in SAD:** coding conventions inside one service (TDD); per-API or per-table schemas (`interfaces/`); deployment commands or incident steps (`operations/`).
- **Note:** for hard-to-reverse choices (service split, database type, auth mechanism), Gemini presents 2–3 options and waits for you to choose.

### 2.4. TDD (Technical Design Document)

Technical blueprint and coding conventions for a single service. Gemini reads this before editing code, making it the highest-value foundation doc for existing codebases.

- **Location:** `services/{service}/tdd/` · **Skill:** `foundation`
- **When to write:** after SAD and before coding the first feature. Backend, web, and mobile apps are each separate services with their own TDD.
- **Author / readers:** drafted by the service's Tech Lead; read by new devs and AI agents when coding.
- **Input:** existing codebase (or chosen tech stack) and SAD.

| File | Contents |
| --- | --- |
| `README.md` | Service-specific technical decisions and Open Questions |
| `tech-stack.md` | Technologies, versions, approved libraries per task, and disallowed libraries |
| `code-structure.md` | Where each component type lives, naming rules, and allowed imports |
| `coding-conventions.md` | Coding rules with rationale and examples |
| `cross-cutting.md` | Auth, error handling, logging, config: how they work and where they live in code |
| `nfr.md` | Service-level targets derived from SRD NFRs, how to meet and measure them |
| `testing.md` | Automated test levels, tools, file locations, what to test, and what to mock |

Next to `tdd/` sits `services/{service}/README.md` with a short service overview and a "When to read which file" table. Gemini reads that first and opens only the files relevant to the current task.

- **Does not belong in TDD:** design of a single feature (DD); system-wide architecture (SAD).
- **Note:** document rules, not a file inventory. Quick test: if you add a new feature following conventions and do not need to edit the TDD, it is at the right level. (TDD here means Technical Design Document, not test-driven development.)

### 2.5. Playbook

Practical companion to the TDD: everyday commands, reference patterns, and Definition of Done.

- **Location:** `services/{service}/playbook/` · **Skill:** `foundation`
- **When to write:** after TDD, once the service has real code.
- **Readers:** devs and AI agents while coding.

| File | Contents |
| --- | --- |
| `commands.md` | Commands to install, run locally, test, and build (flag any unverified commands) |
| `patterns.md` | How to scaffold a new feature, reference code patterns, and anti-patterns with replacements |
| `exceptions.md` | Intentional deviations from conventions, why they exist, and when to remove them |
| `dod.md` | Definition of Done: criteria verifiable by running a command or inspecting a file |

- **Note:** deviations that are just technical debt belong in Open Questions, not `exceptions.md`.

### 2.6. Data Migration Plan

Plan for moving data from a legacy system to the new system without loss or corruption.

- **Location:** `system/data-migration/README.md` · **Skill:** `foundation`
- **When to write:** after SAD, only when replacing an existing system that holds data.
- **Author / readers:** drafted by Architect; reviewed by client and ops team.
- **Required input:** legacy data schema, SRD domain model, and allowed downtime window.
- **Contents:** scope and constraints; source-to-target entity mapping, transformation and cleansing rules; migration steps with estimated duration and rollback plan; verification criteria and sign-off owner.
- **Does not belong here:** column-level mappings and migration scripts (done during implementation).
- **Note:** list excluded entities along with why they are not migrated. Clearly identify the point of no return (where rollback is no longer possible) and the rollback plan before that point.

---

## 3. Feature specs and design

### 3.1. Common Spec

Conventions shared by two or more features so SRS, BD, and API contracts reference one definition instead of drifting apart.

- **Location:** `system/common-spec/` · **Skill:** `spec`
- **When to write:** before the first SRS, then expanded as new shared rules emerge.
- **Readers:** SRS/BD/API authors, designers, devs, QA.

| File | Contents |
| --- | --- |
| `screenflow.md` | Screen list `SCR-NNN`, entry points, allowed roles, and links to feature specs |
| `messages.md` | Shared user-facing messages `MSG-NNN` |
| `error-codes.md` | Common error codes, HTTP statuses, and accompanying messages |
| `code-master.md` | Shared lookup values such as statuses and categories |
| `validation-rules.md` | Shared validation and formatting rules `VAL-NNN` (dates, numbers, currency, lengths) |
| `i18n.md` | Supported languages, language detection, and fallback behavior for missing translations |

- **Does not belong in Common Spec:** messages or rules used by only one feature (SRS); business terminology (SRD `glossary.md`).

### 3.2. Brief

Quick hand-written notes from a dev capturing their understanding of a requirement before asking Gemini to draft the SRS. Optional, but it makes the first SRS draft much more accurate and helps reviewers spot key decisions fast.

- **Location:** `features/{feature}/brief.md`
- **Author / readers:** written by hand by a dev; read-only for the plugin. Read by Gemini when drafting SRS and by reviewers when cross-checking SRS.
- **How it differs from HLR:** HLR is the client's requirement doc in `system/brd/`. Brief does not replace HLR — it links to the relevant parts.
- **Keep it short** (around 50 lines max), with two sections:
  - **Context:** only if the requirements section would be hard to understand on its own.
  - **Requirements:** easy-to-misread points, ambiguous parts of the HLR and how you interpret them, extra requirements you propose, chosen approach when the HLR allows multiple options, and decisions confirmed with the client.
- **Does not belong in brief:** detailed flows, UI design, APIs, or DB tables (those belong in SRS, BD, and `interfaces/`).
- **Note:** once the SRS is approved, the SRS is the sole source of truth — do not treat the brief as authoritative anymore.

### 3.3. SRS (Software Requirements Specification)

Complete behavior of a feature from the end user's point of view. Serves as the acceptance baseline and the sole source for test cases.

- **Location:** `features/{feature}/srs.md`, wireframe images in `assets/` · **Skill:** `spec`
- **When to write:** at the start of every feature, before BD.
- **Author / readers:** BrSE / BA runs the skill; client confirms; devs and testers build and test against it.
- **Input:** HLR, brief, wireframes/mockups, SRD, and Common Spec.
- **Structure:**

| Section | Contents |
| --- | --- |
| Overview | Client request, scope and impact, local terms, navigation, permissions |
| Business Rules | `BR-NNN`: thresholds, limits, formulas with source attribution |
| Screen Specification | Per screen: wireframe `WF-NN`, UI elements `UI-NN`, functions `FR-NN` (triggers, main flow, branches, errors) |
| Error Messages | Feature-specific error messages `ERR-NNN` |
| Non-functional Requirements | Feature-specific performance, security, logging, compatibility rules |
| Open Questions | Unconfirmed points |

- **Compact mode:** ask to "write a compact SRS" or "use user stories" to keep only business rules and user stories with acceptance criteria.
- **Does not belong in SRS:** APIs, tables, or technical solutions (BD, `interfaces/`); system-wide rules (SRD, Common Spec).
- **Note:** every requirement must cite a source. Anything Gemini inferred goes into Open Questions — read that section carefully before approving.

### 3.4. BD (Basic Design)

High-level solution for an SRS: what technical problems must be solved, how to solve them, and how the main flows work.

- **Location:** `features/{feature}/bd.md` (one BD per SRS) · **Skill:** `spec`
- **When to write:** after the SRS is approved. Skip for simple features.
- **Author / readers:** dev runs the skill; Tech Lead approves; BrSE and client can read sections I and II to understand the approach; QA uses it as reference.
- **Input:** SRS, SAD, relevant service docs, `interfaces/`, and Common Spec.
- **Structure:**

| Section | Contents |
| --- | --- |
| I. Overview | Objectives and technical problems to solve |
| II. Solution | High-level approach, affected components, flow details (transactions, concurrency, partial failures) |
| III. Interfaces | APIs and DB tables used (linked to `interfaces/`), plus changes to live interfaces |
| IV. Risks and open questions | Risks, NFR approach, and Open Questions |

- **Does not belong in BD:** classes, functions, or SQL queries (DD); API fields or table columns (`interfaces/`); system-wide architecture (SAD).
- **BD vs DD detail level:** "Two managers may approve the same request simultaneously; only the first succeeds" belongs in BD. "Use `SELECT ... FOR UPDATE` in the repository" belongs in DD.

### 3.5. UI/UX Design

Design system, mockups, and prototypes provided by designers.

- **Location:** `interfaces/ui/` — shared tokens/components in `design-system/`, one subfolder per app or prototype (`web-admin/`, `mobile-app/`). Read-only for the plugin.
- **Used for:** input to SRS (UI components, navigation) and frontend implementation.
- **Should include:** interaction wireframes, screen mockups, design system (colors, typography, components), responsive layouts, and loading/empty/error states.
- **Note:** HTML prototypes work best because Gemini can read the DOM structure and mark individual UI components. Business behavior (what happens when a button is clicked) still belongs in the SRS.

### 3.6. API contract

Data agreement between API caller and provider so both teams can code and mock in parallel without waiting for each other.

- **Location:** `interfaces/contracts/api/{service}/` with `index.md` and one file per API named by action (e.g., `create-leave-request.md`) · **Skill:** `spec`
- **When to write:** usually alongside BD, or on its own when needed.
- **Readers:** devs on both sides and testers writing contract tests.
- **`index.md` contents:** service-wide API conventions (base path, auth, error format, pagination, date/time format, versioning) and API list.
- **Per-API file contents:** request and response schemas (type, required/optional, nullable, meaning), error codes and conditions, important behaviors, and examples.
- **Note:** do not edit a live API contract before coding. Record changes in BD or `scope.md` and update the contract when closing the change. If OpenAPI specs are generated from code, link to them instead of duplicating field tables.

### 3.7. DB design

Storage schema for a database.

- **Location:** `interfaces/databases/{database}/` with `erd.md` and `tables/{table_name}.md` · **Skill:** `spec`
- **When to write:** usually alongside BD, or on its own when needed.
- **Readers:** devs writing migrations/queries and Tech Lead reviewing schema design.
- **`erd.md` contents:** entity-relationship diagram, shared conventions (primary keys, audit columns, soft vs hard delete, naming), and table list.
- **Per-table file contents:** columns (type, nullable, default, constraints, meaning), indexes and the queries they serve, estimated volume and retention.
- **Does not belong in DB design:** migration ordering or rollback steps (DD); actual migration files (code).

### 3.8. Test Plan

Testing strategy for the whole project and criteria for release sign-off.

- **Location:** `testing/test-plan.md` (one per project) · **Skill:** `testcase`
- **When to write:** after SRD and before writing feature test cases in bulk.
- **Author / readers:** drafted by QA Lead; read by testers, dev leads, PM, and client at acceptance.
- **Input:** SRD, SAD, per-service `testing.md`, and `deployment.md`.
- **Contents:** test scope by feature group and risk level; test levels (who runs them and when); how NFRs are measured; environments and test data; entry/exit criteria; bug workflow; roles; and risks.
- **Does not belong in Test Plan:** day-by-day test schedules (track in PM tool); how to write unit tests (TDD).
- **Note:** list only test levels the team will actually execute. Including aspirational levels misleads readers into thinking those risks are covered.

### 3.9. Test Case

Manual test scenarios verifying that a feature behaves as specified in the SRS.

- **Location:** `features/{feature}/testcases/{name}.md`; Excel export creates `{name}-{version}.xlsx` · **Skill:** `testcase`
- **When to write:** right after the SRS is approved — no need to wait for code.
- **Author / readers:** tester runs the skill; QA Lead approves.
- **Input:** SRS. Gemini does not derive expected results from code, since code itself may have bugs.
- **Contents:** requirement summary, test coverage approach, out-of-scope notes, shared test data, and prioritized test cases linked to requirement IDs. Cases are grouped into: Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact.
- **Does not belong in Test Case:** unit or automated tests in code (`develop`); multi-feature flows (Test Suite).
- **Note:** ambiguous SRS points go into Open Questions with no test cases yet. Once answered, ask Gemini to update the test cases.

### 3.10. Test Suite

Test cases targeting bugs that only show up when multiple features or services are combined.

- **Location:** `testing/suites/{type}/{name}.md` · **Skill:** `testcase`
- **When to write:** once the involved features and services have approved specs.

| Type | What it verifies | Source |
| --- | --- | --- |
| `integration` | Boundaries between two services or external systems (timeouts, errors, duplicate responses) | SAD, API contract |
| `contract` | Request, response, error codes, and permissions match the API contract | API contract |
| `e2e` | End-to-end business flows spanning 2 or more features | Function list, SRS |
| `performance` | NFR thresholds under load | `nfr.md`, SRS |

- **Note:** anything verifiable within a single feature belongs in that feature's test cases.

---

## 4. Detail design and development

### 4.1. Change record

Every feature build, change request (CR), bug fix, or refactor gets its own change folder.

- **Location:** `changes/active/{change}/`, moved to `changes/archive/` when closed · **Skill:** `develop`
- **Naming:** `{type}-{number}-{slug}` (e.g., `cr-018-same-day-leave`). Types: `feat` (new feature), `cr` (behavior change on live feature), `bug`, `chore` (refactor, dependency upgrade).
- **Author / readers:** drafted by Gemini from a Tech Lead handoff perspective; approver reads before green-lighting code; dev or AI agent follows it during implementation.

| File | When created | Contents |
| --- | --- | --- |
| `scope.md` | Always | Goal, scope, Document Changes table (`D-NN`: current vs after change), and impact. Bug fixes also include root cause. Small changes fold design, steps, and verification directly into this file |
| `tasks.md` | Large changes | Ordered task list, done criteria per task, and final check |
| `qa.md` | Large changes with questions | Raised questions, proposed options, owner, and resolution |
| `reviews/` | After running review | Reports generated by `review` |

- **Note:** the Document Changes table in `scope.md` is the sole basis for updating SRS, API contracts, and DB design when closing the change — read it carefully before approving. Trivial edits (a copy tweak or single config line) do not need a change record.

### 4.2. DD (Detail Design)

Implementation design for one feature inside one service — detailed enough that a dev or AI agent can code it without making unilateral decisions that affect others.

- **Location:** `features/{feature}/dd/{service}.md` · **Skill:** `develop`
- **When to write:** before coding a new feature. Skip when the service simply follows an existing playbook pattern.
- **Author / readers:** drafted by Gemini from a senior dev perspective; read by the implementer; approved by Tech Lead.
- **Input:** SRS, BD, API contracts, DB design, service TDD and playbook, and current code.
- **Contents:** chosen approach and rejected alternatives; key files, classes, and functions; step-by-step flow logic, transactions, and locking; screens and state management (frontend); migrations, non-trivial queries, and caching; error handling, logging, or security specifics beyond the TDD; unit and integration test cases to write.
- **Does not belong in DD:** business rules (SRS); API fields or table columns (`interfaces/`); general coding conventions (TDD); full source code.
- **Note:** one page is enough for a small feature. For a CR on a live feature, put the design in `scope.md` and update DD only when closing the change.

### 4.3. Review report

Code review results for a change prior to merging.

- **Location:** `changes/active/{change}/reviews/{scope}-{YYMMDD-HHmm}.md`. If the code does not belong to a change, results are returned in chat · **Skill:** `review`
- **When created:** after coding is done, before closing the change and merging the PR.

| Section | Owner | Contents |
| --- | --- | --- |
| Code Review | Dev | Verified defects. ❌ (Critical, Required) must be fixed before merge; ⚠️ (Consider, Pre-existing, Nit, FYI) do not block merge |
| Domain Review | Dev | Items AI cannot verify on its own (undocumented domain rules, real integrations) for the dev to check off |
| Architecture Review | Tech Lead or peer reviewer | System-level questions and risks |

- **Note:** re-reviewing updates the existing report in place. The report speeds up human review; it does not replace it.

---

## 5. Deployment and operations

### 5.1. Deployment

How to release the system to each environment (staging, production, etc.).

- **Location:** `operations/deployment.md` · **Skill:** `foundation`
- **When to write:** once real deployment pipelines or configs exist. Without them, Gemini stops rather than inventing a process.
- **Readers:** devs and ops team.
- **Contents:** pipeline stages; release order across services, promotion gates, and rollback steps; environment variables and secrets (names and storage locations only — never actual values).

### 5.2. Runbook

Quick-reference guide for on-call engineers handling production incidents.

- **Location:** `operations/runbook.md` (system-wide) and `services/{service}/runbook.md` (per service) · **Skill:** `foundation`
- **When to write:** before launch, once services are running in a real environment.
- **Readers:** on-call engineers, ops team, and devs paged for support.
- **System runbook:** isolating the suspect service from symptoms, health checks, reading logs/traces, and incident playbooks.
- **Service runbook:** adds service-specific release procedures.
- **Note:** Gemini cannot run deploy or rollback commands to verify them. Ops engineers should dry-run the runbook before relying on it in an incident.

---

## 6. Technical decisions

Use these only for hard-to-reverse decisions, or decisions affecting 2 or more features or services. Record smaller decisions directly in DD or TDD.

```mermaid
flowchart LR
  SDD["SDD: compare options"] --> RFC["RFC: gather feedback"]
  RFC --> ADR["ADR: record decision"]
  SDD --> ADR
```

SDD and RFC are optional — if the team already knows what to choose, write the ADR directly. Active decisions are indexed in `decisions/README.md`.

### 6.1. SDD (Solution Design Document)

Weighs competing options for a technical problem so the decision maker can choose.

- **Location:** `decisions/sdd/sdd-{NNNN}-{slug}.md` · **Skill:** `decision`
- **When to write:** when the right option is unclear and picking wrong is expensive.
- **Author / readers:** drafted by Architect for the decision maker.
- **Contents:** problem statement; constraints and evaluation criteria; each option; comparison table and biggest risk per option; recommendation; and conclusion.
- **Note:** any numbers calculated by Gemini are labeled `estimate` along with the formula.

### 6.2. RFC (Request for Comments)

Presents a concrete proposal to affected teams for critique and sign-off before implementation.

- **Location:** `decisions/rfc/rfc-{NNNN}-{slug}.md` · **Skill:** `decision`
- **When to write:** when you have a specific proposal that needs buy-in across multiple teams.
- **Author / readers:** drafted by the proposer; reviewed by affected teams.
- **Input:** proposal, why change now, affected parties, required approvers, and feedback deadline.
- **Contents:** context; proposal details; what each team must do and by when; risks and rollback plan; alternatives; approval conditions; feedback table `FB-NN`; and conclusion.
- **Note:** Gemini does not distribute RFCs. Send it to the teams, collect their replies, and pass them back to Gemini to record.

### 6.3. ADR (Architecture Decision Record)

Records the final decision and its rationale so future teammates understand the context without re-litigating it. This is the single authoritative record of a decision.

- **Location:** `decisions/adr/adr-{NNNN}-{slug}.md` (one decision per file, roughly one page) · **Skill:** `decision`
- **When to write:** right after a decision is made.
- **Readers:** future devs and AI agents who can see what the code does, but not why it was built that way.
- **Input:** decision, rationale, and rejected options.
- **Contents:** context; decision; rejected options and why; consequences (including accepted trade-offs); and docs/code that must be updated to match.
- **Status:** `Proposed` (not yet finalized), `Accepted` (in effect), `Superseded` (replaced by a newer ADR), `Deprecated` (retired or rejected).
- **Note:** never edit an `Accepted` ADR. To change course, write a new ADR that supersedes it.
