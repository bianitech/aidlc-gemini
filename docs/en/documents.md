# Document types

[← README](../../README.md) | [Process](process.md) | [Skill usage guide](usage.md)

Each section below explains which question a document type answers, where it lives, who writes it, who reads it, what it contains and which documents it is easily confused with. Paths are relative to `docs/`.

## Table of contents

- [1. Overview](#1-overview)
  - [1.1. Quick reference](#11-quick-reference)
  - [1.2. How the documents relate](#12-how-the-documents-relate)
  - [1.3. Living documents and change records](#13-living-documents-and-change-records)
  - [1.4. What goes where](#14-what-goes-where)
- [2. Architecture and foundation](#2-architecture-and-foundation): [BRD](#21-brd-business-requirements-document), [SRD](#22-srd-system-requirements-definition), [SAD](#23-sad-software-architecture-document), [TDD](#24-tdd-technical-design-document), [Playbook](#25-playbook), [Data Migration Plan](#26-data-migration-plan)
- [3. Functional specification and design](#3-functional-specification-and-design): [Common Spec](#31-common-spec), [Brief](#32-brief), [SRS](#33-srs-software-requirements-specification), [BD](#34-bd-basic-design), [UI/UX Design](#35-uiux-design), [API contract](#36-api-contract), [DB design](#37-db-design), [Test Plan](#38-test-plan), [Test Case](#39-test-case), [Test Suite](#310-test-suite)
- [4. Detailed design and development](#4-detailed-design-and-development): [Change record](#41-change-record), [DD](#42-dd-detail-design), [Review report](#43-review-report)
- [5. Deployment and operations](#5-deployment-and-operations): [Deployment](#51-deployment), [Runbook](#52-runbook)
- [6. Technical decisions](#6-technical-decisions): [SDD](#61-sdd-solution-design-document), [RFC](#62-rfc-request-for-comments), [ADR](#63-adr-architecture-decision-record)

---

## 1. Overview

### 1.1. Quick reference

| Document | Scope | Question it answers | Skill |
| --- | --- | --- | --- |
| BRD | Whole system | Why do it, and how far does it go? | Provided by the customer, the plugin only reads it |
| SRD | Whole system | What must the system do? | `foundation` |
| SAD | Whole system | How is the system divided into parts, and why? | `foundation` |
| TDD | One service | Which framework and conventions does code in this service follow? | `foundation` |
| Playbook | One service | How do you work with this service day to day? | `foundation` |
| Data Migration Plan | Whole system | How is the old data moved over? | `foundation` |
| Common Spec | Whole system | Which conventions are shared by the features? | `spec` |
| Brief | One feature | How does the dev understand this requirement? | Written by hand by the dev, the plugin only reads it |
| SRS | One feature | What does the customer want? | `spec` |
| BD | One feature | How is it solved, at overview level? | `spec` |
| UI/UX Design | Whole system, screens | What does the UI look like and how does it respond? | Provided by the designer, the plugin only reads it |
| API contract | One API | How do the two sides call each other? | `spec` |
| DB design | One database | How is data stored? | `spec` |
| Test Plan | Whole system | How is testing done, and when can we release? | `testcase` |
| Test Case | One feature | Does this feature match its specification? | `testcase` |
| Test Suite | Several features, services | Do the parts work correctly together? | `testcase` |
| Change record | One round of changes | What does this round do, and which documents must change? | `develop` |
| DD | One feature in one service | How is it coded? | `develop` |
| Review report | One round of changes | Can the code be merged yet? | `review` |
| Deployment, Runbook | Whole system, service | How do we release and handle incidents? | `foundation` |
| SDD | One problem | What are the options and their trade-offs? | `decision` |
| RFC | One proposal | Do the parties agree? | `decision` |
| ADR | One decision | What was decided, and why? | `decision` |

Not every project needs all of them. Create only documents with real content; for a small project, TDD, SRS and test cases are usually enough.

### 1.2. How the documents relate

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

- **Trace upward:** a lower document records its sources in the `traces` field and cites the IDs of the upper document instead of copying its content.
- **Separate "what" from "how":** BRD, SRD and SRS describe what the system must do. SAD, TDD, BD and DD describe how the system does it.
- **Fix the interfaces before coding:** once the API contract and DB design are approved, the teams write their DD and code in parallel without waiting for each other.

### 1.3. Living documents and change records

`docs/` is divided into three groups by life cycle; the AI configuration lives separately in `.aidlc/` so that `docs/` can be handed over to the customer.

| Group | Directory | Life cycle |
| --- | --- | --- |
| Living documents | `system/`, `interfaces/`, `services/`, `features/`, `testing/`, `operations/` | Describe the current system, edited in place when the system changes |
| Decisions | `decisions/` | Kept forever; a new decision replaces an old one, never overwrites it |
| Change records | `changes/` | Exist while the work is in progress, archived once closed; can be left out at handover |

Documents for parts that have **not been coded yet** are written directly in `features/` and `interfaces/` and distinguished by `status`. For parts **already running**, the documents stay as they are; changes are written in the change record and the documents are updated only when the change is closed.

### 1.4. What goes where

Each piece of content is defined in only one place. Common mix-ups:

| Content | Goes in | Not in |
| --- | --- | --- |
| A rule that is true for only one feature | SRS (`BR-NNN`) | SRD |
| A rule that applies to two or more features | SRD, `domain-model.md` (`GBR-NNN`) | Each SRS |
| A message used by two or more features | Common Spec (`MSG-NNN`) | Each SRS |
| System-wide performance thresholds | SRD, `nfr.md` | SRS, test plan |
| Fields, data types and error codes of an API | API contract | BD, DD |
| Columns and indexes of a table | DB design | BD, DD |
| Classes, functions, algorithms | DD | BD |
| Coding conventions for every feature | TDD, playbook | DD, perspective |
| The architecture in use | SAD | ADR (the ADR keeps the reasons) |

---

## 2. Architecture and foundation

### 2.1. BRD (Business Requirements Document)

The business problem, the value delivered and the project scope, provided by the customer.

- **Location:** `system/brd/`. HLR and other requirement documents from the customer also go here.
- **Writer:** the customer. The development team does not add technical content, and the plugin only reads it.
- **Used to:** serve as the origin of the SRD.
- **Usually contains:** context, business goals, stakeholders, scope (in, out), current and desired business processes, constraints, success criteria.
- **Note:** if the customer changes their mind after sending the BRD, record the conclusion in the Open Questions of the related document. A later conclusion overrides the BRD.

### 2.2. SRD (System Requirements Definition)

Turns the BRD into a set of requirements with IDs, so that the SAD, SRS and Test Plan all trace back to one place.

- **Location:** `system/srd/` · **Skill:** `foundation`
- **When to write:** right after the BRD or HLR is available, before the SAD.
- **Writer and readers:** written as a BA. The customer reads it to confirm; devs and QA read it to know the scope.
- **Input:** BRD, HLR or requirements you state in the conversation.

| File | Contents |
| --- | --- |
| `README.md` | Goals, scope, Open Questions of the whole set |
| `glossary.md` | Agreed terms: name in code, display name, definition, words not to use |
| `function-list.md` | List of functions `SRD-FN-NNN`: actor, priority, source, matching feature directory |
| `actors-permissions.md` | Actors `SRD-ACT-NNN` and the permission matrix |
| `domain-model.md` | Main entities, states, shared business rules `GBR-NNN` |
| `external-systems.md` | External systems `SRD-EXT-NNN`: role, data direction, managing organization |
| `nfr.md` | Non-functional requirements `SRD-NFR-NNN` with metrics and measurement conditions |

- **Not in the SRD:** screen flows, validation and messages of one function (SRS); technology and how services are divided (SAD).
- **Note:** the function list stops at the level of functions that users can name. Non-functional requirements must be measurable: write "95% of requests under 1 second with 200 concurrent users", not "fast response".

### 2.3. SAD (Software Architecture Document)

The architecture picture: which parts the system has, what each is responsible for, how they communicate and why they are divided that way.

- **Location:** `system/sad/` · **Skill:** `foundation`
- **When to write:** after the SRD, before the TDD of each service.
- **Writer and readers:** written as an architect. Read by tech leads, devs and the infrastructure team.
- **Input:** SRD. Without an SRD, at least the main functions, load scale, external systems and fixed constraints are needed.

| File | Contents |
| --- | --- |
| `README.md` | Overview diagram, modules and responsibilities, Key decisions table (reason, rejected options, ADR) |
| `infrastructure.md` | Environments, infrastructure components, protocols between components |
| `data-flows.md` | Main data flows across services, handling when a step fails |
| `security.md` | Authentication, permission checks, communication between services, secrets, sensitive data |
| `observability.md` | Logs, traces, metrics, alerts |

- **Not in the SAD:** coding conventions inside a service (TDD); the schema of each API or table (`interfaces/`); deploy commands and incident handling (`operations/`).
- **Note:** for decisions that are hard to change later (dividing services, database type, authentication mechanism), Gemini presents 2–3 options and waits for you to choose.

### 2.4. TDD (Technical Design Document)

The technical framework and coding conventions of one service. Gemini reads this set before editing code, so it is the most worthwhile foundation document for a project that already has code.

- **Location:** `services/{service}/tdd/` · **Skill:** `foundation`
- **When to write:** after the SAD, before coding the first feature. Backend, web and mobile apps are all services and each has its own TDD.
- **Writer and readers:** written as the service's tech lead. Read by new devs and AI agents.
- **Input:** existing code or the chosen stack, SAD.

| File | Contents |
| --- | --- |
| `README.md` | Technical decisions of the service, Open Questions |
| `tech-stack.md` | Technologies, versions, which library to use for which job and libraries not to use |
| `code-structure.md` | Each component type: where it goes, how it is named, what it may import |
| `coding-conventions.md` | Coding conventions with reasons and examples |
| `cross-cutting.md` | Authentication, error handling, logging, config: the approach and the entry point in code |
| `nfr.md` | Targets of the service, derived from the NFRs in the SRD, how to meet and measure them |
| `testing.md` | Automated test levels, tools, locations, what to test, what to mock |

Next to `tdd/` is `services/{service}/README.md`: an introduction to the service and the "When to read which file" table. Gemini reads this file first, then opens only the files needed for the current work.

- **Not in the TDD:** the design of a specific feature (DD); the overall architecture (SAD).
- **Note:** record rules, not a list of what currently exists. The test: after adding a feature that follows the conventions, the TDD is still correct without edits. TDD here does not mean test-driven development.

### 2.5. Playbook

The practical companion to the TDD: commands to run, sample code to follow, conditions for being done.

- **Location:** `services/{service}/playbook/` · **Skill:** `foundation`
- **When to write:** when the service has real code, after the TDD.
- **Readers:** devs and AI agents, while coding.

| File | Contents |
| --- | --- |
| `commands.md` | Commands to install, run, test and build; commands not tried yet are clearly marked |
| `patterns.md` | Scaffolding a new feature, sample code, patterns not to use and their replacements |
| `exceptions.md` | Places that deliberately differ from the conventions, the reason, when to remove them |
| `dod.md` | Definition of Done: conditions that can be checked with a command or by looking at a file |

- **Note:** if a deviation is technical debt, record it in Open Questions, not in `exceptions.md`.

### 2.6. Data Migration Plan

How to move data from the old system to the new one without loss or errors.

- **Location:** `system/data-migration/README.md` · **Skill:** `foundation`
- **When to write:** after the SAD, only when there is an old system to replace.
- **Writer and readers:** written as an architect. Read by the customer and the operations team.
- **Required input:** the old data structure, the domain model in the SRD, the allowed system downtime.
- **Contents:** scope and constraints; mapping of source entities to targets, transformation and cleansing; migration steps with durations, rollback; how to verify, and who decides whether it passes.
- **Not in this document:** column-by-column mapping and migration scripts, which are done during implementation.
- **Note:** entities that are not migrated must still be listed with the reason. The point of no return and the rollback plan before that point must be identified.

---

## 3. Functional specification and design

### 3.1. Common Spec

Conventions used by two or more features, so that SRS, BD and API documents refer to them instead of each defining its own.

- **Location:** `system/common-spec/` · **Skill:** `spec`
- **When to write:** before the first SRS, then extended as new shared content appears.
- **Readers:** writers of SRS, BD and API documents; designers; devs; QA.

| File | Contents |
| --- | --- |
| `screenflow.md` | List of screens `SCR-NNN`, how to reach them, roles allowed in, matching specification |
| `messages.md` | User-facing messages `MSG-NNN` |
| `error-codes.md` | Shared error codes, HTTP status, accompanying message |
| `code-master.md` | Shared value lists: statuses, categories |
| `validation-rules.md` | Shared validation rules and formats `VAL-NNN`: date and time, numbers, money, length |
| `i18n.md` | Supported languages, how the language is chosen, handling of missing translations |

- **Not in the Common Spec:** messages and rules used by only one feature (SRS); business terms (the SRD glossary).

### 3.2. Brief

The dev's understanding of the requirements, written before asking Gemini to write the SRS. Optional, but with a brief the SRS is closer to what was intended and reviewers quickly grasp the key decisions.

- **Location:** `features/{feature}/brief.md`
- **Writer and readers:** written by hand by the dev, the plugin only reads it. Gemini reads it when writing the SRS; reviewers read it to compare with the SRS.
- **Different from the HLR:** the HLR is the customer's requirements, stored in `system/brd/`. The brief does not replace the HLR, it only links to the relevant parts.
- **What to write**, at most about 50 lines, in 2 sections:
  - **Context:** only when the requirements would be hard to understand on their own.
  - **Requirements:** points that are easy to misunderstand; points where the HLR is vague and how you understand them; requirements you propose adding; the option chosen when the HLR allows several approaches; what has been discussed with the customer.
- **Not in the brief:** detailed flows, UI design, API, tables. These belong in the SRS, BD and `interfaces/`.
- **Note:** once the SRS is approved, the SRS is the source of truth and the brief is no longer used as a basis.

### 3.3. SRS (Software Requirements Specification)

The behavior of one feature as seen by the end user. It is the acceptance standard and the only source for writing test cases.

- **Location:** `features/{feature}/srs.md`, wireframe images in `assets/` · **Skill:** `spec`
- **When to write:** at the start of each feature, before the BD.
- **Writer and readers:** the BrSE / BA runs the skill. The customer confirms; devs and testers work from it.
- **Input:** HLR, brief, wireframes or mockups, SRD, common spec.
- **Contents:**

| Section | Includes |
| --- | --- |
| Overview | Customer requirements, scope and impact, feature-specific terms, navigation, permissions |
| Business Rules | `BR-NNN`: thresholds, limits, formulas, with sources |
| Screen Specification | Each screen: wireframe `WF-NN`, UI components `UI-NN`, functions `FR-NN` (trigger, main flow, branches and errors) |
| Error Messages | `ERR-NNN`: error messages specific to the feature |
| Non-functional Requirements | Specific requirements for performance, security, logging, compatibility |
| Open Questions | Points not confirmed yet |

- **Compact version:** ask to "write a compact SRS" or to write it "as user stories", and the SRS contains only business rules and user stories with acceptance criteria.
- **Not in the SRS:** API, tables, technical solutions (BD, `interfaces/`); shared rules (SRD, common spec).
- **Note:** every requirement must have a source. Anything Gemini inferred itself is in Open Questions; read that section before approving.

### 3.4. BD (Basic Design)

The overall solution for one SRS: which problems must be solved, how they are solved and how processing flows.

- **Location:** `features/{feature}/bd.md`, one BD per SRS · **Skill:** `spec`
- **When to write:** after the SRS is approved. A simple feature can skip the BD.
- **Writer and readers:** the dev runs the skill. The tech lead approves; the BrSE and customer read parts I and II to understand the solution; QA uses it as a reference.
- **Input:** SRS, SAD, documents of the related services, `interfaces/`, common spec.
- **Contents:**

| Part | Includes |
| --- | --- |
| I. Overview | Work to do, problems to solve |
| II. Solution | Overall solution, changed components, details of each flow: transactions, concurrency, failures midway |
| III. Interface | APIs and tables used (links to `interfaces/`), changes to live interfaces |
| IV. Risks and open points | Risks, solutions for NFRs, Open Questions |

- **Not in the BD:** classes, functions, SQL statements (DD); fields, columns (`interfaces/`); the overall architecture (SAD).
- **Example of the level of detail:** "Two managers may approve the same request; the system accepts only the first" belongs in the BD. "Use `SELECT ... FOR UPDATE` in the repository" belongs in the DD.

### 3.5. UI/UX Design

The design system, mockups and prototypes made by the designer.

- **Location:** `interfaces/ui/`: a shared `design-system/`, and one directory per app or prototype (`web-admin/`, `mobile-app/`). The plugin only reads it.
- **Used to:** provide input for the SRS (UI components, navigation) and for UI code.
- **Should have:** wireframes of the interaction flow, mockups of each screen, design system (colors, typography, components), layouts for each screen size, loading, empty and error states.
- **Note:** HTML files give the best results, because Gemini can read the structure and annotate each component. Behavior (what happens when a button is clicked) must still be written in the SRS.

### 3.6. API contract

The data contract between the caller and the callee, so that both sides can code and mock in parallel.

- **Location:** `interfaces/contracts/api/{service}/`: `index.md` and one file per API, named after the action (`create-leave-request.md`) · **Skill:** `spec`
- **When to write:** in the same pass as the BD; can also be requested separately.
- **Readers:** devs on both sides, testers writing contract tests.
- **Contents of `index.md`:** the service's shared conventions (base path, authentication, error format, pagination, time, version) and the list of APIs.
- **Contents of each API:** request, response (type, required, nullable, meaning), error codes and when they occur, behavior to know about, examples.
- **Note:** for an API already running, do not edit the file before coding. Write the change in the BD or `scope.md`, and update the API only when closing the change. If the API has an OpenAPI file generated from code, link to it instead of copying the field table.

### 3.7. DB design

The storage structure of one database.

- **Location:** `interfaces/databases/{database}/`: `erd.md` and `tables/{table_name}.md` · **Skill:** `spec`
- **When to write:** in the same pass as the BD; can also be requested separately.
- **Readers:** devs writing migrations and queries; the tech lead approves.
- **Contents of `erd.md`:** relationship diagram, shared conventions (primary keys, audit columns, soft or hard delete, naming), list of tables.
- **Contents of each table:** columns (type, null, default, constraints, meaning), indexes and the queries they serve, volume and retention period.
- **Not in the DB design:** migration order, how to roll back (DD); migration files (code).

### 3.8. Test Plan

How the whole project is tested and the conditions for release.

- **Location:** `testing/test-plan.md`, one file per project · **Skill:** `testcase`
- **When to write:** after the SRD, before writing test cases in bulk.
- **Writer and readers:** written as a QA lead. Read by testers, the dev lead and the PM; the customer reads it at acceptance.
- **Input:** SRD, SAD, `testing.md` of each service, `deployment.md`.
- **Contents:** scope by function group and risk level; test levels, who does them and when they run; how NFRs are measured; environments; data; entry and exit criteria; defect management; roles; risks.
- **Not in the Test Plan:** day-by-day schedules (kept in the project management tool); how to write unit tests (TDD).
- **Note:** list only the test levels the team really performs. Listing extra ones makes readers think a risk has been tested.

### 3.9. Test Case

Scenarios for testers to run manually, checking whether a feature matches its SRS.

- **Location:** `features/{feature}/testcases/{name}.md`, exported to Excel as `{name}-{version}.xlsx` · **Skill:** `testcase`
- **When to write:** after the SRS is approved, without waiting for code.
- **Writer and readers:** the tester runs the skill, the QA lead confirms.
- **Input:** SRS. Gemini does not take expected results from the code, because the code may be wrong.
- **Contents:** requirement summary, coverage strategy, what is not tested here, shared data, list of test cases with priorities and matching requirement IDs. Test cases are split into groups: Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact.
- **Not in the Test Case document:** unit tests and automated tests (code, via `develop`); flows across several features (Test Suite).
- **Note:** points the SRS leaves unclear stay in Open Questions and have no test cases yet. Once they are answered, ask Gemini to update the file.

### 3.10. Test Suite

Test cases for problems that appear only when the parts are put together.

- **Location:** `testing/suites/{type}/{name}.md` · **Skill:** `testcase`
- **When to write:** when the related features and services have approved specifications.

| Type | What to check | Source |
| --- | --- | --- |
| `integration` | The connection between two services or with an external system: the other side is slow, fails or returns duplicates | SAD, API contract |
| `contract` | Requests, responses, error codes and permissions match the contract | API contract |
| `e2e` | Business flows across two or more features | Function list, SRS |
| `performance` | NFR thresholds under load | `nfr.md`, SRS |

- **Note:** anything that can be fully checked within one feature belongs in that feature's test cases.

---

## 4. Detailed design and development

### 4.1. Change record

Each feature implementation, requirement change, bug fix or refactoring is a change with its own directory.

- **Location:** `changes/active/{change}/`, moved to `changes/archive/` once closed · **Skill:** `develop`
- **Name:** `{type}-{number}-{slug}`, e.g. `cr-018-same-day-leave`. The types are `feat` (new feature), `cr` (change to existing behavior), `bug`, `chore` (refactoring, version upgrades).
- **Writer and readers:** written as a tech lead assigning work. The approver reads it before allowing coding; devs or AI agents work from it.

| File | When it exists | Contents |
| --- | --- | --- |
| `scope.md` | Always | Goal, scope, Document changes table (`D-NN`: current, after the change), impact. A bug also has the root cause. A small change also includes the design, steps and how to verify |
| `tasks.md` | Large change | Ordered tasks, done condition of each task, final check |
| `qa.md` | Large change with questions | Questions, proposed options, who answers, answers |
| `reviews/` | A review has been run | Reports from `review` |

- **Note:** the Document changes table is the only basis for updating the SRS, API and tables when closing the change, so read it carefully when approving. A very small change (one text, one config value) does not need a change record.

### 4.2. DD (Detail Design)

How to code one feature in one service, detailed enough for a dev or AI agent to do it without having to decide anything that affects others.

- **Location:** `features/{feature}/dd/{service}.md` · **Skill:** `develop`
- **When to write:** before coding a new feature. Skip it when the service only follows patterns already in the playbook.
- **Writer and readers:** written as a senior dev. Read by whoever codes; the tech lead approves.
- **Input:** SRS, BD, API contract, DB design, the service's TDD and playbook, current code.
- **Contents:** approach and rejected options; main files, classes and functions; processing steps of each flow, transactions and locking; screens and state (frontend); migrations, difficult queries, cache; errors, logging and security that differ from the TDD; cases that need unit tests and integration tests.
- **Not in the DD:** business rule content (SRS); fields, columns (`interfaces/`); general coding conventions (TDD); the full code.
- **Note:** a one-page DD is enough for a small feature. For a CR on a running feature, the design goes in `scope.md` and the DD is updated only when closing the change.

### 4.3. Review report

The code review result of one change.

- **Location:** `changes/active/{change}/reviews/{scope}-{YYMMDD-HHmm}.md`. For code that belongs to no change, the result is given in chat · **Skill:** `review`
- **When it exists:** after coding is done, before closing the change and merging.

| Part | Used by | Contents |
| --- | --- | --- |
| Code Review | Dev | Verified issues. ❌ Critical, Required must be fixed before merging; ⚠️ Consider, Pre-existing, Nit, FYI do not block merging |
| Domain Review | Dev | Points AI cannot confirm itself; the dev checks and ticks them |
| Architecture Review | Tech lead or peer reviewer | Questions from a system perspective |

- **Note:** on a re-review, Gemini updates that same report. The report supports reviewers, it does not replace them.

---

## 5. Deployment and operations

### 5.1. Deployment

How to bring the system to each environment.

- **Location:** `operations/deployment.md` · **Skill:** `foundation`
- **When to write:** when a real pipeline or deploy configuration exists. Without one, Gemini stops because there is not enough basis.
- **Readers:** devs, the operations team.
- **Contents:** pipeline stages; release order between services, conditions for moving to the next step, rollback; environment variables and secrets (only names and where they are stored, not values).

### 5.2. Runbook

Instructions for the person on call when the system has an incident.

- **Location:** `operations/runbook.md` for the whole system, `services/{service}/runbook.md` for each service · **Skill:** `foundation`
- **When to write:** before release, when the system already runs in a real environment.
- **Readers:** the person on call, the operations team, devs called in to help.
- **Contents of the system runbook:** narrowing down the suspected service from the symptoms, health checks, how to view logs and traces, handling each incident.
- **Contents of a service runbook:** also how to release that service on its own.
- **Note:** Gemini does not run deploy or rollback commands to verify them. The operators need to try them before relying on the runbook.

---

## 6. Technical decisions

Used when a decision is hard to reverse, or affects two or more features or services. Small decisions are recorded directly in the DD or TDD.

```mermaid
flowchart LR
  SDD["SDD: compare options"] --> RFC["RFC: collect feedback"]
  RFC --> ADR["ADR: record the decision"]
  SDD --> ADR
```

SDD and RFC are optional. If you already know what to choose, write the ADR directly. The lookup table of decisions still in effect is in `decisions/README.md`.

### 6.1. SDD (Solution Design Document)

Compares the options for a problem so that the person with authority can choose.

- **Location:** `decisions/sdd/sdd-{NNNN}-{slug}.md` · **Skill:** `decision`
- **When to write:** when you do not know which option to choose and choosing wrong is costly.
- **Writer and readers:** written as an architect, for the decision maker to read.
- **Contents:** problem; constraints and criteria; each option; comparison table and biggest risk; recommendation; conclusion.
- **Note:** figures Gemini calculated itself are marked `estimate` along with how they were calculated.

### 6.2. RFC (Request for Comments)

Puts a proposal to the affected teams for critique before the work starts.

- **Location:** `decisions/rfc/rfc-{NNNN}-{slug}.md` · **Skill:** `decision`
- **When to write:** when there is a concrete proposal and several parties need to agree.
- **Writer and readers:** written by the proposer, read by the affected teams.
- **Input:** the proposal, why the change is needed now, affected parties, who must agree, feedback deadline.
- **Contents:** context; proposal; what each party must do and by which date; risks and how to go back; other options; approval conditions; feedback table `FB-NN`; conclusion.
- **Note:** Gemini does not send the RFC itself. You send it to the parties, then give the feedback to Gemini to record.

### 6.3. ADR (Architecture Decision Record)

Records a decision that has been made and its reasons, so that people who come later do not reopen the debate from scratch. This is the only place where decisions are recorded.

- **Location:** `decisions/adr/adr-{NNNN}-{slug}.md`, one file per decision, about one page · **Skill:** `decision`
- **When to write:** as soon as the decision is made.
- **Readers:** future devs and AI agents, who can read the code but do not know the reasons.
- **Input:** the decision, the reasons, the rejected options.
- **Contents:** context; decision; rejected options and why; consequences, including what must be given up; places that must match in documents and code.
- **Status:** `Proposed` (not decided yet), `Accepted` (in effect), `Superseded` (replaced by another ADR), `Deprecated` (retired or rejected).
- **Note:** the content of an `Accepted` ADR is not edited. To change the decision, write a new ADR that replaces it.
