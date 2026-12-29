---
name: bd-{screen / feature name, kebab-case}
version: 1.0.0
description: "{One-sentence summary of this BD's scope and purpose}"
srs-ref: {spec_dir}/SRS.md
author: "{username}"
created-at: "{YYYY-MM-DD}"
updated-at: "{YYYY-MM-DD}"
reviewer: ""
reviewed-at: ""
status: draft
---

# BD: {Screen / Feature Name}

> **Intended readers:** BrSE, customer, leader.

---

# I. Overview

## 1. Tasks to Perform

1. {Business task 1}
2. {Business task 2}
3. {Business task 3}

> _List by business function, using SRS terminology (each item < 200 characters) — not implementation (no API calls, DB inserts, or service calls)._

## 2. Challenges / Problems

> **[CONDITIONAL]** Only create this section when the feature has technical/business challenges requiring a technical solution.
> Skip entirely for simple CRUD features.
> Describe PROBLEMS only — do not include solutions here.

- {Problem 1: what is difficult or risky, why a technical solution is needed}
- {Problem 2}

---

# II. Solution

## 1. High-Level Solution

### 1.1 Solution Overview

```mermaid
flowchart LR
    User[User]
    App[Web / Mobile]
    API[Application API]
    Service[Main Service]
    DB[(Database)]

    User --> App
    App --> API
    API --> Service
    Service --> DB
```

> _Diagram must show: who initiates processing, key components involved, where data flows, which external systems and DB/message/batch are involved (if any). No class/method/variable names in diagrams._

### 1.2 Solution Description

{Brief description of how the system operates. Preferred order: user performs → system checks → if valid system processes → system responds. Focus on how it solves the problem, not repeating requirements from SRS.}

### 1.3 Flow Overview

| Flow | Description | SRS Ref |
|------|-------------|---------|
| {Flow 1 name} | {Brief description of business flow} | FR-01 |
| {Flow 2 name} | {Brief description of business flow} | FR-02 |

---

## 2. Deployment Platform

### Application

- {Service/application to deploy}

### Database

- {DB to use, additional entities to create if any; plus cache / message queue / storage if any}

### External Service

> _Remove this section if no external services._

- {External service, communication protocol, authentication}

### Environment

| Environment | Description |
|-------------|-------------|
| Development | {Dev environment} |
| Staging | {Staging config} |
| Production | {Production config} |

> _Use real values. If value not yet decided → add to Open Issues instead of using `${CONFIG}`._

---

## 3. Data Object List

> _Only list roles and references to DB/API Design, do not repeat the full structure._

| Object | Role | Relationship / Changes | Reference |
|--------|------|----------------------|-----------|
| {Entity 1} | {Role in feature} | {Create / Update / Read} | DB Design |
| {Entity 2} | {Role in feature} | {Create / Update / Read} | DB Design |

---

## 4. Processing Flow Details

> _Each flow is an independent unit: all of the flow's information (data, API, transaction, error) stays within that flow, not split into a separate chapter._

### 4.1 Flow: {Business Name}

#### 4.1.1 Purpose

{Brief description of what business problem this flow solves.}

SRS: FR-01

#### 4.1.2 Happy Case

```mermaid
sequenceDiagram
    actor User as User
    participant App as Application
    participant Service as Service
    participant DB as Database

    User->>App: {Action}
    App->>Service: {Send request}
    Service->>DB: {Data operation}
    DB-->>Service: {Result}
    Service-->>App: {Response}
    App-->>User: {Display result}
```

{Briefly explain key steps. Use `sequenceDiagram` to show interaction or `flowchart` to show decisions. Do not narrate every line from the diagram.}

#### 4.1.3 Related Data

| Object | Before processing | After processing |
|--------|-----------------|-----------------|
| {Entity} | {State before} | {State after — use real values, e.g., `CONFIRMED`} |

> _Only describe data that changes in this flow, using real business values. Only draw a State Machine when the entity truly has many states or notable state-transition logic._

#### 4.1.4 Related APIs

> **[CONDITIONAL]** Only present when this flow has API calls. State important fields if clarification is needed (not the full schema).

| API | Method | Purpose |
|----|--------|---------|
| `/resource` | POST | {Purpose} |

#### 4.1.5 Related Batch / Job

> **[CONDITIONAL]** Only present when this flow has a batch/job.

**{Job Name}**

- Purpose: {What the job does}
- Schedule: {Schedule}
- Input: {Input}
- Output: {Output}
- Processing: {Key processing description and retry logic if any}

#### 4.1.6 Transaction Design

> **[CONDITIONAL]** Only write when flow has transactions or potential partial failure.

##### Transaction Boundary

{Describe transaction scope in plain language. E.g., "Creating Order and Order Items are performed within the same transaction. If either step fails, all newly created data is rolled back."}

