---
id: TESTCASE-{FEATURE}
type: testcase
version: 1.0.0
status: draft
traces: [{SRS-FEATURE}]
read_when:
  - running, editing or adding test cases for {feature name}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Feature name}

## Requirement Summary

- **Source:** {SRS-FEATURE version, other documents used}
- {What the feature does and for whom; the scope of this file. 2–5 lines}

## Test Coverage Strategy

{Focus, main risks and methods used. Mention a skipped group only when readers could easily assume it is included.}

## Not Covered

<!-- Requirements not checked here. If there are none, remove the section. -->

| ID | Reason, where it is checked |
|---|---|
| {FR-NN} | {reason} |

## Open Questions

<!-- Requirements without enough information to write test cases. If there are none, remove the section. -->

| ID | Question | Who answers | Status |
|---|---|---|---|
| {OQ-NN, or SRS-FEATURE#OQ-NN when the question already exists in the SRS} | {Question, related requirement IDs} | {Person or role} | {Open / Resolved: conclusion} |

## Common Test Data

<!-- Accounts and data shared by several cases. If there are none, remove the section. -->

| Name used in this file | Required condition |
|---|---|
| {e.g. Manager A} | {role, department, state} |

## Conventions & Terminology

### Design Method

| Symbol | Full name | Meaning |
|---|---|---|
| **EP** | Equivalence Partitioning | Divide input into groups of similar values and choose one representative value per group |
| **BVA** | Boundary Value Analysis | Check values next to the boundary (min, max, min−1, max+1) |
| **ST** | Scenario Testing | Check a usage scenario from start to end |
| **EG** | Error Guessing | Guess error-prone places from experience |

### Priority

| Level | Meaning |
|---|---|
| **P0** | Core function; cannot be released if it fails |
| **P1** | Main function; must be fixed before release |
| **P2** | Secondary function; can be released with the bug noted |
| **P3** | Experience, display, rare cases |

### Status

| Value | When to use |
|---|---|
| **Not Run** | Has not been run yet (default) |
| **In Progress** | Being run, no conclusion yet |
| **Passed** | The actual result matches the expected result |
| **Failed** | The actual result differs from the expected result |
| **Blocked** | Cannot be run because the environment or a dependency is not ready |
| **Skipped** | Does not need to be run this time, or the test case has been removed |

## Test Cases

### {Navigation / Permission / UI / State / Flow / Logic / Performance / Security / Impact}

### [P0] TC-{FEATURE}-001: {Title}

- **Platform:** {Remove this line when multiple platforms are not required}
- **Category:** {Level 1} > {Level 2}
- **Test Type:** {Functional / Negative / Boundary / Validation / UI / Permission / Workflow / Security / Performance / Compatibility / Usability / Data Persistence}
- **Design Method:** {EP / BVA / ST / EG, write EP+BVA when combined}
- **Requirement:** {FR-NN, BR-NNN}
- **Precondition:** {Required condition, or None}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
- **Test Data:** {Specific values, or None}
- **Expected Results:**
  1. {Result of step 1}
  2. {Result of step 2}
- **Notes:**
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
