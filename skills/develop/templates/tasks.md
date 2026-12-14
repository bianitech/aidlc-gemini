---
name: tasks-{spec}-{detail}
version: 1.0.0
description: {One-sentence summary of implementation plan scope — do not repeat Overview content}
projects: [{project}]
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# tasks.md — Implementation Plan

> **How to use this file:**
> 
> - **Input:** `requirements.md` (approved) + `design.md` (approved). Scale Small with design skipped (user confirmed) → only `requirements.md`; the `Design:` line in Meta reads `skipped — user confirmed (Scale Small)`.
> - **AI generating this file:** Read `requirements.md`, `design.md`, and steering thoroughly first. Each task must trace to `Requirement N`, `GBR-XXX`, or a base-on ID in the scope slice (e.g.: `SRS:FR-03`). Do not add tasks outside scope. See `references/task-sequencing.md` to choose the appropriate Task group ordering for the project type.
> - **AI generating this file:** Only create task groups with evidence from design.md/tasks needed. Small features should have short checklists; do not create Database/API/Tests/Migration groups if design does not require them.
> - **AI executing tasks:** Execute each subtask in order. After each subtask, self-verify per the documented criteria. Do not skip. Do not invent alternative implementations unless spec is not feasible — must note clearly.
> - **AI executing tasks:** If a task/design requires breaking steering on naming/stack/folder/security/coding standards, stop and ask the user first.
> - **Dev reviewing:** Use checkboxes to track actual progress. Verify checkpoint before moving to next task.

---

## Meta

```
Feature name:   [Must match requirements.md and design.md]
Requirements:   [Path to requirements.md]
Design:         [Path to design.md, or "skipped — user confirmed (Scale Small)"]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      [X tasks / Y subtasks]
```

---

## Overview

<!--
Summarize the implementation plan in 3–5 sentences.
State clearly: priority order, dependencies between tasks, key risks.
Agent reads this section first to understand the full picture before starting.
-->

**Execution order:** <!-- e.g. Data layer → Business logic → API → Tests -->

**Dependencies:** <!-- Which task must finish before which -->

**Risks / notes:** <!-- What could go wrong, where to be careful -->

---

## Task List

<!--
TASK BREAKDOWN GUIDELINES:
- Each Task (1, 2, 3...) is a group of related work (e.g. "Database", "Service Layer", "API")
- Each Subtask (1.1, 1.2...) is a specific unit of work, independently verifiable
- Each subtask does only ONE thing — if the description needs multiple "and"s, split it
- Subtask order = execution order — dependencies must be arranged correctly
- Only keep task groups applicable to design.md. Remove entire Database/API/Auth/Tests/Integration groups if feature doesn't need them.

TEMPLATE FOR EACH SUBTASK:
- [ ] X.Y — [Concise name]
  - **File:** `path/to/file.ts` [New / Modified]
  - **What:** [What specifically to do — enough to implement without asking further]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [How to know this subtask is correctly done]

3-TIER VERIFY SEPARATION (do not repeat content between tiers):
- **Verify** (each subtask): 1 specific file/unit works correctly — e.g. "function X returns correct type".
- **Checkpoint** (each Task group): code for the entire group is written and runs locally —
  e.g. "build/start without errors", "API call returns correct response shape". DO NOT repeat
  individual subtask Verify statements.
