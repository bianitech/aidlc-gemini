# Guidelines for writing Business Rules (BR) and Functional Requirements (FR)

> The single source within the skill for the definitions, writing rules and checklist for BR/FR. `srs-flow.md` only references this file and does not repeat its content.
> Read before STEP 1 (requirement grouping) and before writing section 2 and section 3 in STEP 2.

**Goal:** An SRS that is concise and easy for humans to read. Each piece of business logic is defined in only one place. When a rule changes, the editor only needs to search for the BR-ID to see every affected place, without re-reading the whole SRS.

---

## 1. Core principles

| | BR — Business Rule | FR — Functional Requirement |
|---|---|---|
| Answers | What does the business require to be true? | What must the system do? |
| Content | Policies, constraints, conditions, thresholds, business formulas | Observable behavior: trigger → processing steps → result |
| System dependency | None. The rule still holds if done manually, without software | Yes. Describes how the system enforces or supports the rule |
| Reviewer | A business stakeholder can understand it without knowing the UI | QA can write pass/fail test cases |

**Relationship:** BR defines the constraint → FR describes how the system enforces that constraint → Tests verify the behavior.

**Valid overlap ≠ duplication.** BR and FR may talk about the same business concept. What must be avoided is **two places defining the same value, condition or formula**: when the rule changes, one place gets updated while the other is missed.

**Standard pattern:**

| ID | Content |
|----|----------|
| BR-001 | Orders with a total value **≥ 10,000,000 VND** must be approved by a manager before delivery. |
| FR-01 | When a customer places an order, the system determines whether the order needs approval (per BR-001). |
| FR-02 | When an order needs approval, the system creates an approval request and notifies the manager. |
| FR-03 | When a warehouse staff member confirms delivery of an order that has not been approved, the system rejects it and displays ERR-005. |

The 10,000,000 VND threshold lives only in BR-001. When the threshold changes to 20,000,000 VND → edit BR-001, search for "BR-001" to review FR-01 and the related FRs; no FR has to change the number.

---

## 2. Business Rule

### 2.1 What is a BR and what is not

| Is a BR | Not a BR → where it goes |
|-------|---------------------------|
| Policy: "Only active customers may place orders." | Feature / capability: "Users can export reports" → 1.2 Scope / Impact + FR |
| Business thresholds and limits: "Each account may have at most 3 devices." | System behavior: "The system shows a popup when…" → FR |
| Formula: "Fee = 1% of the value, minimum 10,000 VND." | UI display: label, badge, color, position → Screen Specification > UI Components |
| Business permission / state conditions: "Delivered orders cannot be cancelled." | Pure input constraints (length, format, required) → Validation column of UI Components |
| Exceptions to a policy: "…except VIP customers." | Login conditions, screen permissions → 1.5 Access Control |

A feature with **no business constraint** does not need a BR. Do not create a BR just so an FR has a reference ID. If the whole SRS has no BR → section 2 states "None".

### 2.2 The unit of a BR

One BR = **one business policy or constraint that can be changed or approved independently**.

Do not create a new BR just because:
- There are multiple options, ON/OFF or Yes/No values of the same attribute.
- There are multiple states, cases or processing branches of the same rule.
- There are multiple UI steps or multiple FRs enforcing the same rule.

Split into a separate BR when at least one condition is met:
- A different business goal or policy.
- An independent scope of application.
- It can be changed or approved independently (including exceptions to another rule).
- Merging it into another BR loses meaning or makes it hard to trace.

**A rule used by only 1 FR:**
- If it is processing behavior → write it in the FR, do not create a BR.
- If it is a changeable business constraint (threshold, limit, formula, policy) → still put it in a BR, so the value has one clearly defined place.

### 2.3 The Rule sentence must be clear enough

Do not add columns to the BR table. The Rule sentence (1–2 sentences) must answer on its own:

| Element | Requirement | Example |
|--------|---------|-------|
| Scope | Which object / scope it applies to | "Retail orders…" |
| Condition | The condition of application; with multiple conditions, state "and" / "or" explicitly | "…with a value ≥ 10 million **and** paid later…" |
| Boundary | Use symbols or precise words: `>`, `≥`, `<`, `≤`, "from … to …" (state whether inclusive or not) | "≥ 10,000,000 VND", not "large orders" |
| Constraint / formula | State clearly what must be true; write formulas explicitly | "Fee = 1% of the value, minimum 10,000 VND" |
| Exception | The main exception, if any | "…except VIP customers." |

Do not use vague words ("large", "small", "usually", "valid", "recent") unless they are defined in 1.3 Definitions or in the BR itself.

### 2.4 BRs do not contain system behavior

In the Rule column, flag the following patterns immediately and move them to FR / UI:
- "The system / application / API … must …"
- "Display / screen / popup / button / click / press …"
- "Save to / database / send request …"
- Specific triggers or UI events ("When the user presses Save…")
- A list of every processing case

The user as subject is allowed when describing a business right or obligation: "Only the owner may change the visibility mode of a post."

### 2.5 Example

**Input:** "Add a Public setting with 2 options, On and Off."

❌ Split by option:

| ID | Rule |
|----|------|
| BR-001 | Add Public setting |
| BR-002 | Public On allows… |
| BR-003 | Public Off does not allow… |

❌ Capability / system behavior written instead of a rule:

| ID | Rule |
|----|------|
| BR-001 | Users can configure Public On/Off. The system applies the corresponding behavior. |

✅ One business rule, detailed cases go down to FR:

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Posts in Public mode can be viewed by everyone; in Private mode only the owner can view them. Only the owner may change the mode. New posts default to Private. | User request | |

