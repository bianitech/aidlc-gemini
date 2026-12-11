# aidlc:develop

A unified skill for creating **steering** (project-level AI guidance), **spec** (feature-level design), **Quick Flow** (one plan file for small tasks), and **Vibe code** (direct edits for light changes). The AI identifies your intent and runs the right flow.

---

## Input

| What you want to do | Input to provide |
|---|---|
| Create/update steering (product, tech, structure) | Project description, stack, architecture — or a repo with existing code for the AI to analyze |
| Create/update a spec for a feature | Description of the feature to build |
| Implement code from a spec | Spec name + detail (e.g. `article-management` / `web`) that already has `tasks.md` |
| Fix bug / small CR / small feature (Quick Flow) | Describe the bug/CR/feature — the AI drafts one plan file for your approval |
| Extremely small change (Vibe code) | Describe the change — the AI edits directly, no documentation file |

---

## Output

### Steering (project-level)

```
docs/steerings/                (= steering_dir)
├── overview.md     # Projects, relationships, shared terms — under 100 lines
└── {project}/      # One directory per project
    ├── product.md      # Entry point: domain, business rules, glossary + steering map
    ├── tech.md         # Stack, coding standards, forbidden patterns
    ├── structure.md    # Architecture, directories, dependency rules
    └── details/        # Optional: specific but important cases (entity map, external integrations, code samples...)
```

Steering is written at the **rule** level, not as a listing of the current state: adding a new feature that follows the steering leaves the steering correct, with no additions needed. Specific cases that need recording are split into `details/`, one file per topic.

The AI always reads `overview.md` + `product.md`; when writing/changing code it also reads `tech.md`, `structure.md`; `details/` files are read only when the current work matches the "When to read" column in the Steering Map (`product.md` Section 0).

### Spec (feature-level)

```
docs/specs/{spec}/details/{detail}/   (= detail_dir; detail = {project}[_{subspec}])
├── requirements.md   # What & why
├── design.md         # How
└── tasks.md          # Implementation order
```

A document (spec set, plan, CR, fixbug) touching several projects is still one document, placed in the main project's detail; each other project has a pointer file `details/{project}[_{subspec}]/ref_{file}` (same subspec as the main document) so the scope is visible from the directory. Details: `shared/conventions.md` § Cross-project documents.

### Implementation

Code is written following `tasks.md`, with checkboxes ticked `[x]` as each task is completed. After coding, the AI runs a **Quality Gate** per `references/code-criteria.md` — fixing code until the checklist passes before reporting completion.

---

## Activation & usage

### Activation

**Method 1 (primary):** Type `/aidlc:develop` to activate the skill directly, then describe your request:

```text
/aidlc:develop
Create steering for this project. Stack: NestJS, PostgreSQL, React.
```

**Method 2:** Prompt directly — if the content contains trigger keywords (such as "tạo steering", "tạo spec", "triển khai"), the rule `aidlc-develop-trigger` automatically detects them and invokes the skill. The AI identifies the appropriate flow.

### Steering Flow

**Minimum input:** Project overview + tech stack (or a repo with existing code for the AI to analyze).

```text
Create steering for this project.
- Product: Order management system for an F&B chain
- Actors: Admin, Staff, Customer
- Stack: NestJS, PostgreSQL, React, Redis
...
```

Or attach a PRD/overview document if you have one, with: "Create steering based on this document."

**Pipeline:** `product.md` → `tech.md` → `structure.md` (each step pauses for your confirmation; `details/` files, if any, are created in the related step)

### Spec Flow

**Minimum input:** The high-level requirement of the feature — describe what needs to be done, for whom, and the expected outcome.

```text
Create a spec for the user-auth feature.
- Users can register with email/password
- Email verification via OTP
- Login returns JWT, refresh token
- Forgot password via an email reset link
- Admin can lock/unlock accounts
```

Or attach an existing requirement/brief file, with: "Create a spec based on this document."

If an SRS/BD or a finalized requirement document already exists (the **base-on** document), `requirements.md` only records what is missing from or different from the base-on — the rest points to IDs, not rewritten.

**Pipeline:** `requirements.md` → `design.md` → `tasks.md` (each step pauses for your confirmation)

### Implementing from an existing spec

**Minimum input:** The spec name (and detail if the spec has several details) that already has `tasks.md`.

```text
Implement the tasks of the user-auth feature.
```

The AI reads steering + spec, then codes following `tasks.md` from top to bottom.

### Quick Flow (small tasks)

For bugs, small change requests, or small new features without a spec. The AI drafts **a single plan file** (`fixbug_{bug}.md` / `cr_{cr}.md` / `plan_{plan}.md`) in the spec's detail directory, then pauses for your approval before coding.

```text
Fix bug: the "Save" button on the profile screen doesn't work when email is empty.
```

If the actual scope is larger than expected (touches schema, multiple modules, a new business flow...), the AI will suggest escalating to Spec Flow.

### Vibe code (light change)

For extremely small, low-risk changes (copy/label edits, a single config, rename, adding a log, a small isolated helper) with scope ≤ 2 files and ≤ ~20 lines (excluding test files/code), not touching DB/API/business flow (full criteria: [`shared/light-change.md`](../../shared/light-change.md)). The AI edits directly, creates no documentation file, then runs the related lint/test and reports the change.

### General process

1. Send a prompt with enough context (description or attached document)
2. The AI creates a draft → you review
3. Confirm or request changes
4. The AI moves to the next step (gate at each step)
5. Repeat until complete
6. The AI reports results and suggests next steps (review in a new session, generate test cases)

**Editing an existing spec / plan file:** The AI edits in place, keeping requirement numbers unchanged; affected later files (design, tasks) go back to `draft` for you to re-approve, and affected ticked tasks are unticked.

---

## Usage tips

- Do steering before Spec — steering is the "contract" that keeps the AI consistent across the project
- Extremely small changes (copy/config/rename) → Vibe code, the AI edits directly; small tasks (bug/CR/small feature) → Quick Flow with one plan file
- You can ask the AI to create all 3 steering files at once (one-shot draft) and review later
- Templates are ready in `templates/` — the AI uses them automatically, you don't need to worry about them
