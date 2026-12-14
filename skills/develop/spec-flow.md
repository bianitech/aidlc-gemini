# Spec Flow (drafting → implementation)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — see `shared/conventions.md` § Spec directory structure.

## Scope

Each implementation set (detail) of a spec lives in:

```
{spec_dir}/details/{detail}/      ← {detail_dir}
├── requirements.md
├── design.md
└── tasks.md
```

**Repo language:** If `{specs_dir}/` already has specs, follow the **language**, **headings**, **numbering**, and **traceability** of sibling directories. Do not assume a stack — adjust depth to each piece of work.

### Spec and detail names

- `{spec}`: lowercase, hyphenated (`user-auth`, `article-management`), matching the names in the existing `{specs_dir}/`.
- How to determine and name `{spec}` / `{detail}`: `shared/conventions.md` § Determine `{spec}` / § Determine `{detail}`.
- Every file declares `projects` in its frontmatter; a spec touching several projects is still one 3-file set, `tasks.md` labels each subtask with `[{project}]` — `shared/conventions.md` § Cross-project documents.

---

## Phase A — Drafting (strict gating)

> Each step below stops at a gate per SKILL.md § Gating principles.

| Step | Agent action | User action |
|------|--------------|-------------|
| 1 | From the high-level request, create or update `requirements.md`. | Review; answer open questions. **Confirm before design.** |
| 2 | From the confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before tasks.** |
| 3 | From the confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready to implement.** |

> **Quality gate (after each step):** Run self-review per `references/cross-model-review.md`, passing `references/spec-quality-checklist.md` as the checklist. Mandatory for large complexity; recommended for medium for `requirements.md` and `design.md`. Note resolved issues before presenting to the user.

**After the `tasks.md` gate:** ask the user whether to start implementation. Yes → Phase B in the same run. Not yet → § Report results.

---

### requirements.md — *what* and *why*

**Purpose:** Actionable intent — clear enough to derive tests and trace implementation.

**Perspective:** Right before drafting, read `{perspective_dir}/spec/requirements.md` (if present) — apply per `shared/conventions.md` § Perspective.

**Viewpoint and readers:** Written from the viewpoint of the project's BA, describing observable behavior. Primary readers: the dev / AI implementing (secondary: QA) — used to know exactly what to build and the acceptance criteria. They have read steering and do not know the feature's requirements.

**Template:** `templates/requirements.md` — the single source of truth for section structure, field order, and per-section instructions.

**Input:** The high-level request from the user, or — when available — a **base-on document**: an approved `{spec_dir}/SRS.md` / `{spec_dir}/BD.md` (skill `aidlc:spec`), or another finalized requirement document (criteria in the blockquote at the top of `templates/requirements.md`). No base-on → draft in full from the user's request.

**With base-on → `requirements.md` as a delta:** only record requirements not in the base-on (`Added`) or different from it (`Differs {ID}`). Base-on parts belonging to this detail that stay unchanged are only listed by ID in the scope slice (Section 1) — not rewritten. The base-on is shared by every detail, so `Differs` points are usually project-specific; a `Differs` point that may apply to the whole spec → record it in Open Questions so the dev can ask the team to update the base-on.

**Document scope:** WHAT and WHY only. No schemas, endpoint contracts, component trees, algorithms — those belong in `design.md`.

**Quality standards:** Every acceptance criterion is testable without guessing (states the condition, component, observable outcome); including field-level validation unless already fully specified in the base-on. Components are named per the Glossary; terminology follows `product.md`; no duplicated information across sections. User Stories and acceptance criteria are written per `references/requirements-criteria.md`.

**Traceability:** `design.md` / `tasks.md` point to `Requirement N`, `Requirement N.M` when a specific acceptance criterion must be targeted, or a base-on ID in the scope slice.

---

### design.md — *how*

**Purpose:** A blueprint traceable to approved requirements and steering.

**Perspective:** Right before drafting, read `{perspective_dir}/spec/design.md` (if present) — apply per `shared/conventions.md` § Perspective.

**Viewpoint and readers:** Written from the viewpoint of a senior dev of the project. Primary readers: the dev / AI implementing (secondary: the tech lead reviewing) — used to implement to the design and approve the technical direction. They have read steering and `requirements.md` and know the codebase.

**Template:** `templates/design.md` — the single source of truth for section structure and per-section instructions.

**Input:** Approved `requirements.md` + the base-on parts in the scope slice (if any) + steering files. For the detailed reading order, see the blockquote at the top of `templates/design.md`.

**Quality standards:** Apply `references/design-criteria.md` while drafting — every technical decision traces to a requirement, interface contracts are explicit, and the error/security/logging strategy is clearly defined before moving to code.

---

### tasks.md — *in what order*

**Purpose:** An ordered work checklist tied to requirements/design.

**Perspective:** Right before drafting, read `{perspective_dir}/spec/task.md` (if present) — apply per `shared/conventions.md` § Perspective.

**Viewpoint and readers:** Written from the viewpoint of a tech lead assigning work. Primary readers: the AI agent / dev executing — used to do each task in order and know when it is done. They have no context from the drafting session; only steering, `requirements.md`, `design.md`.

