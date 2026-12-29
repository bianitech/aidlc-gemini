---
name: tech-{project name, kebab-case}
version: 1.0.0
description: {One-sentence summary — main language/framework of the stack, do not repeat Core Stack table content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# tech.md — Tech Stack & Coding Standards

> **Agent Instructions:**
>
> - Read this file **before generating any code**.
> - All code output must conform to **Section 3 (Coding Standards)** and **Section 4 (Forbidden Patterns)**.
> - Need to add a package → check **Section 2 (Approved Libraries)** first. If not listed → ask, do not add on your own.
> - Unsure about a pattern → check the code samples in `details/` if `product.md` Section 0 (Steering Map) lists them, before deciding.
> - Before implementing business logic → read `product.md` Section 5 (Global Business Rules) and feature spec to know which rules to enforce.
> - Before creating a new file → read `structure.md` Section 6 (File Placement Rules) to place it correctly.
> - This file defines **HOW TO CODE** — business domain and feature spec reside in `product.md` and spec files.
> - `[REQUIRED]` = must be filled completely. `[OPTIONAL]` = only fill when applicable.

---

## 1. Tech Stack `[REQUIRED]`

<!--
Fill according to the actual project type. Remove unused rows.
Pin exact version when critical, range when flexible.
Agent uses this section to avoid using APIs/syntax from different versions.

Suggestions by project type:
  Backend/API  : Language + Runtime + Framework + Database + ORM
  Frontend SPA : Language + Framework + State Management + Styling
  SSR          : Language + Framework (Next.js / Nuxt / SvelteKit...) + Data Fetching
  Mobile       : Language + Framework (React Native / Flutter / Swift / Kotlin)
  Desktop      : Language + Framework (Electron / Tauri / .NET MAUI / SwiftUI)
-->

### Core Stack

| Component          | Technology | Version | Notes |
| ------------------ | ---------- | ------- | ----- |
| Language           |            |         |       |
| Runtime / Platform |            |         |       |
| Framework          |            |         |       |
| UI Library         |            |         |       |
| State Management   |            |         |       |
| Styling            |            |         |       |
| Data Fetching      |            |         |       |
| Database           |            |         |       |
| ORM / Query        |            |         |       |
| Cache              |            |         |       |
| Auth               |            |         |       |

> Remove rows not applicable to the project.

### Build & Tooling

| Tool | Config file | Command |
| ---- | ----------- | ------- |
|      |             |         |
|      |             |         |
|      |             |         |

### Commands

```bash
# Setup
[command]       # e.g. npm install / flutter pub get / pod install

# Development
[command]       # e.g. npm run dev / flutter run / npm run storybook

# Build
[command]       # e.g. npm run build / flutter build apk

# Preview / Production
[command]       # e.g. npm run preview / npm run start:prod

# Quality gates (run before commit)
[command]       # lint
[command]       # type check
[command]       # test
[command]       # e2e / integration test (if applicable)
```

---

## 2. Approved Libraries `[REQUIRED]`

<!--
Agent MUST use these libraries instead of looking for alternatives. Adding a new package: ask first.
-->

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |

**Banned packages:** *(remove if none)*

| Package | Use instead | Reason |
| ------- | ----------- | ------ |
|         |             |        |

---

## 3. Coding Standards `[REQUIRED]`

<!--
ONLY record the project's OWN conventions — taken from existing code, lint/format config, or team decisions.
DO NOT copy generic best practices the AI already knows (clean code, SOLID, async/await, type safety, OWASP...):
this file is loaded into every session, generic content only dilutes the context.
Each convention comes with a short reason. Remove sub-sections with no project-specific convention.
-->

### Naming Conventions

| Type              | Convention | Example |
| ----------------- | ---------- | ------- |
| File              |            |         |
| Class / Component |            |         |
| Function / Method |            |         |
| Constant          |            |         |

### Formatting

<!-- Record the tool + config file (e.g. "Prettier — .prettierrc") instead of re-listing every rule the tool already enforces. -->

### Error Handling

<!-- The project's standard error format: error class / error code / response shape, where errors are caught and mapped. -->

### Logging

<!-- Logger used in the project, required fields (e.g. requestId), level convention if different from the default. -->

### Other conventions

<!-- Other project-specific conventions (state management, async, types...) — only when the project has a specific choice. -->

---

## 4. Forbidden Patterns `[REQUIRED]`

<!--
Specific patterns banned IN THIS PROJECT (e.g. "calling the API directly in a component — use a hook in api/"),
with the replacement. Do not list common anti-patterns (any, eval, SQL concat...).
-->

| Pattern | Use instead | Reason |
| ------- | ----------- | ------ |
|         |             |        |

**Deprecated patterns in this project:** *(remove if none)*

| Old pattern | New pattern | Reason |
| ----------- | ----------- | ------ |
|             |             |        |

---

## 5. Security Standards `[REQUIRED]`

<!--
The project's security decisions: auth mechanism (token, session, TTL), where input is validated, how secrets are managed,
compliance requirements. No project-specific decision → write "Per the stack's general best practices."
-->

-

---

## 6. Definition of Done `[REQUIRED]`

<!--
Conditions for a task to be "done" in this project: commands that must pass (lint, typecheck, test), coverage threshold,
mandatory doc/config updates. Record the specific commands from Section 1 — Commands.
-->

- [ ]

---

## 7. Testing Standards `[OPTIONAL]`

```
Unit test:    [Jest / Vitest / XCTest / JUnit / pytest / ...]
E2E / UI:     [Playwright / Cypress / Detox / Espresso / XCUITest / ...]
Coverage:     [threshold if the project has one]
```

<!-- Project-specific conventions for test naming, mocks, test data — only when the project has them. -->

---

## 8. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering tech.md as approved.
If none remain: write "None."
-->

- **OQ-01:** {Question}
