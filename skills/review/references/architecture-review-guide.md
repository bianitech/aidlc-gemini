# Architecture Review Guide

> A system perspective that adds what is easy to miss when looking only within the task scope.

## How to choose questions

Read the diff and choose from the groups below according to the real risk of the change. Only groups that appear in the diff get questions.

**Questions must be specific and answerable right away by looking at the code** — avoid generic questions like "security đã ổn chưa?" / "is security OK?" that do not point out where.

Do not ask again about what is already in Domain Review: tests, business rules, notifying stakeholders, DB safety, naming.

---

## Strategic Lenses

### Architecture & Technical Direction

Applies when the diff changes layer/module boundaries, introduces a new pattern, or contains an important design decision.

- Does the code follow the boundaries/layers defined in the SAD and TDD, without violating dependency direction?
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

- Is the new pattern documented (playbook or comments) so the team can follow it consistently?
