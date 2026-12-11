# Code inspection questions — Code Review

> Used in the "Inspect code" step of Code Review. These are suggested questions, not a checklist to score in full: record findings only for things found and verified. If steering (`{steering_dir}/`) has its own conventions → prefer steering over default best practices.
>
> Each perspective has a **Where AI often goes wrong** line — places where AI-written code often deviates, so inspect them more closely.

---

## 1. Spec and scope correctness

**Where AI often goes wrong:** adds features beyond the requirement, edits files outside the scope, gets the wording right but the intent wrong.

Applies only when there is a requirement source (`tasks.md` → `requirements.md` → PR description → the user's request in the session).

- Does the code do everything, and only what, the requirement asks? Is there any feature, parameter, or branch nobody asked for?
- Was any file edited outside the agreed scope?
- Where the spec is ambiguous, which interpretation did the code choose? Is it reasonable for the business intent, or does the dev need to confirm?
- With an approved `design.md` / BD: does the code deviate from design decisions (flow, contract, data model)? Deviation — even when technically correct → ❌ Required: fix the code or update the design document.

## 2. Correctness

**Where AI often goes wrong:** writes the happy path well but misses error paths, edge cases, and retries.

- Does the code do what the test (or spec) says it must do?
- Edge cases: null/empty, boundary values, empty lists, duplicate values?
- Error path: how are errors from DB/API/IO handled? Are error responses in the project's format and convention?
- Is there shared state, a race condition, off-by-one, inconsistent state when a step fails midway?
- Can the operation be called again (HTTP retry, queue re-delivery, scheduled job) — is calling it again safe (idempotent)?
- Are configuration values (URL, timeout, limit, key) hardcoded instead of taken from config/env/constants?

## 3. Readability and simplicity

**Where AI often goes wrong:** long, repetitive code, unnecessary abstractions; names that are technically correct but diverge from project terminology.

- Do variable/function/class/file names follow steering conventions and use the terminology the project uses consistently?
- Could it be done with less code? Is the abstraction worth the complexity it adds (no generalization until the third use case)?
- Is logic that already exists elsewhere copy-pasted, or an existing helper rewritten?
- Does it hand-write something the standard library or platform already does?
- Is there a function doing several unrelated things, hard to read or test? Split by responsibility, not by line count.
- Is a new conditional branch attached to an unrelated flow?
- Is there dead code, `TODO`, `FIXME`, or an unreplaced placeholder?
- Format/style is the linter's job — record a ⚠️ Nit only when the repo has no linter/formatter and the code clearly deviates from the surrounding code.

## 4. Architecture and integration

**Where AI often goes wrong:** creates files in the wrong directory, adds its own layers, integrates against a different interface than the one defined.

- Is the new file in the right directory per the architecture (`structure.md`)? Did it create its own layer/directory outside the design?
- Do imports/dependencies go in the right direction, without cycles?
- Does code calling other modules use the defined interface/contract?
- Does it break backward compatibility of a shared API/interface without a migration path in the design?
- Is feature-specific logic placed in a shared module?
- Does the refactor actually reduce complexity, or just move it elsewhere?

## 5. Security

**Where AI often goes wrong:** leaves credentials in code, skips validation, logs sensitive data.

- Are there credentials, secrets, or tokens in code, comments, string literals, or logs?
- Is external input validated at the right layer per the design?
- Is there SQL injection, path traversal, XSS, mass assignment, insecure deserialization?
- Are permission checks (authentication/authorization) present everywhere they are needed?
- Do logs contain passwords, tokens, sessions, PII?

## 6. Performance

**Where AI often goes wrong:** queries inside loops, unbounded data fetching; code that is correct when one user runs it but wrong when many users/processes run it concurrently.

Judge against the **Assumed load** line: slow or broken at that load → ❌ Required; only a problem at a higher load → ⚠️ Consider or drop it.

- Is there an N+1 query, a query inside a loop?
- Is there a read-to-check-then-write (check-then-write) without a lock/transaction/unique constraint — two concurrent requests both pass the check?
- Is there work that every process/replica repeats (e.g. a cron running on every instance)?
- Is there state kept per process (in-memory cache, counter, rate limit) that needs to be shared across instances, or memory/lists that only grow without bound?
- Is data fetched without limits, a list endpoint missing pagination?
- Is there heavy synchronous work in the request path that should be async?
- Are large objects created or computations repeated in a hot path?

## 7. Logging and operations

**Where AI often goes wrong:** forgets to log at important points, or logs too much.

- When an error happens in production, are logs sufficient to debug (input, output, error detail at important points)?
- Is the log level appropriate (info / warn / error)?

## 8. Dependency

**Where AI often goes wrong:** adds a library when the existing stack already does the job, uses wildcard versions.

- Is the new dependency really needed, or can the existing stack already do it?
- Is the version pinned specifically (no `*`, `latest` — unless steering allows it)?
