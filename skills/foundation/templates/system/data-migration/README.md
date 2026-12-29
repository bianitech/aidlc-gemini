---
id: MIGRATION
type: data-migration
version: 1.0.0
status: draft
traces: [SRD-DOMAIN, SAD]
read_when:
  - working with data of the old system
  - preparing to migrate or roll back data
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Data Migration Plan

## Scope and constraints

- **Source system:** {name, database type, volume}
- **Allowed downtime:** {duration, source}

## Mapping

| Source entity | Target entity | Volume | Transformation, cleansing | Not migrated because |
|---|---|---|---|---|
| {source} | {target} | {row count} | {rule} | {reason, if not migrated} |

## Strategy

{All at once / in batches / running in parallel. Reason for the choice.}

| Step | Task | Expected duration | Rollback |
|---|---|---|---|
| 1 | {task} | {duration} | {how to roll back, or: Point of no return} |

## Verification

| Check | Acceptance criterion | Decision maker |
|---|---|---|
| {e.g. total row count} | {threshold} | {role} |

## Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
