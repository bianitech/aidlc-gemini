# Impact scope analysis strategy (Impact Scope)

## 1. Objective

Analyze a code change and list the **impact scope (Impact Scope)** of that change.

### Definition

**Impact = the dependencies affected by the code change.**

Do not include in the Impact Scope the feature itself that the requirement asks to change.

Example:

* The requirement asks to change feature `A`.
* The code change modifies logic `A`.
* `B` calls or depends on `A`.
* `C` uses the output/data produced by `A`.

Result:

* `A` = **not Impact Scope** if `A` is exactly the feature the requirement asks to change.
* `B`, `C` = **Impact Scope** if there is evidence they are affected by the code change.

If there is no requirement:

> There is no predefined scope to exclude. List all areas with evidence of being affected by the code change.

---

## 2. Input

The skill can receive:

* Code diff / changed files
* Pull request
* Commit
* Requirement / ticket / specification, if available
* Repository source code
* Architecture / API / screen documentation if available

The requirement is **optional**.

---

## 3. Distinguish 2 cases

### Case A — There is a clear requirement

First determine:

> Which features does the requirement directly ask to change?

This is the **Requirement Scope**.

The Requirement Scope **must not be included in the Impact Scope**.

Then analyze the dependencies of the code change to find other affected features.

Example:

```text
Requirement:
Change the shipping fee calculation logic.

Changed:
ShippingFeeCalculator

Dependency:
Checkout → ShippingFeeCalculator
Invoice → Order.shippingFee
Reporting → Order.shippingFee
```

Impact Scope:

```text
Checkout Screen > Display Shipping Fee
Invoice Screen > Calculate/Display Shipping Fee
Reporting > Shipping Fee Data
```

Do not list:

```text
Shipping fee calculation
```

if that is exactly the feature the requirement asks to change.

#### Important

Do not drop a dependency just because the requirement says that feature is "out of scope".

If the actual code change affects a feature that the requirement marks as out of scope, that feature must still be listed in the Impact Scope.

Example:

```text
Requirement:
- In scope: Product search
- Out of scope: Recommendation

Code change:
Shared SearchQuery model changed.

Recommendation → RecommendationService
                 → Shared SearchQuery
```

Result:

```text
Recommendation > recommendation logic
```

is still Impact Scope because it is an actual dependency that is affected.

---

### Case B — No requirement

There is no predefined scope to exclude.

Analyze the whole repository to find the dependencies affected by the code change.

Include in the Impact Scope only when there is evidence.

Do not speculate based on module names, file names, or business assumptions.

If there is not enough evidence, do not list it as impacted.

---

## 4. How to identify affected dependencies

Analyze along the following directions.

### 4.1. Direct dependency

Find the functions, classes, services, modules, or components that directly:

* call the modified function/method
* import the modified module
* implement/extend the modified interface
* consume the modified API
* use the modified type/model/schema
* read the output of the modified logic
* write/read data whose behavior has changed

Example:

```text
SearchService.search()
        ↑
SearchController
```

If `SearchService.search()` changes and `SearchController` depends on its behavior:

```text
SearchController → search endpoint
```

is impacted.

---

### 4.2. Indirect dependency

Trace dependencies across multiple layers.

Example:

```text
A
↓
B
↓
C
↓
D
```

If the code change at `A` changes behavior that `C` or `D` depends on, `C` and `D` must be considered impacted.

Do not limit impact analysis to direct callers.

---

### 4.3. Data dependency

Also analyze dependencies through data.

Example:

```text
TaxCalculator
    ↓
Order.taxAmount
    ↓
InvoiceService
```

`InvoiceService` does not call `TaxCalculator` directly but uses the changed data.

If there is evidence that `InvoiceService`'s behavior depends on that data, list:

```text
Invoice Screen > Tax Calculation/Display
```

---

### 4.4. API / contract dependency

If the code change modifies:

* API request
* API response
* HTTP status
* validation
* DTO
* schema
* event
* message
* serialization format

then find all consumers of that contract.

Example:

```text
GET /orders/{id}
        ↓
OrderResponse
        ↓
Web UI
Mobile API consumer
External service
```

