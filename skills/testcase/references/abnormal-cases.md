# Abnormal Cases — Suggestion File

Used to generate **Logic > Case error** (step 2.5).

Each item is already tagged with a type: **ST** (exception flow — has ordered steps) or **EG** (single trigger).

---

## How to use

1. Read the list → pick the cases that fit the spec (do not take all of them)
2. Consider: does this feature have a complex flow, session, network dependency, or concurrent access?
3. For **ST** cases: write the full scenario (precondition → steps → expected)
4. For **EG** cases: single trigger, no need for many steps

---

## Network & Connectivity

| Case | Type | Description |
|------|------|-------|
| Connection lost mid-operation | ST | User is operating → network drops → submit → check behavior |
| Slow network (timeout) | ST | Request times out due to slow network → system shows a message and falls back |
| Server error (5xx) | EG | API returns 500 when submitting a valid form |
| Service unavailable (503) | EG | Dependent service is unavailable |
| Partial response | EG | API returns an incomplete/malformed response |

---

## Session & Authentication

| Case | Type | Description |
|------|------|-------|
| Session expires mid-form | ST | User is filling a form → session expired → submit → redirected to login; is the data preserved? |
| Session expires mid-wizard | ST | User is at step 3/5 → session expired → log in again → returns to the correct step? |
| Logged in on 2 devices at the same time | EG | Log in on tab B while tab A is open → behavior of tab A |
| Token expired (API) | EG | Send a request with an expired JWT/Bearer token |
| Session invalidation after logout | EG | After logout, reuse the old session token → must be rejected |

---

## Form & Data Entry

| Case | Type | Description |
|------|------|-------|
| Refresh mid-form | ST | Fill part of the form → F5 refresh → is the data preserved? |
| Back button after successful submit | ST | Submit form → success → press Back → no re-submit, or a warning is shown |
| Back button to previous step (wizard) | ST | Wizard step 3 → click Back to step 2 → is step 2 data kept or reset? |
| Close tab mid-way | EG | User closes a tab with an unsubmitted form → is a draft saved? |
| Paste unusual data | EG | Paste from clipboard containing HTML or special characters |
| Copy-paste from Excel | EG | Data from Excel may contain hidden tabs, newlines |

---

## Concurrent Operations

| Case | Type | Description |
|------|------|-------|
| Double-click Submit | EG | Click the Submit button twice quickly → only 1 record is created |
| Submit from 2 tabs at the same time | ST | Open the form in 2 tabs, submit almost simultaneously → behavior |
| Concurrent edit | ST | User A and User B edit the same record → User A saves → User B saves → conflict handling |
| Delete a record being edited | EG | User A edits a record → User B deletes the record → User A saves → behavior |
| Concurrent status change | EG | 2 admins approve the same request → only 1 succeeds |

---

## Navigation & Workflow

| Case | Type | Description |
|------|------|-------|
| Direct access to a later step's URL (skip step) | ST | Directly access the URL of wizard step 3 before completing steps 1, 2 |
| Going back after completing the workflow | ST | After Approve, press Back → cannot edit the locked state again |
| Deep link with an invalid ID | EG | Access `/orders/99999999` with a non-existent ID → 404 or redirect |
| Bookmarked URL after the resource is deleted | ST | Open a bookmarked URL of a deleted resource → show 404 or redirect to the list |
| Invalid state transition | EG | Try to move from "Cancelled" → "Approved" (skipping stages) |

---

## Data Integrity

| Case | Type | Description |
|------|------|-------|
| Delete a record that is being referenced | ST | Delete a Category that has Products → show a warning or cascade |
| Create duplicate records | EG | Submit the form twice quickly → 2 identical records are created |
| Import data with duplicates | ST | Import a file containing duplicate rows → how the system handles it (skip/update/error) |
| Update a record while it is in use | EG | Update a Permission role while a user is on a session with the old role |

---

## File Operations

| Case | Type | Description |
|------|------|-------|
| Upload interrupted | ST | Upload a large file → connection lost mid-way → is the file corrupted? |
| Download a file being created | EG | Request to download a file that is still being generated → behavior |
| Disk full | EG | Upload when the server does not have enough storage |
| File deleted after upload | EG | Download link points to a file already deleted from storage |

---

## Browser & Client

| Case | Type | Description |
|------|------|-------|
| Disable JavaScript | EG | Turn off JS → does the form still work? does validation still run? |
| Multiple browser tabs | EG | Open the same page in 2 tabs, act in 1 tab → does the other tab become stale? |
| Print page or PDF export | EG | Print while a modal or tooltip is displayed |
| Wrong browser autofill | EG | Browser autofills the wrong field (e.g., fills the password into another field) |

---

## Notes

- Do not apply all cases — only take cases that can **realistically** occur with the current spec
- Default priority: ST exception flow → P2; EG → P2/P3
- Security-related cases (session, token) → see also `security-cases.md`
