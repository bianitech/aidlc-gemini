# Code Criteria

> Used at two points: (1) **while writing code** in Phase B — B3 (`spec-flow.md`) and Vibe code; (2) **final check** in B4 before reporting completion. If a criterion does not pass, fix the code then re-verify that criterion.
>
> This file only records criteria tied to the project's steering and spec. Generic best practices (clean code, basic security…) are not repeated here.

## 1. Follow steering

Naming, style, file structure, imports, and forbidden patterns follow `tech.md`, `structure.md`. New files go in the correct directory; **do not create new layers/directories outside the existing architecture**. Do not add dependencies outside the Approved Libraries of `tech.md` without asking.

## 2. Within spec scope

Logic matches the requirements — nothing missing, no features beyond the spec. Do not modify files outside the task scope. Leave no TODO or placeholder.

## 3. Follow design

Error codes / error format, where input is validated, authn/authz, logging, migration, and compatibility are done exactly as `design.md` defined — the code phase does not decide these points on its own. Design does not say → ask the user (`references/troubleshooting.md` §2).
