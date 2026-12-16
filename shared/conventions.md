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
2. Working on a document inside a detail → the `projects` field in that document's frontmatter (several projects → read the steering of each project, § Cross-project documents). Document has no `projects` yet → step 3 or 4.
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
        └── {detail}/                    ← {detail_dir}
            ├── requirements.md          # skill develop — spec flow
            ├── design.md                # equivalent to TDD / Detailed Design
            ├── tasks.md
            ├── plan_{plan}.md           # skill develop — quick flow plan
            ├── fixbug_{bug}.md          # skill develop — quick flow fixbug
            ├── cr_{cr}.md               # skill develop — quick flow cr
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
| `{detail}` | Detail name, one implementation set (e.g. `web-admin`, `api_comment`). Only a directory name so a human can guess its purpose — the project is determined by the `projects` field in frontmatter. Naming rules: § Determine `{detail}` |
| `{detail_dir}` | `{spec_dir}/details/{detail}` |
| `{plan}` / `{cr}` / `{bug}` | Quick Flow file name (kebab-case, e.g. `export-csv`, `login-timeout`). **Unique across the whole `{spec_dir}`** (all details) so that referencing by file name is unambiguous across the spec (test case requirement IDs, review report names) |

### Determine `{spec}`

Every artifact (including review, test case, fix bug, CR) is always tied to a spec:
1. The user names the spec → use it.
2. Not named → search `{specs_dir}/` for a spec that matches the request (by directory name, SRS/requirements, related code). Found → tell the user which spec was chosen.
3. No matching spec → create a new spec directory and tell the user its name.

### Determine `{detail}`

Applies only to artifacts inside `details/` (requirements, design, tasks, plan, fixbug, CR, review):
1. The user names the detail → use it.
2. Not named → list the directories in `{spec_dir}/details/`. Only one and it matches → use it; several → ask the user to choose.
3. No matching detail yet → propose a new name per the table below and ask the user to confirm.

**Naming `{detail}`** (`{subspec}`: kebab-case, describes the part of the work, e.g. `comment`):

| Detail is for | Whole spec | Part of the spec |
|---|---|---|
| 1 project | `{project}` | `{project}_{subspec}` |
| A group of projects (not all) | `{group}` | `{group}_{subspec}` |
| All projects | `{spec}` | `{subspec}` |

- `{group}`: short name of the project group. Refer to a detail of another spec with the same `projects`; none yet → propose a name for the user to confirm.
- The name is only for humans browsing directories. The agent determines the project **only** from the `projects` field in frontmatter, never from the directory name.

### SRS/BD ↔ detail relationship

- SRS and BD are shared documents for all teams. A spec can have several details: split by project, or one project split into several sets for incremental delivery.
- SRS/BD exist → the detail's `requirements.md` extracts BR/FR from the SRS (keeping trace IDs) for that detail's scope. Project-specific technical requirements may be added; in that case, mark them clearly as requirements not yet in the SRS and remind the dev to ask the team to update the SRS.
- No SRS/BD (not every project has them) → create `requirements.md` directly in the detail.

### Cross-project documents

Every document in `details/` (`requirements.md`, `design.md`, `tasks.md`, plan, CR, fixbug) declares the projects it changes code in, in frontmatter right after `description`:

```yaml
projects: [pwa, desktop]
```

1. **`projects` is the single source** for the document's project scope; always a list, even one project is written `[pwa]`. Values match the steering directory names. The `requirements.md` / `design.md` / `tasks.md` set of the same detail declares the same value.
2. **One document for every affected project** — reviewed once, step order in one place. Put the document in the detail per § Determine `{detail}`. If another project's part is large enough to be assigned/implemented separately (another person/team, or merged/released separately) → create a separate detail for that project. Not sure whether to split or merge → ask the user.
3. **Project label:** a document touching several projects starts every step (plan, CR, fixbug) and every subtask (`tasks.md`) with `[{project}]`.
4. **Update:** each time a document is created/edited, compare the affected projects (`[{project}]` labels, changed-files table) with `projects` and fix it to match.
5. **Read steering:** read the steering of every project in `projects` (§ Read steering) — even while drafting `requirements.md` when `projects` is still tentative; for each step that edits a project's code, read that project's `tech.md` and `structure.md`.
6. **Find by project:** which documents touch project X → grep `projects:` containing X in `{spec_dir}/details/*/*.md`.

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

## Actions requiring confirmation

Reading files, running check/export scripts, running the project's lint/test are done on your own. The actions below are hard to undo or affect things outside the document being drafted, so stop and ask the user first:

- **Installing packages** (`pip install`, `npm install`…): a script reports a missing package → report the package name and the install command, wait for the user to agree. The user does not agree → stop the step that needs that script, report back.
- **Editing or overwriting an existing document file in place** (SRS/BD, steering, spec set, plan file, test case): before the first write in the run, check the file is tracked by git (`git ls-files --error-unmatch {file}`). Not tracked by git → ask the user before editing, suggest committing first, because an in-place edit loses the old version. Do not create a backup file next to the original (easily misread as the current version).
- **Deleting files or approved content** — list what will be deleted, delete only the parts the user confirms.

## Example `aidlc.config.yml`

Full sample file: `aidlc.config.yml` (in the same directory as this file). Only declare the keys you want to change:

```yaml
specs_dir: specs
steering_dir: docs/steerings
```