**Template:** `templates/tasks.md` — the single source of truth for section structure and per-section instructions. See `references/task-sequencing.md` to choose the task group ordering that fits the project type.

**Input:** Approved `requirements.md` + approved `design.md`. Scale Small with design skipped (user confirmed) → only an approved `requirements.md` is needed; record in the Meta of `tasks.md`: `Design: skipped — user confirmed (Scale Small)`.

**Quality standards:** Clear prerequisites; leaf tasks small enough; verification commands when the repo has standard commands. Each task traces back to the corresponding requirement or design section.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to **execute** the checklist, not to draft a spec.

### B1. Establish context

1. Identify the workspace root.
2. Open `{detail_dir}/`; determine `{spec}` / `{detail}` per `shared/conventions.md` if missing.
3. Read steering per `shared/conventions.md` § Read steering (`overview.md` + the `product.md` of the projects in `projects`, then the files the Steering Map points to when they match — when writing code always read `tech.md` and `structure.md`) **before** writing code. Steering is the authoritative source for stack, layout, and conventions.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before modifying code.

### B2. Read the spec (in order)

1. `requirements.md` — intent, criteria, glossary. With base-on → also read the base-on parts in the scope slice; a `Differs` requirement wins over the base-on.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — the **source of truth** for order and checkboxes.

### B3. Execute

> **Before writing code:** read `references/code-criteria.md` and code to those criteria from the start (conventions, within spec scope, no hardcoding, logging/security per design) — do not code freely and then fix things in B4.

- Follow `tasks.md` from top to bottom; reorder only when a dependency requires it — state the reason.
- Minimal, in-scope changes; follow `_Requirements:_` / `_Design:_` on the task when present.
- Mark `- [x]` when each leaf task is complete.
- At checkpoints, run verification (from the task content or steering). Stop and ask when a task requires it or requirements are unclear.
- When a task is blocked or the spec diverges from reality during implementation, see `references/troubleshooting.md`.

### B4. Quality Gate (final check)

> The code has followed `code-criteria.md` since B3; this is a final pass to catch mistakes that slipped through along the way, run before reporting completion to the user.

1. Quickly review the code just implemented against `references/code-criteria.md`. If a criterion does not apply, note it briefly and skip it.
2. Any criterion that does not pass: fix the code, then re-verify that criterion — no need to rerun the whole list.

### B5. Wrap up

- After substantive edits, run the usual lint/test per steering; fix errors caused by this change.
- Do not expand scope beyond the spec unless the user asks.
- **Move status:** every task in `tasks.md` is `[x]` and lint/test pass → set `status: implemented` in the frontmatter of `requirements.md`, `design.md` and `tasks.md` (do not bump `version`). Tasks still open or lint/test not passing → leave `status` unchanged.
- → § Report results.

---

## Update mode — editing an existing spec

Use when `requirements.md` / `design.md` / `tasks.md` already exist and the user asks to edit or add to them, or the base-on document has changed. Edit in place, do not regenerate the whole file — `design.md`, `tasks.md` and test cases point to existing `Requirement N` numbers, and renumbering would break traceability.

1. **Read the current spec set** — all three files, the `status` of each file, the tasks already `[x]` in `tasks.md`.
2. **Identify the changes** — find the earliest file touched, in the order `requirements.md` → `design.md` → `tasks.md`. Classify each point: edit an existing item · add new · remove. Unclear points → ask in one pass, or record in Open Questions.
3. **Edit the earliest file touched** — perspective and quality standards as in Phase A for that file.
   - Keep `Requirement N` / `N.M`, `GBR-XXX` numbers unchanged; new items continue the numbering; removed items keep their number, marked `[REMOVED] — {reason}`, without renumbering the items after them.
   - Bump `version` per `references/output-conventions.md` §2; set `status` back to `draft`.
4. **Propagate to later files** — any part of `design.md` / `tasks.md` that points to a changed item → edit that part; that file also gets a version bump and goes back to `draft`. Affected tasks already `[x]` → untick them and add the note `Needs redo — {change}`. Later files not touched → leave unchanged. A change that makes the spec touch more/fewer projects → update `projects` in the existing files of the spec set and the `[{project}]` labels to match; a file whose only change is `projects` (no content edit) does not need its `status` moved back to `draft` (only content edits move it to `draft` for re-review).
5. **Gate** — present each edited file in turn (only the changed parts), stopping at the gate as in Phase A; run the Phase A quality gate on the edited parts.
6. **In the middle of Phase B** (code half done) and the user changes the requirements → stop coding, run this mode, pass the gate, then resume Phase B from the first unticked task.

Finish with § Report results.

---

## Report results

A short report, once at the end of the run — after the run's final gate (Phase A, Update mode) or after Phase B — B5:

1. Files created/edited with their `status`. Update mode: new version, later files moved back to `draft`, tasks unticked.
2. Phase B: tasks done / remaining, lint/test results, deviations from the spec (if any).
3. Open Questions still open.
4. Suggested next steps, listing only steps not yet done:
   - Phase A done → implement (Phase B).
   - Phase B done → review with `aidlc:review` (if available in the project) in a **new session** — coding and reviewing in the same session makes it hard to catch errors objectively; generate or update test cases with `aidlc:testcase`.
