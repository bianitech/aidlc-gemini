---
name: test-cases-{spec name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which spec/feature is being tested — do not repeat the Requirement Summary content}
based-on: {Path to the requirement document / URL, or "user prompt"}
author: {username from git config or OS}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Test Cases: {Spec Name}

## Requirement Summary

{3–6 bullet summary of the requirement}

<!-- ## Open Questions — add this section only when there are gaps not yet confirmed by the user -->
<!-- - **OQ-XX:** Question + related requirement + why a test case cannot be written. -->
<!-- Do not write test cases for requirements still in Open Questions -->

<!-- STATIC SECTION — keep the structure as-is; translate all content into the test case language -->
## Conventions & Terminology

### Design Method

| Symbol | Full Name | Meaning |
|----------|------------|----------|
| **EP** | Equivalence Partitioning | Split input into equivalent groups, pick 1 representative value per group to test |
| **BVA** | Boundary Value Analysis | Test values right at the boundaries (min, max, min−1, max+1) — where bugs occur most often |
| **ST** | Scenario Testing | Test real end-to-end usage scenarios (happy path, alternate branches, error branches) |
| **EG** | Error Guessing | Guess error-prone spots based on experience (unusual input, abnormal actions, edge data) |

Combine multiple methods with `+`, for example: `EP+BVA`, `ST+EG`.

### Priority

| Level | Meaning |
|-----|----------|
| **P0** | Blocking — Core function; unusable = system stops working |
| **P1** | Critical — Main function, affects the business flow |
| **P2** | Major — Secondary function, does not affect the main flow |
| **P3** | Minor — UX, edge cases, UI issues |

### Status

| Value | Meaning | When to use |
|---------|----------|--------------|
| **Not Run** | Not executed | Default when test cases are generated |
| **Passed** | Passed | Actual result matches the expected result |
| **Failed** | Failed | Actual result differs from the expected result |
| **Blocked** | Blocked | Cannot execute because a dependency/environment is not ready |
| **Skipped** | Skipped | Not needed this round (out of scope or deprioritized) |
| **In Progress** | In progress | Tester is testing, no conclusion yet |
<!-- END STATIC SECTION -->

## Test Coverage Strategy

{Coverage areas, methods used; only note skipped groups + reasons when a reader might expect them to be tested — do not list obviously irrelevant groups}

## Test Cases

### {Category name: Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact}

### [P0] TC-XXX-001: {Title}

- **Platform:** {Optional — omit if the spec has no multi-platform requirement}
- **Category:** {Category Level 1} > {Category Level 2}
- **Test Type:** {Functional | Negative | Boundary | Validation | UI | Permission | Workflow | Security | Performance | Compatibility | Usability | Data Persistence}
- **Design Method:** {EP | BVA | ST | EG or a combination}
- **Requirement:** {Source requirement reference}
- **Precondition:** {Prerequisite condition, or "None"}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
- **Test Data:** {Concrete data — no placeholders}
- **Expected Results:**
  1. {Result for step 1}
  2. {Result for step 2}
- **Notes:**
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
