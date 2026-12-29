# Plan Quality Checklist

Use for self-review before presenting the plan file to the user. Applies to
all 3 types: fixbug, cr, plan.

---

## Structure

- [ ] Frontmatter complete per `shared/output-conventions.md`: `name`, `version`, `description`, `projects`, `author`, `created-at`, `status`
- [ ] `scripts/check_doc.py` passes (no leftover placeholders, template comments)
- [ ] All required sections have content (none left empty)

---

## Content by type

### fixbug
- [ ] Symptoms described well enough to reproduce the bug (or clearly stated that the bug is persistent)
- [ ] Root cause points to a specific file and line — not generic
- [ ] Solution is clear, not vague

### cr
- [ ] Current behavior vs behavior after the CR are clearly distinguished
- [ ] Breaking change has been identified (Yes/No)
- [ ] Change design is detailed enough to implement

### plan
- [ ] Out of scope (if present) only lists items easily mistaken as in-scope — no obvious items; dropped entirely if none
- [ ] Design states the important decisions clearly

---

## Files changed list

- [ ] All files that will be affected are listed — none missed
- [ ] Change descriptions are specific enough for a developer to understand the scope (not generic)
- [ ] Downstream dependencies considered — not just the directly changed files
- [ ] `projects` matches the projects the plan actually touches; a plan touching several projects has a `[{project}]` label on every step (`shared/conventions.md` § Cross-project documents)

---

## Implementation steps

- [ ] Each step has a specific `What to do` and an observable `Verify`
- [ ] Step order follows dependencies
- [ ] The final checkpoint has specific conditions to confirm "DONE" — not "implementation finished"
- [ ] No step goes beyond the scope stated in the plan

---

## Result verification

- [ ] Based on observable behavior — not "code is done"
- [ ] Covers the happy path
- [ ] Covers the main error/edge cases (if applicable)

---

## Open Questions

- [ ] If there are questions: described clearly enough for the user to answer right away, not vague
- [ ] If there are no questions: write `None.` — do not leave the section empty

---

## Scope and risk

- [ ] No step breaks steering (naming, stack, folder, security) — if any does, state it as a question needing confirmation
- [ ] Rollback plan present if the CR changes an API or DB _(check only when applicable)_

---

If any item does not pass: fix the plan file before notifying the user.
