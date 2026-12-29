---
name: design-{spec}-{detail}
version: 1.0.0
description: {One-sentence summary of the technical approach for this feature — do not repeat Section 1 Design Overview content}
projects: [{project}]
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# design.md — Feature Detail Design

> **How to use this file:**
> 
> - **Input:** `requirements.md` (approved) + the base-on parts in the scope slice of `requirements.md` (if any) + steering (`overview.md` + `product.md` of `{project}`, plus the files that `product.md` Section 0 (Steering Map) points to when they match).
> - **AI generating this file:** Read in this order before writing:
>   1. `requirements.md` — understand WHAT to build. With base-on → also read the base-on parts in the scope slice (`requirements.md` only records additions/differences; a `Differs` requirement wins over base-on)
>   2. Entity map in `details/` (if listed in `product.md` Section 0) — cross-reference entity names, lifecycle states, relationships before designing schema; detailed attributes come from feature requirements/design
>   3. `product.md` Section 5 (Global Business Rules) — enforce the correct `GBR-XXX` referenced by requirements
>   4. `structure.md` Section 6 (File Placement Rules) — place files in correct locations per project type
>   5. `tech.md` Section 1 (Tech Stack) — use correct DB, ORM, framework when writing schema and API
> - **AI generating this file:** Every design decision must trace to `Requirement N`, `GBR-XXX`, or a base-on ID in the scope slice (e.g.: `SRS:FR-03`). Do not add scope not in requirements.
> - **AI generating this file:** If design needs to break steering on naming/stack/folder/security/coding standards, stop and ask the user first.
> - **AI generating this file:** Scale to complexity. Small features use minimal design; only keep sections with evidence from requirements or steering.
> - **AI generating this file:** Use MUST (required to implement) vs SHOULD (recommended) explicitly when describing behavior. When persistence is involved: document migration order and rollback method.
> - **AI reading this file (when executing tasks):** This is the source of truth for HOW. Implement exactly per spec — do not invent alternative solutions unless spec is not feasible, and must note the deviation.
> - **Sections marked `[REQUIRED]`:** Must be fully filled before presenting for user review. Agent does not begin creating `tasks.md` until `design.md` has `Status: Approved` or the user explicitly confirms in chat.
> - **Sections marked `[OPTIONAL]`:** Remove if not applicable.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Must match requirements.md]
Requirements:   [Link / path to requirements.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
```

---

## 1. Design Overview `[REQUIRED]`

<!--
Brief description of the overall technical approach.
Agent reads this section first to understand the "big picture" before reading details.
Must answer: what is being implemented, using which pattern, why this approach was chosen.
-->

**Approach:** <!-- 3–5 sentences describing the overall technical solution, naming the main modules/layers involved -->

<!-- Specific file list (new/modified) is only listed in Section 5 — do not repeat here. -->

**Decisions & trade-offs:**

<!--
Record important design decisions and rationale — agent must not change these decisions on its own.
Only use the 4-part format (Context/Options/Decision/Rationale) below for IMPORTANT design
decisions with ≥ 2 genuinely considered options. Obvious decisions (no significant alternatives
to compare) can still be noted as a single line:
"- **Decision:** [content] — **Rationale:** [content]" without the full 4 parts.
-->

**Decision: [Short decision name]**

- **Context:** [Problem/constraint requiring a decision, why this decision is needed]
- **Options considered:**
  1. [Option 1]
  2. [Option 2]
- **Decision:** [Chosen option]
- **Rationale:** [Why this option was chosen, why others were rejected]

<!-- Repeat the block above for each important decision. -->

---

## 2. Data Design `[REQUIRED if feature has Database]`

<!--
Specific schema — agent implements exactly per this spec.
Before writing schema: cross-reference with the entity map in steering `details/` (if any) — use correct entity names, lifecycle states and relationships; detailed attributes belong to feature requirements/design.
Name migration files per convention in structure.md Section 6 (File Placement Rules).
-->

### Database Changes

#### New Tables

```sql
-- [table_name]
-- Refs: Requirement N, GBR-XXX
CREATE TABLE [table_name] (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  -- [column]  [type]  [constraints]  -- [description]
  created_at  TIMESTAMP NOT NULL DEFAULT NOW(),
  updated_at  TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_[table]_[column] ON [table_name]([column]);
```

#### Modified Tables

```sql
-- Add/modify columns on existing table
-- Refs: Requirement N
ALTER TABLE [table_name]
  ADD COLUMN [column] [type] [constraints];
```

#### Migration File

```
Location:  src/database/migrations/[timestamp]_[description].ts
Rollback:  [Describe how to rollback if migration fails]
```

**Compatibility:** <!-- Only when changing a shared schema or interface: migration strategy, rollback plan, or deprecation path. -->

### Data Validation (Technical)

<!--
Technical-level validation — implement in DTO/schema.
Business-level validation is already in acceptance criteria of requirements.md Section 4 (Requirements) or in base-on.
-->

| Field | Schema rule | Error code | HTTP status |
| ----- | ----------- | ---------- | ----------- |
|       |             |            |             |

---

## 3. API Design `[REQUIRED if feature has API]`

<!--
Complete spec so agent can implement without guessing.
Use correct naming conventions from structure.md Section 6.
-->

### Endpoints

---

#### `[METHOD] /[resource]`

**Refs:** Requirement N  
**Auth:** [Required / Public / Role-based: admin]  
**Description:** [Short description]

**Request:**

```typescript
// Headers
Authorization: Bearer <token>    // if required
Content-Type: application/json

// Params (if any)
:id  string  UUID

// Query (if any)
page?     number   default: 1
pageSize? number   default: 20, max: 100

// Body (if any)
{
  field:    type    // [required/optional] — description
}
```

**Response:**

```typescript
// 200 OK / 201 Created
{
  "success": true,
  "data": {
    // returned fields
  }
}

// 400 Bad Request
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "...",
    "details": [{ "field": "...", "message": "..." }]
  }
}
```

**Error Cases:** <!-- Only list Error Code — HTTP status/cause details in Section 6 (Error Handling) -->

- `[ERROR_CODE]` <!-- add one error code per line applicable to this endpoint -->

<!-- If endpoint has error cases not yet in Section 6, add that case to Section 6 table first, do not create a separate table here. -->

---

<!-- Repeat the block above for each endpoint -->

---

## 4. Business Logic `[REQUIRED]`

<!--
This is the most important section for the agent.
Describe in enough detail for the agent to implement correctly — not too abstract.
Use pseudo-code or step-by-step flow, not prose.
-->

### Flow: [Main flow name]

**Refs:** Requirement N <!-- list additional requirements if flow serves multiple requirements -->

```
INPUT: [params]

