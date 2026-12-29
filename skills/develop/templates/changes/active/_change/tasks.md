---
id: {CHANGE-ID}-TASKS
type: tasks
version: 1.0.0
status: draft
traces: [{CHANGE-ID}, {DD-FEATURE-SERVICE}]
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Tasks: {CHANGE-ID} {Change name}

**Order:** {which group comes first, which groups can be done in parallel}

**Watch out for:** {what is easy to get wrong}

## 1. {service}: {task group}

- [ ] **T-01** {Task}
  - File: {path} ({new / edit})
  - Source: {SRS-FEATURE#FR-NN, DD-FEATURE-SERVICE section N, D-NN}
  - Done when: {command or something observable}

**Checkpoint:** {condition for moving to the next group}

## Final check

- [ ] {FR-NN: the action and the expected result when really run}
- [ ] {Error cases, wrong permissions, two requests at the same time}
- [ ] {Lint, test and build commands of each service}

## Notes

<!-- Deviations from the plan, blocked tasks. Each line: date, task, content. If there are none, remove this section. -->
