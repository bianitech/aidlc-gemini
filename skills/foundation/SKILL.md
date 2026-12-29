---
name: foundation
version: 1.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Create or update the project's foundation documents: SRD, SAD, TDD, playbook, Data Migration Plan, deployment, runbook, docs/README.md.
  Keywords: "khởi tạo docs", "initialize docs", "viết SRD", "write SRD", "function list", "glossary", "ma trận phân quyền", "permission matrix", "NFR", "viết SAD", "write SAD", "kiến trúc hệ thống", "system architecture",
  "TDD", "coding convention", "quy ước code của service", "service code conventions", "playbook", "steering", "kế hoạch chuyển đổi dữ liệu", "data migration plan", "runbook", "tài liệu deploy", "deployment docs".
  Do not use for the specification of a single feature (SRS, BD, API, DB) or for test-driven development.
---

# aidlc:foundation

Foundation documents are what every skill and every later feature relies on: what the system must do, how it is divided into components, which conventions the code follows, how it is operated. A mistake here spreads to every feature, so for each document you must stop and wait for the user's approval.

**Do not use when** (often confused):

- Specifying or designing a single feature, an API, a DB table, or the common spec: `aidlc:spec`.
- "TDD" in the sense of writing tests before code, writing unit tests, editing code, running a real deployment: not part of this skill.
- Comparing options, writing an ADR/RFC: `aidlc:decision`. Test plan: `aidlc:testcase`.

## Documents and readers

| Document | Location in `{docs_dir}/` | Written as | Readers: already know / do not know yet | Read when writing |
|---|---|---|---|---|
| SRD | `system/srd/` | BA | Customer: knows the business, does not know the technology. Dev, QA: the reverse | `system-flow.md` |
| SAD | `system/sad/` | Architect | Tech lead, dev, infra: know the technology, do not know yet why the system is divided this way | `system-flow.md` |
| Data Migration Plan | `system/data-migration/README.md` | Architect | Customer, operations team: know the old data, do not know the new structure yet | `system-flow.md` |
| Service README, TDD, playbook | `services/{service}/` | Tech lead of the service | New dev, AI agent: know the language and framework, do not know the service's own conventions yet | `service-flow.md` |
| Deployment, runbook | `operations/`, `services/{service}/runbook.md` | DevOps | Person on call for incidents: knows the infrastructure, may never have read the code | `operations-flow.md` |

`templates/` has the same directory tree as `{docs_dir}/`; `services/_service/` corresponds to `services/{service}/`.

## Process

### 1. Prepare

Read `../../shared/docs-conventions.md` (relative to this skill's directory), then `{docs_dir}/README.md` if it exists. Determine the document to work on and the mode:

| Situation | Action |
|---|---|
| The user names the document explicitly | Work on exactly that document |
| "Khởi tạo docs" / "Initialize docs", or `{docs_dir}/README.md` does not exist yet and the user does not name a specific document | Propose a list in the order below and wait for the user to choose |
| The document already exists | Read `update-flow.md` instead of steps 2 and 3 |

Dependency order: SRD → SAD → TDD of each service → playbook → deployment, runbook. The Data Migration Plan comes after the SAD, and only when there is an old system to replace. Write the playbook, deployment and runbook only when real code or configuration exists.

If a preceding document does not exist or has not been `approved` yet: tell the user once and ask whether to do that document first or to continue; if the user has already clearly said to continue, do not ask again. If the user chooses to continue, the information given by the user and the code stand in for that document: `traces` points to the real source instead of the value prefilled in the template, acceptance criteria that require IDs from that document are skipped, and anything inferred goes into Open Questions.

### 2. Collect input

Read the input according to the flow file. Do not invent requirements, numbers, reasons or technical decisions to fill gaps:

- **Required input is missing:** stop and ask the user, at most 5 questions per turn.
- **Input exists but lacks details:** continue writing and record what is missing in Open Questions.

If there is a `docs/steerings/` or `docs/steering/` from the old AIDLC set, read it as input; do not move or delete it.

### 3. Write

- Follow the corresponding template. Only create files that have content: a system without external systems has no `external-systems.md`.
- The first time a document is created in `{docs_dir}`: create `README.md` in the same turn. When adding a service: add a row to the Services table of that file; if the service has no documents yet, write its name without a link.
- Open Questions (code `OQ-NN`, numbered separately in each set; when citing from another set, include the `id`, e.g. `SAD#OQ-03`) go in the `README.md` of the document set; the playbook and runbook of a service share the table in `tdd/README.md`; for files in `operations/`, add this table at the end of the file.
- If you find a secret, a vulnerability or a bug while reading code or configuration: tell the user, do not edit the code. Do not copy secret values into documents or replies.

### 4. Check

Run the script `index` and then `check` (`docs-conventions.md` § 6) until there are no errors left within the current scope, then compare against § Acceptance criteria of the flow file. If the script cannot be run, tell the user; do not treat the check as passed.

### 5. Gate

Present each document to the user (the whole SRD set counts as one document) and stop. State briefly: the files created, the points the user needs to decide, Open Questions. Move on to the next document only when the user confirms.

If the user asks to write everything in one go and review later: write the documents one after another and keep all of them at `draft`. Where the flow file says to ask the user or wait for the user to choose, write according to the proposed option or number and mark it with an OQ code right at that spot. Except that when required input is missing, you must still stop.

When the user approves: change `status` to `approved` for every file of that document (and for the `README.md` of `{docs_dir}` and of the service if still `draft`), and add a line to `CHANGELOG.md`; if that file does not exist yet, create it from the template. In addition:

- An SRD needs confirmation from the customer: ask the user whether the customer has confirmed it before changing the status.
- The user approves with requested edits: if you edit exactly as the user stated, set `approved` right away. If you must add content the user has not seen (a new concept, rule or assumption), keep the file containing that content at `draft` and present the added part to the user again.
- Open Questions that are still open do not block approval; state which ones affect the next document.

### 6. Finish

Report once: the files created or edited with their `status`, the Open Questions still open, and the document that should be done next.
