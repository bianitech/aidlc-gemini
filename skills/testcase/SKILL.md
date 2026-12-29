---
name: testcase
version: 9.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Write test documents that testers execute manually: test cases per feature, cross-feature test suites (integration, contract, E2E, performance), test plan; export to Excel.
  Keywords: "test case", "gen/sinh test case", "generate test cases", "test case cho tester/QA", "test cases for testers/QA", "test case từ SRS/mockup", "test cases from SRS/mockup",
  "test scenario", "test case cho bug vừa fix", "test case for the just-fixed bug", "test plan", "kế hoạch kiểm thử", "test hồi quy", "regression test",
  "test E2E cho tester", "E2E test for testers", "xuất test case ra Excel", "export test cases to Excel".
  Do not use to write or edit automated tests in code (unit test, Playwright, Jest, pytest).
---

# aidlc:testcase

Turns specifications into test scenarios that testers can follow step by step, and shows which requirements already have test cases and which do not.

**Test cases are independent of the code.** Take expected results from the specification, not from the code, because the code may be wrong and test cases are the yardstick for detecting that. Rely on the code only when the user explicitly asks for it.

**Do not use when** (often confused):

- Writing or editing automated tests in code: `aidlc:develop`.
- Unit test strategy of a service (`tdd/testing.md`): `aidlc:foundation`.
- The user reports a bug and wants it fixed: `aidlc:develop`.

## Documents

| Document | Location in `{docs_dir}/` | Question it answers | Read when writing |
|---|---|---|---|
| Feature test cases | `features/{feature}/testcases/{name}.md` | Does this feature match the specification? | `case-flow.md` |
| Test suite | `testing/suites/{integration,contract,e2e,performance}/{name}.md` | Do the parts work correctly when put together? | `case-flow.md`, `suite-flow.md` |
| Test plan | `testing/test-plan.md` | How is the whole project tested, and when may it be released? | `plan-flow.md` |

`templates/` has the same directory tree as `{docs_dir}/`; `_feature` and `_name` stand for the real names. Test suites use the same template as feature test cases. For these documents, `status` is only ever `draft` or `approved`.

## Process

### 1. Prepare

Read `../../shared/docs-conventions.md` (relative to this skill's directory) and `{docs_dir}/README.md` if it exists, then choose the work by the first matching row. If the user asks for several things, do all of them and then present them to the user once; documents just written in this turn may be used as input for each other even while still `draft`.

| Situation | Action |
|---|---|
| The user only asks to export Excel from an existing file | `export-flow.md` |
| The user approves a document already presented | § 4 |
| Test plan, creating or editing | `plan-flow.md` |
| Testing across two or more features or two or more services, or testing a contract or load | `suite-flow.md` |
| The feature already has a test case file: the SRS changed, there is a new bug or CR, an open question has been answered, or cases need to be added | `update-flow.md` |
| Everything else | `case-flow.md` |

### 2. Write

Follow the corresponding flow file and template.

### 3. Check

Test cases and test suites: run until there are no errors.

```bash
python <skill-dir>/scripts/validate_testcase.py {docs_dir}/features/{feature}
python <skill-dir>/scripts/validate_testcase.py {docs_dir}/testing/suites/{suite-type} --ids {requirement IDs in scope}
```

The script checks the format, duplicate IDs, IDs that are not in the SRS, and requirements that have no test case yet (counted across all files in the directory). For test cases written for a change, add `--ids {CHANGE-ID}#D-NN` for each `D-NN` that testers can check; for any other `D-NN` (internal design, API error codes), only state in the report who checks it. If the user asked for only part of the SRS, missing-coverage errors for the rest do not have to be fixed; only mention them in the report.

For every document: run `index` and `check` (`docs-conventions.md` § 6), then check it against § Acceptance criteria of the flow file. If a script cannot be run, tell the user; do not treat the check as passed.

### 4. Gate

Present the following to the user and stop: files created or edited, number of test cases by group and by priority, requirements that have no test case yet with the reason, open questions (at most the 5 most important). When the user approves, change `status` to `approved`, add one line to `{docs_dir}/CHANGELOG.md`, and run `check` again.

Tell the user the next step, if any: export Excel for the testers, or add test cases once the open questions are answered.
