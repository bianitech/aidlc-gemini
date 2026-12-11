# Output Conventions — Frontmatter & Versioning

## 1. Required YAML Frontmatter

Every file must have **YAML frontmatter** at the top of the file (before the title):

```markdown
---
name: {output name, kebab-case}
version: {version from template}
description: {1-sentence summary}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# {File name}
```

- **name**: output name, kebab-case format, following the existing pattern in the template (e.g., `requirements-user-auth`, `design-payment-flow`)
- **version**: handled per case:
  - **Create:** inherit the `version` value from the template as-is at generation time (helps trace which template version was used). Do not change it on your own.
  - **Update:** bump the version following the semver rules in [Output Versioning](#2-output-versioning-semver). Version only increases, never decreases.
- **description**: a short 1-sentence description of the scope/purpose of this specific output — do not repeat the content of the first section in the file (e.g., "Requirements for the account registration feature")
- **based-on**: path to the source document or related URL. If the user writes the request directly in the prompt → use the value `user prompt`
- **author**: user name, determined in priority order:
  1. `git config user.name` (if available in the workspace)
  2. OS username (`whoami` / `$USER`)
  3. User name from the AI assistant's context/prompt (last fallback)
- **created-at**: file creation date, filled in by the AI with the current date (format `YYYY-MM-DD`)
- **reviewer**: leave empty, the reviewer will fill in their name
- **reviewed-at**: leave empty, the reviewer will fill in the review date
- **status**: artifact lifecycle:
  - `draft` — default when created
  - `reviewed` — after the user completes self-review
  - `approved` — after the user's peer review confirms the artifact

## 2. Output Versioning (semver)

Every output file has a `version` field in its YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` per case:**

- **Create:** inherit the `version` value from the template as-is at generation time (helps trace which template version was used). Do not change it on your own.
- **Update an existing output file:** bump `version` in the frontmatter according to the extent of the content change:

| Change type | Bump | Example |
| --- | --- | --- |
| Fix spelling, typos, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/edit a section, change guidance logic, add a new feature | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change that makes old files incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.
