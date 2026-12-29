---
name: plan-{feature-name, kebab-case}
version: 1.0.0
description: {One-sentence summary of what this feature does}
projects: [{project}]
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Plan: {Feature name}

## Purpose

**What the feature does:** {Short description — enough to understand WHY before reading the rest}

**User / actor:** {Who uses this feature}

---

## Requirements

{Short list of requirements — what the feature MUST do. No need to be as complete
as the acceptance criteria in requirements.md, but must be specific enough to verify.}

- {Requirement 1}
- {Requirement 2}
- {Requirement 3 — main edge case if any}

**Out of scope:** *(only list items easily mistaken as in-scope if not explicitly excluded — do not list obvious items; none → drop this line entirely)*

---

## Design

{How to implement — pattern, data flow, main components. Enough detail to code
without guessing. No need to write as long as design.md — only the important
decisions.}

**Integrates with:** {Existing module / service to connect with}

---

## Files Changed

| File | Operation | Description |
| --- | --- | --- |
| `path/to/file.ts` | Create | {Content / purpose} |
| `path/to/file.ts` | Edit | {Specific change} |

---

## Implementation Steps

- [ ] **1.** {Step name}
  - **File:** `path/to/file.ts`
  - **What to do:** {Specific description}
  - **Verify:** {How to know this step is correct}

- [ ] **2.** {Step name}
  - **File:** `path/to/file.ts`
  - **What to do:** {Description}
  - **Verify:** {Criteria}

**✓ Checkpoint:** {Condition confirming the feature has been implemented}

---

## Result Verification

- [ ] {Requirement 1 — describe how to verify with real action}
- [ ] {Requirement 2}
- [ ] {Main edge case has no error}

**Test command (if any):**
```bash
{command to run related tests}
```

---

## Notes

| Date | Step | Type | Description |
| --- | --- | --- | --- |
| | | DEVIATION / ISSUE / QUESTION | |

---

## Open Questions

{Points that are unclear found during code exploration — AI needs user
confirmation before implementing. Write `None.` if there are no questions.}

- **OQ-01:** {Describe the unclear point — e.g. "Is the actor a user or admin?"}
- **OQ-02:** {...}
