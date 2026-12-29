# Document conventions — steering, spec, plan files

> Read when drafting or editing any steering file, spec (`requirements.md`, `design.md`, `tasks.md`) or Quick Flow plan file. Re-check § General conventions before presenting for review. How to word sentences: `writing-principles.md`.

## 1. Steering ↔ Spec boundary

> **When to apply:** Whenever unsure "does this content belong in steering or spec?". Quick question: *does this content apply to many features or just one?* If just one feature → it belongs in spec.

| Content | Steering (`overview.md` + `{project_steering_dir}/`) | Spec (`{detail_dir}/`) |
| --- | --- | --- |
| Domain terms | Canonical project-wide glossary | Feature-specific auxiliary terms if needed; do not change canonical terms |
| Business rules | Global rules applying to many features, ID `GBR-XXX` | Feature-specific rules → acceptance criteria in `requirements.md` |
| Entities | Name, lifecycle state, high-level relationships | Attributes, schema, validation, migration, transition detail |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | Specific file list, API contract, data design for the feature |
| Testing | Test standards, test location, common commands | Feature-specific test cases/fixtures |

**When there is a conflict:** Steering wins on glossary, naming, stack, folder/layer, dependency direction, security, coding standards. An approved spec wins on specific feature behavior. If the spec needs to break steering, or steering conflicts with an approved spec/code — **stop and ask the user**, do not decide on your own.

## 2. General conventions

- One primary language per folder; follow the language of existing files.
- Keep requirement numbers and IDs (`GBR-XXX`) stable; append new ones, avoid renumbering.
- Traceability: `design.md` / `tasks.md` point to `Requirement N`, or `Requirement N.M` when a specific criterion must be targeted.
- **Base-on document (SRS/BD or another finalized requirement document):** `requirements.md` only records requirements not in the base-on or different from it; the rest just points to IDs. See the blockquote at the top of `templates/requirements.md`.
- Each file has an `Open Questions` section (code `OQ-NN`); write `None.` when everything is clear.
- Each file starts with agent instructions in a blockquote.
- Frontmatter and versioning: `../../shared/output-conventions.md` (relative to the skill directory).
- **No leftover placeholders** before presenting for review: remove unfilled placeholders, template comments, unused blocks, empty rows, and inapplicable optional sections. Check with the script (§ 3).
- **Steering only:** Must not contain specific endpoints, DTO/schema/table columns, screen UI behavior, acceptance criteria, feature task plans, or business rules that apply to only one feature.

**Quick Flow** — applies a subset: consistent language within the folder, correct frontmatter, and no leftover placeholders. Rules on requirement IDs, traceability, and Open Questions are not mandatory.

## 3. Check with the script

Before presenting for review, run:

```bash
python3 <skill-dir>/scripts/check_doc.py {file} [{file} ...]
```

- `<skill-dir>` = the `develop` skill directory (containing `SKILL.md`).
- The script reports leftover placeholders outside code blocks/inline code (`{...}`, `[path/to/file]`, `[Điền ...]`, `[Tên ...]`, `[command]`, `<!-- ... -->`) and an `overview.md` of 100 lines or more (including frontmatter). Non-zero exit code → fix per the list and run again.
