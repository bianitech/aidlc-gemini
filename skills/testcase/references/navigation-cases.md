# Navigation Cases — Suggestion File

Used to generate the **Navigation group** (step 2.1).

Take the cases that fit the spec's navigation structure. Do not apply all of them — skip unrelated cases.

---

## Direct URL Access

| Case | Description | Priority |
|------|-------|----------|
| Access a valid URL while logged in | Enter the URL directly → the correct page loads | P1 |
| Access a URL while not logged in | Redirect to the login page; after login, redirect back to the original URL | P1 |
| Access a URL with a non-existent ID | `/resource/99999` → show 404 or redirect to the list | P1 |
| Access a URL with an ID not belonging to the user | `/orders/123` (another user's) → 403 or redirect | P1 |
| Bookmarked URL after the resource is deleted | Open the URL of a deleted resource → 404 or redirect with a message | P2 |

---

## Menu & Sidebar Navigation

| Case | Description | Priority |
|------|-------|----------|
| Click menu item → navigates to the correct page | Each menu item leads to the correct page | P0 |
| Correct active state | The current page's menu item is highlighted | P1 |
| Menu item disabled (by permission) | User without permission → menu item hidden or disabled | P1 |
| Menu collapse/expand (sidebar) | Click collapse → sidebar shrinks, main content expands | P2 |
| Sub-menu dropdown | Hover/click a menu with a sub-menu → dropdown displays correctly | P1 |

---

## Tab Navigation

| Case | Description | Priority |
|------|-------|----------|
| Click tab → the correct tab content is shown | Content switches correctly, without mixing | P0 |
| Active tab shows the correct style | The selected tab has a distinct style | P1 |
| Switch tab → no data loss | Tab A data is not reset when switching to tab B and back to A | P1 |
| Default tab on page load | Page opened for the first time → the default tab is selected | P1 |
| First / last tab | First tab has no Previous, last tab has no Next | P2 |

---

## Breadcrumb

| Case | Description | Priority |
|------|-------|----------|
| Breadcrumb shows the correct hierarchy | Current page in the breadcrumb has the correct path | P1 |
| Click breadcrumb item → navigates correctly | Click a parent node → back to the parent page | P1 |
| Last node (current page) is not clickable | Current page in the breadcrumb is not a link | P2 |
| Breadcrumb on deep (nested) access | Long path → breadcrumb truncates or scrolls correctly | P2 |

---

## Pagination

| Case | Description | Priority |
|------|-------|----------|
| Click Next → next page loads correctly | Page 2 items differ from page 1, no duplicates | P1 |
| Click Previous → previous page loads correctly | Back to the previous page with correct data | P1 |
| Click a specific page number | Jumps to the correct page | P1 |
| First page → Previous is disabled | Cannot go to page 0 | P1 |
| Last page → Next is disabled | Cannot go to a non-existent page | P1 |
| Change page size → reset to page 1 | After changing 10→25 items/page, back to page 1 | P2 |
| URL reflects page number | URL changes when switching pages (allows bookmarking) | P2 |
| Total items and page count shown correctly | "Showing 21-30 of 150 items" is accurate | P1 |

---

## Back & Forward Button

| Case | Description | Priority |
|------|-------|----------|
| Browser Back → returns to the previous page | Browser Back button works correctly | P1 |
| Back after form submit → no re-submit | After a successful submit → Back → not submitted again | P1 |
| Back after redirect → no loop | After redirect A→B → Back from B goes to the correct place before A | P2 |
| Forward after Back | Browser Forward works correctly | P2 |

---

## Deep Link & URL State

| Case | Description | Priority |
|------|-------|----------|
| URL reflects the current state | Filter/search/sort are encoded in the URL | P2 |
| Share URL → others see the same view | Copy URL, open a new tab → same result | P2 |
| URL with valid query params | `?page=2&sort=name&order=asc` → loads correctly | P1 |
| URL with invalid query params | `?page=abc` → falls back to default, no crash | P2 |
| Hash navigation | Scrolls to the correct section when clicking an anchor link | P2 |

---

## Scroll Behavior

| Case | Description | Priority |
|------|-------|----------|
| Navigate to a new page → scroll to top | Does not keep the previous page's scroll position | P1 |
| Scroll position kept on Back (if required) | Back to list → scroll position kept | P2 |
| Sticky header/navbar | Header stays visible when scrolling down | P1 |
| Infinite scroll loads more | Scroll to the bottom → next items load | P1 |

---

## Loading States

| Case | Description | Priority |
|------|-------|----------|
| Loading indicator shown while navigating | Spinner or skeleton appears while loading | P1 |
| Loading state does not get stuck | After max timeout → show error or empty state | P2 |
| Clicking multiple times while loading | No duplicate requests or flash of content | P2 |
