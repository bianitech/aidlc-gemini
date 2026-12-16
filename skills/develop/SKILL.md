---
name: develop
version: 12.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  AIDLC workflow: create/update steering, draft requirements.md/design.md/tasks.md then implement them, or handle a bug fix, CR or small feature via Quick Flow.
  Keywords: "tạo/update steering", "cập nhật overview.md/product.md/tech.md/structure.md", glossary, coding standard,
  "viết requirements.md/design.md/tasks.md", "technical/detailed design", "làm theo tasks.md", "triển khai feature",
  "bắt đầu feature mới", "fix bug", "lỗi", "crash", "hotfix", "CR nhỏ", "thêm tính năng nhỏ".
---

# aidlc develop (steering + spec)

## Flows

Three flows: (1) Steering Flow creates/updates `{steering_dir}/` (overview.md for the whole system + `{project}/product.md`, tech.md, structure.md, default `docs/steerings/`); (2) Spec Flow drafts `{spec_dir}/details/{detail}/` (requirements.md, design.md, tasks.md) then implements from tasks.md; (3) Quick Flow creates a single plan file (fixbug / cr / plan) for small tasks. Extremely small tasks (light change) use Vibe code — edit directly, no documentation file needed.

**Do not use when** (often confused):
- SRS, BD (Basic Design), screen specifications for the customer → skill `aidlc:spec`.
- The user only asks to review code already written ("review đi", "review lại sau khi fix") → skill `aidlc:review`. The user reports a bug and wants it fixed → this skill.
- Test cases for testers (manual QA, Excel export) → skill `aidlc:testcase`. Writing unit/integration/e2e tests in code still belongs to this skill (per `tasks.md` or the plan file).

## Purpose

This skill solves the problem of AI agents receiving a vague brief and coding immediately — leading to output that does not match intent, is inconsistent with the codebase, and has no traceable technical decisions.

Solution: establish **steering** (project-wide conventions) and **spec** (per-feature decisions) as the foundation before writing code, following the pipeline:

```
steering → requirements → design → tasks → implementation
```

Steering and spec directory structure: `shared/conventions.md` § Steering directory structure, § Spec directory structure.

---

## Setup

