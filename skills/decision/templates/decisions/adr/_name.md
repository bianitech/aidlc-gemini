---
id: {ADR-NNNN}
type: adr
version: 1.0.0
status: Proposed
traces: [{SDD-NNNN, RFC-NNNN, SRD-NFR-NNN or user prompt}]
supersedes: []
superseded-by:
read_when:
  - {work that could easily break this decision unknowingly}
author: {git user.name}
created-at: {YYYY-MM-DD}
deciders:
decided-at:
---

# {ADR-NNNN}: {Decision, written as an affirmative sentence}

## Context

{The problem and constraints that force a decision, citing IDs if there are any. Enough for someone who was not in the discussion to understand.}

## Decision

{What is done, which parts of the system it applies to, which parts it does not apply to.}

**Reason:** {tied to the constraints in Context}

## Rejected options

| Option | Why rejected |
|---|---|
| {option} | {reason in the context of the project} |

## Consequences

- **Gained:** {what gets better}
- **Lost, technical debt:** {what must be accepted}
- **Revisit when:** {observable condition}

## Must match

| Document or code | What it must reflect |
|---|---|
| {path or id} | {content} |

## Open Questions

<!-- If there are none, remove this section. -->

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
