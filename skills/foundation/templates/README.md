---
id: DOCS
type: index
version: 1.0.0
status: draft
traces: [{source}]
read_when:
  - starting any work in the project
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# {System name}

{2–4 sentences: what the system does, for whom, what problem it solves.}

## Services

| Service | Role | Stack | Code |
|---|---|---|---|
| [{service}](services/{service}/README.md) | {role} | {one line} | {path from the project root, or repo name} |

## Document map

A directory that does not exist means the document has not been written yet.

| Directory | Content | When to read |
|---|---|---|
| `system/srd/` | System-wide requirements: glossary, function list, permissions, domain model, NFR | Analyzing requirements; naming things by business terms |
| `system/sad/` | Architecture, infrastructure, data flows, security, monitoring | A change that touches two or more services or touches the infrastructure |
| `system/common-spec/` | Screenflow, messages, error codes, code master, validation, i18n | Writing an SRS or BD; building a screen or API |
| `system/data-migration/` | Data migration plan | Working with data of the old system |
| `interfaces/` | UI, API contract, DB design | Calling or editing an API, editing a DB table, building UI |
| `services/{service}/README.md` | Entry point of each service, with the "When to read which file" table | Writing, editing or reviewing code of the service |
| `features/{feature}/` | SRS, BD, DD, test cases of a feature | Working on that feature |
| `testing/` | Test plan, cross-feature test suites | Planning or writing cross-feature tests |
| `operations/` | Deployment, system-wide runbook | Release, incident handling |
| `decisions/README.md` | Lookup table of SDDs, RFCs, ADRs | Wanting to change the architecture, the technology or how services work together |
| `changes/active/` | Changes in progress | Continuing an open change |
