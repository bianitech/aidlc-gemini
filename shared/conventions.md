# AIDLC — Shared conventions (config, steering and spec structure, perspective)

Every skill in the `aidlc` plugin reads this file before starting work.

## Rules

1. Look for `aidlc.config.yml` at the project root.
2. File missing or key missing → use the default values in the table below. Do not create the config file yourself.
3. All paths are relative to the project root.
4. Each key is a variable of the same name (e.g. `specs_dir` → `{specs_dir}`), shared by every skill and flow file.

## Keys and default values

| Key / variable | Default | Meaning |
|----------------|---------|---------|
| `specs_dir` | `docs/specs` | Root containing all specs (see § Spec directory structure) |
| `steering_dir` | `docs/steerings` | Steering root: `overview.md` + per-project steering (see § Steering directory structure) |
| `template_dir` | `docs/templates` | Project templates: `testcase.xlsx` (Excel export), `testcase.md` (test case file structure) |
| `perspective_dir` | `docs/perspectives` | Project perspective files |
| `retro_dir` | `docs/retro` | Retro logs and `feedback.md` for the plugin owner (skill `retro`) |
| `review_impact_analysis` | `false` | Whether `aidlc:review` analyzes the impact scope of the code change. `true` → add the analysis step, the "Impact scope" table and the dev confirmation item to the report |

## Steering directory structure

One documentation set can serve several projects (web, mobile, API, admin…). Steering has two tiers:

```
{steering_dir}/
├── overview.md                  # whole system — under 100 lines
└── {project}/                   ← {project_steering_dir}
    ├── product.md               # entry point: domain & business + steering map (Section 0)
    ├── tech.md                  # stack & coding standards
    ├── structure.md             # architecture & directory structure
    └── details/                 # optional: steering for specific cases, one file per topic
```

- **`overview.md`** — the big picture, **under 100 lines**: what the system does, the list of projects (`{project}` directory name, role, one-line stack, code path), which project calls which, core terms and `GBR-XXX` shared by several projects. Details go down into `{project}/`.
- **`{project}/`** — steering specific to one project. Content that is true for only one project does not go into `overview.md`.
- A system with only one project still uses this structure (a single `{project}` directory).
- `GBR-XXX` IDs are unique across the whole `{steering_dir}`.

### Determine `{project}`

1. The user names the project → use it.
2. Working on a detail → the part of `{detail}` before the first `_`.
3. No detail (vibe code, review not tied to a spec…) → match the code files being worked on against the project code paths in `overview.md`.
4. Cannot determine → ask the user.

### Read steering

When a skill/flow says "read steering": read `{steering_dir}/overview.md` and `{project_steering_dir}/product.md` (entry point). The project's other steering files (`tech.md`, `structure.md`, `details/*.md`) are read only when the current work matches the "When to read" column in `product.md` Section 0 (Steering Map); when writing or changing code, always read `tech.md` and `structure.md`. Only read another project's steering when the current work touches that project (e.g. changing an API another project calls).

`{project}/` contradicts `overview.md` → `{project}/` wins for that project; tell the user so one of the two files gets fixed.

## Spec directory structure

```
{specs_dir}/
└── {spec}/                              ← {spec_dir}
    ├── SRS.md                           # shared by all teams (skill spec)
    ├── BD.md                            # shared by all teams (skill spec)
    ├── wireframes/
    ├── testcases/                       # skill testcase
    └── details/
        └── {project}[_{subspec}]/       ← {detail_dir}
            ├── requirements.md          # skill develop — spec flow
            ├── design.md                # equivalent to TDD / Detailed Design
            ├── tasks.md
            ├── plan_{plan}.md           # skill develop — quick flow plan
            ├── fixbug_{bug}.md          # skill develop — quick flow fixbug
            ├── cr_{cr}.md               # skill develop — quick flow cr
            ├── ref_{file}.md            # pointer file to a cross-project document in another detail
            └── reviews/
                └── {task}-YYMMDD-HHmm.md          # skill review
```

### Derived variables

