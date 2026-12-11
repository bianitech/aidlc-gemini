---
name: structure-{project name, kebab-case}
version: 1.0.0
description: {One-sentence summary — project type + main architecture pattern, do not repeat Section 1 Architecture Overview content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - When creating new files → check **Section 6 (File Placement Rules)**.
> - When importing modules → check **Section 5 (Import & Dependency Rules)** to avoid circular dependencies.
> - When naming files/folders → check **Section 6 (Naming Conventions)**.
> - When adding a new feature → use **Section 10 (Feature Scaffolding)** to set up the file skeleton per pattern; detailed implementation order is in `tasks.md` of the feature spec.
> - When naming modules/folders → use exact terms from `product.md` Section 3 (Glossary) — do not invent names.
> - When writing code in files → follow coding standards in `tech.md` Section 3.
> - This file defines **WHERE** (structure, file locations, dependencies) — business domain is in `product.md`, coding standards are in `tech.md`.
> - This file describes structural **rules** (module types, layers, placeholders), not a list of existing modules/features. Special cases live in `details/`, listed in `product.md` Section 0 (Steering Map).
> - `[REQUIRED]` = must be filled completely. `[OPTIONAL]` = only fill when applicable.

---

## 0. Project Type `[REQUIRED]`

<!--
Declare the project type so agent reads correct context in subsequent sections.
-->

```
Project Type: [Backend API | Frontend SPA | SSR Web App | Mobile App | Desktop App | Monorepo]
Language:     [TypeScript | Dart | Swift | Kotlin | Python | ...]
```

---

## 1. Architecture Overview `[REQUIRED]`

### Pattern

```
Pattern:  [Monolith | Modular Monolith | Microservices | Serverless | Client-only]
Style:    [Layered | Clean Architecture | DDD | Hexagonal | MVC | MVVM | BLoC | Flux/Redux]
```

**Rationale:**

<!--
Example: "Modular Monolith + Layered. Small team < 5 devs, low traffic in early phase.
Modules are separated so they can be extracted to microservices later if scaling is needed."
-->

### Architecture Diagram

<!--
Text diagram showing main components and data flow direction.

Backend:
  [Client] → [API Gateway] → [App Server: Module A, Module B, Shared] → [DB | Cache | Queue]

Frontend SPA:
  [Browser] → [React App] → [Feature Modules] → [API calls]
                          → [Shared / Design System]

SSR (Next.js):
  [Browser] → [Next.js Server] → [Server Components] → [DB / External APIs]
                               → [Client Components]
                               → [API Routes / Server Actions]

Mobile (Flutter/RN):
  [UI] → [BLoC/ViewModel] → [UseCase] → [Repository] → [Remote DS | Local DS]

Desktop (Electron/Tauri):
  [Renderer/WebView] ←IPC→ [Main Process] → [Native APIs | File System | Local DB]
-->

```
[Fill with actual diagram]
```

### Main Components

| Component | Role | Technology |
| --------- | ---- | ---------- |
|           |      |            |

---

## 2. Directory Structure `[REQUIRED]`

<!--
MUST have inline comments explaining the purpose of each folder.
Replace the tree below with the actual project structure — keep `# [description]` comments on each line.

⚠️ LISTING DEPTH RULES:
- List to FOLDER level, do not list individual feature files.
- Use `[domain]/` or `[feature]/` as placeholder for feature modules — do not enumerate each feature.
- Only list files when they are CORE INFRASTRUCTURE files (main.ts, app.tsx, pubspec.yaml...).
- Feature-specific files (UserController, OrderService...) are products of following this structure — not declared here.
- Do not list existing feature/module names (auth/, orders/...) — adding a new feature must not make this tree wrong or incomplete.
- The tree must have room for component types not yet present in the code but reasonable to extend to (e.g. background jobs, external integrations) if the architecture already points that way.

✅ CORRECT (list folder skeleton + placeholder):
  src/modules/[domain]/       # Each domain has structure: controllers/ services/ repositories/
  src/shared/

❌ WRONG (list feature-specific files):
  src/modules/auth/controllers/UserController.ts
  src/modules/auth/services/AuthService.ts

─── TEMPLATE A: Backend API (NestJS / Express / FastAPI / ...) ────────────────
project-root/
├── src/
│   ├── modules/                  # Feature modules — one folder per business domain
│   │   └── [domain]/             # Structure within each domain: controllers/ services/ repositories/ dto/ entities/
│   ├── shared/                   # Shared code, no domain-specific business logic
│   │   ├── guards/
│   │   ├── middlewares/
│   │   ├── filters/
│   │   ├── pipes/
│   │   ├── decorators/
│   │   └── utils/
│   ├── config/
│   ├── database/
│   │   ├── migrations/           # DO NOT modify already-applied files
│   │   └── seeds/
│   └── main.ts
├── test/                         # E2E tests
├── docs/
├── scripts/
├── .env.example
└── docker-compose.yml

─── TEMPLATE B: Frontend SPA (React / Vue / Angular) ─────────────────────────
project-root/
├── src/
│   ├── features/                 # Feature modules
│   │   └── [feature]/            # Structure within each feature: components/ hooks/ store/ api/ types/ index.ts
│   ├── shared/
│   │   ├── components/           # Reusable UI components
│   │   ├── hooks/
│   │   └── utils/
│   ├── app/
│   │   ├── router/
│   │   ├── store/                # Root store
│   │   └── App.tsx
│   ├── assets/
│   └── styles/
├── tests/                        # E2E tests
└── package.json

─── TEMPLATE C: SSR Web App (Next.js / Nuxt / Remix) ─────────────────────────
project-root/
├── src/
│   ├── app/                      # File-based routing
│   │   ├── (public)/             # Route groups — each group has page.tsx + layout.tsx
│   │   ├── (auth)/
│   │   ├── api/                  # API Route Handlers
│   │   └── layout.tsx
│   ├── features/
│   │   └── [feature]/            # Structure within each feature: components/ hooks/ actions/ types/
│   ├── shared/
│   │   ├── components/
│   │   └── utils/
│   └── server/                   # Server-only code
│       ├── db/
│       ├── services/
│       └── auth/
├── public/
└── package.json

─── TEMPLATE D: Mobile App (Flutter / React Native) ──────────────────────────
project-root/
├── lib/                          # Flutter (or src/ for RN)
│   ├── features/
│   │   └── [feature]/            # Structure within each feature: data/ domain/ presentation/
│   │       ├── data/             # datasources/ models/ repositories/
│   │       ├── domain/           # entities/ repositories/ usecases/
│   │       └── presentation/     # bloc/ pages/ widgets/
│   ├── core/                     # Shared across entire app
│   │   ├── network/
│   │   ├── storage/
│   │   ├── error/
│   │   └── constants/
│   ├── shared/
│   │   ├── widgets/
│   │   └── theme/
│   └── main.dart
├── test/
├── assets/
└── pubspec.yaml

─── TEMPLATE E: Desktop App (Electron / Tauri) ────────────────────────────────
project-root/
├── src/
│   ├── main/                     # Main process
│   │   ├── ipc/                  # IPC handlers
│   │   ├── services/             # Native services (infrastructure, do not list individual service files)
│   │   └── database/
│   ├── renderer/                 # Renderer process (Web app — use Template B)
│   └── preload/                  # Secure bridge between main and renderer
├── resources/
└── package.json
-->

```
[Replace with actual directory tree — delete template comments above after choosing]
```

### Key Rules

- [Rule 1 — e.g.: "Each business domain = 1 folder in modules/"]
- [Rule 2 — e.g.: "Feature only exports via index.ts — do not import deep into internal files"]

---

## 3. Module Responsibilities `[REQUIRED]`

<!--
Agent uses this section to know which module type to implement new features in.
Each row is a module TYPE (feature module, shared, core, app shell...), not each existing module.
Specific module names = terms in product.md Glossary — no mapping table needed here.
-->

| Module type      | Does                             | Does NOT do            | May depend on                   |
| ---------------- | -------------------------------- | ---------------------- | ------------------------------- |
| `[feature]`      |                                  |                        |                                 |
| `shared`         | Utilities, shared components     | Domain-specific logic  | Does not depend on any feature  |
|                  |                                  |                        |                                 |

### Dependency Graph

<!--
Rule: dependency must be a DAG — no cycles. Draw by module type / layer.

Backend:  [app] → [feature] → [shared] → [core]
Frontend: [app shell] → [feature] → [shared]
Mobile:   [presentation] → [domain] ← [data]
-->

```
[Draw actual dependency graph]
```

---

## 4. Layer Definitions `[REQUIRED]`

<!--
Agent uses this section to know which layer to place logic in.
Choose the appropriate model, delete unused parts.

─── Backend (Layered) ────────────────────────────────────────
Controller → Service → Repository → Database

Layer        | Contains                          | Does NOT contain
Controller   | Parse req, validate, call service | Business logic, DB calls
Service      | Business rules, orchestration     | HTTP context, direct DB queries
Repository   | DB queries, data mapping          | Business rules, HTTP context

─── Frontend (Feature-based) ─────────────────────────────────
Page → Component → Hook/Store → API Layer

Layer     | Contains                      | Does NOT contain
Page      | Compose layout, route setup  | Business logic, raw API calls
Component | Render UI, handle events     | Direct store mutations, API calls
Hook/Store| State management, effects    | UI rendering
API Layer | HTTP calls, data transform   | Business logic, UI state

─── Mobile (Clean Architecture) ──────────────────────────────
Presentation → Domain (UseCase) → Data (Repository → DataSource)

Layer        | Contains                        | Does NOT contain
Presentation | UI, BLoC/ViewModel             | Business rules, DB/API calls
Domain       | Entities, UseCases, Interfaces | Framework deps, implementation
Data         | Repository impl, DataSource    | UI logic, business rules
-->

```
[Fill with actual layer diagram]
```

| Layer | Contains | Does NOT contain |
| ----- | -------- | ---------------- |
|       |          |                  |

**Dependency direction:**

```
✅ [A] → [B] → [C]
❌ [C] → [A] (reverse direction)
❌ [A] ↔ [B] (circular)
```

---

## 5. Import & Dependency Rules `[REQUIRED]`

### Path Convention

```typescript
// ✅ Absolute imports using path alias (cross-module)
import { UserService } from '@/features/users';
import { Button } from '@/shared/components/Button';

// ✅ Relative imports only within same module/folder
import { CreateUserDto } from './dto/create-user.dto';

// ❌ Deep relative path cross-module
import { UserService } from '../../../features/users/services/user.service';
```

### Path Aliases

```json
// tsconfig.json
{
  "@/*": ["src/*"],
  "@features/*": ["src/features/*"],
  "@shared/*": ["src/shared/*"]
}
// Flutter: package imports — import 'package:[app]/features/auth/...';
```

### Dependency Matrix

<!--
Fill by module type (Section 3), not by individual feature.
-->

```
               feature  shared  core  config
feature          ?       ✅      ✅     ✅
shared           ❌      -       ✅     ✅
core             ❌      ❌      -      ✅

✅ can import | ❌ cannot import | ? special rule (e.g. feature → feature only via public API)
```

```bash
# Detect circular imports
[command]  # npx madge --circular src/
```

---

## 6. File & Folder Naming `[REQUIRED]`

<!--
Fill with conventions matching the project type.
-->

```
Folders:                 kebab-case              users/, order-items/
TypeScript files:        [name].[type].ts        user.service.ts, create-user.dto.ts
React components:        PascalCase.tsx           LoginForm.tsx
Flutter/Dart files:      snake_case.dart          user_repository.dart
Test files (TS):         [name].spec.ts           user.service.spec.ts
Test files (Dart):       [name]_test.dart         user_repository_test.dart
```

**File Placement Rules:**

| File type | Location | Naming pattern | Example |
| --------- | -------- | -------------- | ------- |
|           |          |                |         |

<!--
─── Backend suggestions ──────────────────────────────────────────────────────
| Controller      | src/modules/[domain]/controllers/   | [domain].controller.ts    |
| Service         | src/modules/[domain]/services/      | [domain].service.ts       |
| Repository      | src/modules/[domain]/repositories/  | [domain].repository.ts    |
| DTO             | src/modules/[domain]/dto/           | [action]-[domain].dto.ts  |
| Entity          | src/modules/[domain]/entities/      | [domain].entity.ts        |
| DB Migration    | src/database/migrations/            | [timestamp]_[desc].ts     |
| Unit Test       | Next to source file                 | [filename].spec.ts        |
| E2E Test        | test/[domain]/                      | [domain].e2e-spec.ts      |

─── Frontend SPA suggestions ────────────────────────────────────────────────
| Page            | src/features/[feat]/pages/          | [Name]Page.tsx            |
| Component (feat)| src/features/[feat]/components/     | [Name].tsx                |
| Component (shared)| src/shared/components/            | [Name].tsx                |
| Hook (feature)  | src/features/[feat]/hooks/          | use[Name].ts              |
| Hook (shared)   | src/shared/hooks/                   | use[Name].ts              |
| Store/Slice     | src/features/[feat]/store/          | [feat].slice.ts           |
| API call        | src/features/[feat]/api/            | [feat].api.ts             |
| Feature barrel  | src/features/[feat]/                | index.ts                  |

─── Mobile Flutter suggestions ──────────────────────────────────────────────
| Widget          | lib/features/[feat]/presentation/widgets/   | [Name]Widget.dart      |
| Page            | lib/features/[feat]/presentation/pages/     | [name]_page.dart       |
| BLoC            | lib/features/[feat]/presentation/bloc/      | [name]_bloc.dart       |
| UseCase         | lib/features/[feat]/domain/usecases/        | [action]_[entity].dart |
| Entity          | lib/features/[feat]/domain/entities/        | [name].dart            |
| Repository impl | lib/features/[feat]/data/repositories/      | [name]_repo_impl.dart  |
| Model           | lib/features/[feat]/data/models/            | [name]_model.dart      |
-->

---

## 7. Configuration & Environments `[REQUIRED]`

```
project-root/
├── .env                    # Local values — DO NOT commit
├── .env.example            # Template — MUST commit, update when adding vars
└── .env.test               # Test env — can commit (no secrets)
```

| Profile       | Database      | Log Level | Notes             |
| ------------- | ------------- | --------- | ----------------- |
| `development` | Local DB      | `debug`   | Hot reload        |
| `test`        | Test DB       | `error`   | No external calls |
| `staging`     | Staging DB    | `info`    | Production-like   |
| `production`  | Production DB | `warn`    | Secret manager    |

**Config access:**

```typescript
// ✅ Read via abstraction — do not read process.env directly in business code
const dbUrl = configService.get<string>('database.url');           // NestJS
const apiUrl = import.meta.env.VITE_API_URL;                       // Vite/React (API layer only)
const apiUrl = const String.fromEnvironment('API_URL');            // Flutter

// ❌ process.env.DATABASE_URL in service/component — only allowed in config files
```

---

## 8. Testing Structure `[OPTIONAL]`

```
─── Backend / Frontend ──────────────────────────────────────────
src/features/[feat]/services/
├── user.service.ts
└── user.service.spec.ts         ← Unit test next to source

test/[feat]/
└── users.e2e-spec.ts            ← E2E tests

─── Flutter ─────────────────────────────────────────────────────
lib/features/[feat]/domain/usecases/get_user.dart
test/features/[feat]/domain/usecases/get_user_test.dart  ← Mirror lib/ structure
```

| Category     | Scope                 | Mock                        |
| ------------ | --------------------- | --------------------------- |
| Unit         | Single class/function | Mock all dependencies       |
| Integration  | Module + real infra   | Mock external HTTP          |
| E2E / Widget | Full flow             | Mock external services only |

---

## 9. Logging & Monitoring `[REQUIRED]`

<!--
Adjust per project type. Backend/API needs request tracing; frontend/mobile/desktop needs screen/action context, crash reporting or appropriate telemetry.
-->

```json
{
  "timestamp": "2024-01-01T00:00:00.000Z",
  "level": "info",
  "message": "Order created",
  "context": "OrderService",
  "requestId": "uuid",
  "userId": "uuid",
  "meta": {}
}
```

- Backend/API: each HTTP request must have `requestId` (UUID) at entry, passed through entire lifecycle; response header `X-Request-Id`
- Frontend/mobile/desktop: logs must have screen/route/action context and correlation id when calling backend
- Background jobs/workers: logs must have job id, queue/topic, retry count, and correlation id if available

```
Development:  stdout / console
Production:   [CloudWatch | Datadog | ELK | Firebase Crashlytics | Sentry]
```

---

## 10. Feature Scaffolding `[REQUIRED]`

<!--
After filling Section 0 (Project Type), uncomment the correct checklist below and delete unused types.
This checklist only describes scaffolding/file placement pattern per project type.
It does NOT replace the implementation plan; task order, specific file lists, API/data design, test cases and acceptance criteria belong in `{specs_dir}/{spec}/details/{detail}/tasks.md` + `design.md`.
Checklist must be in plain text, not comments.
-->

### Scaffold new feature

> Uncomment the checklist matching your Project Type (Section 0) below, delete unused types, then delete the `<!-- ... -->` comment block.

<!--
⚠️ INSTRUCTIONS: Copy the checklist matching your project type outside the comment block below.

─── Backend API ─────────────────────────────────────────────────
- [ ] 1. Determine which module it belongs to (Section 3 — Module Responsibilities, named per `product.md` Section 3 — Glossary)
- [ ] 2. Create folder/layer shell per Section 2 and Section 4
- [ ] 3. Place DTO/entity/repository/service/controller per Section 6 when `design.md` requires
- [ ] 4. Register module/barrel per project convention
- [ ] 5. Place test files per Section 8 when `tasks.md` requires
- [ ] 6. Update `.env.example` if feature spec adds env vars

─── Frontend SPA ──────────────────────────────────────────────
- [ ] 1. Determine feature folder (Section 2 — Directory Structure)
- [ ] 2. Create shell folders for components/hooks/store/api/types per Section 2 if feature spec needs
- [ ] 3. Place page/component/hook/store/api files per Section 6
- [ ] 4. Export via feature `index.ts` if project uses barrels
- [ ] 5. Place test files per Section 8 when `tasks.md` requires

─── SSR Web App (Next.js / Nuxt / Remix) ─────────────────────
- [ ] 1. Create feature module (Section 2 — Directory Structure)
- [ ] 2. Place server-side/client-side files per layer and route convention
- [ ] 3. Create API route/server action shell when `design.md` requires
- [ ] 4. Place test files per Section 8 when `tasks.md` requires

─── Mobile App (Flutter / React Native) ──────────────────────
- [ ] 1. Create shell folders domain/data/presentation per Section 2
- [ ] 2. Place Entity/UseCase/Repository/Model/BLoC/Page/Widget per Section 6 when `design.md` requires
- [ ] 3. Register DI/routes per project convention if feature spec requires
- [ ] 4. Place unit/widget tests per Section 8 when `tasks.md` requires

─── Mobile App (Swift / Kotlin / Java / Objective-C) ─────────
- [ ] 1. Place Model/Entity/Repository/ViewModel/View per project convention when `design.md` requires
- [ ] 2. Register DI/navigation per convention if feature spec requires
- [ ] 3. Place unit/UI tests per Section 8 when `tasks.md` requires
-->

### Add new module

- [ ] 1. Create folder per Section 2 structure
- [ ] 2. Determine dependencies with other modules (update Section 3 & 5)
- [ ] 3. Create barrel file / module definition
- [ ] 4. Follow "Scaffold new feature" checklist for the first item

### Refactor

- [ ] 1. Ensure tests cover code about to be refactored
- [ ] 2. Refactor in small steps — not many files at once
- [ ] 3. Run tests after each step
- [ ] 4. Update this file if structure changes
- [ ] 5. Check import rules after refactoring (Section 5)

---

## 11. Quick Reference `[OPTIONAL]`

| I want to...              | What to do                                |
| ------------------------- | ----------------------------------------- |
| Add a new feature         | Use Section 10 to scaffold; follow `tasks.md` to implement |
| Know where to put file X  | Section 6 File Placement Rules            |
| Import from another module| Section 5 Dependency Matrix               |
| Add an env var            | Add to `.env.example` + tech.md           |
| Add a DB table/column     | Migration in `database/migrations/`       |
| Debug a request           | Find `X-Request-Id` in response header    |

---

## 12. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering structure.md as approved.
If none remain: write "None."
-->

-
