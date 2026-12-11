---
name: spec
version: 5.5.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Create or update SRS and BD specification documents for a screen/feature, including from wireframes, mockups or Figma; supports DOCX export.
---

# aidlc:spec (SRS + BD for each screen / feature)

## When to use

Use when the user needs to: write an SRS, write a BD, specify a feature, document a screen, write functional requirements, write a basic design, write a technical spec, update/edit an existing SRS or BD; or provides a wireframe, mockup, or Figma design and wants it specified as a structured SRS. Keywords: "SRS", "tạo/viết SRS", "BD", "tạo/viết BD", "basic design", "software requirements", "requirements specification", "functional spec", "screen spec", "spec màn hình", "đặc tả màn hình", "thiết kế kỹ thuật", "technical design", "system design", "sửa/cập nhật SRS/BD", "xuất word", "export docx".

## Purpose

This skill handles **two types of specification documents** in the AIDLC pipeline:

| Document | Answers the question | Flow file |
|----------|----------------|-----------|
| **SRS** — Software Requirements Specification | What does the customer want? | `./srs-flow.md` |
| **BD** — Basic Design | What high-level solution does dev propose? | `./bd-flow.md` |

## Read config

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{spec_dir}` (the spec layer — SRS, BD, wireframes shared by all teams) and does not write to `details/`.

The perspective files (`{perspective_dir}/SRS.md`, `{perspective_dir}/BD.md`) are read at the writing step in each flow file — both when creating and in Edit Mode.

---

## Process

Each step below has a detailed section with the same number.

```
0. Routing — determine what to do (do not ask the user)
1. Run the flow up to the user-approval GATE   (srs-flow.md or bd-flow.md — picks Create / Edit Mode by itself)
2. SRS → BD: SRS approved → run bd-flow.md up to its approval GATE
3. Export DOCX                        (only when the user asks, after the document is approved)
4. Report results + suggest next steps
```

## 0. Routing

Determine **automatically** using the table, stopping at the first matching row. **DO NOT ASK the user** "do you want an SRS or a BD". If the user states it explicitly → follow the request.

| Request | Flow | Next step |
|---------|-------|-----------|
| The `.md` file already exists, the user only asks to export Word/DOCX | Export DOCX only | Step 3 → 4 |
| Both SRS and BD; or BD when `{spec_dir}/SRS.md` does not exist yet | **SRS → BD** | Step 1 (SRS) → 2 |
| "viết/sửa BD", "basic design", "thiết kế", "technical design" and `{spec_dir}/SRS.md` already exists | **BD mode** | Step 1 with `./bd-flow.md` |
| Everything else (SRS, spec, specification, wireframe...) | **SRS mode** | Step 1 with `./srs-flow.md` |

SRS → BD flow: tell the user in one line before starting — _"There is no SRS for {spec} yet, I will write the SRS first and then do the BD."_

## 1. Run the flow

Read the corresponding flow file and follow it up to the user-approval GATE (SRS: GATE 4 · BD: GATE 3 · Edit Mode: GATE Edit). The flow file picks Create or Edit Mode by itself based on the existing files.

## 2. SRS → BD

Applies only to the SRS → BD flow. After the user approves the SRS (GATE 4) → run `./bd-flow.md` from STEP 0. Not approved → do not start the BD (the BD is based on the finalized SRS).

---

## 3. Export DOCX

Only when the user asks for output in `.doc` or `.docx` format. Not requested → skip this step.

1. Export only after the `.md` file has been approved by the user (steps 1–2), or the `.md` file already exists (export-DOCX-only flow). Exporting before approval and then editing per feedback → the DOCX drifts from the `.md`.
2. Run the export script:

```bash
python3 <skill-dir>/scripts/export_doc.py {spec_dir}/SRS.md [output.docx]
python3 <skill-dir>/scripts/export_doc.py  {spec_dir}/BD.md  [output.docx]
```

- `<skill-dir>` = path to the `spec` skill directory (containing this SKILL.md file).
- If `output.docx` is not specified, the docx file is created in the same directory as the `.md` file.
- The script requires the `python-docx` package. If it is not installed → run `pip install python-docx` first.
- Editing the `.md` after exporting → export again so the DOCX matches.

---

## 4. Report results

After the final approval GATE of the run (and step 3 if any), report briefly:

1. Paths of files created/edited (`SRS.md`, `BD.md`, `.docx`, marked wireframes).
2. Number of Open Questions (SRS) / Open Issues (BD) still open.
3. Suggest next steps, mentioning only steps not yet done:
   - SRS done → write the BD (this skill), generate test cases (`aidlc:testcase`), or draft `requirements.md` for each detail (`aidlc:develop`).
   - BD done → draft the implementation spec for each detail (`aidlc:develop`).

---

## Output location

```
{spec_dir}/
├── SRS.md           ← SRS
├── SRS.docx         ← DOCX export (when requested)
├── BD.md            ← BD (same directory as the SRS)
├── BD.docx          ← DOCX export (when requested)
└── wireframes/      ← All wireframes (marked HTML, images, PDF...)
    └── {name}_marked.html
```

- `{spec_dir}` = `{specs_dir}/{spec}`, relative to the **workspace root**. Create it if it does not exist.
- `{spec}` = kebab-case slug of the screen/feature name (e.g. `login-screen`, `payment-transfer`). Determined per `shared/conventions.md` § Determine `{spec}`.
- The `testcases/` and `details/` directories in `{spec_dir}` belong to the testcase and develop skills — this skill does not write to them.

---

## ID Convention — Shared by SRS and BD

### SRS IDs

| Type | Format | Example |
|------|--------|-------|
| Business Rule | `BR-NNN` | BR-001, BR-002 |
| Wireframe | `WF-NN` | WF-01, WF-02 |
| UI Component | `UI-NN` | UI-01, UI-02 |
| Error Message | `ERR-NNN` | ERR-001, ERR-002 |
| Functional Requirement | `FR-NN` | FR-01, FR-02 |
| Performance | `PERF-NN` | PERF-01 |
| Security | `SEC-NN` | SEC-01 |
| Logging | `LOG-NN` | LOG-01 |
| Monitoring | `MON-NN` | MON-01 |
| Availability | `AVL-NN` | AVL-01 |
| Compatibility | `CMP-NN` | CMP-01 |

### BD IDs (prefix `BD-`)

| Type | Format | Example |
|------|--------|-------|
| Interface | `BD-IF-NN` | BD-IF-01, BD-IF-02 |
| Risk | `BD-RISK-NN` | BD-RISK-01, BD-RISK-02 |
| Open Issue | `BD-OI-NN` | BD-OI-01, BD-OI-02 |

- BD **referencing the SRS** → use the SRS IDs as-is (FR-NN, BR-NNN, SEC-NN...).
- BD **referencing another BD** → write `[CROSS-REF: {spec}/BD.md]`.

---

## Requirement Language — Shared

| Phrasing | Use when | Example |
|-----------|----------|-------|
| Declarative sentence / **must** / **shall** | Mandatory — the default for every BR, FR, NFR. No need to repeat "must" in each Main Flow step. | "The system displays error message ERR-001" |
| **The user can / may** | Describes a user's permission | "Only the owner may change the visibility setting" |
| **should** / **may** / **is expected to** with the system as subject | Not used in requirements. Uncertain → `[ASSUMPTION]` + Open Question (SRS) or Open Issue (BD) | ~~"The system should cache the results"~~ |

Do not use vague words: "fast", "efficient", "user-friendly", "reasonable", "appropriate".
