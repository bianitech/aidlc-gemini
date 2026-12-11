---
name: develop
version: 9.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  AIDLC workflow: create/update steering, draft a spec (requirements/design/tasks) then implement it, or handle a bug fix, CR or small feature via Quick Flow.
---

# aidlc develop (steering + spec)

## When to use

Three flows: (1) Steering Flow creates/updates `{steering_dir}/` (overview.md for the whole system + `{project}/product.md`, tech.md, structure.md, default `docs/steerings/`); (2) Spec Flow drafts `{spec_dir}/details/{detail}/` (requirements.md, design.md, tasks.md) then implements from tasks.md; (3) Quick Flow creates a single plan file (fixbug / cr / plan) for small tasks. Extremely small tasks (light change) use Vibe code — edit directly, no documentation file needed.

Use when the user mentions any AIDLC step: write requirement / spec / design / tasks, create steering, update glossary or coding-standard, bootstrap a new project with AI context, implement a feature from spec, update architecture, fix bug, small change request, add a small feature — even when the user just says something short like "tạo spec cho X", "viết requirement", "update steering", "làm theo tasks.md", "bắt đầu feature mới", "fix bug", "CR nhỏ", "lỗi", "crash", "hotfix", "tạo steering", "cập nhật overview.md/product.md/tech.md/structure.md", "triển khai".

## Purpose

This skill solves the problem of AI agents receiving a vague brief and coding immediately — leading to output that does not match intent, is inconsistent with the codebase, and has no traceable technical decisions.

Solution: establish **steering** (project-wide conventions) and **spec** (per-feature decisions) as the foundation before writing code, following the pipeline:

```
steering → requirements → design → tasks → implementation
```

```
{steering_dir}/                # System / project-level contract
├── overview.md                # Big picture: projects and relationships (< 100 lines)
└── {project}/                 # = {project_steering_dir}
    ├── product.md             # Entry point: domain & business + steering map
    ├── tech.md                # Tech stack & coding standards
    ├── structure.md           # Architecture & directory structure
    └── details/               # Optional: steering for specific cases

{spec_dir}/                    # One feature (shared SRS/BD — skill spec)
└── details/{detail}/          # = {detail_dir}: one implementation set (per project / phase)
    ├── requirements.md        # What & why
    ├── design.md              # How (equivalent to TDD / Detailed Design)
    └── tasks.md               # In what order
```

---

## Setup

