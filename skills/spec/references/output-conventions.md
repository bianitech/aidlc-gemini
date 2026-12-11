# Output Conventions — Frontmatter & Versioning

## 1. Required YAML Frontmatter

Every file must have **YAML frontmatter** at the top of the file (before the title):

```markdown
---
name: {output name, kebab-case}
version: {version from template}
description: {One-sentence summary}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# {File Name}
```

- **name**: output name, kebab-case format, following the pattern provided in the template (e.g., `requirements-user-auth`, `design-payment-flow`)
- **version**: handled by case:
  - **Create (new):** inherit the exact `version` value from the template at generation time (to trace which template version was used). Do not change.
  - **Update:** increment version per semver rules in [Output Versioning](#2-output-versioning-semver). Version only increases, never decreases.
- **description**: short one-sentence description of this specific output's scope/purpose — do not repeat the first section's content (e.g., "Requirements for the user registration feature")
- **based-on**: path to source document or related URL. If user writes requirements directly in the prompt → use value `user prompt`
- **author**: username, determined in priority order:
  1. `git config user.name` (if available in workspace)
  2. OS username (`whoami` / `$USER`)
  3. Username from AI assistant context/prompt (last fallback)
- **created-at**: file creation date, AI fills in automatically with current date (format `YYYY-MM-DD`)
- **reviewer**: leave blank, reviewer fills in their name
- **reviewed-at**: leave blank, reviewer fills in the review date
- **status**: artifact lifecycle:
  - `draft` — default when creating new
  - `reviewed` — after user self-review is complete
  - `approved` — after user peer-review confirms the artifact

## 2. Output Versioning (semver)

Each output file has a `version` field in the YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherit the exact `version` value from the template at generation time (to trace which template version was used). Do not change.
- **Update (existing output file):** increment `version` in the frontmatter based on the level of content change:

| Change Type | Increment | Example |
| --- | --- | --- |
| Fix spelling errors, typos, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/modify section, change guidance logic, add new feature | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change making old file incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.
