# How to write test cases

## Write for testers

- Write in terms of actions and what is seen, not how the code works.

  ```text
  Right: Enter a wrong password, click "Log in". The screen shows "Incorrect email or password".
  Wrong: Call the login API with invalid credentials, the API returns 401.
  ```

  Exception: the `contract` and `performance` suites.
- Copy button names, input fields and messages exactly as worded in the SRS. Replace the variable part of a message with the specific value from Test Data; if the value depends on an existing account, keep `[employee name]` and state clearly which account's name it is.
- If the UI is in a different language from the test cases: add the meaning right after it, e.g. `Click "保存" (Save)`.
- The title states the condition and the result, and is understandable on its own. E.g. `Rejecting a request with a 501-character reason shows an error`.

## Field conventions

| Field | Convention |
|---|---|
| Field names and order | Keep exactly as in the template, because scripts read by them. Write every field other than Test Steps and Expected Results on one line |
| Category | `Level 1 > Level 2`, in English, Title Case, by screen or component (e.g. `Approval Detail > Reject Reason`), not the same as a group name. Use Level 2 only when it groups two or more cases. A case that touches several components follows its main action. Place cases of the same Category next to each other |
| Test Steps, Expected Results | Equal number of steps. For a step that is only setup, write `(setup)` |
| Precondition | The state needed before step 1, including the role that is logged in |
| Test Data | Specific values. For data that must already exist, describe the condition, do not invent accounts: `Required: a manager account of department A`. Give data shared by several cases a name and describe it once in the Common Test Data section. Put JSON in backticks |

## Priority

Assign by the consequences if the bug gets out, not by ratio. P0 is the set that is run first to find out whether the build is usable, so when there are several variants of the same risk, only the representative case is P0 and the rest are P1.

| Level | Usually |
|---|---|
| P0 | Main path of a core function; wrong money, data loss, data exposure, exceeding permissions |
| P1 | Business rules, boundaries of rules, common branches, main path of an ordinary function |
| P2 | Input field validation, uncommon error branches, secondary functions |
| P3 | Display, rare cases that have another way to do the work |

For a function that is rarely used or has an alternative, lower by one level; do not lower cases about permissions, money or data.

## Remove duplicates

For each case, ask yourself: "If this case is Failed while all other cases are Passed, what more do we learn?" If you cannot answer, remove or merge it.

- **Merge:** same action, same type of input, same result, only the value differs. E.g. three wrongly formatted emails are one case with three values in Test Data. Also merge cases where only the existing data differs but the same rule is checked.
- **Keep separate:** different role, different state that makes the logic branch differently, different error message, different consequence.
- **Often duplicated:** an out-of-range value and a value next to the boundary of the same field (keep the one next to the boundary); Permission and Security checking the same unauthorized access path; a main path case and an Impact case with the same expected result.