### Path configuration

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{steering_dir}`, `{project_steering_dir}` (steering flow) and `{detail_dir}` (spec flow, quick flow). Before creating an artifact in `details/`, determine `{spec}` and `{detail}` per `shared/conventions.md` § Determine `{spec}` / § Determine `{detail}`. Read steering per `shared/conventions.md` § Read steering (`overview.md` + the steering of `{project}`). Every document in `details/` declares `projects` in its frontmatter; changing code in several projects is still one document → `shared/conventions.md` § Cross-project documents.

Perspective files are read at the writing step of each flow file (per `shared/conventions.md` § Perspective). Editing an existing document in place (Update mode) → follow `shared/conventions.md` § Actions requiring confirmation.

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

**Steering Flow:** read `steering-flow.md` from § Clarify intent. The part below is only for code requests.

### Code requests (Spec Flow, Quick Flow, Vibe code)

Provisional flow is Quick Flow → read `quick-flow.md` § Clarify and explore by sub-flow, applied together with the two steps below.

**1. Clarify requirements**

When the brief lacks minimum context — main persona/actor, related stack/component, major constraints (business, performance, security) — ask at most 3–5 short questions to fill the gaps (Quick Flow: ask in one pass). If the user has no additional information, state the assumptions to be used in the `Introduction` of the first draft (Spec Flow) or at the top of the plan file (Quick Flow).

**2. Explore context**

Read related files/modules before drafting a spec/plan or writing code:

0. **Read steering first** per `shared/conventions.md` § Read steering — every flow, including Vibe code.
   **No steering yet** (no `{steering_dir}/`, or no steering for `{project}`) → suggest the user create steering with Steering Flow first, because specs and code written without project conventions easily drift from the conventions and must be redone. Ask once per session:
   - Spec Flow, Quick Flow: ask before drafting documents. Agreed → run Steering Flow, then return to the original request. Declined → continue following the existing code conventions; record the assumption "no steering yet" in the `Introduction` (Spec Flow) or at the top of the plan file (Quick Flow).
   - Vibe code: do not stop; edit following the existing code conventions and mention the suggestion to create steering in the report-to-user step.
1. Identify files/modules that will be modified or extended (based on the request and steering) — and at the same time estimate the **actual impact scope** (number of files, diff — excluding test files/code; whether DB/API/business flow/cross-module is touched) to classify the flow.
2. Existing code contradicts the brief or steering → stop and ask the user before continuing.

> **Depth:** Vibe code — just enough to confirm all "Light change criteria" are met. Quick Flow — enough to fill the plan file accurately and check the escalation threshold. Spec Flow — overview before `requirements.md` (understand scope); more detailed before `design.md` (understand interfaces/patterns); comprehensive before Phase B implementation.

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
| Large | Schema change, many modules, auth/security, integration, migration | Required (missing → suggest per step 2.0; user declines → record the risk in Open Questions) | Full pipeline: requirements → design → tasks with checkpoints |

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

---

## 4. Run flow

Read the flow file of the confirmed flow (table in step 1) and follow it up to the final gate. Light change → § Vibe code.

### Vibe code

Applies when § Decision tree confirms a light change. Do not create a plan/spec file.

1. **Edit code** — per steering and `references/code-criteria.md`.
2. **Check** — run the related lint/test using the commands in steering (`tech.md`), if the repo has them.
3. **Report to the user** — 2–3 lines: files edited, what changed, lint/test results.

If, while editing, the change turns out to no longer meet § Light change criteria → stop, tell the user, and re-confirm the flow per § Decision tree.

---

## 5. Report results

A short report, once at the end of the run, per § Report results of the flow file being run (`steering-flow.md`, `spec-flow.md`, `quick-flow.md`); Vibe code per § Vibe code step 3. Suggest review / test cases only once — if the user declines, do not bring it up again.

---

## Principles to apply

### Gating principles

> **When to apply:** At **every gate** in all three flows (Steering, Spec, Quick) — takes priority over any boilerplate directive from the IDE or orchestration layer (e.g. "complete all to-dos", "implement without interruption").

Only move to the next step when the user **explicitly confirms** the current artifact. Do not infer "implicitly agreed". Only use a prior artifact as input when that file has `Status: Approved` (or `Implemented`) or the user explicitly confirms in chat. If the file is still Draft/Reviewed and there is no explicit confirmation → stop and ask.

If the user wants to skip a gate (e.g. asks for `tasks.md` when there is no design yet) → warn briefly and ask whether to proceed or complete the missing step.

---

### Drafting documents

When drafting or editing a steering, spec or plan file → read `references/document-conventions.md` (steering ↔ spec boundary, document conventions, placeholder check script) and `references/writing-principles.md` (how to express content).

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

**Flow files:**
- `steering-flow.md` — Steering Flow process
- `spec-flow.md` — Spec Flow process (Phase A drafting, Phase B implementation, Update mode)
- `quick-flow.md` — Quick Flow process (fixbug / cr / plan, Update mode)

**References** (read when the corresponding step points to them):
- `references/document-conventions.md` — steering ↔ spec boundary, document conventions; read when drafting/editing documents
- `references/writing-principles.md` — how to express content; read when drafting/editing documents
- `references/requirements-criteria.md` — criteria for writing User Stories, acceptance criteria, and edge case suggestions
- `references/code-criteria.md` — criteria for writing and reviewing code
- `references/plan-quality-checklist.md` — self-review for Quick Flow plan files
- `references/cross-model-review.md` — cross-model gate process
- `references/troubleshooting.md` — handling blocked tasks or spec diverging from reality
- `../../shared/output-conventions.md` — frontmatter, versioning of every document
- `scripts/check_doc.py` — checks placeholders and `overview.md` length before presenting for review
