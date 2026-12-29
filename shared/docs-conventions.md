# AIDLC: Document conventions

Applies to the skills that use the new `docs/` structure. If a skill refers to this file, read it before starting work.

## 1. Config

Read `.aidlc/config.yml` at the project root. If the file or a key is missing, use the default; do not create the file on your own. `aidlc.config.yml` is the config of the old structure and does not apply here.

| Key | Default | Meaning |
|---|---|---|
| `docs_dir` | `docs` | Root of the project documents, written as `{docs_dir}` in the skills |
| `review_impact_analysis` | `false` | `aidlc:review` always analyzes the impact scope of the change |

All paths are relative to the project root. All subdirectories below are fixed conventions and are not configurable.

## 2. Structure and owning skills

| Path in `{docs_dir}/` | Content | Owning skill |
|---|---|---|
| `README.md`, `CHANGELOG.md` | Entry point and log of document changes | `foundation` |
| `system/brd/` | BRD, HLR provided by the customer, **read-only** | None |
| `system/{srd,sad,data-migration}/` | System-wide requirements, architecture, data migration | `foundation` |
| `system/common-spec/` | Screenflow, messages, error codes, code master, validation, i18n | `spec` |
| `interfaces/ui/` | Design system, prototype, **read-only** | None |
| `interfaces/contracts/api/{service}/` | `index.md` and one file per API | `spec` |
| `interfaces/databases/{database}/` | `erd.md` and `tables/{table_name}.md` | `spec` |
| `services/{service}/` | `README.md`, `tdd/`, `playbook/`, `runbook.md` | `foundation` |
| `features/{feature}/` | `brief.md` (written by hand by the dev, **read-only**), `srs.md`, `bd.md` | `spec` |
| `features/{feature}/dd/` | Detail Design per service | `develop` |
| `features/{feature}/testcases/`, `testing/` | Test cases, test plan, suites | `testcase` |
| `operations/` | Deployment, system-wide runbook | `foundation` |
| `decisions/` | `README.md`, `{sdd,rfc,adr}/`: analysis, feedback, decisions | `decision` |
| `changes/{active,archive}/` | Records of each change | `develop` (`reviews/`: `review`) |

- The owning skill creates documents and makes major edits. Other skills may only edit the following parts: `develop` applies the delta when closing a change (in test cases it only replaces the `D-NN` references, the change code and the source version); `spec` adds rows to `glossary.md` and `function-list.md` of the SRD; `decision` fills in the ADR column in the SAD. In addition, when the user answers an Open Question of another document, write the conclusion in exactly that row (if part of it is still unanswered, keep it Open and state which part) and tell the user which content needs to be updated accordingly.
- Directory and file names are lowercase kebab-case, except `README.md`, `CHANGELOG.md` and table files (keep the exact name in the DB).
- `{service}` is a deployment unit (backend, web and mobile app all count) and matches the directory name in `services/`. Determine it in this order: the user names it; the code file being worked on matches the Code column in `{docs_dir}/README.md`; if there is no `services/` yet, use the code directory name; if several candidates remain, ask the user.
- `{feature}` is the directory name in `features/`. Determine it in this order: the user names it; a directory whose `srs.md` or `brief.md` matches the request; the Feature column in `function-list.md`. When found, tell the user the chosen name. If there is none yet, choose an English name based on the terms in the glossary and tell the user.
- `{change}` is the directory name in `changes/active/`, in the form `{type}-{number}-{slug}` (e.g. `cr-018-same-day-leave`). Determine it in this order: the user gives the code or name; `features`, `services` and the content of `scope.md` match the current work; if several candidates remain, ask the user.
- Do not read `changes/archive/` unless the user needs to trace history.

## 3. Frontmatter

