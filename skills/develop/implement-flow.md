# Code

## Read before writing

1. `scope.md`; for a large change also `tasks.md` and `qa.md`.
2. The parts of the SRS, BD, DD, API and tables that the task cites.
3. The code structure and coding convention documents in `services/{service}/tdd/`; other TDD and playbook files when `read_when` matches. If there are none yet, follow the nearest code of the same kind in the service.

If `scope.md` (and `tasks.md` of a large change) is not `approved` yet: stop and present it to the user for approval first.

## Do the work

- Follow the task order; change the order when a dependency requires it, and state the reason.
- Bug: write a test that reproduces it, run it and see it fail, and only then fix the bug. If an automated test cannot be written, record how to reproduce the bug by hand and the results before and after the fix.
- Edit only within the scope. If you find other bugs or code that should be cleaned up: tell the user, do not fix them along the way. A pre-existing bug that makes a requirement or a `D-NN` of the change fail is within the scope of the change.
- Do not leave TODOs, temporary code or debug logs behind.
- Tick `[x]` as soon as the `Done when` of a task is met, so that the next session knows how far the work has got.
- At the end of each task group: run the checkpoint before moving to the next group.

## When reality differs from the documents

| Level | Example | Action |
|---|---|---|
| Nobody outside the service sees a difference | Splitting functions differently from the DD, renaming a file | Do it in the reasonable way and write one line in Notes |
| Changes behavior, contract, tables or permissions | The SRS misses a case, the API needs another field | Finish the tasks that do not depend on this point, then stop. Present the evidence, the options and a proposal to the user. After the user chooses, update the scope, and only then continue to code |
| Larger than expected | A small change touches a sign of a large change | Stop and propose to the user switching to a large change |
| Cannot be done | Missing permissions, the library does not support it | Record the blocked task and the reason. Continue with the tasks that do not depend on it, then tell the user |

If the same error is still not fixed after two attempts: stop trying and re-examine the assumption about the cause.

If an API or table that is still `approved` (coding not finished) needs to change after the user agrees: edit the file in `interfaces/` first, the code after, and tell the parties using that contract.

## Fixing from a review report

1. Read the latest report in `reviews/`. Fix every ❌ finding that is not `[x]`; fix a ⚠️ finding only when the user chooses it. If the user names specific findings, fix those. If the review was answered in chat, fix according to that content; there is no file to record in.
2. Look at the code again before fixing. If a finding is wrong, do not fix it; record the reason in Action.
3. If the fix changes behavior, contract or tables: follow the table in the section above, including asking the user and recording a `D-NN`. If a `D-NN` is added for a document that was missed and the approved behavior does not change, the scope stays `implemented`.
4. Do § Final check for the part just fixed, then record **Action** under each finding: what was done. Do not change `[ ]` to `[x]` on your own; only the re-review confirms it.
5. Tell the user and propose a re-review with `aidlc:review`.

## Final check

1. Run the full lint, tests and build per `playbook/commands.md` or the commands in the repo. Fix errors caused by this change; list errors that existed before separately.
2. Check each FR and `D-NN` in the scope against the real behavior at runtime, not only by reading the code.
3. Check the code against the API contract and the table design: field names, types, error codes, indexes.
4. Everything passes: tick the Check section (Final check in `tasks.md` for a large change) and change the `status` of the scope and tasks to `implemented`. If something does not pass or could not be checked: keep `approved` and say so clearly.

If the change fixes a bug or has a `D-NN` that changes behavior, and the feature's test cases do not cover this part yet: remind the user to add them with `aidlc:testcase`.

Report to the user together with the two next steps: review with `aidlc:review` in a new session (whoever has just written the code finds it hard to see their own mistakes), then close the change. Do not repeat this if the user declines.
