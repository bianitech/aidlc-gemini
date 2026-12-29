# Domain Review Guide

> These are the points **only a human can confirm** — either because they require running the real app, or because they require business context the AI does not have. They are also the places AI often gets wrong, so the dev must check them personally.

**How to use:** always consider groups A and C; consider group B only when the change has a migration, query or schema. Choose items that fit the change and rewrite them to be specific, do not copy them verbatim. Questions from the Code Review part that lack enough evidence also go here. If the report has an impact scope table, add a first item: the dev confirms that the table is correct and complete, and records corrections in Action.

## Group A — Business correctness & integration

Most business and integration correctness is guaranteed by the feature's test cases. But test cases are usually generated from the spec itself, so they inherit the very gaps in the spec — the last two items are what "tests pass" cannot catch and the dev must judge personally.

- **[DEV-A01]** Tried out against the real service in a test or staging environment, not just mocks, covering both the main path and edge cases.
- **[DEV-A02]** Where the spec is ambiguous or left open: the code result matches the **real business intent**, not just the literal meaning — and this was communicated to and confirmed with the relevant stakeholders (tester, BrSE, leader...) before doing it.
  - E.g. _Spec says "show recent orders" → AI does "the 10 latest orders", but it actually means "orders in the last 30 days". Both match the wording, only one matches the intent._
- **[DEV-A03]** Implicit business rules — known by the whole team but not written in the spec — are still handled correctly.
  - E.g. _"VIP customer orders are always processed first" is obvious to the team, but AI cannot know it unless someone writes it down._
- **[DEV-A04]** Changes affecting other parties have been communicated and confirmation feedback has been received from the relevant stakeholders.

## Group B — Data & Database

AI writes migrations correctly per the spec, but cannot foresee what happens on a production DB with real data.

- **[DEV-B01]** The migration script has no obvious risk: it does not lock the whole table, it can be rolled back, it does not drop/change the type of a column with data without a safe conversion step. Who runs it and in which environment depends on the project process — this criterion only requires that the dev has read and confirmed the script is safe before submitting.
- **[DEV-B02]** Indexes, constraints, and data types fit the actual volume and query patterns.
- **[DEV-B03]** After running the whole flow, there is no orphaned or inconsistent data.

## Group C — Naming & readability

AI names things correctly in a technical sense but often fails to reflect the team's business vocabulary.

- **[DEV-C01]** Variable / function / class names use the keywords already used across the whole project — AI often names things correctly within the task's scope but diverges from the terminology the project uses consistently elsewhere.
  - E.g. _The project uses `order` throughout, AI names it `booking` because the spec used that word._
- **[DEV-C02]** Anywhere the logic is unusual or complex (a workaround, a hidden constraint, the reason for choosing this solution over another) has a comment explaining **why**, not just **what**.