| Variable | Value |
|----------|-------|
| `{project}` | Project name (kebab-case, no `_`, e.g. `web-admin`, `android-app`, `api`). Same as the directory name in `{steering_dir}/` |
| `{project_steering_dir}` | `{steering_dir}/{project}` |
| `{spec}` | Spec directory name (kebab-case, e.g. `article-management`) |
| `{spec_dir}` | `{specs_dir}/{spec}` |
| `{detail}` | Detail name: `{project}` or `{project}_{subspec}` (e.g. `web-admin`, `android-app`, `api_comment`) |
| `{detail_dir}` | `{spec_dir}/details/{detail}` |
| `{plan}` / `{cr}` / `{bug}` | Quick Flow file name (kebab-case, e.g. `export-csv`, `login-timeout`). **Unique across the whole `{spec_dir}`** (all details) so that referencing by file name is unambiguous across the spec (pointer files, test case requirement IDs, review report names) |

### Determine `{spec}`

Every artifact (including review, test case, fix bug, CR) is always tied to a spec:
1. The user names the spec → use it.
2. Not named → search `{specs_dir}/` for a spec that matches the request (by directory name, SRS/requirements, related code). Found → tell the user which spec was chosen.
3. No matching spec → create a new spec directory and tell the user its name.

### Determine `{detail}`

Applies only to artifacts inside `details/` (requirements, design, tasks, plan, fixbug, CR, review):
1. The current work belongs to a document that a pointer file `ref_*.md` points to → use the detail of the main document (per the `ref` field; several documents → pick the one matching the current work, unclear → ask the user), not the directory containing the pointer file — even if the user names that directory (§ Cross-project documents).
2. The user names the detail → use it.
3. Not named → list the directories in `{spec_dir}/details/`, skipping directories that contain only pointer files. Only one and it matches → use it; several → ask the user to choose.
4. No matching detail yet → propose a new name following `{project}[_{subspec}]` (project name taken from `overview.md`) and ask the user to confirm. Only add `_{subspec}` when that project is split into several detail sets.

### SRS/BD ↔ detail relationship

- SRS and BD are shared documents for all teams. A spec can have several details: split by project, or one project split into several sets for incremental delivery.
- SRS/BD exist → the detail's `requirements.md` extracts BR/FR from the SRS (keeping trace IDs) for that detail's scope. Project-specific technical requirements may be added; in that case, mark them clearly as requirements not yet in the SRS and remind the dev to ask the team to update the SRS.
- No SRS/BD (not every project has them) → create `requirements.md` directly in the detail.

### Cross-project documents

A document (a `requirements.md` / `design.md` / `tasks.md` set, plan, CR, fixbug) that changes code in several projects → still write **one** document, so it is reviewed once and the step order stays in one place:

1. **Main document** lives in the detail of the main project — the project containing most of the changes or owning the feature. Unclear → ask the user. If another project's part is large enough to be assigned/implemented separately (e.g. done by another person/team, or merged/released separately from the main project) → create a separate detail for that project as usual, without a pointer file. Not sure whether to split or merge → ask the user.
2. **Project label:** every step (plan, CR, fixbug) and every subtask (`tasks.md`) starts its name with `[{project}]`.
3. **Pointer file:** each other affected project has a pointer file in the same spec and same subspec as the main document, named `ref_` + the main document's file name (template `skills/develop/templates/ref.md`):
   - `{spec_dir}/details/{main-project}[_{subspec}]/{file}` → `{spec_dir}/details/{project}[_{subspec}]/ref_{file}`.
   - The 3-file set → a single `ref_spec.md` file.
   - E.g. `pwa/plan_export-csv.md` → `desktop/ref_plan_export-csv.md`; `pwa_subfeat01/design.md` → `desktop_subfeat01/ref_spec.md`.
   - Directory does not exist yet → create a directory containing only the pointer file.
   - The `ref` field is always a list: one pointer file is shared by every main document with the same file name (e.g. `desktop_subfeat01/ref_spec.md` points to both `pwa_subfeat01/design.md` and `api_subfeat01/design.md`).
   - Contains only frontmatter and links to the main document — do not copy content, not even the step list.
