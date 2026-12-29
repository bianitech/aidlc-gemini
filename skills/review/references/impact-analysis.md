# Impact scope analysis

List the **other** features affected by this change. Do not list features that the requirement directly asks to change. If there is no requirement, list every place that has evidence.

## Where to look

Start from the behavior, contract and data that changed (not from the files that changed), and trace through multiple levels:

- Places that call the function, use the type, or inherit the interface.
- Places that read the data this code writes: DB columns, cache, events, messages. They are affected even without a direct call.
- API consumers: web, mobile, other services.
- Places that depend on configuration, routing, feature flags, shared components.

## Evidence

- Each row in the table must be able to point to: which line of the change makes this feature change, and which line proves the dependency.
- An import or a function call is not enough; it must use exactly the part that changed.
- If the requirement says feature X is "ngoài phạm vi" / "out of scope" but the code makes X change as well, still list it.
- Do not list "may be affected" without evidence. If the caller is outside the workspace, record it in Not checked.

## Table

| # | Affected features | Basis |
|---|---|---|
| 1 | Checkout (`/checkout`) > Calculate order total | `tax.ts:42` → `order-service.ts:87` |
| 2 | `GET /orders/{id}` > Tax amount in the response | `tax.ts:42` → `order-mapper.ts:31` |

- Name features in the form `Screen (URL) > Logic` or `METHOD /path > Logic`; if that cannot be determined, use `Module > Logic`. Use names that already exist in the SRS, screenflow or API contract; do not make up URLs.
- If there are no rows, write: "No other affected features found, based on the code in the workspace."
