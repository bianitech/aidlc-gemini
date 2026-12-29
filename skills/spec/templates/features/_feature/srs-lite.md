---
id: SRS-{FEATURE}
type: srs
version: 1.0.0
status: draft
traces: [{SRD-FN-NNN}, {HLR path}, {brief.md path if any}]
read_when:
  - designing, coding or writing test cases for {feature name}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SRS: {Feature name}

> **Intended readers:** BrSE, customer, leader.

## 1. Overview

- **Customer request:** {core need, 1–3 sentences}
- **Users, permissions:** {role, SRD-FN-NNN}
- **In scope:** {major functions}
- **Out of scope:** {things that are easily mistaken as included}

## 2. Business Rules

| ID | Rule | Source |
|---|---|---|
| {BR-NNN} | {business constraint, with clear conditions and thresholds} | {HLR section X, brief, user request, or OQ-NN} |

## 3. User Stories

<!-- One user goal per story. Write acceptance criteria in the form "When ..., the system ...", including the cases where a condition is not met. Reference from outside: FR-01 AC2. -->

| ID | User story | Acceptance criteria | Source |
|---|---|---|---|
| {FR-NN} | As a {role}, I want {goal} so that {benefit} | 1. {When ..., the system ...}<br>2. {...} | {source; if each AC has its own source, write AC1: brief, AC2: OQ-01} |

## 4. Specific NFRs

| ID | Requirement | Metric, how to measure |
|---|---|---|
| {PERF-NN / SEC-NN} | {requirement} | {number} |

## 5. Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
