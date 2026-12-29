---
id: {SDD-NNNN}
type: sdd
version: 1.0.0
status: Proposed
traces: [{SRD-NFR-NNN, SAD, ticket or user prompt}]
read_when:
  - {wanting to review the options for this problem}
author: {git user.name}
created-at: {YYYY-MM-DD}
deciders:
decided-at:
---

# {SDD-NNNN}: {Problem}

## Problem

{What the difficulty is, who is affected, what happens if it is not solved. Include measurements if there are any.}

## Constraints and criteria

| Criterion | Type | Source |
|---|---|---|
| {condition, with a number} | {Mandatory / Comparison} | {SRD-NFR-NNN, the person who stated it, or a measurement} |

**Differs from approved documents:** {id, what it currently says, how this document differs. If there is none, remove this line.}

## Options

### PA-01: {Name}

{How it works in 3–6 sentences, plus a diagram if there are many components. The hardest part of doing it.}

### PA-02: {Name}

{...}

**Ruled out early:** {option and the mandatory constraint it violates}

## Comparison

| Criterion | PA-01 | PA-02 |
|---|---|---|
| {criterion} | {statement with a basis} | {statement with a basis} |
| Biggest risk | {risk} | {risk} |

## Recommendation

{Which option to choose, because of which criteria, what loss is accepted.}

**The recommendation changes if:** {measurable condition}

## Conclusion

{Not decided yet. / Choose PA-NN, see ADR-NNNN. If it differs from the recommendation, state the decision maker's reason.}

## Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
