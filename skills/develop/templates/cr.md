---
name: cr-{cr-name, kebab-case}
version: 1.0.0
description: {One-sentence summary of what this change is and why}
projects: [{project}]
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Change Request: {CR Name}

## Change Request

{Describe the change: what needs to be done, why, who requested it. 2–4 sentences is enough.}

---

## Impact Analysis

**Affected functionality:** {Feature name / component / flow}

**Current behavior:** {Describe how it currently works}

**Behavior after CR:** {Describe how it will work after the change}

**Breaking change:** ☐ Yes / ☐ No
_(If Yes: describe what is affected and how it needs to be handled)_

---

## Change Design

{How to implement the CR — enough detail to code without guessing. Describe:
the pattern used, data flow, interface changes if any.}

---

## Files Changed

| File | Operation | Description |
| --- | --- | --- |
| `path/to/file.ts` | Edit | {Specific change} |
| `path/to/file.ts` | Create | {Content / purpose} |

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

**✓ Checkpoint:** {Condition confirming the CR has been implemented — e.g. "Build ok, feature runs with new behavior"}

---

## Result Verification

- [ ] {New behavior works correctly — describe action and observable outcome}
- [ ] {Old behavior has no regression — unchanged parts still work}
- [ ] {Breaking change (if any) has been handled}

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

- **OQ-01:** {Describe the unclear point — e.g. "Does the new rule apply to existing users or only new ones?"}
- **OQ-02:** {...}
