---
id: SRD-DOMAIN
type: srd
version: 1.0.0
status: draft
traces: [{source}]
read_when:
  - adding an entity or changing relationships between entities
  - writing business logic shared by several features
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Domain model

Conceptual level. Columns and data types are in `interfaces/databases/`.

```mermaid
erDiagram
    ENTITY_A ||--o{ ENTITY_B : "relationship"
```

## Entity

| Entity | Meaning | States |
|---|---|---|
| {term in the glossary} | {meaning} | {the states and their transition order; leave empty if there are none} |

## Shared business rules

Contains only rules that apply to two or more features.

| ID | Rule | Applies to | Source |
|---|---|---|---|
| {GBR-NNN} | {rule} | {entity or function group} | {source} |
