# Elicit Workflow — Requirements analysis & elicitation process

## Purpose

Detailed guidance for STEP 0 + STEP 1 of `aidlc:spec` (SRS mode). This file enriches the first two steps with structured elicitation techniques, helping the AI agent analyze input more deeply **without needing multiple rounds of questions to the user**.

> **Core principle:** Gather as much information as possible from the available input → infer → mark uncertainty → present once for user review. Do not turn the chat into an interview.

---

## Phase 1: Context Extraction (STEP 0 enriched)

### 1.1 Read & classify input

When receiving input from the user, classify it by richness level:

| Level | Description | Action |
|-----|--------|-----------|
| **Rich** | URD + mockup + user stories | Run directly, few assumptions |
| **Medium** | Ticket/business description, no mockup | Infer the UI, mark `[ASSUMPTION]` |
| **Lean** | 1-2 sentence description | Infer as much as possible, many OQs, may ask a single question if the screen name cannot be determined |
| **Insufficient** | Not enough to infer any business logic | Ask for clarification (rare exception) |

### 1.2 Context Ledger

Initialize a trace table right from the start. This table tracks every decision and will feed into the SRS sections:

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| URD section 2.1 | User must register with an email | BR-001, FR-01, UI-01 | proposed | — |
| Mockup v2 | Form has 4 fields | UI-01→UI-04 | proposed | — |
| *[Inferred]* | Email is unique across the system | BR-002 | assumption | Needs confirmation |

**Ledger rules:**
- Each row = 1 requirements decision (BR, FR, UI, VAL, NFR)
- `Source` = a specific citation from the input, or `[Inferred]` if the AI guessed it
- `Status`: `proposed` (from input) | `assumption` (AI inferred) | `approved` (user confirmed) | `rejected`
- `Risk`: a brief note if there is ambiguity or contradiction
- The ledger is used internally by the AI agent, **not output to the final SRS file** — but its trace information is converted into the `Source` field in BR/FR

### 1.3 System Boundary (simplified)

Determine the system boundary at the **screen/feature** level, no DOT diagram needed:

```
┌─────────────────────────────────┐
│ In scope (this screen/feature): │
│ - ...                           │
│ - ...                           │
└─────────────────────────────────┘

Out of scope (interacts but not specified):
- [CROSS-REF: {other screen name}]
- External system: ...
```

---

## Phase 2: Structured Analysis (STEP 1 enriched)

### 2.1 Actor Classification

List and classify every related actor:

| Actor | Type | Role with this screen | Source |
|-------|------|---------------------|--------|
| End user | Primary | Interacts directly | URD |
| Admin | Secondary | Manages configuration | [Inferred] |
| Payment Gateway | External system | Processes payments | URD section 4 |

**Actor types:**
- `Primary` — interacts directly with the screen
- `Secondary` — interacts indirectly or administratively
- `External system` — an external system exchanging data
- `Timer/Scheduler` — automatic trigger

### 2.2 Entity & Data Identification

Identify the data entities this screen processes:

| Entity | Key attributes | CRUD in this screen | Source |
|--------|------------------|---------------------|--------|
| User Account | email, password, full_name, status | Create | URD |
| Session | token, expires_at | Create, Read | [Inferred] |

**Rules:**
- Only list entities **directly relevant** to this screen
- Note attributes at the requirements level (not a DB schema)
- CRUD = this screen's behavior on the entity (Create/Read/Update/Delete)

### 2.3 Uncertainty Classification

Classify every unclear point by severity level:

| ID | Unclear point | Level | Handling |
|----|--------------|-----|--------|
| U-01 | Does the email need verification? | `assumption` | Assume verification is needed → BR-003, note an OQ |
| U-02 | Specific password policy? | `provisional` | Use the default (8 chars, 1 uppercase, 1 number) → note an OQ |
| U-03 | SSO integration? | `missing` | Not enough data to guess → note an OQ, mark MH-### |

**Uncertainty levels:**
- `assumption` — the AI has a reasonable basis for inference, mark `[ASSUMPTION]` in the SRS
- `provisional` — use a reasonable default value, mark `[PROVISIONAL]` + note an OQ
- `missing` — insufficient data, use the placeholder `Missing - OI-###` + a mandatory OQ

### 2.4 Glossary Building

Build a glossary from the analysis results:

| Term | Definition | Source |
|-----------|-------------|-------|
| {term} | {definition} | Input / [Inferred] |

**Rules:**
- Prefer the stakeholder's/input's own wording
- If the input does not define it clearly → the AI defines it + marks the source `[Inferred]`
- The glossary feeds directly into SRS section 1.3 Definitions

---

## Phase 3: Pre-generation Checklist

Before moving to STEP 2 (Generate SRS), verify:

- [ ] Screen/feature name determined
- [ ] Context ledger has ≥ 1 row for each SRS section to be written (BR, UI, FR)
- [ ] System boundary clearly defines in/out of scope
- [ ] Actors fully classified
- [ ] Key entities identified
- [ ] Every uncertainty classified (assumption/provisional/missing)
- [ ] Glossary covers domain terminology
- [ ] Domain detection done (or `general` used)

**If any item is missing** → fill it in by inference + mark it, without asking the user (except for the Insufficient input exception).

---

## Applied example

### Input (Medium level):

> "Create an SRS for the internal money transfer screen. The user selects the source account, enters the amount, selects the destination account, confirms the OTP, and completes."

### Context Ledger (excerpt):

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| User request | Screen: Internal money transfer | — | proposed | — |
| User request | Flow: select source account → enter amount → select destination account → OTP → complete | FR-01 | proposed | — |
| [Inferred] | Domain: finance | NFR inject | assumption | — |
| [Inferred] | Amount has a min/max limit | BR-001, UI-xx (Validation) | assumption | Needs confirmation of the specific limit |
| [Inferred] | OTP via SMS, expires in 5 minutes | BR-002, FR-01 step 4 | assumption | Could be email/app |
| [Inferred] | Cannot transfer to oneself | BR-003 | assumption | — |

### Uncertainty:

| ID | Unclear point | Level | Handling |
|----|--------------|-----|--------|
| U-01 | Min/max transfer amount? | provisional | Default: min 10,000 VND, max 500,000,000 VND → OQ |
| U-02 | Which channel is the OTP sent through? | assumption | Assume SMS → OQ |
| U-03 | Transfer fee? | missing | Not enough data → mandatory OQ |
| U-04 | Receipt after the transfer? | assumption | Assume there is a receipt → FR adds a step |

→ After Phase 3, move to STEP 2 to generate the SRS with full context, without needing to ask further.
