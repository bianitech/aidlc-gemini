# Handling Spec-Reality Divergence / Blocked Tasks

## 1. When the spec is found to diverge from reality during implementation

Apply according to the degree of divergence. In every case, record it in the "Notes / Deviations" table of `tasks.md` (see `templates/tasks.md`) using exactly the format `[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Description]`.

- **Minor divergence** (does not change acceptance criteria): the agent adjusts the implementation approach to fit reality on its own, records 1 line of type `DEVIATION` in Notes/Deviations with a short reason, then continues with the next task — no need to stop and ask.
- **Major divergence** (an assumption in `design.md` is wrong — the API does not exist, the schema differs from the description, a component does not work as designed): stop, do not redesign or guess an alternative solution on your own. Record 1 line of type `ISSUE` in Notes/Deviations, notify the user, and propose going back to the `design.md` stage to update it before continuing with `tasks.md`.
- **Infeasible requirements** (acceptance criteria cannot be met under the current technical/steering constraints): stop, do not lower the standard or skip a criterion on your own. Record 1 line of type `QUESTION` in Notes/Deviations, notify the user to confirm adjustments to `requirements.md` before continuing.

## 2. When a task is blocked by a dependency

- **Missing prerequisite task due to wrong ordering** (the current task needs the result of a task not yet done, because the task list was misordered): do the prerequisite task first, record 1 line of type `DEVIATION` in Notes/Deviations explaining the reason for reordering, then update the order of similar remaining tasks in the task list.
- **Task too large, partly blocked** (part of a subtask depends on a condition not yet ready, the rest can be done right away): split the current task into smaller subtasks following the rule "each subtask does only 1 thing" (see `templates/tasks.md`), do the unblocked part first, record 1 line of type `DEVIATION` describing the split.
- **Depends on an undecided matter** (the task needs a design decision that `design.md` has not clarified or that is not yet approved): stop, record 1 line of type `QUESTION` in Notes/Deviations, ask the user — do not guess or choose a new design decision outside the scope of the approved `design.md`.

## 3. When a task requires violating steering

If implementing the spec as written would break steering on naming, stack, folder/layer, security, or coding standards: **stop immediately**, do not adjust steering on your own. Record 1 line of type `QUESTION` in Notes/Deviations describing the specific conflict (what the spec says, what steering says), and ask the user to confirm the resolution — either update the spec, update steering, or accept a deliberate exception.