```yaml
---
id: TDD-API-TECH-STACK        # unique across all docs; {FEATURE}, {SERVICE} in upper case, `_` replaced with `-`
type: tdd                     # document type, per the template
service: api                  # only for documents in services/ and dd/
version: 1.0.0
status: draft
traces: [SAD, SRD-NFR-001]    # sources of the document
read_when:                    # if the current work matches any line, this file must be read
  - adding a library or upgrading its version
author: tuyennv               # git config user.name
created-at: 2026-01-01
reviewer:                     # filled in by the reviewer
reviewed-at:
---
```

- **`traces`:** accepts a document `id`, `id#item` for an item in an SRS or BD (e.g. `SRS-LEAVE-REQUEST#FR-03`), a system-wide item ID (§ 5), a file path (`#item` may be appended), a URL, or `user prompt` when the requirement exists only in the conversation.
- **`read_when`:** state the specific work so that the agent can decide whether to read the file. Right: `adding a table or changing a foreign key`. Wrong: `need to understand the database`.
- **`version`:** semver, only increases. Wording edits: patch. Adding, changing or removing content: minor. Changing the structure: major. Filling in the Feature column, the ADR column or the conclusion of an Open Question, changing `status`, the `Implemented` line, or regenerating the index: no increase. A document that has never been `approved` or `Accepted` stays at `1.0.0`; except that an RFC increases once it has been sent to the parties, so that it is clear who agreed to which version. On a minor or major increase, clear `reviewer` and `reviewed-at`, because the person who signed has not seen the new version. Within a set, when a child file increases minor or major, the `README.md` of the set increases by the same level (only SRD, SAD, TDD; `index.md` and `erd.md` have their own versions).

## 4. `status`

| `status` | Meaning |
|---|---|
| `draft` | Being written or content just edited; must not be used as input for the next step yet |
| `approved` | The user has explicitly confirmed it |
| `implemented` | Used only for `features/`, `interfaces/` and `changes/`: already coded |

- Set `approved` only when the user confirms that very document; do not infer it from silence or from the user moving on to another request. For a patch edit, adding a row to the Services table, filling in the Feature column of the function list, the ADR column of the SAD or the conclusion of an Open Question, or regenerating the index, keep `status` unchanged.
- Changing the behavior of a part that is already `implemented` (SRS, BD, API, table): do not edit the document right away, because documents must match the running code. Write the change in `scope.md` of the change, and update the document only when closing the change. When editing a document to match the running code, edit it directly and keep `implemented`.
- Test cases of the part being changed are edited as soon as the user approves `scope.md`, citing `D-NN`, because testers must run them before release.
- The current state of the system is the `implemented` documents in `features/` and `interfaces/` and the `approved` documents in the remaining directories.
- SDD, RFC and ADR use `Proposed` (not decided yet, must not be used as a basis), `Accepted` (in effect), `Superseded` (replaced by another document), `Deprecated` (retired or rejected), and use `deciders`, `decided-at` instead of `reviewer`, `reviewed-at`.

## 5. Item IDs

Other documents refer to items by ID, so once an ID has been assigned, do not change its meaning and do not renumber it. If a rule or function still exists but its value or condition changes, edit it in place and keep the ID. An item that is dropped entirely keeps its row, marked `[REMOVED] reason`.

| ID | Defined only in |
|---|---|
| `SRD-FN-NNN` (function) | `system/srd/function-list.md` |
| `SRD-ACT-NNN` (actor) | `system/srd/actors-permissions.md` |
| `SRD-EXT-NNN` (external system) | `system/srd/external-systems.md` |
| `SRD-NFR-NNN` (non-functional requirement) | `system/srd/nfr.md` |
| `GBR-NNN` (business rule that applies to several features) | `system/srd/domain-model.md` |
| `SCR-NNN` (screen) | `system/common-spec/screenflow.md` |
| `MSG-NNN` (message used by two or more features) | `system/common-spec/messages.md` |
| `VAL-NNN` (validation rule or format used by two or more features) | `system/common-spec/validation-rules.md` |

The ID is in the first cell of the table row where it is defined. IDs in an SRS and BD (`BR-001`, `FR-01`...) are unique only within one feature, so other documents must cite them together with the `id`: `SRS-LEAVE-REQUEST#FR-03`. `OQ-NN` is also numbered separately in each document (each SRD, SAD, TDD, API or database set has one table, in the index file of the set); cite it from outside as `SRD#OQ-14`.

