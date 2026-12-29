# Feature test cases

- **Written as:** a QA designer, operating the system like an end user.
- **Readers:** testers. They can use the application, have not read the SRS and do not read code. Secondary readers: QA lead (approves), customer (acceptance).
- **Used to:** follow each step and conclude Passed or Failed without having to ask anyone.

## Input

| Situation | Source |
|---|---|
| There is an `approved` or `implemented` `srs.md` | `srs.md`, plus the wireframe, common spec and permission matrix it refers to. Read the BD and API contract only when the SRS is not enough to know how to set up a situation or what behavior is displayed; when an expected result is taken from them, write the `id` of that document in Requirement |
| `srs.md` is still `draft` | Tell the user that the requirements may still change, and ask whether to wait for approval or write now. If the user has already said to write now ("viết luôn" / "just write it"), write and note this in Requirement Summary |
| There is no `srs.md` yet | HLR, mockup, images, description in the prompt. Remind the user in one line that an SRS should be created with `aidlc:spec`; do not stop because of this |
| Test cases for a change (bug, CR) | Also `scope.md`: correct behavior, how to reproduce, document changes, impact. Do not take expected results from the fixed code |

Still write test cases for parts that have not been coded or have no screen yet, and state in Requirement Summary when they can be run.

If there is a `testing/test-plan.md`, follow the test levels, environments and priorities in it.

**Missing information:** if the gap is small, write it in Open Questions and continue with the rest. If the gap would make many test cases wrong (e.g. it is unclear who may use the function), stop and ask the user in one round before writing the file. If the sources contradict each other, follow `docs-conventions.md` § 7. If a question already exists in the SRS, write `SRS-X#OQ-NN` in the ID column; do not assign a new ID.

## Files and IDs

- By default there is one file per feature, `{name}` = `{feature}`. Split into several files when different people run the parts or when there are more than about 80 test cases; in that case the `id` is `TESTCASE-{FEATURE}-{NAME}`.
- ID: `TC-{FEATURE}-{NNN}`, numbered continuously across the whole feature, even when it is split into files, because bugs in the bug tracking system are recorded by this ID.
- **Requirement:** write IDs from the feature's own SRS in short form (`FR-05, BR-002`; for the compact SRS also `FR-03 AC2`). Write IDs from other documents together with the `id` (`CR-018#D-02`). If the source has no IDs, write `[Prompt] "requirement summary"` or `"Document name" > "Section"`.

## Write

1. Read `references/case-guidelines.md`.
2. List the test cases from the specification. Minimum level:

   | In the specification | Must have |
   |---|---|
   | Main Flow of an FR | One case that runs the whole flow and checks every result the user can see |
   | Each Alternative / Error branch, each AC | One case |
   | Threshold in a BR, length, date range | Cases on both sides of the boundary |
   | Each `ERR` message | One case that checks the exact wording |
   | Permissions | One case for each role without permission, including direct access by URL |
   | A rule that allows something only once, or several people acting at the same time | A case with two people acting at the same time, and a case with two consecutive clicks |
   | Data used on another screen or in another feature | A case that checks that place after the action |

3. Put them into groups in this order: Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact. Remove groups that do not apply. Within a group, order by Category; within a Category, put negative cases first and positive cases after.
4. Assign priorities and remove duplicates per `references/case-guidelines.md`.
5. Requirements that testers cannot check (e.g. logs visible only on the server) or that are checked in another suite: write them in Not Covered with the reason.

## Test cases for a change

Write them in the feature's file as soon as the user approves `scope.md`; do not wait for the change to be closed, because testers need to run them before release.

- **Bug where the SRS is already correct:** Requirement cites the ID in the SRS, Notes says `Regression: BUG-021`. Also add cases for what is listed in the Impact section.
- **New or changed behavior (`D-NN`):** Requirement cites `CR-018#D-02`. When closing the change, `aidlc:develop` replaces it with the ID of the document that received that content. Do not put the change code in `traces`, because the change record will be archived.
- If the change has nothing for testers to operate yet (e.g. only the backend exists), still write the cases, and state at the very start of the report that testers have not checked this part before release.
- If the feature has no test case file yet, write cases only for the change, and state in the report that the rest of the SRS has no test cases yet.

## Acceptance criteria

- Every requirement in scope has a test case, or is in Not Covered or Open Questions. The script only sees requirements that have an ID: you must check permissions, navigation and the error branches within each FR yourself.
- No test case checks something the specification does not mention.
- Each test case has one purpose; the expected result is observable on the screen, in an email, a file or a response.
- Testers can run it without reading the SRS or asking anyone: the preconditions, data and actions are complete.
- No two test cases with different names prove the same thing.
