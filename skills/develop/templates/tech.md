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
Agent MUST use these libraries instead of looking for alternatives.
Adding a new package: must have clear justification, do not add if stdlib or existing library is sufficient.
-->

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |
|         |         |         |                |

**Banned packages:**

| Package | Use instead | Reason |
| ------- | ----------- | ------ |
|         |             |        |

**Dependency policy:**

- Pin exact version for security-sensitive packages (auth, crypto)
- Commit lockfile to git (`package-lock.json` / `yarn.lock` / `pnpm-lock.yaml` / `pubspec.lock` / `Podfile.lock`...)
- Run appropriate audit tool before each release (`npm audit` / `cargo audit` / `pip-audit`...)

---

## 3. Coding Standards `[REQUIRED]`

<!--
Agent must follow this entire section when generating code.
Adjust naming conventions to the actual project language.
-->

### Naming Conventions

| Type              | Convention | Example |
| ----------------- | ---------- | ------- |
| File              |            |         |
| Class / Component |            |         |
| Interface / Type  |            |         |
| Function / Method |            |         |
| Variable          |            |         |
| Constant          |            |         |
| Enum              |            |         |

<!--
Suggestions by language:
  TypeScript/JS : file kebab-case, class PascalCase, fn camelCase, const UPPER_SNAKE
  Python        : file snake_case, class PascalCase, fn snake_case, const UPPER_SNAKE
  Swift/Kotlin  : file PascalCase, class PascalCase, fn camelCase, const camelCase
  Dart/Flutter  : file snake_case, class PascalCase, fn camelCase, const camelCase
-->

### Formatting

```
Package manager:  [npm / yarn / pnpm / pip / pub / cargo / ...] — pick 1, DO NOT mix
Indentation:      [2 / 4] spaces  (or tabs if language requires)
Line length:      max [100 / 120 / 80] characters
Quotes:           [single / double]
Semicolons:       [yes / no]  (if applicable)
Trailing comma:   [always / es5 / never]  (if applicable)
```

### Import / Module Order

```
1. Platform / language built-ins
2. Third-party packages
3. Internal — absolute (path alias / barrel)
4. Internal — relative
5. Assets / styles (if applicable)

Blank line between each group. DO NOT mix groups.
```

### Error Handling

```
✅ Use custom error class / typed error with error code
✅ Catch specific errors — do not catch-all and ignore
✅ Re-throw errors that cannot be handled
✅ Show user-friendly errors at UI layer, log details at service layer
❌ DO NOT swallow errors silently (empty catch block)
❌ DO NOT use null/undefined to represent errors at internal boundaries — use Result type, typed error, or throw per project convention
```

### Logging

```
Levels: error (needs immediate fix) | warn (recoverable) | info (business event) | debug (dev only)

✅ Structured logging with context (userId, requestId, screen name...)
✅ Log at service/domain layer — do not log at UI component level
❌ DO NOT log sensitive data (password, token, PII, payment info)
❌ DO NOT use console.log / print in production code — use logger service
```

### Input Validation

```
✅ Validate all external input at entry point (API handler / form submit / deep link param)
✅ Use schema validation library — do not validate manually with if/else
✅ Sanitize output when rendering dynamic content (XSS prevention)
❌ DO NOT trust input from client / external source without validation
```

### Async / Concurrency

```
✅ Use async/await (or language-equivalent idiom) — do not use nested callbacks
✅ Parallelize when operations have no interdependencies
✅ Handle loading / error state clearly at UI
❌ DO NOT use unnecessary sequential await — wastes time
❌ DO NOT block main thread / UI thread with heavy computation
```

### Type Safety

```
✅ Enable strict mode (TypeScript strict / Swift strict concurrency / Kotlin non-null by default...)
✅ Do not use any / dynamic / Object when avoidable
✅ Optional chaining and null-safe operators
❌ DO NOT force unwrap / non-null assertion unless clearly justified with a comment
```

### Comment Rules

- Write comments explaining **WHY**, not WHAT — good code explains WHAT by itself
- Public API / exported functions need doc comments if behavior is not self-evident
- TODO must include ticket: `// TODO(#123): Implement rate limiting`
- Do not comment out dead code — delete it, git tracks history

---

## 4. Forbidden Patterns `[REQUIRED]`

