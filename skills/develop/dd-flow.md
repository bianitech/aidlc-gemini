# Detail Design

Each service whose code changes has one file `features/{feature}/dd/{service}.md`. Skip the DD when the service only follows a pattern already in the playbook and has no logic of its own; in that case record the reason in the scope.

- **Written as:** a senior dev of the service.
- **Readers:** the dev or AI agent who will code (primary), the tech lead who approves the technical direction (secondary). They already know the service's conventions and have read the SRS and BD.
- **Used to:** code without having to decide alone anything that affects other people.

## Input

The approved `srs.md` and `bd.md`; the API and table files the BD refers to; `services/{service}/README.md` and the TDD and playbook files whose `read_when` matches the current work; the current code at the places to be edited.

- No BD yet: for a simple feature, the user confirms that it can be done without a BD; for a feature with external integration, concurrency handling or several services, propose to the user writing the BD first.
- An API or table is missing, or the existing design cannot be used: switch to `aidlc:spec` to update it; do not define it in the DD on your own.
- You need to deviate from the TDD or BD: stop and ask the user; if the user has already requested or agreed to it, record it in Design decisions.

## Boundaries

| Belongs in the DD | Does not belong in the DD |
|---|---|
| Main files, classes, functions and their responsibilities | The full code; things that are obvious from the service's patterns |
| Processing steps, where each BR is applied, transaction scope, locking method | The content of BRs, the overall solution: cite the SRS, BD |
| Migration order, rollback method, difficult queries | Columns, types, indexes: `interfaces/databases/` |
| How errors from inner layers map to error codes | Field lists, error codes: `interfaces/contracts/` |
| Screen states, where state is kept (frontend) | UI components, validation: SRS |
| Cases that need unit tests, integration tests | Common code conventions, logging, security: TDD |

## Write

Follow `templates/features/_feature/dd/_service.md`. Keep only the sections that have content; for a small feature a one-page DD is enough. Write questions in the change's `qa.md`.

If this change covers only part of the FRs: the DD describes only the flows of this change. A later change adds its flows to the same file, sets `status` back to `draft` and adds the line `Implemented: FR-05, FR-06 (feat-012)` below the title for the older part.

For a decision with two or more options worth considering: record the rejected options and the reasons, so that nobody proposes them again later. For a decision that affects several features: suggest `aidlc:decision` to the user.

Large change: before presenting to the user, have a subagent with no prior context read the DD together with the SRS, BD and § Acceptance criteria, and list the places where it would have to guess when coding. Fix them, and only then present. If no subagent is available, review it yourself.

## Acceptance criteria

- For each FR and BR this service is responsible for, the place in the code that handles it can be pointed out.
- Each flow that writes data states: what the transaction includes, what happens on an error midway, what happens when two requests arrive at the same time.
- Each error in the API contract has a place where it is raised. Each outgoing call has a timeout and a way to handle failure.
- It is stated where permissions are checked, including permissions on each data item, not only permission to open the screen.
- File paths follow the structure in the TDD; files to be edited really exist.
- The migration can run while the old code version is still running, or it is clearly stated that the system must be stopped.
- There is no place left where the coder has to make a choice whose different outcomes are visible from the outside.