FRs enforcing BR-001:
- FR-01: The owner changes the Public / Private mode.
- FR-02: A viewer opens a post → the system displays or blocks it according to the mode (per BR-001).

---

## 3. Functional Requirement

### 3.1 The unit of an FR

**1 FR = 1 trigger or 1 user goal.** The steps to reach that goal belong in the Main Flow of the same FR.

- Split FRs when: the trigger differs, or that part of the behavior can be changed / tested independently.
- Do not split each step into its own FR — that loses the business context and makes the SRS long.
- Do not cram behaviors with different triggers into one FR (e.g., placing an order + end-of-day report).

### 3.2 FR structure (per the template table, do not add columns)

| Column | Requirement |
|-----|---------|
| Trigger | The triggering event or condition: user action, system event, state change, point in time. Preconditions (if any) are noted here as well. |
| Main Flow | Numbered steps. **The last step is a result observable by the user / external system** (what is displayed, what state changes, who receives what notification). |
| Alternative / Error | What the system does when a condition is not met or a BR is violated (reject, display ERR-xxx, allow retry…). If none → write "No exceptions". |
| Source | The origin of the requirement (URD, ticket, user request, `[ASSUMPTION]`, code reference). |

### 3.3 Reference the BR instead of copying it

- At the step where the rule applies, write "(per BR-xxx)". **Do not copy the BR's threshold, condition or formula** into the FR.
- The FR must still be readable on its own in terms of **behavior**: the reader knows what the system does in each case. The concrete values of the rule are looked up in the BR.
- ❌ "If the order is ≥ 10,000,000 VND, create an approval request." — copies the threshold.
- ❌ "Process per BR-001." — does not describe behavior.
- ✅ "If the order needs approval (per BR-001), the system creates an approval request and sends a notification to the manager."

### 3.4 Testable, no implementation detail

- QA must be able to answer: "What do I do and what do I observe to know whether this FR is right or wrong?"
- An FR describes WHAT, not HOW: no table names, frameworks, APIs, classes or technical mechanisms (details in `srs-flow.md` § Conversion rules when reverse-engineering). Code references belong only in Source.

---

## 4. One place of definition for each business value

| Value type | Where it is defined | What other places write |
|--------------|----------------|--------------|
| Business thresholds, limits, formulas, policies | BR | FR, Validation: "per BR-xxx" |
| Input constraints (length, format, required) | Validation column of UI Components | FR: "per the validation of UI-xx" |
| Message content | Error Messages (ERR) | FR, Validation: only the ERR-ID |
| Terms | 1.3 Definitions | Use the exact term, do not redefine it |

- **Exception:** ERR text is the actual displayed sentence and may contain a value (e.g., "Maximum 100 characters"). This is allowed, but when the value changes the ERR must be updated too (see Edit Mode in `srs-flow.md`).
- **One-way references:** FR / Validation point to the BR. Do not list FRs in the BR, and do not generate a BR → FR traceability matrix — that is a second copy that will drift when one side is edited. To find out where a BR has impact → search for the BR-ID in the file.

---

## 5. Requirement language

- Sentences in BR / FR / NFR are **mandatory** by default. Sentences describing system behavior (FR, NFR) are written as affirmative statements with plain verbs ("The system displays ERR-001"), without "must" / "shall" — the same convention as `requirements.md` of the `develop` skill, so requirements extracted from the SRS do not need rewriting. A BR is a policy, so it states "what must hold" (e.g. "Orders ≥ 10,000,000 VND must be approved by a manager").
- Do not use "should", "may", "is expected to", "usually" with the system as subject. If uncertain → `[ASSUMPTION]` + Open Question (SRS) or Open Issue (BD).
- "The user can / may …" is valid when describing a user's right.
- Do not use vague words ("fast", "efficient", "user-friendly", "reasonable", "appropriate") without an accompanying number or definition.

---

## 6. BR / FR checklist

Used in STEP 3 and Edit Mode of `srs-flow.md`. Performed internally — do not put the checklist into the SRS.

**BR**

| # | Criterion |
|---|----------|
| BR-C1 | Each BR is a business policy / constraint; it does not describe what the system, UI or API does (§2.1, §2.4). |
| BR-C2 | BRs are not split by option / case / state; no BRs with duplicate meaning; no BR created just to have a reference ID (§2.2). |
| BR-C3 | Scope, condition, boundary, AND/OR, formula and exception are clear; no undefined vague words (§2.3). |
| BR-C4 | Each BR is referenced by at least one FR or the Validation column. A BR that nothing references → a missing FR or a redundant BR. |
| BR-C5 | Each BR has a Source. |

**FR**

| # | Criterion |
|---|----------|
| FR-C1 | Each FR corresponds to one trigger / one user goal (§3.1). |
| FR-C2 | Has a Trigger and a numbered Main Flow; the last step is an observable result (§3.2). |
| FR-C3 | Alternative / Error describes the behavior when a condition or BR is not met, or states "No exceptions". |
| FR-C4 | References the BR-ID, does not copy the BR's value / condition / formula; still describes the full behavior (§3.3). |
| FR-C5 | Testable pass/fail; no implementation detail; has a Source (§3.4). |

**Consistency**

| # | Criterion |
|---|----------|
| CS-1 | No two BRs contradict each other. |
| CS-2 | No two FRs contradict each other (same trigger and condition but different results). |
| CS-3 | No FR / VAL contradicts the BR it references (condition, boundary, exception). |
| CS-4 | Each business value is defined in only one place per §4 — check every number and threshold in the SRS. |
| CS-5 | A business concept uses a single name throughout BR, UI and FR. |
