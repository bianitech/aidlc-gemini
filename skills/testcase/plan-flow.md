# Test plan

One file per project, shared by all features.

- **Written as:** a QA lead.
- **Readers:** QA, testers, dev lead, PM; the customer at acceptance. They know what the system does, but not who tests which part or when it is good enough to release.
- **Used to:** keep the test case sets consistent in test levels and environments, and have everyone use the same release criteria.

## Input

SRD (`function-list.md`, `nfr.md`, `external-systems.md`), SAD (infrastructure, data flows), `services/{service}/tdd/testing.md`, `operations/deployment.md`, the CI pipeline in the repo.

- There is no SRD yet: tell the user and suggest creating it with `aidlc:foundation`. If the user wants to write the test plan now, take the scope from `features/` and the HLR, and write the assumptions in Open Questions.
- Roles, the bug tracking tool, environments and bug fix deadlines are usually not in any document: ask the user in one round, at most 5 questions, each with a proposed option. If the user has not answered yet, write them in Open Questions.

## Write

- Follow `templates/testing/test-plan.md`. Write only the test levels that the team really performs or that the user has agreed to perform; listing a level nobody performs makes readers think the risk has been tested. If an environment or tool does not really exist yet, write "not available yet" right in that row.
- The risk level of a function group is based on the consequences when it is wrong (money, data, permissions, number of users), not on how hard it is to code.
- NFR thresholds, how to test in code, the deploy process: cite the ID or link.
- The day-by-day test schedule changes constantly, so keep it in the project management tool.

Editing an existing test plan: edit only the affected sections, keep the IDs of open questions, and handle `version` and `status` per `docs-conventions.md` § 3, § 4.

## Acceptance criteria

- Every `SRD-FN` belongs to a function group or is in Out of scope. Every `SRD-NFR` has a way to measure it.
- The entry and exit criteria can be answered with yes or no.
- After reading it, a new tester knows where to write test cases, which environment to run them in, and where to record bugs.
