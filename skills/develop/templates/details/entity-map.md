---
name: entity-map-{project name, kebab-case}
version: 1.0.0
description: Domain entities, lifecycle states and relationships — read when designing data model/schema, adding or changing entities
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Entity Map

<!--
Goal: AI knows which entities exist, how they relate, and which states are valid.
This is a HIGH-LEVEL domain map — not a DB schema, not a per-feature design.
Entity names use the exact terms in product.md Section 3 (Glossary).

Only include:
✅ Entity name + short description (1 sentence)
✅ State lifecycle if entity has states (draft / active / archived...)
✅ Relationships and cardinality between entities

Do NOT include here:
❌ Detailed attribute tables → belong in DB schema / feature spec
❌ Detailed transition rules (who can transition which state, conditions) → belong in feature spec
❌ Per-attribute validation rules → belong in feature spec
❌ Business rules → product.md Section 5 if spanning multiple features, otherwise belong in feature spec
-->

## Entities

| Entity | Description | States (if any) |
| ------ | ----------- | --------------- |
|        |             |                 |

## Relationships

| Relationship | Cardinality | Notes |
| ------------ | ----------- | ----- |
|              |             |       |