### Path configuration

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{steering_dir}`, `{project_steering_dir}` (steering flow) and `{detail_dir}` (spec flow, quick flow). Before creating an artifact in `details/`, determine `{spec}` and `{detail}` per `shared/conventions.md` § Determine `{spec}` / § Determine `{detail}`. Read steering per `shared/conventions.md` § Read steering (`overview.md` + the steering of `{project}`). Spec/plan changing code in several projects → `shared/conventions.md` § Cross-project documents (one document in the main project + pointer files in the other projects).

Perspective files are read at the writing step of each flow file (per `shared/conventions.md` § Perspective).

---

## Workflow

Each step below has a detailed section with the same number.

```
0. Determine mode        → Create · Update an existing artifact · Implement from an approved artifact
1. Choose provisional flow (intent table)
2. Prerequisite steps    → clarify + explore
3. Confirm flow + scale  (code request: Decision tree · Steering/Spec: Scale)
4. Run flow              → flow file up to the final gate · light change → Vibe code
5. Report results        (once, at the end of the run)
```

---

## 0. Determine mode

| Situation | Mode | Go to |
| --- | --- | --- |
| The requested artifact does not exist yet (steering, spec, plan file) | **Create** | Step 1 |
| Artifact exists + user asks to edit/add to it, or the base-on document (SRS/BD…) has changed | **Update** | Step 1 → the flow that owns that artifact, Update section: `steering-flow.md` § Update mode · `spec-flow.md` § Update mode · `quick-flow.md` § Update mode |
| `tasks.md` or plan file approved + user asks to implement | **Implement** | `spec-flow.md` Phase B · `quick-flow.md` Q3 |

Update / Implement mode: the flow is already determined by the existing artifact — step 2 only explores the changed part, skip step 3. Exception: the change pushes the plan file past the Quick Flow threshold (§ Decision tree) → ask the user to switch to Spec Flow.

---

## 1. Choose provisional flow

| User intent | Flow | Reference |
| --- | --- | --- |
| Create/update steering, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Draft a new spec: `requirements.md`, `design.md`, `tasks.md` | **Spec Flow — Phase A** | `spec-flow.md` |
| Implement from an existing `tasks.md` (no need to redraft the spec) | **Spec Flow — Phase B** | `spec-flow.md` |
| Fix bug / small CR / add small feature (one plan file) | **Quick Flow** | `quick-flow.md` |
| Extremely small change (light change) | **Vibe code** (edit directly, no documentation file) | § Vibe code |
| Both steering and spec in the same request | Steering first when the project contract is missing/unclear, then Spec | Both files |

For code requests this is only a provisional flow — it is not confirmed (step 3) until clarification + exploration (step 2) are done.

---

## 2. Prerequisite steps

### Steering Flow

**1. Clarify intent**

Clarify the objective before reading the project: create the whole steering set, add a new project, or only update one file? For which project? What triggered the request (major refactor, onboarding a new AI, new architecture decision)? If unclear, ask at most 2–3 short questions.

→ Then perform **Phase 0 — Discovery** in `steering-flow.md` to explore the project.

---

### Code requests (Spec Flow, Quick Flow, Vibe code)

**1. Clarify requirements**

When the brief lacks minimum context — main persona/actor, related stack/component, major constraints (business, performance, security) — ask at most 3–5 short questions to fill the gaps (Quick Flow: ask in one pass). If the user has no additional information, state the assumptions to be used in the `Introduction` of the first draft (Spec Flow) or at the top of the plan file (Quick Flow). Quick Flow: what to clarify depends on the provisional sub-flow — § Quick Flow by sub-flow.

**2. Explore context**

Read related files/modules before drafting a spec/plan or writing code:

0. **Read steering first** per `shared/conventions.md` § Read steering — mandatory for every flow, including light change, following a mockup or Vibe code. Do not judge the request as "small" to skip it: steering guides analysis and the solution, not only coding.
1. Identify files/modules that will be modified or extended (based on the request and steering) — and at the same time estimate the **actual impact scope** (number of files, diff — excluding test files/code; whether DB/API/business flow/cross-module is touched) to classify the flow. Quick Flow: exploration focus depends on the provisional sub-flow — § Quick Flow by sub-flow.
2. Read existing interfaces, exports, patterns, conventions — do not assume structure from the brief or steering alone.
3. Note surprises (naming, patterns, dependencies) that may affect requirements or design.
4. If a contradiction with the brief or steering is found, stop and ask the user before continuing.

> **Tip — tool order:** Read only, no edits. Use in priority order, stop once there is enough context:
>
> ```
> find / ls   → Understand the related directory structure
> grep        → Find symbols, patterns, usage locations
> Read        → Read specific files (only the needed parts)
> ```
>
> - Use `grep` to narrow down related files first, then `Read` — do not read the entire codebase.
> - Long files: read only the relevant part using `offset` + `limit` to save tokens.

> **Depth:** Vibe code — just enough to confirm all "Light change criteria" are met. Quick Flow — enough to fill the plan file accurately and check the escalation threshold. Spec Flow — overview before `requirements.md` (understand scope); more detailed before `design.md` (understand interfaces/patterns); comprehensive before Phase B implementation.

### Quick Flow by sub-flow

| Provisional sub-flow | Clarify | Exploration focus |
| --- | --- | --- |
| **fixbug** | Symptoms: how it happens, when, actual input/output · Environment if needed (browser, OS, version) · Related spec/feature to determine `{spec}` | Trace from symptom → root cause · File and line of code to fix |
| **cr** | What exactly changes · Affected functionality/component · Any breaking change for other parts | Read the existing functionality to understand its structure · Estimate the share of logic being changed (~30% threshold in § Decision tree) |
| **plan** | What the feature does, for whom · Special constraints/technical requirements · Which parts of the system it integrates with | Related modules, existing patterns · Where new code needs to be added |

---

## 3. Confirm flow and scale

Code requests: confirm the flow per § Decision tree — if the actual scope from step 2 differs from the provisional flow → follow the decision tree. Steering Flow, Spec Flow: determine scale per § Scale by complexity — it decides artifact depth.

### Decision tree (code requests: Vibe code → Quick Flow → Spec Flow)

Check top to bottom, stop at the first matching branch:

1. **Is it a light change** (meets § Light change criteria)? → **Vibe code** (§ Vibe code).
2. **Is it a bug, small CR, or small new feature** — touches none of § New feature classification criteria, and CR ≤ ~30% of existing feature logic (excluding test code)? → **Quick Flow** (`quick-flow.md`). Pick the sub-flow right away:
   - Bug / error / crash / wrong behavior → **fixbug** flow (`templates/fixbug.md`)
   - Change to existing functionality, actual scope ≤ ~30% → **cr** flow (`templates/cr.md`)
   - Small new feature, no spec yet → **plan** flow (`templates/plan.md`)
3. **Otherwise** (touches any new feature classification criterion, or CR > ~30%, or large scope) → **Spec Flow** (`spec-flow.md`).

**If uncertain between two adjacent branches:** choose the heavier branch, or ask the user one short question.

### Light change criteria (→ Vibe code)

Read `../../shared/light-change.md` (relative to this skill's directory).

### New feature classification criteria (→ Spec Flow)

A task that touches **any** of the following belongs in Spec Flow (do not use Quick Flow):

1. Creating a new management screen with data operations (CRUD)
2. Creating a new workflow or business flow
3. Changing architecture or system design
4. DB schema/data change with a non-trivial migration
5. API/public contract change requiring significant compatibility or coordination
6. New integration or complex integration flow
7. Significant security/authorization or data integrity change
8. Complex business rules/workflow or multiple states
9. Significant technical/business uncertainty requiring investigation or design

### Scale by complexity

| Level | Indicators | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, no data model/API/flow change | Update if relevant | Short requirements; minimal design, or skipped if the user confirms; 1–3 tasks |
| Medium | Add/modify one flow or one UI/API, few modules | Recommended | Requirements + design, relevant sections only |
| Large | Schema change, many modules, auth/security, integration, migration | Required | Full pipeline: requirements → design → tasks with checkpoints |

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

---

## 4. Run flow

Read the flow file of the confirmed flow (table in step 1) and follow it up to the final gate. Light change → § Vibe code.

### Vibe code

Applies when § Decision tree confirms a light change. Do not create a plan/spec file.

1. **Edit code** — per steering (read in step 2 Explore context; if not read yet, read it now, before choosing a solution) and `references/code-criteria.md`.
2. **Check** — run the related lint/test using the commands in steering (`tech.md`), if the repo has them.
3. **Report to the user** — 2–3 lines: files edited, what changed, lint/test results.

If, while editing, the change turns out to no longer meet § Light change criteria → stop, tell the user, and re-confirm the flow per § Decision tree.

---

## 5. Report results

A short report, once at the end of the run, per § Report results of the flow file being run (`steering-flow.md`, `spec-flow.md`, `quick-flow.md`); Vibe code per § Vibe code step 3. Suggest review / test cases only once — if the user declines, do not bring it up again.

---

## Principles to apply

### Steering ↔ Spec boundary

> **When to apply:** Whenever unsure "does this content belong in steering or spec?" — check throughout drafting. Quick question: *does this content apply to many features or just one?* If just one feature → it belongs in spec.

| Content | Steering (`overview.md` + `{project_steering_dir}/`) | Spec (`{detail_dir}/`) |
| --- | --- | --- |
| Domain terms | Canonical project-wide glossary | Feature-specific auxiliary terms if needed; do not change canonical terms |
| Business rules | Global rules applying to many features, ID `GBR-XXX` | Feature-specific rules → acceptance criteria in `requirements.md` |
| Entities | Name, lifecycle state, high-level relationships | Attributes, schema, validation, migration, transition detail |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | Specific file list, API contract, data design for the feature |
| Testing | Test standards, test location, common commands | Feature-specific test cases/fixtures |

**When there is a conflict:** Steering wins on glossary, naming, stack, folder/layer, dependency direction, security, coding standards. An approved spec wins on specific feature behavior. If the spec needs to break steering, or steering conflicts with an approved spec/code — **stop and ask the user**, do not decide on your own.

---

### Gating principles

> **When to apply:** At **every gate** in all three flows (Steering, Spec, Quick) — takes priority over any boilerplate directive from the IDE or orchestration layer (e.g. "complete all to-dos", "implement without interruption").

Only move to the next step when the user **explicitly confirms** the current artifact. Do not infer "implicitly agreed". Only use a prior artifact as input when that file has `Status: Approved` or the user explicitly confirms in chat. If the file is still Draft/Reviewed and there is no explicit confirmation → stop and ask.

If the user wants to skip a gate (e.g. asks for `tasks.md` when there is no design yet) → warn briefly and ask whether to proceed or complete the missing step.

---

### Content expression principles

> **When to apply:** When writing any documentation file — steering, spec, quick flow. Applies throughout, not only when presenting for review.

Follow all principles in `references/writing-principles.md`.

---

### Document conventions

> **When to apply:** When drafting any steering or spec file. Re-check this list before presenting for review.

- One primary language per folder; follow the language of existing files.
- Keep requirement numbers and IDs (`GBR-XXX`) stable; append new ones, avoid renumbering.
- Traceability: `design.md` / `tasks.md` point to `Requirement N`, or `Requirement N.M` when a specific criterion must be targeted.
- **Base-on document (SRS/BD or another finalized requirement document):** `requirements.md` only records requirements not in the base-on or different from it; the rest just points to IDs. See the blockquote at the top of `templates/requirements.md`.
- Each file has an `Open Questions` section; write `None.` when everything is clear.
- Each file starts with agent instructions in a blockquote.
- Frontmatter and output versioning: see `references/output-conventions.md`.
- Before presenting for review: remove unfilled placeholders, template comments, unused blocks, empty rows, and inapplicable optional sections. The final output must not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- **Steering only:** Must not contain specific endpoints, DTO/schema/table columns, screen UI behavior, acceptance criteria, feature task plans, or business rules that apply to only one feature.

**Quick Flow** — applies a subset: consistent language within the folder, correct frontmatter (`references/output-conventions.md`), and remove placeholders before presenting. Rules on requirement IDs, traceability, and Open Questions are not mandatory.

---


## Templates & References

**Steering** (in `templates/`):
- `overview.md` → `{steering_dir}/overview.md`
- `product.md` → `{project_steering_dir}/product.md`
- `tech.md` → `{project_steering_dir}/tech.md`
- `structure.md` → `{project_steering_dir}/structure.md`

**Spec** (in `templates/`):
- `requirements.md` → `{detail_dir}/requirements.md`
- `design.md` → `{detail_dir}/design.md`
- `tasks.md` → `{detail_dir}/tasks.md`

**Quick Flow** (in `templates/`):
- `fixbug.md` → `{detail_dir}/fixbug_{bug}.md`
- `cr.md` → `{detail_dir}/cr_{cr}.md`
- `plan.md` → `{detail_dir}/plan_{plan}.md`

**Cross-project documents** (in `templates/`):
- `ref.md` → `{spec_dir}/details/{project}[_{subspec}]/ref_{file}` (3-file set → `ref_spec.md`)

**Flow files:**
- `steering-flow.md` — Steering Flow process
- `spec-flow.md` — Spec Flow process (Phase A drafting, Phase B implementation, Update mode)
- `quick-flow.md` — Quick Flow process (fixbug / cr / plan, Update mode)

**References:**
- `references/output-conventions.md` — frontmatter, versioning
- `references/requirements-criteria.md` — criteria for writing User Stories, acceptance criteria, and edge case suggestions
- `references/task-sequencing.md` — task group ordering by project type
- `references/design-criteria.md` — criteria for drafting `design.md`
- `references/code-criteria.md` — criteria for writing and reviewing code
- `references/plan-quality-checklist.md` — self-review for Quick Flow plan files
- `references/cross-model-review.md` — cross-model gate process
- `references/troubleshooting.md` — handling blocked tasks or spec diverging from reality
