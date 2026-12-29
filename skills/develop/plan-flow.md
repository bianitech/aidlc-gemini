# Opening a change: scope, tasks

- **Written as:** a tech lead assigning work.
- **Readers:** the approver (knows the system, does not know the approach yet) and the dev or AI agent who does the work (was not present in the writing session, knows only what is written in the file).
- **Used to:** approve the scope before coding, and update the documents when closing.

## Change name

`{change}` = `{type}-{number}-{slug}`, e.g. `cr-018-same-day-leave`.

- `{type}`: `feat` (new feature), `cr` (changes existing behavior), `bug`, `chore` (refactor, version upgrade, no behavior change).
- `{number}`: the ticket code if the user provides one, in lower case; if there is none, take the largest number of the same type in `changes/active/` and `changes/archive/` plus 1, padded to 3 digits.

## Clarify

Stop to ask the user before writing the scope only when you do not know what the new behavior is or cannot reproduce the bug. For other points, write according to the proposed option, record them as open questions, and ask when presenting to the user (at most the 5 most important questions). If the user approves the scope without answering a question, or says "theo đề xuất" / "go with the proposal" to a question that the customer has to answer, follow the proposal for that question and keep it Open; except that a question which has no proposal yet and affects the code must be answered before that part is coded.

| Type | Must be known before writing the scope |
|---|---|
| `feat` | Which FRs are done in this change; which services must be edited |
| `cr` | The current behavior (per the code), the new behavior, whether the customer has agreed, how existing data and callers are affected |
| `bug` | How to reproduce; the root cause at a specific file and line; the correct behavior per the SRS |
| `chore` | Why it is needed; how to prove that behavior does not change |

**Bug: compare the code with the SRS first.** The SRS is right and the code is wrong: fix the code, the documents do not change. The code follows the SRS but the user wants something else: this is a CR. The SRS does not mention it or is not clear enough: ask the user for the correct behavior, then record it in the document changes table, even when the answer only adds a definition to an existing rule.

## Scope

Template `templates/changes/active/_change/scope.md`. Keep only the sections that have content.

- **Scope** (`feat`): cite the IDs in the SRS, do not copy the requirements. If the SRS lacks a rule: when the SRS is not `implemented` yet, switch to `aidlc:spec` to add it before coding; when it is already `implemented`, record a `D-NN`.
- **Document changes:** every part of the Living Docs that will be different after this change, one `D-NN` row per change. This is the only source for updating the documents when closing, so write the new content in full, do not write "update the SRS". The Current column is copied from the document; if the running code differs from the document, also record what the code does. A new item is not given an ID yet (`new FR`), because another change may be running in parallel; the ID is assigned when closing.
- Find the affected places by searching for the ID, API name and table name in `{docs_dir}` (except `changes/archive/`) and in the code. If another change in `changes/active/` touches the same place, tell the user.
- **Design, Steps, Check** exist only in a small change. A large change uses the DD and `tasks.md`.
- A large CR on a feature that is already `implemented`: do not edit the old DD; write the design in the Design section of the scope, following the criteria of `dd-flow.md`.

A large change for a new feature: after writing the scope, read `dd-flow.md` and write the DD in that same turn.

**Questions:** a small change records them in Open Questions at the end of the scope. A large change records them in `qa.md` per the template and does not repeat them in the scope.

## Tasks (large change)

Template `templates/changes/active/_change/tasks.md`, written after the user has approved the scope and DD.

- Each task has one verifiable result and is finished in one uninterrupted stretch of work. Order tasks by dependency, group them by service.
- Each task cites its source: an FR, a `D-NN`, or a section of the DD. Do not copy the content of the DD.
- Work that cannot be verified on its own (e.g. only adding a class that reads data) is merged into the task that uses it.
- Tests are written in the same task that creates the logic, not collected into a final group.
- `Done when` is a command that can be run or something that can be observed. Wrong: "the code works correctly". Right: "`npm test -- approve-leave` passes, including the case where two people approve at the same time".

When the user approves the tasks, ask the user whether to start coding, or code right away if the user has already said so.

## Acceptance criteria

- Someone who has not read the conversation still understands what to do, why, and when it counts as done.
- Each FR in scope has at least one task; each task belongs to the scope.
- `cr`: each `D-NN` states the old and the new behavior clearly; there is a conclusion about existing data and current callers.
- `bug`: the cause explains every symptom; the steps include writing a test that reproduces the bug before the fix.
- It is stated how to go back to the old version if the change has a migration or changes a contract.
- Out-of-scope parts that readers could easily assume are included are stated clearly.
