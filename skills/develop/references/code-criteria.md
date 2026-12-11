# Code Criteria

> These criteria are used at two points: (1) **while writing code** in Phase B — B3 (`spec-flow.md`) — code to the criteria from the start; (2) **final check** in B4 — a last pass before reporting completion. If a criterion does not pass, fix the code then re-verify that criterion, no need to rerun the whole list.

## 1. Coding conventions & structure

Code follows the naming, style, and file structure defined in steering. New files go in the correct directory; **do not create new layers/directories outside the existing architecture**; import paths are consistent with the actual structure. No dead code, TODO, or unreplaced placeholders.

## 2. Within spec scope

Logic matches the requirements exactly — no missing features, no features beyond the spec. No file is modified outside the task scope.

## 3. Clean code

- **SRP at the function level:** each function/class does one clear thing, without bloated responsibilities.
- **DRY:** no copy-pasted logic; repeated parts should be extracted into a shared function/module.
- **Simple & no excess (KISS/YAGNI):** choose the simplest solution that is good enough; do not add abstractions/parameters/branches for situations nobody has asked for.

## 4. Correctness

The happy path runs correctly end-to-end. The error path returns responses in the format and convention defined in the design. Edge cases are handled: null/empty input, boundary values, and concurrent access (when applicable).

## 5. No hardcoding

Configuration values come from config / env / constants, not embedded directly in code.

## 6. Logging

Important events are logged per the strategy defined in the design. Log levels are appropriate. No sensitive information is logged (password, token, PII).

## 7. Security

No credentials or secrets exposed in code. External input is validated at the layer defined in the design, avoiding common vulnerabilities (SQL injection, path traversal, etc.).

## 8. Dependency

Versions of new dependencies are pinned specifically (no `*` or `latest`). Do not break backward compatibility of shared interfaces unless the design has defined a migration path.