##### Exception Flow

{Describe: which steps can fail, what state data is in on failure, how the system handles it.}

##### Retry / Fallback

> _Remove this section if flow has no retry/fallback._

{Describe retry/fallback with specific values. E.g., "Retry up to 3 times. Increasing intervals between retries. If still failing, keep status as PENDING."}

##### Concurrency Strategy

> _Remove this section if flow has no concurrent processing risk. Describe the specific problem and explain why the chosen technique solves it — do not just name the technique._

{Describe the specific problem first, then the solution. E.g., "Two requests may simultaneously update inventory for the same product. The system uses optimistic locking to ensure only one request succeeds. The other request receives a conflict result and performs the check again."}

#### 4.1.7 Error Case

| Scenario | Cause | Handling |
|----------|-------|---------|
| {Error 1} | {Cause} | {How the system handles it} |
| {Error 2} | {Cause} | {How the system handles it} |

> _Only list important errors that affect the flow. Complex error handling → describe further or link to a separate flow._

---

### 4.2 Flow: {Business Name 2}

> _Add flows following the same structure. Each flow is an independent unit._

---

# III. Design

> This section is primarily for developers. Only create subsections when there is content. Do not create empty headings.

## 1. Layer Architecture

> **[CONDITIONAL]** Write when module has multiple internal components or complex layers.

```mermaid
flowchart TD
    Controller[Controller]
    Application[Application Service]
    Domain[Domain Logic]
    Repository[Repository]
    External[External Service]

    Controller --> Application
    Application --> Domain
    Application --> Repository
    Application --> External
```

| Layer / Component | Key Responsibilities |
|------------------|---------------------|
| Controller | {Responsibilities} |
| Application Service | {Responsibilities} |
| Domain | {Responsibilities} |
| Repository | {Responsibilities} |

---

## 2. DB Design

> **[CONDITIONAL]** Write when feature has significant DB changes or usage.
> Logical level only — no physical schema, indexes, or partitions. Those belong in Detailed Design.

```mermaid
erDiagram
    ENTITY_A ||--|{ ENTITY_B : contains
    ENTITY_A {
        EntityAId id
        string name
        EntityAStatus status
    }
    ENTITY_B {
        EntityBId id
        EntityAId entityAId
        string data
    }
```

### Migration Strategy

> **[CONDITIONAL]** Write when there is a legacy system requiring data migration.

| Item | Description |
|------|-------------|
| Strategy | {Big bang / Phased / Parallel run} |
| Legacy data | {How it is handled} |
| Downtime required? | {Yes / No} |
| Post-migration validation | {What to verify} |

---

## 3. API Design

> **[CONDITIONAL]** Write when there are new or changed APIs.
> BD level: endpoint list + key fields. Full JSON schema / OpenAPI spec → Detailed Design.

| Method | Endpoint | Purpose |
|--------|---------|---------|
| POST | `/resource` | {Purpose} |
| GET | `/resource/{id}` | {Purpose} |

---

## 4. Batch / Job Design

> **[CONDITIONAL]** Write when there are batch/jobs to summarize at design level.

| Job | Purpose | Schedule | Input | Output |
|----|---------|---------|-------|-------|
| {Job Name} | {Purpose} | {Schedule} | {Input} | {Output} |

---

## 5. Other Services

> **[CONDITIONAL]** Write when the solution depends significantly on other services/systems.
> If a service was fully described in Part II, only reference it here — do not repeat.

| Service | Role | Communication |
|---------|------|--------------|
| {Service Name} | {Role in solution} | {REST / Message Queue / ...} |

---

# V. Risks

> Only create sections if there is content. Do not create empty headings.

## 1. Technical Risks

| ID | Risk | Impact | Solution / Mitigation |
|----|-----|--------|----------------------|
| BD-RISK-01 | {Specific risk} | {Actual impact} | {Solution / Mitigation} |

---

## 2. Security Notes / Solutions

> **[CONDITIONAL]** Only write when security affects the solution. Focus on solutions, not repeating requirements from SRS.

- {Specific security solution}

---

## 3. Performance Notes / Solutions

> **[CONDITIONAL]** Only write when performance is an issue or SRS has performance requirements. Use real values.

- {Specific performance solution with real values}

---

## 4. Scalability & Availability Solutions

> **[CONDITIONAL]** Only write when there are related requirements or risks.

- {Specific scalability/availability solution}

---

## 5. Open Issues

> Only list issues that cannot be decided at the time of BD creation and affect the solution.
> Do not use `TBD` or `${CONFIG}` to hide undecided choices.

| ID | Open Issue | Needs confirmation from |
|----|-----------|------------------------|
| BD-OI-01 | {Specific undecided issue} | {Customer / Dev Team / ...} |
