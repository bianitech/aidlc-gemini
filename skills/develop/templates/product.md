---
name: product-{project name, kebab-case}
version: 1.0.0
description: {One-sentence summary of what the product/project is — do not repeat Section 1 Product Overview content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - This file is the **entry point** of the project's steering: always read this file; other steering files (`tech.md`, `structure.md`, `details/*.md`) are read only when the current work matches the "When to read" column in **Section 0 (Steering Map)**.
> - This is the **source of truth** for approved domain language. When conflicting with existing code/documentation → stop, report the mismatch, do not pick a winner.
> - Encounter a term not in **Section 3 (Glossary)** → stop and ask, do not infer.
> - When naming modules, folders, classes → use the exact terms from **Section 3 (Glossary)**, cross-reference with `structure.md`.
> - This file describes **WHAT** (domain, entities, general rules) — **HOW** to implement each feature is in spec files (`requirements.md` → `design.md` → `tasks.md`). Do not look for step-by-step instructions here.
> - This file belongs to one project (`{steering_dir}/{project}/`). Terms and `GBR-XXX` shared by several projects live in `overview.md` — reference them, do not redefine.
> - Global business rules in this file use IDs `GBR-XXX`. Feature specs express feature-specific rules as acceptance criteria and only reference `GBR-XXX`, without duplicating.
> - `[REQUIRED]` = must be filled completely. `[OPTIONAL]` = only fill when applicable.

---

## 0. Steering Map `[REQUIRED]`

<!--
List every other steering file of the project — tech.md, structure.md and each file in details/.
"When to read" must be specific so the agent can decide on its own whether it needs to read it.
Add/remove a details/ file → update this table at the same time.
-->

| File | Content | When to read |
| ---- | ------- | ------------ |
| `tech.md` | Stack, coding standards, forbidden patterns, security, Definition of Done | Writing, changing, reviewing code; adding a dependency |
| `structure.md` | Architecture, directory structure, layers, import rules, file placement rules | Writing, changing code (file placement, layers, imports); changing architecture |
| `details/[topic].md` |  |  |

---

## 1. Product Overview `[REQUIRED]`

<!--
3–5 sentences. Goal: AI understands the "big picture" — what the product does, for whom, why it exists.
Do not list features, do not include implementation details.
-->

**Product:** <!-- Name -->

**Description:** <!-- What it does, for whom, why it exists -->

**Problem statement:** <!-- Specific problem being solved -->

**Philosophy / Core values:** <!-- Design principles / measurable values -->

---

## 2. Actors `[REQUIRED]`

<!--
List who interacts with the system and their general permissions.
Do not include detailed access control rules (those belong in auth spec for each feature).
-->

| Actor | Description | General permissions | Cannot do |
| ----- | ----------- | ------------------- | --------- |
|       |             |                     |           |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

<!--
This is the MOST IMPORTANT section.
AI MUST use these exact terms in: variable names, class names, function names, API endpoints, DB columns.
- Only include core domain terms (used across many features). Terms specific to one feature → glossary in that feature's requirements.md.
- Use English for code identifiers, Vietnamese for descriptions.
- When multiple terms exist → pick one canonical term, list banned aliases in the last column.
-->

### Canonical Terms

| Term (EN) | Meaning | Short definition | Banned aliases |
| --------- | ------- | --------------- | -------------- |
|           |         |                 |                |

### Forbidden Terms

| Forbidden term | Use instead | Reason |
| -------------- | ----------- | ------ |
|                |             |        |

---

## 4. Domain Scope `[REQUIRED]`

<!--
Define clear boundaries so AI does not add features outside scope.
List external integrations so AI knows boundaries when calling/receiving data from other systems.
-->

**In-scope** — this system is responsible for:
-

**Out-of-scope** *(drop entirely if none — only list items easily mistaken as handled by this system; do not list obvious items)*:
-

**External integrations:** *(remove if none)*

| System | Role | Interaction direction |
| ------ | ---- | -------------------- |
|        |      |                      |

---

## 5. Global Business Rules `[OPTIONAL]`

<!--
Only include rules that apply ACROSS multiple features — rules AI needs to remember in ALL contexts.
Each rule must have a stable ID `GBR-XXX`.
Feature specs in `{specs_dir}/{spec}/details/{detail}/` express feature-specific rules as acceptance criteria and reference `GBR-XXX` when needed.

Correct examples: "All entities must have createdBy and updatedBy", "Soft delete applies system-wide"
Wrong examples: "Email must be unique when registering" (belongs in auth spec), "Order cannot be cancelled after SHIPPED" (belongs in order spec)

If a rule only applies to 1 feature → put it in that feature's spec, not here.
-->

| ID | Rule | Applies to | Feature specs reference |
| -- | ---- | ---------- | ----------------------- |
| GBR-001 |      |            |                         |

---

## 6. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering product.md as approved.
If none remain: write "None."
-->

- **OQ-01:** {Question}
