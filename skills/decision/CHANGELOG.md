# Changelog

Records notable changes to the `decision` skill. The format is based on [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.0.0]

### Added

- **New skill** (`SKILL.md`, `sdd-flow.md`, `rfc-flow.md`, `adr-flow.md`, `templates/`): writes SDDs, RFCs and ADRs in `docs/decisions/`; records RFC feedback; closes, replaces and retires decisions.
- **Decision lookup table** (`templates/decisions/README.md`): lists the documents still in effect by `read_when`.
- **Decision document checks** (`shared/scripts/aidlc_docs.py`): valid `status`, file name matching `id`, both directions of `supersedes` and `superseded-by`; the "When to read" table leaves out `Superseded` and `Deprecated` documents.
