# Quality Checklist — Steering Flow

## 1. Steering drafting (general operations)

- [ ] Repo discovery done before drafting or updating.
- [ ] `{steering_dir}/` has `overview.md`; every project in `overview.md` Section 2 has a `{project}/` containing `product.md`, `tech.md`, `structure.md`.
- [ ] `{project}` names are kebab-case, contain no `_`, and match between the steering directories and the Projects table.
- [ ] Required sections are filled; inapplicable optional sections are removed.
- [ ] Boundaries are correct; global rules use `GBR-XXX`.
- [ ] **Generalization** (`steering-flow.md` § Generalization): written as rules/patterns, not listing existing features, modules, screens. Test: adding a new feature that follows the steering requires no edits to the main files.
- [ ] Specific but important cases and catalogs that grow with features live in `details/`; they do not contradict the rules in the main files.
- [ ] `product.md` Section 0 (Steering Map) lists `tech.md`, `structure.md` and every `details/` file, each with a specific "When to read".
- [ ] Contains no endpoint/DTO/schema/acceptance criteria or feature-only rules.
- [ ] Right tier: content for only one project lives in `{project}/`; content shared by several projects is not copied into several `{project}/`.
- [ ] `scripts/check_doc.py` passes (no leftover placeholders, template comments; `overview.md` under 100 lines).
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirms before moving to the next file.

## 2. Steering maintenance (general operations)

- [ ] Change scope classified (small vs. large).
- [ ] Only relevant sections updated; existing dialect preserved.
- [ ] User confirms before deleting steering content.
- [ ] Consistency checked across the project's `product.md`, `tech.md`, `structure.md` and with `overview.md`.
- [ ] Quality gate applied for large changes.

## 3. Specific checklist — overview.md

- [ ] **Under 100 lines** including frontmatter
- [ ] Projects table lists every project, each with role, one-line stack, code path
- [ ] No detailed stack, directory tree, coding standards, or entity map of a single project
- [ ] Terms / `GBR-XXX` here are used by ≥ 2 projects; `GBR` IDs do not collide with any `{project}/product.md`

## 4. Specific checklist — product.md

- [ ] Glossary (Section 3) is the single standard, with no internal conflicts
- [ ] Glossary only contains core terms used across many features
- [ ] Global business rules (Section 5) apply to ≥ 2 features, with a stable GBR-XXX ID
- [ ] `details/entity-map.md` (if any) only has name/state/relationship — no detailed attributes

## 5. Specific checklist — tech.md

- [ ] Contains only project-specific conventions — no generic best practices copied in (clean code, OWASP, async/await…)
- [ ] All code examples (including `details/code-examples.md`) are generic patterns, not the design of 1 specific feature
- [ ] Forbidden patterns do not conflict with Coding Standards
- [ ] Approved Libraries do not list multiple choices for the same purpose

## 6. Specific checklist — structure.md

- [ ] Directory Structure, Module Responsibilities, Dependency Matrix are described by module type / layer / placeholder — not listing each existing module, feature
- [ ] Answers "where does a new component type (not yet in the code) go, and what does it depend on"
- [ ] Feature scaffolding (Section 10) is a placement pattern — not an implementation plan
- [ ] Dependency Matrix has no cycles (circular dependency)
- [ ] File Placement Rules match the declared Directory Structure (Section 2)