<!--
Agent MUST absolutely avoid these patterns.
Add additional patterns specific to the project's language / framework.
-->

| Pattern                       | Use instead                | Reason                   |
| ----------------------------- | -------------------------- | ------------------------ |
| `any` / dynamic type          | Specific type or `unknown` | Loses type safety        |
| Hardcode secrets / API keys   | Environment variables      | Security risk            |
| `console.log` / `print` debug | Logger service             | No structure/level       |
| String concatenation for SQL  | Parameterized queries      | SQL injection            |
| Catch-all error swallowing    | Explicit error handling    | Errors get hidden        |
| Mutable shared/global state   | Scoped / immutable state   | Race condition / bugs    |
| Sync I/O on main thread       | Async alternatives         | Blocking UI / event loop |
| `eval()` / dynamic code exec  | —                          | Security + performance   |

**Code smells to avoid:**

- **God function / God component:** > 50 lines of logic → split
- **Deep nesting:** > 3 levels → extract function or early return
- **Magic numbers/strings:** `if (status === 3)` → use enum/constant
- **Duplicated logic:** copy-paste > 3 times → extract utility / hook / helper
- **Prop drilling > 3 levels** (frontend): use context / state management

**Deprecated patterns in this project:**

| Old pattern | New pattern | Reason |
| ----------- | ----------- | ------ |
|             |             |        |

---

## 5. Security Standards `[REQUIRED]`

- Validate ALL external input at entry point (API handler, form submit, CLI args, deep link, background job payload)
- Parameterized queries for all DB operations when project has a database
- Rate limiting on public endpoints when project has backend/API
- Sanitize output when rendering dynamic HTML / deep link content

**Secrets:**

```
✅ Store in environment variables / secret manager / keychain
✅ Rotate regularly
❌ DO NOT commit to git (including in comments)
❌ DO NOT log (including masked)
❌ DO NOT hardcode in source code or bundle
❌ DO NOT pass via URL parameters
```

**Auth:**

```
✅ Access token short-lived [e.g. 15 minutes], refresh token long-lived [e.g. 7 days]
✅ Password: bcrypt / argon2, salt rounds ≥ 12, never store plaintext
✅ HTTPS only on staging and production
✅ Certificate pinning for mobile app (if applicable)
```

---

## 6. Definition of Done `[REQUIRED]`

<!--
Agent checks this list before considering a task "done".
Add / remove items based on project type.
-->

**Code quality:**

- [ ] No type errors (typecheck passes)
- [ ] No lint errors (lint passes)
- [ ] No `any` / dynamic type, no debug logs, no hardcoded secrets
- [ ] No magic numbers — use enum/constant

**Testing:**

- [ ] Unit tests for new business logic
- [ ] Integration / E2E / Widget tests for new flows
- [ ] Coverage does not drop below threshold

**UI / UX (if applicable):**

- [ ] Responsive / adaptive across target screen sizes
- [ ] Loading state and error state handled
- [ ] Basic accessibility (labels, contrast, keyboard nav)

**Documentation:**

- [ ] New env vars / config added to `.env.example` or config template
- [ ] Breaking changes noted in commit message
- [ ] Public API / exported functions have doc comments if needed

**Security:**

- [ ] Input validation complete
- [ ] No sensitive data logged
- [ ] Dependency audit has no new critical/high issues

---

## 7. Testing Standards `[OPTIONAL]`

### Framework

```
Unit test:    [Jest / Vitest / XCTest / JUnit / pytest / ...]
E2E / UI:     [Playwright / Cypress / Detox / Espresso / XCUITest / ...]
Coverage:     [Istanbul / c8 / llvm-cov / ...]
Target:       [80%] overall, [100%] for critical business logic
```

### Naming Convention

```
describe('<Unit/Component/Screen name>', () => {
  describe('<method/action>', () => {
    it('should <expected result> when <condition>', () => { ... });
    it('should <throw/show error> when <invalid condition>', () => { ... });
  });
});
```

### Mock Rules

```
✅ Mock external dependencies (DB, HTTP, third-party services, native APIs)
✅ Mock at the boundary of the unit — do not mock internal implementation
✅ Test behavior, not implementation
❌ DO NOT mock internal modules of the unit being tested
❌ DO NOT test only that a mock was called without asserting the result
```

---

## 8. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering tech.md as approved.
If none remain: write "None."
-->

-
