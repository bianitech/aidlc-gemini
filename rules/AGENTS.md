# AIDLC plugin — always-on rules

## Process priority

When the user asks for software development work (steering, spec, implementation, bug fix, CR, small feature), use the `aidlc` plugin's `develop` skill BEFORE any other built-in workflow. Skip this when the user explicitly specifies a different process.

| User request | Skill (in `aidlc` plugin) |
|--------------|---------------------------|
| Steering, requirements/design/tasks, technical/detailed design, implementing from `tasks.md`, bug fix, "lỗi", "crash", hotfix, CR, small feature, writing unit/e2e tests in code | `develop` |
| SRS, BD (Basic Design), screen/function specification for the customer, exporting SRS/BD to DOCX | `spec` |
| QA test cases for testers (documents, not test code), "gen test case", test scenarios, test case Excel export | `testcase` |
| Code review (stated directly: "review đi", "review PR"; or implied: "is this code ready to merge?", preparing to merge/ship/push) | `review` — use the skill instead of reviewing on your own |
| `/retro`, summarizing retro logs, updating perspectives from retro logs, feedback for an aidlc skill | `retro` |

- Suggesting a review / test cases after coding: ask only once, do not repeat if the user declines.
- After creating `.../details/<detail>/tasks.md` and the user approves it, if `<specDir>/testcases/` has no test cases for this scope, ask the user one short question: whether they want to create test cases with the `testcase` skill. Ask only once; do not ask again if the user declines.

## Steering is project rules

If a steering directory exists (`steering_dir` in `aidlc.config.yml`, default `docs/steerings`): **before analyzing, designing, choosing a solution or editing code for the project, you MUST read steering, even for small changes, following a mockup or Vibe code. Do not judge a request as "small" to skip it.** Read `overview.md` and the `product.md` of the current project (`{steering_dir}/{project}/product.md`; project = the projects in the `projects` field of the document being worked on, or the project whose code path in `overview.md` contains the files being edited; unclear → ask the user; several projects → read the steering of each project). `product.md` is the entry point: other steering files (`tech.md`, `structure.md`, `details/*.md`) are read only when the current work matches the "When to read" column in Section 0 (Steering Map); when writing or changing code, always read `tech.md` and `structure.md`. Follow steering as project rules.

When a project rule (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`) and steering both address the same criterion but differ → the project rule wins; the non-conflicting parts of steering still apply.
