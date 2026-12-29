---
id: SAD
type: sad
version: 1.0.0
status: draft
traces: [SRD]
read_when:
  - need to understand which components the system consists of
  - adding or splitting a service
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SAD: {System name}

## Architecture overview

{Architecture style and reason for the choice, citing `SRD-NFR` or constraints.}

```mermaid
flowchart LR
    A[Component A] -->|protocol| B[Component B]
```

## Module

| Module | Responsibility | Does not do | Service |
|---|---|---|---|
| {name} | {responsibility} | {work easily misplaced here} | {implementing service} |

## Key decisions

| Decision | Reason | Rejected options | ADR |
|---|---|---|---|
| {decision} | {reason} | {options and why they were rejected} | {link if there is one} |

## Documents in the SAD

<!-- index:start -->
<!-- index:end -->

## Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
