# Permission Cases — Suggestion File

Used to generate the **Permission group** (step 2.2).

Take the cases according to the roles/workflow of the current spec. Skip categories that do not apply.

---

## Authentication

| Case | Description | Priority |
|------|-------|----------|
| Access a login-required page while not logged in | Redirect to the login page | P0 |
| Access a login-required page after logging in | Correct content is displayed | P0 |
| Session expired → access a protected page | Redirect to login; after login, back to the original page | P1 |
| Access a public page while logged in | No redirect, displays normally (or redirect to home if designed that way) | P1 |
| Log out → re-access a logged-in URL | Redirect to login | P1 |
| Remember me / persistent session | After closing and reopening the browser → still logged in or not (per design) | P2 |

---

## Role-Based Access Control (RBAC)

Apply each role in the spec to each function that needs checking.

### Read Access

| Case | Description | Priority |
|------|-------|----------|
| Role WITH view permission → sees the content | List/detail displayed in full | P0 |
| Role WITHOUT view permission → blocked | 403 or redirect or menu hidden | P1 |
| Role can view but not edit → does not see the Edit button | Edit button hidden or disabled | P1 |

### Write Access

| Case | Description | Priority |
|------|-------|----------|
| Role WITH create permission → creates successfully | Submit form → record is created | P0 |
| Role WITHOUT create permission → blocked | "Create new" button hidden; direct API access → 403 | P1 |
| Role WITH edit permission → edits successfully | Edit and save → changes are saved | P0 |
| Role WITHOUT edit permission → blocked | Form displayed read-only or redirect | P1 |

### Delete Access

| Case | Description | Priority |
|------|-------|----------|
| Role WITH delete permission → deletes successfully | Click Delete → confirm → record is deleted | P0 |
| Role WITHOUT delete permission → button hidden/disabled | Delete button not visible; calling the delete API directly → 403 | P1 |
| Admin deletes another user's record | Succeeds if the admin has cross-user delete permission | P1 |

---

## Resource-Level Permission

| Case | Description | Priority |
|------|-------|----------|
| User views their own resource | Success | P0 |
| User views another person's resource | 403 or 404 (per design) | P0 |
| User edits their own resource | Success | P0 |
| User edits another person's resource | 403 — not allowed even with the same role | P0 |
| User deletes their own resource | Success | P1 |
| User deletes another person's resource | 403 | P1 |
| Admin views/edits any user's resource | Success (if the admin has permission) | P1 |

---

## Workflow Stage Permission

Apply when the feature has a stateful workflow (Draft → Pending → Approved → Rejected).

| Case | Description | Priority |
|------|-------|----------|
| Creator can edit when status = Draft | Success | P0 |
| Creator CANNOT edit when status = Pending | Form read-only or blocked | P1 |
| Approver can Approve/Reject when Pending | Approve/Reject buttons displayed and working | P0 |
| Creator CANNOT self-Approve | Approve button hidden or 403 | P1 |
| After Approved → nobody can edit (except Admin) | Form locked | P1 |
| Reverse transition (Approved → Draft) is blocked (if not allowed) | "Revert to Draft" button hidden or 403 | P1 |
| Reviewer role can only comment, cannot Approve | Approve button hidden for the Reviewer role | P1 |

---

## API-Level Permission Bypass

Check that the backend does not rely only on the UI to enforce permissions.

| Case | Description | Priority |
|------|-------|----------|
| Call the create-record API with a role without permission | HTTP 403, no record created | P1 |
| Call the API to delete another user's record (not admin) | HTTP 403 | P1 |
| Call the API with an expired/invalid token | HTTP 401 | P1 |
| Call the API with a lower role's token for an endpoint requiring a higher role | HTTP 403 | P1 |

---

## UI Permission Visibility

| Case | Description | Priority |
|------|-------|----------|
| User without permission → action button hidden or disabled | "Delete", "Approve", "Export" not visible without permission | P1 |
| Menu item hidden by permission | "User Management" visible only to Admin | P1 |
| Field read-only by permission | Regular user cannot edit the "Status" field | P1 |
| Sensitive data hidden by permission | Account number, salary displayed only to those with permission | P1 |

---

## Notes

- For each role in the spec, check: Read, Create, Update, Delete for each resource
- Prioritize testing API-level bypass because the UI is only the first line of defense
- Permission cases and Security cases may overlap — see also `security-cases.md` for the attacker's perspective