## 6. Script

`<plugin-dir>` is the directory of the `aidlc` plugin. Run from the project root:

```bash
python <plugin-dir>/shared/scripts/aidlc_docs.py index {docs_dir}
python <plugin-dir>/shared/scripts/aidlc_docs.py check {docs_dir}
```

- `index`: regenerates the "When to read" table from `read_when` between `<!-- index:start -->` and `<!-- index:end -->` in every `README.md`, `index.md` and `erd.md` that has these two markers, leaving out `Superseded` and `Deprecated` documents. Do not edit the part in between by hand. Run it after adding, removing or renaming a file or editing `read_when`.
- `check`: checks frontmatter, duplicate `id`, duplicate or undefined item IDs (including the `SRD#OQ-14` form), `traces` that do not exist, leftover placeholders, outdated indexes, `status` and replacement relations in `decisions/`, and `{docs_dir}/README.md` reaching 100 lines or more. If the exit code is not 0, fix the errors and run it again. For errors in files outside the current scope: tell the user, do not fix them on your own.

## 7. Reading context

1. `{docs_dir}/README.md`.
2. When working within a change: `changes/active/{change}/scope.md`.
3. `services/{service}/README.md` of each related service.
4. Other files, looked up through the "When to read" table in the index file of each set (e.g. `system/srd/README.md`): read them only when the current work matches `read_when` or when `traces` points to them.

When documents contradict each other or contradict the code: stop, present the evidence on both sides, and ask the user. Do not pick the winning side on your own. If the contradiction does not affect the current work, just tell the user and continue. Exception: a decision made later by the customer and recorded in Open Questions overrides the BRD and HLR, because those two documents must not be edited.

## 8. Project customization

- **Perspective** (`.aidlc/perspectives/{type}.md`, `{type}` as in the frontmatter): the team's view on how to write a type of document. Read it right before writing that type. Do not use it as a source of business requirements. In case of conflict, the order of priority is: the user's request, the mandatory rules of the skill, `approved` documents, and only then the perspective.
- **Template** (`.aidlc/templates/{path}`): if a file exists at the same path as a file in the skill's `templates/`, use it instead.

If the file does not exist, skip it without asking.

## 9. Actions that need confirmation

You may do the following without asking: read files, run the scripts in § 6, run the project's lint and tests. You must ask the user first for the following, unless the user's own request or the step the user has just approved already covers it:

- Editing an existing document file that is not in git (`git ls-files --error-unmatch {file}` reports an error), because the old version would be lost. For records in `changes/active/` and files just created in this session, there is no need to ask.
- Deleting files, deleting `approved` content, moving files.
- Installing packages.

## 10. Writing style

- If content already exists in another document, cite its ID or link to it; do not copy it.
- Write anything not yet confirmed as an assumption in Open Questions, not as a fact.
- Use measurements and specific names instead of "nhanh" / "fast", "tối ưu" / "optimal", "phù hợp" / "appropriate".
- Write the variable part of a sample sentence in square brackets (`Please enter [field name]`), because the script treats `{...}` as a leftover placeholder.
- One concept, one name, per `system/srd/glossary.md`. Keep common IT terms as they are.
- Follow the language of the existing documents in `{docs_dir}`; if there are none yet, follow the language the user is using. If a template is written in another language, translate its headings, column names and sample text too; keep the frontmatter, `status` values, ID codes, and all English headings and labels in the test case template unchanged, because scripts read these parts. When a skill mentions a section, or requires a fixed sentence to be written, in another language, use the section or sentence with the same meaning in the document's language.
- Remove sections, rows and files that do not apply (after removing a section, renumber the sections that follow); put `-` in cells that do not apply. For a cell that applies but has no information yet, write an `OQ-NN` code instead of leaving it empty, so that readers can tell "not known yet" from "forgot to fill in".
