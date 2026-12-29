# SRS

Unit: one SRS file per feature, covering one or a few screens that serve the same business goal.

- **Written as:** a BA on the user's side who treats the system as a black box.
- **Readers:** BrSE, customer, leader (primary); QA, designer, dev (secondary). They already know the business, are not strong in technology, and do not know the solution yet.
- **Used to:** let the customer confirm, the BrSE translate, the leader estimate. Therefore write short sentences with a clear subject, and do not use idioms or internal shorthand.

## Input

1. HLR, BRD in `{docs_dir}/system/brd/` and documents the user provides.
2. `features/{feature}/brief.md`: the dev's understanding and decisions. Read it together with the HLR; it does not replace the HLR; do not edit it.
3. SRD: function list, permissions, glossary, domain model. Common spec if there is one.
4. Wireframes, prototypes in `{docs_dir}/interfaces/ui/` or provided by the user.
5. Code, when specifying a running feature.

**Ask or write right away:**

| Situation | Action |
|---|---|
| The feature cannot be determined, or the sources do not say who does what and gets what result | Ask the user, wait for the answer |
| Two sources cannot both be right (e.g. the HLR says the department head approves, the brief says HR approves) | Ask the user, wait for the answer |
| There is only an HLR (no `brief.md` yet, and the user has not given detailed requirements either), and there are still ambiguous points whose answers would change an FR or BR | Ask the user, wait for the answer |
| All other cases | Write according to the proposed option, record an Open Question |

Ask in a single round, at most 5 questions, each with a proposal; the remaining points become Open Questions. Also ask again about a point that is already an Open Question of the SRD if it belongs to the main flow of the feature. If the user cannot answer yet or has to wait for the customer, write according to the proposal and cite `OQ-NN` or `SRD#OQ-NN`. Mark an Open Question `Resolved` only when the person in the "Who answers" column has confirmed it; if the user agrees to a proposal on the customer's behalf, still keep it Open and record the option currently written. Never create `brief.md` on your own.

**The feature is not in `function-list.md` yet:** ask the user whether to add it to the scope. If they agree, add a new `SRD-FN` row. If there is no SRD, `traces` points to the real source and this step is skipped. If the feature needs an external system that is not in `external-systems.md` yet: record an Open Question and tell the user to update it with `aidlc:foundation`.

## Choosing the template

| Template | Use when |
|---|---|
| `templates/features/_feature/srs.md` | Default |
| `templates/features/_feature/srs-lite.md` (written out to `srs.md`) | The user wants a compact SRS or one written as user stories, or the existing SRSs of the project follow this template |

**Differences of the compact version:** it has no UI table, no `ERR`, no Definitions section and no Access Control section.

- Validation and message content are written verbatim in the acceptance criteria of the user stories; permissions are written in the Overview, citing `SRD-FN`.
- The acceptance criteria of the user stories replace Trigger, Main Flow and Alternative in `br-fr-guidelines.md`; they must also include the cases where a condition is not met.
- Any criterion in the last section of this file that mentions UI components applies to each piece of data the user enters.

## Write

- Read `references/br-fr-guidelines.md` before writing BRs and FRs.
- If there is a wireframe file: read `references/wireframe-marking-flow.md` after assigning the WF-ID and before building the UI Components table.
- For messages, validation, terms and rules that already exist in another feature or in the common spec: read `common-flow.md` to know where they belong; the SRS only cites the ID.
- When the SRS is done: fill in the Feature column of `function-list.md`; if there is a `screenflow.md`, add the new screens to it.

**Writing from code:** convert in the direction code → behavior → requirement, because SRS readers do not read code.

| In the code | In the SRS |
|---|---|
| Names of classes, functions, variables, fields | The behavior or the meaning of the data (`userId` becomes "Employee ID") |
| Internal enums, states (`ON_AIR`) | The real label displayed on the UI |
| Technical terms (`debounce` 500ms, FIFO) | What the user sees ("search runs when typing stops for 500ms", "the oldest item is dropped first") |
| Configuration values | The real value, with "adjustable" if an admin can change it |
| Differences between platforms | The different experience on each platform |

File and function names are written only in the Source column.

## One place for each piece of content

| Content | Where it is defined | Other places |
|---|---|---|
| Business policies, thresholds, formulas | BR | FR, Validation write "per BR-NNN" |
| Numbers of system behavior (rows per page, number of resends) | FR | Cite the FR |
| Length, format, required input | Validation column of the UI | FR writes "per the validation of UI-NN" |
| Error messages | Error Messages (`ERR`) or `MSG` of the common spec | Write only the ID |
| Success messages, empty lists | The FR where they appear, written verbatim; if used by two or more features, `MSG` | Cite the FR or `MSG` |
| Terms | Glossary of the SRD; if used only in this feature, the Definitions section | Use the exact name |
| Permissions | The matrix in the SRD; the Access Control section states only the specific conditions | Do not repeat in FRs |

References are one-way: an FR points to a BR; do not list FRs in a BR, because the second copy will drift when one side changes.

## Acceptance criteria

- Every requirement of the HLR and brief that belongs to this feature has a corresponding FR or BR, or is in Out of scope, or has become an Open Question.
- The BR, FR and Consistency checklists in `references/br-fr-guidelines.md` § 6 are met.
- QA reading any FR can answer: what to do, and what to see to know whether it is right or wrong.
- Every UI component for data entry has validation or a reason why none is needed; every validation has a condition, a time of checking and a message ID.
- Every NFR has a number and a way to measure it. If the input has no NFR specific to the feature, remove that section.
- The parts that users read contain no class names, function names, APIs or internal enums.
- Every assumption has a corresponding Open Question.
