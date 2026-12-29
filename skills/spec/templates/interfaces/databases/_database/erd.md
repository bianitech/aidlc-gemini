---
id: DB-{DATABASE}
type: db
version: 1.0.0
status: draft
traces: [{SRD-DOMAIN or SRS}]
read_when:
  - adding a table or changing relationships between tables in {database}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# ERD: {database}

- **Type, version:** {e.g. PostgreSQL 16}
- **Owning service:** {the service that may write; other services only read or have no access}

```mermaid
erDiagram
    table_a ||--o{ table_b : "relationship"
```

## Common conventions

| Topic | Convention |
|---|---|
| Primary key | {data type, how it is generated} |
| Audit columns | {column names, data types} |
| Data deletion | {soft delete or hard delete} |
| Time | {data type, time zone} |
| Naming | {rule} |

## Table list

<!-- index:start -->
<!-- index:end -->

## Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
