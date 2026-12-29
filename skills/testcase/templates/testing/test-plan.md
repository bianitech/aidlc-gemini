---
id: TEST-PLAN
type: test-plan
version: 1.0.0
status: draft
traces: [{SRD}, {SAD}]
read_when:
  - writing test cases, choosing a test level, or preparing test environments or test data
  - considering the release conditions
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Plan: {System name}

## 1. Scope

| Function group | ID | Risk level | Test focus |
|---|---|---|---|
| {group} | {SRD-FN-NNN} | {High / Medium / Low} | {where a mistake has the most serious consequences} |

**Out of scope:** {parts not tested and the reason}

## 2. Test levels

<!-- Keep only the levels the project really performs. -->

| Level | What to check | Who does it | Stored in | When to run |
|---|---|---|---|---|
| Unit, integration in code | Per the testing document of each service | Dev | {link services/.../tdd/testing.md} | {every commit / every PR} |
| Functional, per feature | Each FR, BR and message of the SRS | {QA} | `features/{feature}/testcases/` | {when the feature is coded} |
| Contract | The API matches the contract | {role} | `testing/suites/contract/` | {when} |
| Integration between systems | {integration points, SRD-EXT-NNN} | {role} | `testing/suites/integration/` | {when} |
| E2E | Business flows across several features | {role} | `testing/suites/e2e/` | {before every release} |
| Performance | Section 3 | {role} | `testing/suites/performance/` | {when} |
| Regression | {what to run again: priorities, related features} | {role} | - | {when} |

## 3. Testing non-functional requirements

| ID | How to measure | Tool | Passes when |
|---|---|---|---|
| {SRD-NFR-NNN} | {scenario, load, data} | {tool} | {cite the threshold of the NFR, do not set a new number} |

## 4. Environments

| Environment | Used for | Differences from production | Who manages it |
|---|---|---|---|
| {name} | {test level} | {configuration, data, integrations} | {role} |

## 5. Data and external systems

- **Test data:** {source, how to create it, how to clean it up; for real data, how to mask it}
- **Test accounts:** {roles needed, where to request them; do not write passwords}
- **External systems:** {SRD-EXT-NNN: sandbox, mock or the real one}

## 6. Entry and exit criteria

- **Start when:** {observable condition}
- **Finish when:** {e.g. 100% of P0, P1 have been run and Passed; which levels of bugs must no longer remain}
- **Stop midway when:** {e.g. the first P0 is Failed so that the other cases cannot be run}

## 7. Bug management

| Level | Definition | Fix within |
|---|---|---|
| {level} | {consequences for users, data} | {deadline} |

- **Where to record bugs:** {tool, link}. Record the test case ID with every bug.
- **Process:** {who confirms, who fixes, who retests}

## 8. Roles

| Task | Person, role |
|---|---|
| {Write test cases / Approve / Run / Decide on release} | {role} |

## 9. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| {risk of the testing work, not of the project} | {impact} | {mitigation} |

## 10. Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
