---
name: fixbug-{bug-name, kebab-case}
version: 1.0.0
description: {One-sentence summary of what this bug is — main symptom}
projects: [{project}]
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Fix Bug: {Short bug description}

## Symptoms

**Current behavior:** {Describe how the bug occurs — input, action, actual output}

**Expected behavior:** {What should have happened instead}

**Steps to reproduce:**
1. {Step 1}
2. {Step 2}
3. → Bug appears

_(Remove if bug occurs continuously without reproduction steps.)_

---

## Root Cause

{Root cause after reading the code — specific down to file and line. Do not
write generically "due to wrong logic".}

**Related file:** `{path/to/file.ts}:{line}`

---

## Solution

{How to fix — describe the changes to be made. If there are multiple approaches,
explain why this one was chosen.}

---

## Files Changed

| File | Operation | Description |
| --- | --- | --- |
| `path/to/file.ts` | Edit | {Specific change} |

---

## Fix Steps

- [ ] **1.** {Step name}
  - **File:** `path/to/file.ts`
  - **What to do:** {Specific description}
  - **Verify:** {How to know this step is correct}

- [ ] **2.** {Next step if needed}
  - **File:** `path/to/file.ts`
  - **What to do:** {Description}
  - **Verify:** {Criteria}

---

## Post-Fix Verification

- [ ] {Reproduce the bug using the steps above — bug no longer occurs}
- [ ] {Expected behavior is correct}
- [ ] {No regression in related functionality}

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

- **OQ-01:** {Describe the unclear point — e.g. "What is the expected behavior when X?"}
- **OQ-02:** {...}
