# Design Criteria (embedded while drafting design.md)

> Apply when creating or updating `design.md`. Each criterion below must be reflected in the design — not for self-scoring, but to ensure the design is of sufficient quality before moving on to tasks.

## 1. Traceability to requirements

Every technical decision (component choice, data structure, processing flow) must point back to `Requirement N`, `GBR-XXX`, or a base-on ID in the scope slice of the requirements. Do not design features outside the scope of the approved requirements (YAGNI at the design level: no over-engineering, no abstractions/layers nobody needs yet).

## 2. Clear separation of responsibilities (SRP / SoC)

Each component/module/layer does only one thing. If a component has to do several things, split it — or explain clearly why that is not possible. Do not mix business logic with persistence or presentation.

## 3. Explicit interfaces and contracts

Every boundary between components must have a clear contract: input, output, error type. Avoid vague prose like "component A calls component B" — state the signature, payload, or protocol.

## 4. Error handling, retry & concurrency strategy

Define at the design level: which errors are propagated up, which are handled locally, the error response format, the HTTP/status code convention. **When the system has retries or concurrent processing:** clearly define idempotency and how race conditions are avoided — this is a design decision, the code phase does not invent it. Skip the retry/concurrency part if not applicable.

## 5. Security at the architecture level

Define clearly: at which layer input is validated, where authn/authz happens, how sensitive data is handled. Do not leave these for the code phase to decide.

## 6. Logging and observability

Define which events need logging (no need to specify each log line, only the business level): important requests/responses, state transitions, critical errors. The code phase implements according to this decision.

## 7. Backward compatibility

If a shared interface or schema changes, the design must state clearly: the migration strategy, rollback plan, or deprecation path. Do not leave the code phase to infer it.