STEP 1: [Validate input]
  - Check [criterion from Requirement N / GBR-XXX] → if fail: throw [ErrorCode]
  - Check [criterion from Requirement N / GBR-XXX] → if fail: throw [ErrorCode]

STEP 2: [Main business logic]
  - IF [condition] THEN [action]
  - ELSE [action]

STEP 3: [Persist data]
  - [DB operation]
  - [Side effects: emit event, send notification, etc.]

STEP 4: [Return]
  - Map to ResponseDto
  - Return

EXCEPTION PATHS: <!-- Only list Error Code — HTTP status/cause details in Section 6 -->
  - [Condition] → [ErrorCode]
  - [Condition] → [ErrorCode]
```

---

<!-- Add more flows if applicable -->

### Decision Logic

<!--
Decisions with multiple branches — document clearly so agent does not decide on its own.
-->

**[Decision name]:**

```
IF [condition A]
  → [result A]
ELSE IF [condition B]
  → [result B]
ELSE
  → [default result]
```

---

## 5. Module / Component Design `[REQUIRED]`

<!--
Document clearly which modules/classes/components to create or modify, which methods/props, what signatures.
Agent uses this section to know where to implement — do not invent structure.
Place files per structure.md (File Placement Rules).

Fill based on actual project type, remove non-applicable blocks:
  Backend/API  → Service Interface + Repository Interface
  Frontend SPA → Component Tree + Hook/Store Interface
  SSR          → Page/Layout + Server Action/Loader Interface
  Mobile       → Screen/Widget + ViewModel/Store Interface
  Desktop      → View/Panel + Controller/ViewModel Interface
-->

### Files to create / modify

#### New Files

```
[List new file paths — following structure from structure.md]

Example Backend:
  src/modules/[domain]/
  ├── [name].service.ts        ← New
  ├── [name].repository.ts     ← New
  └── dto/[action]-[name].dto.ts

Example Frontend:
  src/features/[domain]/
  ├── components/[Name].tsx    ← New
  ├── hooks/use[Name].ts       ← New
  └── [name].store.ts          ← New / Modified

Example Mobile:
  src/screens/[Domain]/
  ├── [Name]Screen.tsx         ← New
  ├── [Name]ViewModel.ts       ← New
  └── components/[Name]Card.tsx
```

#### Modified Files

```
[List existing files to modify and reason]
[path/to/file]  ← [Describe change: add method / add prop / modify logic]
```

---

### Service / Use Case Interface

<!--
Backend: Service class handling business logic
Frontend/Mobile: Custom hook, store action, use case, view model method
SSR: Server action, loader function
Fill using the actual project language.
-->

```
// [Name]Service / use[Name] / [Name]ViewModel
// Location: [path per structure.md]

// Refs: Requirement N
methodName(input):
  - Input:  [describe params]
  - Output: [describe return value / state change]
  - Side effects: [emit event / update store / navigate / etc.]

// Refs: Requirement N
anotherMethod(id):
  - Input:  [describe]
  - Output: [describe]
```

---

### Data Access Interface

<!--
Backend: Repository / DAO pattern
Frontend/Mobile: API client method, local DB query, cache layer
SSR: Data fetching function (getServerSideProps / loader / server component)
Remove this block if feature has no dedicated data access layer.
-->

```
// [Name]Repository / [name]Api / [name]Query
// Location: [path per structure.md]

