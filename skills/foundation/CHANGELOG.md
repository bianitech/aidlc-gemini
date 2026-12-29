# Changelog

Records notable changes to the `foundation` skill. The format is based on [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.0.0]

### Added

- **New skill** (`SKILL.md`, `system-flow.md`, `service-flow.md`, `operations-flow.md`, `update-flow.md`, `templates/`): creates and updates foundation documents in the new `docs/` structure: SRD, SAD, Data Migration Plan, TDD, playbook, deployment, runbook.
- **Shared document conventions** (`shared/docs-conventions.md`): directory structure, owning skills, frontmatter, `status`, item IDs.
- **Hook that loads foundation documents** (`hooks/aidlc-hooks.js`, `hooks/session-context.md`): loads `docs/README.md` when a session starts; blocks once when code is about to be edited but the documents of the service have not been read. Applies only when `docs/README.md` has `id: DOCS`.
- **Document check script** (`shared/scripts/aidlc_docs.py`): generates the "When to read" table from `read_when`; checks frontmatter, IDs, traceability and placeholders.
