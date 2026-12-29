---
id: {CHANGE-ID}
type: scope
version: 1.0.0
status: draft
features: [{feature}]
services: [{service}]
traces: [{SRS-FEATURE, ticket or user prompt}]
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# {CHANGE-ID, e.g. CR-018}: {Change name}

## Goal

{What is done, why, who requested it. 1–3 sentences.}

## Symptoms and cause

<!-- Bug only. -->

- **Symptoms:** {what is happening, what should happen and per which SRS ID}
- **How to reproduce:** {steps}
- **Root cause:** {explanation, with file path and line}

## Scope

<!-- feat: list the FRs done in this change. cr, bug, chore: list the functions and modules that change. -->

| Requirement | Service |
|---|---|
| {SRS-FEATURE#FR-NN} | {service} |

**Out of scope:** {what readers could easily assume is included}

## Document changes

<!-- The parts of the Living Docs that will be different after this change. A feat that follows the approved SRS and BD exactly, or a bug that does not change documents: remove this section. -->

| ID | Document, item | Current | After the change |
|---|---|---|---|
| {D-NN} | {SRS-FEATURE#BR-NNN, or SRS-FEATURE: new FR} | {content currently in the document} | {new content, complete enough to copy into the document} |

## Impact

- **Existing data:** {whether it must be converted, and how}
- **Current callers, other screens:** {who, what the effect is}
- **Going back to the old version:** {how to roll back}

## Design

<!-- Small change, or a large CR on an implemented feature. A large feat that already has a DD: remove this section. -->

{Where to edit, in what way; rejected options and reasons, if any.}

## Steps

<!-- A large change uses tasks.md: remove this section. -->

- [ ] **T-01** {Task}
  - File: {path}
  - Done when: {command or something observable}

## Check

<!-- Check the final behavior; do not repeat the "Done when" of each step. A large change records this in tasks.md: remove this section. -->

- [ ] {New behavior or bug: the action and the expected result}
- [ ] {Related old behavior is still correct}

## Notes

<!-- Deviations from the plan, blocked tasks. Each line: date, task, content. If there are none, remove this section. -->

## Open Questions

<!-- A large change uses qa.md: remove this section. -->

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
