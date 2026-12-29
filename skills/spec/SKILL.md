---
name: spec
version: 8.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Create or update the specification of a feature or screen: SRS, BD (Basic Design), API contract, DB design (ERD, tables) and shared common spec;
  takes input from HLR, wireframe, mockup, Figma; exports SRS/BD to DOCX.
  Keywords: "SRS", "BD", "basic design", "functional spec", "screen spec", "đặc tả màn hình/chức năng", "user story", "acceptance criteria", "thiết kế API", "API design", "API contract",
  "thiết kế bảng", "table design", "thiết kế DB", "DB design", "ERD", "screenflow", "message list", "mã lỗi chung", "common error codes", "xuất SRS/BD sang Word", "export SRS/BD to Word".
  Do not use for detail design, writing code, writing migrations, or changing the behavior of a feature that is already coded.
---

# aidlc:spec

Specifies a feature before it is coded: what the customer needs (SRS), what the overall solution is (BD), and how the parties communicate with each other (API, DB). These documents are fixed first so that teams can work in parallel without waiting for each other.

**Do not use when** (commonly confused):

- Detail Design, splitting tasks, writing code or migration files, changing a running feature (CR, bug): `aidlc:develop`.
- Function list, glossary, system-wide NFR, architecture: `aidlc:foundation`.
- Exporting Word for a file that is not an SRS or BD: not part of this skill.

## Documents

| Document | Location in `{docs_dir}/` | Answers the question | Read when writing |
|---|---|---|---|
| SRS | `features/{feature}/srs.md` | What does the customer want? | `srs-flow.md` |
| BD | `features/{feature}/bd.md` | How is it solved, at the overview level? | `bd-flow.md` |
| API contract | `interfaces/contracts/api/{service}/` | How do the two sides call each other? | `interface-flow.md` |
| DB design | `interfaces/databases/{database}/` | How is the data stored? | `interface-flow.md` |
| Common spec | `system/common-spec/` | Which conventions are shared by two or more features? | `common-flow.md` |

`templates/` has the same directory tree as `{docs_dir}/`; `_feature`, `_service`, `_database` stand for the real names.

## Process

### 1. Prepare

Read `../../shared/docs-conventions.md` (relative to this skill's directory), `{docs_dir}/README.md` if it exists, then determine `{feature}`. Choose the work yourself from the first matching row; do not ask the user which type of document they want:

| Situation | Action |
|---|---|
| The user only asks to export Word from an existing file | § Export to DOCX |
| The user approves a document, possibly together with a request to do the next step | Do step 4 for that document, then go through this table again for the remaining request |
| The document already exists and needs to be edited | `update-flow.md` instead of step 2 |
| Both SRS and BD are requested in one go | Do `srs-flow.md` and then `bd-flow.md` without a break, keep everything at `draft` |
| Only a BD is requested but there is no approved `srs.md` yet | Tell the user in one line, follow `srs-flow.md` first (if there is already a `draft`, present that draft for approval); do the BD only after the user approves the SRS |
| A specific document is requested | Read the corresponding flow file |

### 2. Write

Follow the corresponding flow file and template.

### 3. Check

If there is an `srs.md` or `bd.md`, run this until there are no errors:

```bash
python <skill-dir>/scripts/validate_spec.py {docs_dir}/features/{feature}
```

This script checks the IDs in the SRS, BRs not used yet, the IDs that the BD references, and FRs not yet covered in the BD.

For every document: run `index` and `check` (`docs-conventions.md` § 6), then check it against § Acceptance criteria of the flow file. If a script cannot be run, tell the user; do not treat it as passed.

### 4. Gate

Present the document to the user and stop: the files created or edited, at most 5 points the user needs to decide first (with the option currently written in the document), and the number of remaining Open Questions. Move on to the BD only after the SRS is approved. The BD and the `interfaces/` files created with it are presented and approved together.

- The user approves: change `status` to `approved`, add one row to `{docs_dir}/CHANGELOG.md`, run `check` again. Open Questions that are still open do not block approval; state which of them affect the next step. An SRS needs the customer's confirmation, so before changing the status ask the user whether the customer has confirmed it.
- The user approves with requested edits: if you edit exactly as the user stated, set `approved` right away. If you have to add content the user has not seen, keep `draft` and present the added part again.

### 5. Finish

After the user approves, report the new `status` and what should be done next: for an SRS, write the BD or use `aidlc:testcase`; for a BD, API or table, use `aidlc:develop`.

## Export to DOCX

Only when the user asks for it, and after the `.md` file has been approved; if you export first and edit later, the two versions drift apart.

```bash
python <skill-dir>/scripts/export_doc.py {file.md} [output.docx]
```

If no output is given, the file is created in the same directory as the `.md` file. If the `python-docx` package is missing, ask the user before installing it.
