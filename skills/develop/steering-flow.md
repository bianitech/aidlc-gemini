# Steering Flow (bootstrap → maintenance)

> **Paths:** `{steering_dir}`, `{project_steering_dir}`, `{spec_dir}`, `{detail_dir}` — see `shared/conventions.md` § Steering directory structure, § Spec directory structure.

## Scope

Steering files capture cross-feature knowledge that guides AI behavior. The two-tier structure (`overview.md` + `{project}/`) and how the agent reads steering: `shared/conventions.md` § Steering directory structure, § Read steering.

**The entry point is `product.md`:** `tech.md`, `structure.md` and `details/` are parts split out from `product.md`. The Steering Map (`product.md` Section 0) must list every steering file of the project.

**Content scope:** True for every project (or describes relationships between projects) → `overview.md`. True for only one project → `{project}/`. Do not copy the same content into several `{project}/` — if several projects share it, lift it to `overview.md` as a single line.

**Repo dialect:** If `{steering_dir}/` already has files, mimic the **language**, **section depth**, **naming**, and **structure** of the existing files. Adapt to the actual complexity of the project; **do not** rigidly impose the template.

**Choose a phase** (after Phase 0 — Discovery):

| Situation | Phase |
|-----------|-------|
| `{steering_dir}/` has no files yet, or the user asks to recreate the whole set | **Phase A** — `overview.md` then each project, with gates |
| Adding a new project to a system that already has `overview.md` | **Phase A** for `{project}/` + **Update mode** for `overview.md` (project list, relationships) |
| Steering exists and needs updating (terms, rules, commands, architecture) | **Update mode** — edit only the relevant sections |
| Steering exists but a file is missing (`overview.md` or one of the project's three files) | **Phase A** for the missing file, Update mode for the files that must be reconciled with it |
| Old flat steering (`product.md`, `tech.md`, `structure.md` directly in `{steering_dir}/` or `docs/steering/`) | Ask the user for the project name → move the 3 files into `{project}/`, then Phase A for `overview.md`. Only move files after the user confirms |

End every phase with § Report results.

---

## Generalization — the most important criterion

Steering describes **rules**, not the **current state of each case**. Test: implementing a new feature by following the steering leaves the steering **still correct without additions**. If a new feature forces a steering edit to find its place → the steering is not generalized; rewrite it at the rule level.

- **Write in patterns, do not enumerate:** describe component types (feature module, shared, core, layer…), roles, naming rules, dependency direction. Do not list each existing feature, module, screen, file. Use placeholders (`[feature]/`, `[domain]/`); real names are only used as illustrative examples of a rule.
- **Source code structure seen as a whole, long term:** must answer "where does a new feature / module / component type go, and what may it depend on" — including types not yet present in the current code. Do not describe the structure based on the existing cases.
- **Derive rules from code, do not copy code:** read many cases to extract what they have in common. A case that deviates from the rule must not be promoted into a rule: intentional exception → § Detailed steering; suspected technical debt → Open Questions.
- **Code without a clear or consistent pattern:** propose a rule oriented toward extension, record the assumption in Open Questions for the user to settle.

Example in `structure.md`:

```markdown
❌ Wrong — lists the current state, adding an `invoice` feature means editing steering:
- `src/features/order/` — orders: `OrderList`, `OrderDetail`, `orderApi.ts`
- `src/features/payment/` — payments: `PaymentForm`, `paymentApi.ts`

✅ Right — a rule, a new feature knows where it goes on its own:
- `src/features/[feature]/` — one directory per business feature, containing `components/`, `api.ts`, `types.ts`.
  Features do not import each other; shared parts move up to `src/shared/`. Example: `src/features/order/`.
```

### Detailed steering — `{project_steering_dir}/details/`

Specific cases that are nonetheless important guidance (without them the AI gets it wrong) — e.g. a module's special mechanism, integration with an external system, an intentional exception to a rule — are split into separate files in `details/`, not put into the main files.

- One file per topic, kebab-case name by topic (e.g. `payment-gateway.md`). Frontmatter as in the main steering files; `description` states clearly when it needs to be read.
- Catalogs that grow with the number of features (entities, flows, code samples…) or operational details (deployment) also belong in `details/`, not in the main files. Ready-made templates in `templates/details/`: `entity-map.md`, `core-flows.md`, `code-examples.md`, `deployment.md` — only create a file when the project has the corresponding content.
- Each file is listed in `product.md` Section 0 (file + content + when to read); main files only point to it, do not copy its content.
- `details/` content does not contradict the rules in the main files; exceptions are explicitly marked as exceptions, with the reason.
- Do not use `details/` for a single feature's details (endpoints, DTOs, file lists, task order) — those belong in the spec.

---

## Clarify intent

Clarify the objective before reading the project: create the whole steering set, add a new project, or only update one file? For which project? What triggered the request (major refactor, onboarding a new AI, new architecture decision)? If unclear, ask at most 2–3 short questions. Then move on to Phase 0.

---

## Phase 0 — Discovery

Before creating or updating steering, identify the **workspace root** (root of the current repo) and the **project** being worked on:

- Project list: take it from `overview.md` if it exists; otherwise infer it from the workspace layout (each app/service with its own package/config is a project), then ask the user to confirm the name (kebab-case, no `_`) and code path of each project. Code outside the workspace → ask for the path; cannot read it → record in Open Questions.
- `{project}` to draft/update: per `shared/conventions.md` § Determine `{project}`. Changes only to `overview.md` need no `{project}`.

Then read at minimum, **within the code path of the project** being worked on (drafting `overview.md` → skim each project):

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- High-level directory structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `{steering_dir}/overview.md`, `{project_steering_dir}/*.md` and `{project_steering_dir}/details/*.md`, if any
- Specs in `{specs_dir}/` when terminology or approved flows need cross-checking

If existing steering contradicts the current code or documentation, **do not pick a winner on your own**. Record the mismatch, state the evidence briefly, then ask the user, or update steering once the user has confirmed the correct direction.

---

## Phase A — Drafting (with gating)

> Each step below stops at a gate per SKILL.md § Gating principles.

**One-shot draft exception:** If the user explicitly asks to create all three files in one pass or accepts "draft first, review later", `product.md`, `tech.md`, and `structure.md` may be created at once. In that case, assumptions must be marked in `Open Questions` and the steering set is not considered approved until the user confirms.

**Perspective:** Before step 0, read `{perspective_dir}/steering.md` (if present) and apply it to every steering file per `shared/conventions.md` § Perspective.

**Viewpoint and readers:**
- Written from the viewpoint of: a tech lead / architect describing the current state (`overview.md`, `tech.md`, `structure.md`); a BA / PO describing the business (`product.md`).
- Primary readers: devs. Secondary: AI agents, tech leads of other projects, QA.
- Used to: understand the system, the business and the conventions to code to the project's standards.
- Already know: a dev new to the project — knows the stack; does not know the project's domain, architecture and conventions.
- Each convention carries a short reason. Rules must be specific and checkable, because AI agents apply them too.

| Step | Agent action | User action |
|------|--------------|-------------|
| 0 | Create/update `{steering_dir}/overview.md` (skip if it exists and needs no change). | Review the project list and relationships. **Confirm before moving to the projects.** |
| 1 | Create/update `{project_steering_dir}/product.md`. | Review, answer open questions. **Confirm before moving to tech.md.** |
| 2 | Create/update `{project_steering_dir}/tech.md` from the confirmed `product.md`. | Review, answer open questions. **Confirm before moving to structure.md.** |
| 3 | Create/update `{project_steering_dir}/structure.md` from the confirmed `tech.md`. | Review. **Confirm when ready.** |

Several projects → repeat steps 1–3 for each project, in the order listed in `overview.md` unless the user specifies otherwise.

A step that has cases to split out per § Detailed steering → create the `details/` file in the same step, present it together with the main file, and add a row to `product.md` Section 0.

> **Quality gate (after each step):** Run self-review per `references/cross-model-review.md`, passing `references/steering-quality-checklist.md` as the checklist. Mandatory for large complexity, recommended for medium. Note resolved issues before presenting to the user.

---

### overview.md — *the big picture*

**Purpose:** Tell the AI which projects the system has, what each does, where it lives, and how they talk to each other — enough to pick the right `{project}/` to read next.

**Template:** `templates/overview.md`.

**Quality standards:** **Under 100 lines** including frontmatter (checked with `scripts/check_doc.py`) — if over, move details down into `{project}/`; do not trim the project list. Only content true for several projects or describing relationships between them: no detailed stack, directory tree, coding standards or entity map of a single project.

---

### product.md — *what* and *why*

**Purpose:** The project's steering entry point (Section 0 — Steering Map) and business domain, actors, and the unified language the AI must use within the project. Steering at the project level — does not go into the details of individual features. Terms and `GBR-XXX` already in `overview.md` are referenced, not redefined.

**Template:** `templates/product.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** The steering map lists every other steering file of the project; the glossary is the single standard, containing only core terms; entity map and core flows (if any) live in `details/`; global rules (`GBR-XXX`) apply across many features — do not record rules that apply to only one feature.

---

### tech.md — *how to code*

**Purpose:** Stack, coding standards, forbidden patterns, security rules — constraints for all code.

**Template:** `templates/tech.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** Only record **project-specific** conventions — taken from code, config, lint rules, or team decisions; do not copy generic best practices the AI already knows (clean code, OWASP, async/await…). Examples must be generic patterns, not a feature's design. Forbidden patterns must be specific — not abstract principles.

---

### structure.md — *where*

**Purpose:** Architecture, directory structure, module responsibilities, import rules, and dependency direction.

**Template:** `templates/structure.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** Meet § Generalization — this is the file most prone to sliding into detail. Describe the structure with module types / layers / placeholders and file placement rules, do not list existing modules or features; only list core infrastructure files. Feature scaffolding is a placement pattern, not an implementation plan; `tasks.md` is the source of truth for specific work.

---

## Update mode — editing existing steering

Use when steering already exists and needs updating due to a refactor, a new feature, or a team decision. Edit in place, do not regenerate the whole file — steering is loaded as project rules in every later session, and specs point to existing terms / `GBR-XXX`.

1. **Read the current state** — `overview.md` and all three files of the relevant `{project}`, the `version` and `status` of each file. Decide whether each change belongs to `overview.md` or `{project}/` per § Scope.
2. **Identify the changes** — **small** scope (add a term/rule/command) or **large** (new architecture/major restructuring). Classify each point: edit an existing item · add new · remove. Unclear points → ask in one pass, or record in Open Questions.
   - Steering needs an edit because of a new feature → revisit § Generalization: prefer raising the rule so it covers that feature, do not add the case to the main files. Important case that needs its own record → § Detailed steering.
   - Add/remove/rename a `details/` file → update `product.md` Section 0 in the same pass.
3. **Edit in place** — only the relevant sections, preserving the existing dialect. Ask before deleting steering content.
   - Keep `GBR-XXX` numbers unchanged; new items continue the numbering; removed items keep their number, marked `[REMOVED] — {reason}`, without renumbering the items after them.
   - Bump `version` per `shared/output-conventions.md` §2; set `status` back to `draft`.
4. **Propagate the change** — check consistency across the project's `product.md`, `tech.md`, `structure.md`, and with `overview.md` (project list, relationships, shared terms). Editing `overview.md` → check which `{project}/` files point to the changed part. After editing, `overview.md` must still be under 100 lines. Renaming/removing a canonical term or `GBR-XXX` → grep in `{specs_dir}/`, list the affected specs (do not edit specs yourself — edit specs per `spec-flow.md` § Update mode when the user asks).
5. **Gate** — present the changes and the list of affected specs; stop per SKILL.md § Gating principles. Large changes: run self-review per `references/cross-model-review.md` (passing `references/steering-quality-checklist.md` as the checklist) before presenting.

---

## Report results

A short report after the final gate (Phase A or Update mode):

1. Files created/edited and the main sections changed. Update mode: new version, affected specs that need updating accordingly.
2. Open Questions still open; steering ↔ code mismatches recorded in Phase 0 that the user has not yet settled.
3. Suggested next step if the user is preparing to build a feature: Spec Flow or Quick Flow (`SKILL.md` § Workflow).
