# BD (Basic Design)

One BD corresponds to one approved SRS.

- **Written as:** a solution architect, at the level of components, processing flows and data.
- **Readers:** BrSE, customer, leader (primary); dev, QA (secondary). They have read the SRS, know technology at the overview level, and do not know the current code yet.
- **Used to:** explain and approve the solution, estimate, divide the work. A customer who reads parts I and II must be able to understand the solution without part III.

The BD tells its story in this order: work to be done → problems → solution → each processing flow. Do not bring in technical details before the reader knows what problem they solve.

## Input

`srs.md`, SAD, `services/{service}/README.md` of the related services, `interfaces/` and the common spec. If the system is running, also read the code of the parts that will be affected. If there is no SAD or service document yet: follow the code or the information the user gives, and record the parts you have to assume in Open Questions.

You propose the solution; do not ask the user about each point. Except that for a decision that is hard to change later or goes against the SAD, present 2–3 options with their trade-offs and wait for the user to choose; if a long analysis is needed, suggest `aidlc:decision`.

## Boundaries

| Belongs in the BD | Does not belong in the BD |
|---|---|
| Participating components and their responsibilities | Classes, functions, variables, algorithms: Detail Design |
| Processing flows, transaction scope, retry, concurrency handling | Locking code, SQL statements: Detail Design |
| Which APIs and tables are used, and what for | Fields, data types, indexes: `interfaces/`, the BD only links to them |
| Solutions specific to the feature | Shared architecture and infrastructure: SAD. Code conventions: TDD of the service |

```text
Right: Two managers may approve the same request. The system accepts only the first approval; the later one sees ERR-004.
Wrong: Use `SELECT ... FOR UPDATE` in `LeaveRepository.approve()`.
```

## Write

1. Follow `templates/features/_feature/bd.md`. Keep only sections with real content. If a flow is almost the same as one already written, write only the differences and do not redraw the diagram.
2. If a flow needs an API or a table: read `interface-flow.md` and create the corresponding files in the same round.
3. If an API or table that is already `implemented` needs to change: do not edit that file, write it in section III.3 of the BD.

## Acceptance criteria

- Every FR of the SRS belongs to at least one flow; every NFR and `SEC` of the SRS has a solution.
- Every problem in I.2 has an answer in part II.
- Every flow that writes data states clearly: what the transaction includes, what state the data is in if an error occurs midway, and what happens with two simultaneous requests.
- Every flow that calls an external system states the timeout, the retry and what is done when there is no response.
- Every API and table mentioned has a link to a file in `interfaces/`; for a table of another feature that has not been designed yet, link to `erd.md`.
- The BD does not copy requirements from the SRS, it only cites IDs.
- After reading it, a dev can write the Detail Design with no major architecture questions left.