findById(id)      → [Entity | null]
findMany(filter)  → [[Entity], totalCount]
create(data)      → [Entity]
update(id, data)  → [Entity]
// Add / remove methods as needed
```

---

### UI Component Tree

<!--
Only fill for Frontend / Mobile / Desktop / SSR.
Remove this block for pure Backend/API.
-->

```
[ParentScreen / PageComponent]
├── [ChildComponent A]          ← Props: [list main props]
│   └── [GrandchildComponent]  ← Props: [list main props]
├── [ChildComponent B]          ← Props: [list main props]
└── [SharedComponent]           ← Reused from [path]
```

**State & Props:**

| Component | Props (input) | Local state | Emits / Callbacks |
| --------- | ------------- | ----------- | ----------------- |
|           |               |             |                   |

---

## 6. Error Handling `[REQUIRED]`

<!--
SINGLE SOURCE OF TRUTH for all error codes of this feature.
Section 3 (API) and Section 4 (Business Logic) only reference Error Code from this
table — do not repeat HTTP status/cause. If a new error case arises when writing
Section 3/4, add the case to this table first, then reference it back.
Use the project's standard error format if already defined in tech.md or codebase; if not yet defined, use the format in Section 3 of this file and document clearly in design.
Retry or concurrent processing → state idempotency and how race conditions are avoided below the table — the code phase does not decide this on its own.
-->

| Error Code                | HTTP Status | Cause                              | Handling        |
| ------------------------- | ----------- | ---------------------------------- | --------------- |
| `[ENTITY]_NOT_FOUND`      | 404         | Entity does not exist for given ID | Throw AppError  |
| `[ENTITY]_ALREADY_EXISTS` | 409         | Duplicate per unique constraint    | Throw AppError  |
| `UNAUTHORIZED`            | 401         | Token missing/invalid              | Guard handles   |
| `FORBIDDEN`               | 403         | Authenticated but lacks permission | Throw AppError  |
| `VALIDATION_ERROR`        | 400         | Invalid input                      | Pipe handles    |
|                           |             |                                    |                 |

---

## 7. Security Considerations `[REQUIRED]`

<!--
Document clearly so agent does not miss security implementation.
If feature has no special security concerns, write "No additional security requirements beyond tech.md standards."
-->

### Authentication & Authorization

- **Auth required:** Yes / No
- **Roles allowed:** [list roles]
- **Data ownership rule:** [e.g. User can only access their own data]

### Input Security

- [ ] All inputs validated via DTO schema
- [ ] No raw SQL — use ORM parameterized queries
- [ ] File upload validation (if applicable): allowed types, max size
- [ ] Rate limiting required: Yes / No — [limit if Yes]

### Sensitive Data

<!-- Are there fields that need encryption / masking? -->

- Fields to encrypt: [list or "None"]
- Fields not to log: [list or "None"]

### Logging

<!-- Business events to log (state transitions, critical errors, important requests) and their level. Nothing beyond the tech.md standard → write "Per tech.md". -->

-

---

## 8. Performance Considerations `[OPTIONAL]`

<!--
Remove this section if feature has no special performance concerns.
Only document if special handling beyond standard is needed.
-->

### Expected Bottlenecks

-

### Caching Strategy

```
Cache key:    [pattern]
Cache TTL:    [seconds]
Invalidate:   [when to invalidate cache]
```

### Query Optimization

<!-- Queries needing attention — indexes already in Section 2 -->

-

---

## 9. Testing Strategy `[OPTIONAL]`

<!--
Document test cases to write so agent (or dev) implements correctly.
Unit tests are optional per workflow, but design should still document what needs testing.
-->

### Unit Test Cases (for Service layer)

| Test case           | Input | Expected output  | Refs   |
| ------------------- | ----- | ---------------- | ------ |
| Happy path: [desc]  |       |                  | Requirement N |
| Error: [condition]  |       | AppError([code]) | Requirement N, GBR-XXX |
| Edge case: [desc]   |       |                  |        |

### E2E Test Cases (for API)

| Endpoint              | Scenario               | Expected HTTP        | Refs   |
| --------------------- | ---------------------- | -------------------- | ------ |
| `POST /[resource]`    | Valid input            | 201 + created object | Requirement N |
| `POST /[resource]`    | Missing required field | 400 VALIDATION_ERROR | Requirement N |
| `GET /[resource]/:id` | Non-existent ID        | 404 NOT_FOUND        |        |
| `GET /[resource]/:id` | Unauthorized           | 401                  |        |

---

## 10. Integration Points `[OPTIONAL]`

<!--
Remove this section if feature does not integrate with external systems.
-->

### External Systems

| System | Endpoint | Method | Retry strategy | Timeout |
| ------ | -------- | ------ | -------------- | ------- |
|        |          |        |                |         |

### Events / Queues

<!-- If feature emits or consumes events -->

| Event | Direction      | Payload | Trigger |
| ----- | -------------- | ------- | ------- |
|       | Emit / Consume |         |         |

---

## 11. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering design.md as approved.
If none remain: write "None."
-->

- **OQ-01:** {Question}
