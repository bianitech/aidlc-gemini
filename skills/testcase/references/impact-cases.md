# Impact Cases — Suggestion File

Used to generate the **Impact group** (step 2.8) — impact on other modules/features when a change is made.

Only apply when the feature has dependencies on other modules. Skip if the feature is completely isolated.

---

## How to determine scope

Before writing impact cases, determine:
1. This feature **changes what data** → which **other modules read** that data?
2. This feature **changes permission/role** → who is affected?
3. This feature **changes config/setting** → where is the config used?
4. This feature **creates side effects** (sends email, triggers a job, updates cache)?

---

## Data Propagation

| Case | Description | Priority |
|------|-------|----------|
| Create record → shown correctly in related module | Create Product → Product appears in the Order dropdown | P1 |
| Update record → other modules reflect it correctly | Edit Product name → does Order history show the new or old name? | P1 |
| Delete record → referencing modules handle it correctly | Delete Category → how are Products in that category handled (null, cascade, block) | P1 |
| Soft delete → other modules filter correctly | Archive User → User does not appear in the active list, but history still shows | P1 |
| Bulk update → all related modules update | Update prices of many products → do Cart, Invoice use the new or old price? | P1 |

---

## Permission Propagation

| Case | Description | Priority |
|------|-------|----------|
| Change user role → permissions across the system update immediately | Upgrade from Viewer → Editor → can edit immediately | P1 |
| Delete role → users with that role are affected | Delete role "Approver" → users with this role no longer see the Approve button | P1 |
| Change a role's permissions → current session updates | Admin revokes a permission → the active user can no longer access | P1 |
| Assign user to group → receives the group's permissions | User is added to a group → receives all group permissions | P1 |
| Create resource with special permission → permission initialized correctly | Create a private Project → only the owner and invited users see it | P1 |

---

## Config & Cache Invalidation

| Case | Description | Priority |
|------|-------|----------|
| Change setting → feature changes accordingly | Enable "Maintenance mode" → all regular users are blocked | P1 |
| Change setting → cache is invalidated | Update "Homepage banner" → homepage does not show the old banner from cache | P1 |
| Change email config → new emails are sent correctly | Change SMTP config → next email is sent via the new SMTP | P2 |
| Feature flag toggle → feature turns on/off immediately | Enable feature flag → feature appears for users | P1 |
| Rate limit config changes → applied immediately | Raise the limit from 10 → 100 req/min → takes effect on the next request | P2 |

---

## Side Effects

| Case | Description | Priority |
|------|-------|----------|
| Submit form → email notification sent correctly | Create Order → confirmation email sent to the customer | P1 |
| Submit form → email sent to the correct recipient list | Approve request → email sent to the requester, not to the whole team | P1 |
| Action → webhook is triggered | Create/update/delete record → webhook payload is correct and sent to the endpoint | P2 |
| Action → audit log is recorded | Delete record → audit log records correctly: who, when, what action | P1 |
| Action → background job is scheduled | Upload file → processing job is queued and runs | P2 |
| Cancel/Undo → side effects are rolled back | Cancel order → cancellation email sent; no further emails sent | P1 |

---

## Cross-Module Data Consistency

| Case | Description | Priority |
|------|-------|----------|
| Data calculated from multiple modules | Invoice total = sum(Order items) × tax → calculated correctly when the discount module applies | P1 |
| Report aggregated from multiple modules | Dashboard count shows correctly after adding/deleting a record | P1 |
| Search index is updated | Create/edit record → search results reflect it immediately or per the designed interval | P2 |
| Notification count updates correctly | Receive a notification → badge count increases; read → count decreases | P2 |

---

## Cascade Operations

| Case | Description | Priority |
|------|-------|----------|
| Delete parent → cascade to child (if any) | Delete User → also delete Profile, Settings, Preferences | P1 |
| Delete parent → block if there are active children | Delete Department → block if active Employees remain | P1 |
| Archive instead of delete → links still work | Archive User → Order still shows the user name, not "Deleted" | P1 |
| Restore after archive → correct state | Restore User → access regained, old data intact | P2 |

---

## Notes

- Impact cases are usually **ST** or **EG** — write the full scenario
- Scope in Expected Results must be clear: check in which module, which field
- Distinguish from Happy case: a happy case verifies the outcome within the same module; an impact case verifies the outcome in a **different module**
- Boundary example: "Save successfully → confirmation page shows correctly" = happy case; "Save successfully → warehouse module decreases stock" = impact case
