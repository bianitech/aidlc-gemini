---
name: overview-{system name, kebab-case}
version: 1.0.0
description: {1-sentence summary of what the system is}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# overview.md — System Big Picture

> **Agent Instructions:**
>
> - Read this file **before** a project's steering. Use the table in **Section 2** to determine `{project}`, then read `{project}/product.md` (entry point); the project's other steering files are read per Section 0 (Steering Map) of `product.md`.
> - This file only holds content true for several projects or the relationships between them. Details of a single project live in `{project}/`.
> - `{project}/` contradicts this file → `{project}/` wins for that project; tell the user so it gets fixed.
> - **Limit: under 100 lines** (including frontmatter). Over the limit → move details down into `{project}/`.

---

## 1. System

<!-- 2–4 sentences: what the system does, for whom, what problem it solves. No feature list. -->

## 2. Projects

<!--
One row per project. Project column = the `{project}` directory name (kebab-case, no `_`), also a value in the `projects` field of spec documents.
Code: path from the project root, or the repo name if it lives in another repo. Stack: one line, details in `{project}/tech.md`.
-->

| Project | Role | Stack | Code |
|---------|------|-------|------|
| <!-- web-admin --> | <!-- Admin site for staff --> | <!-- React + Vite --> | <!-- apps/web-admin --> |

## 3. Relationships between projects

<!-- Who calls whom, over what channel (REST, gRPC, queue, shared DB…), with what data. One line per relationship. Drop this section if there is only one project. -->

- <!-- web-admin → api: REST /api/v1, JWT auth -->

## 4. Shared terms `[OPTIONAL]`

<!-- Only terms used in ≥ 2 projects. Terms of a single project → `{project}/product.md`. -->

| Term | Meaning |
|------|---------|
| <!-- Order --> | <!-- … --> |

## 5. Shared global rules `[OPTIONAL]`

<!-- Rules that apply to ≥ 2 projects, IDs `GBR-XXX` must not collide with the `GBR` in any `{project}/product.md`. -->

- **GBR-001:** <!-- … -->

## 6. Shared conventions `[OPTIONAL]`

<!-- Conventions every project must follow: git flow, API versioning, i18n, logging, security… One line each; details in `{project}/tech.md`. -->

## Open Questions

None.
