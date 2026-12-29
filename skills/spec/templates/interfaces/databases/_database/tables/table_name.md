---
id: TBL-{DATABASE}-{TABLE}
type: db
version: 1.0.0
status: draft
traces: [DB-{DATABASE}, {SRS-FEATURE#FR-NN}]
read_when:
  - reading, writing or modifying the {table_name} table
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# {table_name}

{One sentence: what each row of the table represents.}

## Columns

| Column | Type | Null | Default | Constraints | Meaning |
|---|---|---|---|---|---|
| {name} | {data type} | {Yes / No} | {value} | {PK / FK to which table, what happens on delete / UNIQUE / CHECK / personal data} | {meaning; a status column lists its values} |

## Index

| Name | Columns | Type | Query served |
|---|---|---|---|
| {name} | {columns} | {UNIQUE / regular} | {query} |

## Volume and retention

<!-- Remove this section if the table is small and kept forever. -->

- {Expected number of rows, partitioning, retention period, seed data}
