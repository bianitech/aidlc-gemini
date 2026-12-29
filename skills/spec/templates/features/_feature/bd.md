---
id: BD-{FEATURE}
type: bd
version: 1.0.0
status: draft
traces: [SRS-{FEATURE}, {SAD if any}]
read_when:
  - writing the detail design or code for {feature name}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# BD: {Feature name}

> **Intended readers:** BrSE, customer, leader.

# I. Overview

## 1. Work to be done

1. {Work in business terms, not technical operations}

## 2. Problems to solve

<!-- State only the problems, not the solutions yet. A simple function with no significant problem → remove this section. -->

- {What is difficult or risky, and why}

# II. Solution

## 1. Overall solution

```mermaid
flowchart LR
    U[User] --> A[Application] --> S[Service] --> D[(Database)]
```

{How the system operates, in order: what the user does, what the system checks, how it processes, how it responds. State clearly how each problem in I.2 is solved.}

| Flow | Content | SRS |
|---|---|---|
| {flow name} | {short description} | {FR-NN} |

## 2. Changed components

| Component | New / Modified / Reused | Responsibility in this feature |
|---|---|---|
| {service, job, external system} | {New / Modified / Reused} | {responsibility} |

## 3. Flow details

### 3.1 {Flow name} ({FR-NN})

```mermaid
sequenceDiagram
    actor U as User
    participant A as Application
    participant S as Service
    U->>A: action
    A->>S: request
    S-->>A: result
    A-->>U: display
```

{Explain the important steps, do not read the diagram aloud again.}

**Data changes**

| Object | Before | After |
|---|---|---|
| {entity} | {state} | {state} |

**Job:** {schedule, input, output; if the flow has no job, remove this line}

**Transaction, concurrency, retry**

<!-- Write only when the flow writes data or calls another system. State the problem first, then how it is solved, with the numbers that have been decided. -->

- {transaction scope; what happens to the data if an error occurs midway; two simultaneous requests; how many retries, and what is done after that}

**Error cases**

| Case | Cause | Handling |
|---|---|---|
| {error that affects the flow} | {cause} | {what the system does, what the user sees} |

# III. Interface

## 1. API

| API | New / Reused | Used for flow |
|---|---|---|
| {link to interfaces/contracts/api/...} | {New / Reused} | {flow} |

## 2. Data tables

| Table | New / Reused | Used for flow |
|---|---|---|
| {link to interfaces/databases/...} | {New / Reused} | {flow} |

## 3. Changes to live interfaces

<!-- An implemented interface file must not be edited before the code is done. None → remove this section. -->

| File | Current | Change | Impact on current consumers and existing data |
|---|---|---|---|
| {link} | {current} | {change} | {impact and how it is handled} |

# IV. Risks and open points

## 1. Risks

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| {RISK-NN} | {specific risk} | {impact} | {mitigation} |

## 2. Solutions for NFRs

| SRS | Solution |
|---|---|
| {SEC-NN, PERF-NN, SRD-NFR-NNN} | {solution, numbers} |

## 3. Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