4. **Pointer list:** the main document declares `pointers` in its frontmatter — pointer file paths relative to `{spec_dir}/details/` (e.g. `desktop/ref_plan_export-csv.md`). The 3-file set declares it only in `design.md`.
5. **Sync:** each time the main document is created/updated, compare the affected projects (`[{project}]` labels, changed-files table) with `pointers`, then update `pointers` and tell the user which pointer files were created/edited/deleted:
   - Newly affected project without a pointer file → create the pointer file, with `ref` containing only this document.
   - Pointer file exists but `ref` does not include this document → add the path to `ref` and the link to the content.
   - Project no longer affected → remove this document from `ref` and the link; `ref` empty → delete the pointer file.
6. **Read steering:** read the steering of the main project and of every affected project (§ Read steering) — even when `pointers` does not exist yet (while drafting `requirements.md`); for each step that edits a project's code, read that project's `tech.md` and `structure.md`.
7. **Other skills** encountering `ref_*.md` → follow `ref` to the main document; do not treat the pointer file as an artifact. `ref` has several documents → pick the one matching the current work; unclear → ask the user. Review reports go in the main document's detail; no pointer file is needed.

## Perspective (project viewpoint)

### What it is for

A perspective is the project's own viewpoint on **how to produce** a type of artifact, written and accumulated over time by the team: where to focus, level of detail, terminology, naming conventions, common mistakes to avoid, what this project always/never does.

A perspective is **not** a source of requirements: do not add, remove or change business requirements based on a perspective.

### File per artifact

| Artifact | Skill / flow | Perspective file |
|----------|--------------|------------------|
| Review report | `review` | `{perspective_dir}/review.md` |
| Test case | `testcase` | `{perspective_dir}/testcase.md` |
| Steering (`overview.md`, `product.md`, `tech.md`, `structure.md`) | `develop` — steering flow | `{perspective_dir}/steering.md` |
| SRS | `spec` — SRS mode | `{perspective_dir}/SRS.md` |
| BD | `spec` — BD mode | `{perspective_dir}/BD.md` |
| `requirements.md` | `develop` — spec flow | `{perspective_dir}/spec/requirements.md` |
| `design.md` | `develop` — spec flow | `{perspective_dir}/spec/design.md` |
| `tasks.md` | `develop` — spec flow | `{perspective_dir}/spec/task.md` |
| Plan | `develop` — quick flow `plan` | `{perspective_dir}/spec/plan.md` |
| Change request | `develop` — quick flow `cr` | `{perspective_dir}/spec/cr.md` |
| Fix bug | `develop` — quick flow `fixbug` | `{perspective_dir}/spec/fixbug.md` |

### When to read

- Read **right before drafting** the artifact, after reading the input (requirement, spec, steering, code under review). Do not read it at the start of the session.
- Flows that create several artifacts (e.g. `requirements.md` → `design.md` → `tasks.md`): read the perspective file of **each** artifact right before that artifact.
- Updating an existing artifact: still read the perspective, but apply it only to the part being edited — do not rewrite other parts just to match the perspective.
- File does not exist → skip it, do not ask the user, do not create an empty file.
- A skill may create/edit a perspective when needed (e.g. `retro` writes lessons from retro logs). A new file starts with the heading `# Perspective — {artifact}`. After writing, tell the user the file and what was written.

### Priority order on conflict

1. The user's direct request in the current session.
2. The skill's mandatory rules: Red Flags, Gate, output format and structure, template.
3. The feature's source of truth: requirement, SRS/BD, approved spec, steering.
4. **Perspective.**
5. Default guidance and best practices in the skill's `references/`.

A perspective only overrides item 5. When ignoring a point in the perspective because it conflicts with items 1–3, briefly note the reason in the artifact's Open Questions / notes section.

### How to apply

- Adapt it to the feature at hand; do not copy the perspective verbatim into the artifact.
- Points in the perspective that are irrelevant to the current feature → skip.
- A perspective with a checklist section → use it as an additional checklist in the skill's self-review / quality gate step.

## Example `aidlc.config.yml`

Full sample file: `aidlc.config.yml` (in the same directory as this file). Only declare the keys you want to change:

```yaml
specs_dir: specs
steering_dir: docs/steerings
```