Affected consumers must be included in the Impact Scope if there is evidence.

---

### 4.5. Configuration dependency

Analyze dependencies through:

* configuration
* feature flag
* environment variable
* routing
* dependency injection
* build configuration

If the code change alters the behavior of a configuration or a configuration consumer, consider that consumer.

---

### 4.6. Shared component dependency

Pay special attention to:

* shared utility
* common library
* base class
* shared component
* common model
* shared DTO
* shared validation
* shared middleware

A change in a shared component can affect many features.

The actual consumers must be traced before drawing a conclusion.

---

## 5. Evidence rule

Every Impact Scope entry must have **evidence from the codebase**.

Evidence priority order:

1. Direct code reference
2. Call/reference relationship
3. Data flow
4. API/contract usage
5. Configuration/dependency relationship
6. Documentation with a clear mapping to the code

The following are not considered strong enough evidence:

* A file name that looks related
* A module name that looks related
* Speculation about business behavior
* "Might" be affected but no reference found
* General domain knowledge

If no evidence can be found, **do not include it in the Impact Scope**.

---

## 6. Identifying the "affected feature"

The output must represent the dependency in the form:

```text
<Screen name (Url)> or <API name (HTTP Method /endpoint)> > <Affected logic name>
```

Examples:

```text
Order Detail (/orders/:id) > Calculate Order Total
GET /orders/{id} > Build Order Response
Checkout (/checkout) > Calculate Shipping Fee
POST /orders > Validate Order Price
```

### Mapping

If the dependency belongs to the UI:

```text
<Screen name (Url)> > <Logic name>
```

Examples:

```text
Checkout (/checkout) > Display Shipping Fee
Order Detail (/orders/:id) > Calculate Order Total
```

If the dependency belongs to the API:

```text
<API name (HTTP Method /endpoint)> > <Logic name>
```

Examples:

```text
GET /orders/{id} > Build Order Detail Response
POST /orders > Validate Order Amount
```

If neither the screen nor the endpoint can be identified:

```text
<Module/Component> > <Logic name>
```

Example:

```text
InvoiceService > Calculate Tax Amount
```

Do not invent screen or endpoint names if the repository does not provide evidence.

### General naming principles

Applies to screen names, API names, and logic names:

- **Prefer names already agreed in the project**: If you have read project documentation (steering, spec, requirements, design, API docs...) and the screen / API / feature name is already defined there, use that exact name — do not rename it.
- **Name based on meaning, not technical names**: Read the code or documentation to understand *what the feature does*, then choose a name that correctly describes the business action. Avoid generic technical names (`handleRequest`, `processData`, `execute`) if they do not describe the actual business behavior.
- **The name must answer**: *"What is this screen / API / feature doing for the user or the system?"*

### How to determine the screen name and URL

Apply the general naming principles, then look for technical sources in this order:

1. **File/component name**: Infer from the file name if it is clear enough. E.g. `CheckoutPage.tsx` → `Checkout (/checkout)`.
2. **Router file**: If there is no URL yet, grep the component name in the router file to get the route path.
3. **Cannot be determined**: Skip the name part, do not fill in a placeholder.

### How to determine the API name and endpoint

Apply the general naming principles, then look for technical sources in this order:

1. **Route definition in the diff or controller**: Take `HTTP Method + /path` from the decorator or route registration (`@Get`, `router.get`, `app.get`...).
2. **Cannot be determined**: Skip the name part, do not fill in a placeholder.

### How to determine the affected logic name

The logic name describes the **specific affected feature** within that screen or API — not a file or class name.

Apply the general naming principles, then look for technical sources in this order:

1. **Function/method name**: Use it as a hint if the function name already describes the business behavior clearly. E.g. `calculateShippingFee()` → `Calculate Shipping Fee`.
2. **Cannot be determined**: Skip the name part, do not fill in a placeholder.

---

## 7. Refer column

Each impact must reference the code that causes the effect.

The `Refer` column must contain:

```text
<file path>:<line> → <evidence file>:<line>
```

Where:

