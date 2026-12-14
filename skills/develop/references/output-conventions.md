# Output Conventions — Frontmatter & Versioning

## 1. Mandatory YAML frontmatter

Every file must have **YAML frontmatter** at the top of the file (before the title):

```markdown
---
name: {output name, kebab-case}
version: {version from template}
description: {1-sentence summary}
projects: [{project}]   # only documents in details/
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# {File name}
```

- **name**: output name, kebab-case format, following the existing pattern in the template (e.g. `requirements-user-auth`, `design-payment-flow`)
- **version**: handled by case:
  - **Create:** inherit the `version` value from the template as-is at generation time (helps trace which template version was used). Do not change it yourself.
  - **Update:** bump the version following the semver rules in [Output Versioning](#2-output-versioning-semver). Version only increases, never decreases.
- **description**: a short 1-sentence description of the scope/purpose of this specific output — do not repeat the content of the first section in the file (e.g. "Requirements for the account registration feature")
- **projects** (documents in `details/`): list of projects the document changes code in, placed right after `description` (e.g. `projects: [pwa, desktop]`) — see `shared/conventions.md` § Cross-project documents.
- **based-on**: path to the source document or related URL. If the user writes the request directly in the prompt → use the value `user prompt`
- **author**: the user's name, determined in priority order:
  1. `git config user.name` (if available in the workspace)
  2. OS username (`whoami` / `$USER`)
  3. The user's name from the AI assistant's context/prompt (last fallback)
- **created-at**: file creation date, filled in by the AI with the current date (format `YYYY-MM-DD`)
- **reviewer**: leave blank, the reviewer fills in their own name
- **reviewed-at**: leave blank, the reviewer fills in the review date
- **status**: the artifact's lifecycle:
  - `draft` — default on creation
  - `reviewed` — after the user completes a self-review
  - `approved` — after the user's peer review confirms the artifact
  - `implemented` — implementation finished, every task/step `[x]`: the spec set (`requirements.md`, `design.md`, `tasks.md`) or the Quick Flow plan file. Set only by the agent, at the end of Phase B (`spec-flow.md` B5) / Q4 (`quick-flow.md`). Editing the content → back to `draft`

## 2. Output Versioning (semver)

Each output file has a `version` field in its YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create:** inherit the `version` value from the template as-is at generation time (helps trace which template version was used). Do not change it yourself.
- **Update an existing output file:** bump `version` in the frontmatter according to the degree of content change:

| Type of change | Bump | Example |
| --- | --- | --- |
| Fix spelling, typos, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/modify sections, change guidance logic, add new features | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change that makes old files incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.
