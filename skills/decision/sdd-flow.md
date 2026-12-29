# SDD: analyzing options

**Used to** let the decision maker choose an option without having to research each option again on their own.

**Required input:** the problem to solve and the main constraints (scale, deadline, budget, team, existing infrastructure). First read the SRD (`nfr.md`), the SAD and the related code; for anything still missing that would change the comparison result, ask the user, at most 5 questions per turn. If other details are missing, continue writing and record them in Open Questions.

Follow `templates/decisions/sdd/_name.md`.

- **Options:** 2–4 options that could really be chosen. If the system is already running, also include the option of keeping the current state, to show the cost of doing nothing. An option that violates a mandatory constraint goes in Ruled out early with the reason, not in the comparison table; for an option raised by the user, explain enough for the user to verify it themselves. If it is not known yet whether an option violates a constraint, keep it and record an Open Question. If only one feasible option remains: tell the user and propose writing an ADR directly.
- **Criteria:** set them before comparing, and take them from the constraints of the problem. If criteria are added after already leaning towards an option, the comparison table only serves to justify it.
- **Comparison table:** each cell is a statement with a basis, not a score. Right: `Adds 1 broker to be on call for, the team has never operated one`. Wrong: `Complexity: 3/5`.

**Boundaries:** enough to choose, not enough to code. Schemas, API lists and implementation steps belong to the BD and DD.

**Acceptance criteria:**

- Every criterion cites its source: an ID in the SRD, a constraint stated by the user, or a measurement from the system.
- All options are evaluated on the same set of criteria, with no empty cells.
- Every option, including the recommended one, has at least one real disadvantage.
- The recommendation states its reason in terms of the criteria and the conditions that would change the recommendation (e.g. load exceeds 500 requests/second).