- **Final Verification Checklist** (end of file): behavior of the ENTIRE feature is correct per
  requirements when all parts are assembled — based on acceptance criteria, not based on
  "was implemented" (that's what Checkpoint covers).
-->

---

### Task 1: [Group name — e.g. Database / Schema]

<!--
Refs: Requirement N
Usually the first task since other tasks depend on the data layer.
-->

- [ ] 1.1 — [Subtask name]

  - **File:** `[path/to/file]` [New]
  - **What:** [Specific description — e.g. "Create migration file, define table X with columns per Section 2 of design.md"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Migration runs without errors, table exists with correct columns and indexes"]

- [ ] 1.2 — [Subtask name]

  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verify criteria]

<!-- Add more subtasks as needed -->

**✓ Checkpoint 1:** <!-- Condition to consider Task 1 DONE before moving to Task 2 -->

- [ ] [Condition 1 — e.g. Migration applies successfully on local environment]
- [ ] [Condition 2]

---

### Task 2: [Group name — e.g. Repository / Data Access Layer]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 2.1 — [Subtask name]

  - **File:** `[path/to/repository.ts]` [New]
  - **What:** [e.g. "Implement XxxRepository with methods: findById, findMany, create, update per interface in design.md Section 5"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Each method can be called and returns correct type"]

- [ ] 2.2 — [Subtask name]

  - **File:** `[path/to/file]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verify criteria]

**✓ Checkpoint 2:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 3: [Group name — e.g. DTOs / Validation]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 3.1 — [Subtask name]

  - **File:** `[path/to/dto.ts]` [New]
  - **What:** [e.g. "Create CreateXxxDto with validation decorators per Data Validation in design.md Section 2"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "DTO rejects input missing required field with correct error code"]

- [ ] 3.2 — [Subtask name]

  - **File:** `[path/to/response.dto.ts]` [New]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verify criteria]

**✓ Checkpoint 3:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 4: [Group name — e.g. Service / Business Logic]

<!--
Refs: Requirement N, GBR-XXX
Depends on: Task 2, Task 3
This is usually the most complex task — implement exactly the flows in design.md Section 4.
-->

- [ ] 4.1 — [Subtask name]

  - **File:** `[path/to/service.ts]` [New]
  - **What:** [e.g. "Implement method createXxx() per Flow in design.md Section 4: validate input → check acceptance criteria from Requirement 1 and GBR-001 → persist → return response"]
  - **Refs:** Requirement 1, GBR-001
  - **Verify:** [e.g. "Happy path creates successfully; violating Requirement 1 / GBR-001 criteria throws correct error code"]

- [ ] 4.2 — [Subtask name — e.g. implement second flow]

  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [Verify criteria]

- [ ] 4.3 — [Error handling]

  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [e.g. "Ensure all error cases in design.md Section 6 throw correct error code and HTTP status"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Each error case in Section 6 table is handled — no case throws generic 500"]

**✓ Checkpoint 4:** <!-- Code is written — real rule/exception behavior verified at Final Verification -->

- [ ] [Condition 1 — e.g. All flows in design.md Section 4 have code implementation, no remaining TODOs]
- [ ] [Condition 2 — e.g. Each exception path throws correct ErrorCode referencing Section 6]

---

### Task 5: [Group name — e.g. Controller / API Layer]

<!--
Refs: Requirement N
Depends on: Task 3, Task 4
-->

- [ ] 5.1 — [Subtask name — e.g. implement endpoint 1]

  - **File:** `[path/to/controller.ts]` [New]
  - **What:** [e.g. "Implement POST /xxx per design.md Section 3 spec: bind DTO, call service, return correct HTTP status 201 and response shape"]
  - **Refs:** Requirement 1, Requirement 2
  - **Verify:** [e.g. "curl POST /xxx with valid body returns 201 + object; body missing field returns 400 VALIDATION_ERROR"]

- [ ] 5.2 — [Subtask name — e.g. implement endpoint 2]

  - **File:** `[path/to/controller.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verify criteria]

- [ ] 5.3 — [Auth / Guard]

  - **File:** `[path/to/controller.ts or guard]` [New / Modified]
  - **What:** [e.g. "Apply authentication guard, check role per design.md Section 7"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Request without token returns 401; wrong role returns 403"]

**✓ Checkpoint 5:** <!-- Code is written, runs locally — correct behavior per requirements verified at Final Verification -->

- [ ] [Condition 1 — e.g. All endpoints in design.md Section 3 have routes, build succeeds]
- [ ] [Condition 2 — e.g. Guard/middleware wired to correct endpoints per design.md Section 7]

---

### Task 6: [Group name — e.g. Module Wiring / DI Registration]

<!--
Refs: (no specific US/BR/GBR needed — purely technical task, no requirement trace)
Depends on: All previous tasks
-->

- [ ] 6.1 — [Register providers into module]

  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Import and register Controller, Service, Repository into XxxModule. Add dependency imports (TypeOrmModule, etc.)"]
  - **Refs:** design.md Section 5
  - **Verify:** [e.g. "App starts without dependency injection errors"]

- [ ] 6.2 — [Export if needed]

  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Export Service if other modules need it"]
  - **Refs:** design.md Section 5
  - **Verify:** [Other module can inject this service]

**✓ Checkpoint 6:**

- [ ] App builds successfully, no errors
- [ ] App starts without runtime errors

---

### Task 7: [Group name — e.g. Tests] `[OPTIONAL]`

<!--
Remove this task if project does not require writing tests.
Depends on: All previous tasks
-->

- [ ] 7.1 — [Unit tests for Service]

  - **File:** `[path/to/service.spec.ts]` [New]
  - **What:** [e.g. "Write unit tests per test cases in design.md Section 9: happy path, error cases, edge cases"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "All test cases in design.md Section 9 pass"]

- [ ] 7.2 — [E2E / Integration tests]

  - **File:** `[path/to/xxx.e2e-spec.ts]` [New]
  - **What:** [e.g. "Write E2E tests for all endpoints per table in design.md Section 9"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "npm run test:e2e passes 100%"]

**✓ Checkpoint 7:**

- [ ] [e.g. Unit test coverage > X%]
- [ ] [e.g. E2E tests pass on CI environment]

---

### Task 8: [Group name — e.g. Integration Points / External Services] `[OPTIONAL]`

<!--
Remove this task if feature does not integrate with external systems.
Refs: design.md Section 10
-->

- [ ] 8.1 — [Subtask name]
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Describe specific integration]
  - **Refs:** Requirement N
  - **Verify:** [Verify criteria]

**✓ Checkpoint 8:**

- [ ] [Condition 1]

---

## Final Verification Checklist

<!--
Different from Checkpoint (confirms CODE is written): this section confirms the actual BEHAVIOR
of the feature is correct per spec when running — test via real requests/tests, not by reading code.
Copy each acceptance criterion from requirements.md Section 4 (Requirements) — one group per requirement.
With base-on: one line per ID in the scope slice `- [ ] [SRS:FR-03] {one-line summary} — per base-on`, do not copy criteria from base-on.
Agent self-checks this entire list after completing all tasks.
Dev verifies one final time before merging.
-->

### Functional (from requirements.md Section 4 — Requirements)

- [ ] [Requirement 1.1] [Acceptance criterion — copy from requirements.md, test via real request/action]
- [ ] [Requirement 1.2] [Acceptance criterion]

  <!-- Copy each acceptance criterion from each requirement -->

### Technical (from design.md)

- [ ] Each error case in design.md Section 6 table — trigger for real, receive correct HTTP status + error code
- [ ] Data ownership / role check in design.md Section 7 — test with unauthorized user, receive correct 401/403
- [ ] No raw SQL — use ORM parameterized queries
- [ ] Sensitive fields not logged (per design.md Section 7)

### Edge Cases & Error Handling

- [ ] [Edge case 1 — copy from `IF ... THEN ...` criterion in requirements.md Section 4]
- [ ] [Edge case 2]

  <!-- Copy from `IF ... THEN ...` criteria of each requirement -->

### Non-Functional

- [ ] [NFR 1 from requirements.md Section 5]
- [ ] [NFR 2]

  <!-- Copy from requirements.md Section 5 — Non-Functional Requirements -->

---

## Notes / Deviations

<!--
Agent records here if:
- Encountering implementation issues — spec not feasible, conflict with existing code
- Encountering conflict with steering — DO NOT break steering on your own, wait for confirmation
- Must implement differently from design.md — document reason clearly
- Detecting scope creep — record and DO NOT implement, wait for confirmation
- Questions needing clarification from dev before continuing

Format:
[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Description]
-->

See `references/troubleshooting.md`

| Date | Task | Type                         | Description |
| ---- | ---- | ---------------------------- | ----------- |
|      |      | DEVIATION / ISSUE / QUESTION |             |
