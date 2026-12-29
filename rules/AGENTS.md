# AIDLC plugin — always-on rules

## Choosing a skill

If the request matches the table below, use that skill BEFORE any other built-in workflow, unless the user specifies a different process. If the user only asks a question that needs an answer, answer it directly without calling a skill.

| User request | Skill (in `aidlc` plugin) |
|---|---|
| Foundation documents: SRD, SAD, TDD, playbook, code conventions, data migration, deployment, runbook, "khởi tạo docs" / "initialize docs" | `foundation` |
| Specification of a feature or screen that is **not coded yet**: SRS, BD, API contract, table design, common spec; exporting SRS/BD to DOCX | `spec` |
| Any work that edits code: implementing a feature, detail design, a CR or a behavior change of something **already coded**, "lỗi" / "bug", "crash", hotfix, refactor, automated tests | `develop` |
| Test cases and test plans for testers to run manually; Excel export | `testcase` |
| Code review, even when asked indirectly ("code này đã ổn để merge chưa?" / "is this code ready to merge?") | `review`; do not review on your own |
| Writing an SDD, RFC or ADR; deciding or replacing a technical decision | `decision` |
| `/retro`, summarizing retro logs, feedback for an aidlc skill | `retro` |

Suggest a review or test cases after coding only once; do not repeat it if the user declines.

## Project documents are mandatory rules

Applies when `docs/README.md` has `id: DOCS` (another directory if `.aidlc/config.yml` declares `docs_dir`).

- **Before analyzing, designing or editing code, you MUST read `services/{service}/README.md`** of the service that contains the file being worked on, then read the files that its "When to read" table requires. This also applies to small changes, following a mockup or vibe coding; do not judge a change as "small" on your own to skip it. Look up `{service}` in the Code column of the Services table; if it is unclear, ask the user.
- Look up other documents through the Document map in `docs/README.md`, and read them only when the current work needs them.
- If a project rule (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`) differs from the documents, the project rule wins; the parts that do not conflict still apply.