* **Before `→`**: the file/line in the code change that causes the impact
* **After `→`**: the file/line proving the dependency (can be omitted if it is the same file as the first part)

Example:

```text
TaxCalculator.ts:42 → InvoiceService.ts:87
```

Each end is a markdown link: short display text (file name:line), URL relative from the report's location — per `SKILL.md` § Output writing rules.

### The reference must point out:

> Which file/line in the code change causes this dependency to be affected.

Do not reference only the dependency's file.

---

## 8. Output format

Return only the main Impact Scope table.

| # | Affected feature                                     | Refer                                          |
|---|------------------------------------------------------|------------------------------------------------|
| 1 | Checkout (/checkout) > Calculate Order Total         | `TaxCalculator.ts:42` → `OrderService.ts:87`   |
| 2 | Get Order Detail (GET /orders/:id) > Build Response  | `OrderService.ts:87`                           |
| 3 | Invoice Detail (/invoices/:id) > Display Tax Amount  | `TaxCalculator.ts:42` → `InvoiceService.ts:31` |

If no impact is found:

```text
No affected dependency could be identified from the code change based on the available evidence.
```

---

## 9. Exclusion rules

Do not include in the table:

### 9.1. The feature itself that the requirement asks to change

If:

```text
Requirement Scope:
Checkout > Calculate Shipping Fee
```

and the code change is within this logic, do not include it in the Impact Scope.

### 9.2. Files/modules that are only modified but are not dependencies

A changed file does not mean impacted functionality.

### 9.3. Callers that do not actually depend on the changed behavior

A module importing or calling a function does not automatically mean that module is affected.

You must determine whether the behavior/data/contract the caller uses has changed.

### 9.4. Hypothetical impact

Do not list:

```text
Might affect Mobile App
Might affect External System
Might affect Reporting
```

if there is no evidence in the repository or documentation.

---

## 10. Analysis principles

### Rule 1 — Impact is not Change Scope

```text
Change Scope:
What the code change directly modifies.

Impact Scope:
The dependencies affected by that change.
```

### Rule 2 — The requirement is used only to exclude the intended scope

With a requirement:

```text
Impact = Dependencies affected by change
          - Functions explicitly/directly targeted by requirement
```

Without a requirement:

```text
Impact = All evidenced affected dependencies
```

### Rule 3 — Do not speculate

Conclude impacted only when there is evidence.

### Rule 4 — Trace multiple layers

Do not stop at the direct caller.

### Rule 5 — Trace both code dependencies and data dependencies

Do not only look for function calls.

### Rule 6 — Impact must be explainable

For each row, you must be able to answer:

> "Where in the code change does this feature get affected?"

If it cannot be answered with a code reference, do not include it in the result.

### Rule 7 — Prefer precision over recall

When unsure between "Has evidence" and "Possibly", include only cases with evidence in the Impact Scope.

Do not widen the scope just to avoid missing a hypothetical impact.

---

## 11. Execution process

Proceed in this order:

1. Read the code diff and determine exactly which behavior/contract/data changed.
2. If there is a requirement:
   * identify the features the requirement directly asks to change;
   * mark them as `Change Scope` and exclude them from the Impact Scope.
3. Find direct dependencies.
4. Trace indirect dependencies.
5. Trace data dependencies.
6. Trace API/contract/event dependencies if any.
7. Map dependencies to screens, endpoints, or components/logic.
8. Check evidence for each dependency.
9. Remove dependencies based only on assumptions.
10. Output the Impact Scope table in the required format.
11. Each row must have the file and line of the code change causing the impact, with evidence if needed.

---

## 12. Output quality criteria

A valid result must ensure:

* The intended requirement scope is not included in the Impact Scope.
* No indirect dependency with evidence is skipped.
* No hypothetical dependency is included in the result.
* Each impact has code evidence.
* `Refer` points back to the code change causing the impact; if more evidence is needed, use the `cause → evidence` format.
* Feature names follow the `Screen > Logic` or `HTTP Method Endpoint > Logic` format.
* Screen/endpoint names are not invented when there is no evidence.
* Do not claim "all impacted areas" if the repository does not have enough information to verify.
