# Cross-feature test suites

Read `case-flow.md` first. This file only states what is different.

- **Readers:** QA, testers. The `contract` and `performance` suites are run by people who can call APIs and run load tools, so technical terms may be used.
- **Used to:** find bugs that appear only when the parts are put together. Anything that can be checked within one feature stays in `features/{feature}/testcases/`.

| Type | What to check | Source | Split files by |
|---|---|---|---|
| `integration/` | Data and errors at the connection point between two services or with an external system: the other side is slow, fails, or returns duplicates | SAD (data flows), API contract, `SRD-EXT-NNN` | Integration point |
| `contract/` | Request, response, error codes and permissions of the API match the contract file | `interfaces/contracts/api/{service}/` | Service |
| `e2e/` | Business flows across two or more features, from the user's point of view | Function list, SRS of the features, HLR | Business flow |
| `performance/` | Thresholds of `SRD-NFR-NNN`, `PERF-NN` under load | `nfr.md`, SRS, section 3 of the test plan | Load scenario |

## Differences from feature test cases

- **`id`:** `TESTCASE-{E2E, CONTRACT, INTEGRATION or PERFORMANCE}-{NAME}`. Test case ID: `TC-E2E-NNN`, `TC-CT-NNN`, `TC-IT-NNN`, `TC-PERF-NNN`, numbered continuously across the whole directory of that type.
- **`traces`:** the documents being tested. **Requirement** is always written together with the `id`: `SRS-LEAVE-APPROVAL#FR-05`. If an API has no item IDs, cite the `id` of the contract file.
- **`e2e`:** choose only flows whose failure stops the business; each flow has one case for the main path plus cases for branches with serious consequences. Do not repeat the validation of each input field.
- **`contract`:** each API has cases for success, each error code in the Errors table, no permission, and a repeated second call. Put paths with parameters and JSON in backticks.
- **`performance`:** Test Steps are the load scenario (number of users, duration, existing data), Expected Results are the thresholds already in the NFR. If there is no threshold yet, put it in Open Questions; do not set a number on your own.

- **Results visible only in the DB:** check through an API or another screen. If there is no way to do so, write it in Not Covered, unless the test plan allows testers to query the DB.
- **Flow that passes through a function without an SRS:** write that step at the business level, and write what is missing in Open Questions.

`--ids` when running the script: the IDs of the requirements that the files in the directory of that type are responsible for checking.

## Acceptance criteria

- No case could be checked completely within one feature.
- Every API, integration point or NFR in the stated scope has at least one case.
- The remaining criteria follow `case-flow.md`.
