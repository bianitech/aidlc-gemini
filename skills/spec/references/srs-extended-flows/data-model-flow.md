# Data Model Workflow — Data modeling process for SRS

## Purpose

Additional guidance for when a screen/feature is **data-complex** — many entities, cross-relationships, state transitions. This workflow runs **after STEP 1** (actors + preliminary entities already identified) and feeds its results into STEP 2 so the SRS output has a more rigorous data section.

> **When to activate:** Not mandatory for every SRS. Only activate when:
> - The screen has ≥ 3 entities with complex relationships (1:N, N:N, inheritance)
> - There is a clear state machine (e.g., an order with multiple statuses)
> - CRUD behavior is non-trivial (an entity is created in this screen, edited in another)
> - The user explicitly requests a detailed data model section

---

## Phase 1: Entity Deep Dive

### 1.1 Data Dictionary (Requirements-level)

Expand the entities table from STEP 1 (elicit-workflow) into a detailed data dictionary:

| Entity | Attribute | Type/Format | Required? | Rules/Constraints | Source |
|--------|-----------|-------------|-----------|-------------------|--------|
| Transfer | amount | number, #,###.## | Yes | min: 10,000; max: 500,000,000 | BR-001 |
| Transfer | status | enum | Yes | pending → confirmed → completed / failed | [Inferred] |
| Transfer | created_at | datetime, ISO 8601 | Yes | auto-generated | [Inferred] |

**Rules:**
- Type at the requirements level (number, string, enum, datetime, boolean, file), not a DB type (VARCHAR(255), BIGINT)
- Rules/Constraints link back to a BR-ID or UI-ID (Validation column) when available
- Source = citation from the input or `[Inferred]`
- Do not add implementation-only fields (created_by, updated_at) unless there is a clear requirement (audit trail, logging)

### 1.2 Entity Relationships

| Entity A | Relationship | Entity B | Cardinality | Constraint | Source |
|----------|-------------|----------|-------------|------------|--------|
| User | owns | Account | 1:N | User must have ≥ 1 account | URD |
| Transfer | from | Account | N:1 | — | User request |
| Transfer | to | Account | N:1 | Differs from the source account (BR-003) | [Inferred] |

**Rules:**
- Only describe relationships **relevant to this screen**
- Relationships outside scope → note `[CROSS-REF: {MH}]`
- If cardinality is unclear → mark `[PROVISIONAL]` + OQ

---

## Phase 2: State Modeling

### 2.1 State Identification

Only applies when an entity has a clear lifecycle (≥ 3 states):

| Entity | States | Source |
|--------|--------|--------|
| Transfer | `pending` → `otp_sent` → `confirmed` → `processing` → `completed` / `failed` | [Inferred from flow] |

### 2.2 State Transition Table

| From State | Event/Trigger | To State | Guard Condition | Action | FR Reference |
|------------|---------------|----------|-----------------|--------|--------------|
| pending | User submits form | otp_sent | All validations pass | Send OTP | FR-01 step 3 |
| otp_sent | User enters correct OTP | confirmed | OTP matches + not expired | — | FR-01 step 4 |
| otp_sent | OTP expired (5 min) | failed | Timer expired | Display ERR-005 | FR-01 error path |
| confirmed | System processes | completed | Sufficient balance, no error | Debit + credit funds | FR-01 step 5 |
| confirmed | System error | failed | Exception | Log error, notify user | FR-01 error path |

**Rules:**
- Every transition must have a guard condition (the condition to transition)
- Every transition must link back to an FR step or error path
- Terminal states (completed, failed, cancelled) have no outgoing transition
- If a transition is unclear → mark `[PROVISIONAL]` + OQ

### 2.3 State Diagram (text-based)

Use a simple text diagram, no PlantUML required:

```
[pending] ──submit──→ [otp_sent] ──correct OTP──→ [confirmed] ──success──→ [completed]
                          │                         │
                      OTP expired                System error
                          ↓                         ↓
                      [failed]                  [failed]
```

---

## Phase 3: CRUD Accountability

### 3.1 CRUD Matrix for this screen

| Entity | Create | Read | Update | Delete/Archive | Note |
|--------|--------|------|--------|----------------|---------|
| Transfer | ✅ (FR-01) | ✅ (FR-02: view receipt) | ❌ | ❌ | Immutable after creation |
| Account (balance) | ❌ | ✅ (display balance) | ✅ (debit/credit) | ❌ | Only updated via Transfer |
| OTP | ✅ (auto) | ❌ | ❌ | ✅ (auto expire) | Self-managed lifecycle |

**Rules:**
- Each ✅ must link back to an FR-ID
- If an entity appears but has no CRUD in this screen → note `[CROSS-REF]`
- Unclear Delete/Archive → OQ (data retention policy)

### 3.2 Data Integrity Rules

List the constraints that affect the SRS:

| Rule | Type | Entities | Impact | Written in SRS |
|------|------|----------|--------|---------------|
| Source account ≠ destination account | Business constraint | Transfer, Account | BR-003, UI-xx | BR + Validation column |
| Balance ≥ transfer amount | Business constraint | Transfer, Account | BR-004, UI-xx | BR + Validation column |
| Transfer is immutable | Data policy | Transfer | No edit/delete allowed | FR note |

---

## Phase 4: Feed into SRS

Results from this workflow feed into these SRS sections:

| Output | Feeds into SRS section |
|--------|-------------------|
| Data Dictionary attributes | Section 3 (UI Components — Value, Format, Validation) |
| Entity Relationships | Section 1.2 (Scope / Impact — related systems/modules) + Section 2 (BR) |
| State Transitions | Section 3 (FR of the corresponding screen — Main Flow steps + Alternative/Error) |
| CRUD Matrix | Section 3 (FR — confirming full feature coverage) |
| Data Integrity Rules | Section 2 (BR) + Section 3 (Validation column of UI Components) |
| Unknowns | Section 7 (Open Questions) |

---

## Notes

- This workflow **supplements**, not replaces, STEP 2 SRS generation
- Output is an internal analysis table — the AI uses it to generate a more accurate SRS, not output separately to the user (unless the user requests it)
- If the screen is simple (1-2 entities, no state machine) → **skip this workflow**, run STEP 2 directly
