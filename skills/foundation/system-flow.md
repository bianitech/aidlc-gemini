# SRD, SAD, Data Migration Plan

## SRD

**Required input:** the BRD or HLR in `{docs_dir}/system/brd/`, or requirements the user states in the conversation. If there is only code and no business documents: ask the user whether they want to build the SRD from the code, because code shows what the system is doing, not what the customer needs.

**Boundaries:** the SRD states what the system must do at the system-wide level.

- Details of a function (screen flow, validation, messages) belong to the SRS. The function list stops at the level of functions that a user can name.
- Technology and how services are divided belong to the SAD.
- A rule that holds for only one feature belongs to the SRS of that feature; `GBR-NNN` is only for rules that apply to two or more features.

```text
Right: SRD-FN-004 | Approve leave requests | A manager approves or rejects requests from employees in the department
Wrong: SRD-FN-004 | Approve button         | Clicking the button calls PATCH /leave/{id} and shows a toast
```

**Acceptance criteria:**

- Every requirement in the BRD/HLR has a corresponding `SRD-FN` or `SRD-NFR`, or is in the Out of scope section, or has become an Open Question.
- Every row of the function list and NFR states its source. For items proposed by the development team, write `Proposed by the team`, so that the customer sees that it is not their requirement.
- Every NFR has a number and measurement conditions. If the source gives no number, put it in Open Questions; do not set one on your own.
- Every function that has users appears in the permission matrix; every actor used in the function list is in the actor table. For functions that run automatically, write the actor as `System`; they do not need to be in these two tables.

## SAD

**Required input:** the SRD. If the user chooses to proceed without an SRD, the minimum needed is: main functions, load scale, external systems, constraints already fixed (technology, team, infrastructure). If the system already has code, also read the code and the infrastructure configuration files.

**Architecture decisions belong to the user.** For every decision that is hard to change later (how services are divided, database type, synchronous or asynchronous, authentication mechanism) and is not in the input yet: present 2–3 options with their trade-offs against the project's NFRs, propose one, and wait for the user to choose before writing. Ask for missing input first and present the options in a later turn, because the options depend on the input. For decisions the user has already stated, do not ask again; only ask for the reason if it is not known yet. If a decision needs a long analysis, suggest `aidlc:decision`.

**Boundaries:** code conventions inside a service belong to the TDD; the schema of each API and each table belongs to `interfaces/`; deploy commands and incident handling belong to `operations/`.

**Acceptance criteria:**

- Every decision states its reason and cites a specific `SRD-NFR` or constraint.
- Every `SRD-EXT` appears in a diagram or data flow.
- Every flow that passes through two or more components states what to do when a step fails.
- The module table matches the Services table in `{docs_dir}/README.md`.

## Data Migration Plan

**Required input:** the data structure of the old system (schema, sample files or a description from the user), the domain model in the SRD, the allowed system downtime. If any of the three is missing, ask the user.

**Boundaries:** mapping at entity level. Column-by-column mapping and conversion scripts are done during implementation.

**Acceptance criteria:**

- Every entity of the old system has a destination, or is clearly marked as not migrated with the reason.
- There is a measurable way to verify the result after migration (row counts, total amounts...) and a person who decides whether it passes.
- There is a point of no return and a rollback plan before that point.
