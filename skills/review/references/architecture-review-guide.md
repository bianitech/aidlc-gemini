# Architecture Review Guide

> Suggested **focus points** for the reviewer: the tech lead on a merge request, or the dev when the project does not use MRs. This is a **strategic and system-level** perspective — adding what is easy to miss when looking only within the task scope, not re-confirming what was already done in the Domain Review part.
>
> The reviewer ticks `[x]` and records **Action** for each item in the report; feedback the dev needs to fix goes as comments on the MR (if any).

---

## 0. Reviewer's gate — the AI does not apply it

_For the reviewer when opening the report on the MR: if not satisfied, ask the dev to complete it before reviewing. The AI generates the Architecture Review part while the dev has not done the Domain Review yet, so it **does not use this gate to stop** — it still generates questions per § How the AI generates suggestions._

- The change includes all deliverables required by team rules (changelog, migration script, config update, related documentation…).
- The dev has completed the Domain Review part and CI passes.
- Relevant stakeholders have been notified and have confirmed (see DEV-A04).

---

## How the AI generates suggestions

The AI reads this PR's diff and chooses **2–4 specific questions** from the lenses list below, prioritized by the actual risk of the change. Do not list all groups evenly — only groups that actually appear in the diff get questions.

**Questions must be specific and answerable right away by looking at the code** — avoid generic questions like "is security OK?" without pointing out where.

**Do not repeat what has been confirmed in the Domain Review part.** If that part is done, the reviewer does not need to re-check: tests pass (DEV-A01), business correctness (DEV-A02/A03), stakeholder notification (DEV-A04), DB safety (DEV-B), naming (DEV-C).

---

## Strategic Lenses

### Architecture & Technical Direction

Applies when the diff changes layer/module boundaries, introduces a new pattern, or contains an important design decision.

- Does the code follow the boundaries/layers defined in steering, without violating dependency direction?
- Is the chosen pattern consistent with the codebase elsewhere, or does it create divergence?
- Is any technical debt created without an explicit plan?

### Scalability & Performance

Applies when the diff has new queries, data processing, or I/O-heavy code.

- Is this query or computation still correct when data volume and traffic exceed the **Assumed load** in the report?
- Does the caching strategy (if any) avoid stale data?

### Security (Independent Review)

Applies when the diff has a new endpoint, auth logic, or handles sensitive data.

- Is auth/authorization at the right level — not over-permissive, not under-restrictive?
- Does the API return sensitive information the client does not need?

### API & Contract Stability

Applies when the diff changes a public interface, endpoint, or event/message schema.

- Does the change break any client — internal or external?
- If breaking: are the migration path and communication plan clear?

### Cross-team & Cross-service

Applies when the diff touches a shared library, downstream code, or another service's API.

- Which other team or service is affected and may not have been notified?
- Is a coordinated deploy order or a feature flag needed?

### Observability & Production Readiness

Applies when the diff adds a new feature or changes an important processing flow.

- Are there enough logs/metrics to detect and investigate incidents when this feature runs for real?
- Is the fallback handled when a dependency fails?
- Is a rollback plan needed for this deployment?

### Maintainability & Knowledge Transfer

Applies when the diff introduces a new abstraction, a new pattern, or complex non-obvious logic.

- Is the new pattern documented (steering or comments) so the team can follow it consistently?
