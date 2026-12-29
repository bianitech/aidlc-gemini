# Updating an existing document

Edit in place, do not regenerate the whole file: other documents point to the IDs and terms in this file.

1. **Read** the file to edit, the corresponding flow file and the source of the change. If the file is not in git yet: ask the user before editing (`docs-conventions.md` § 9).
2. **Find the affected places:** grep in `{docs_dir}` (except `changes/archive/`) for the document `id`, the item IDs and the terms about to change.
3. **Present to the user before editing** if the change removes `approved` content, changes the meaning of an ID or term, or changes an architecture decision. State the old content, the new content and the list of affected places. For other changes, or when the user has already stated the new content clearly, edit right away.
4. **Edit** only the relevant part and keep the file's existing structure. Item IDs follow `docs-conventions.md` § 5. `version` and `status` follow `docs-conventions.md` § 3, § 4.
5. **Propagate the change:** edit documents owned by `foundation` in the same turn. For documents of other skills, only list them for the user; do not edit them on your own.

If the playbook differs from the code: ask the user which side is correct. If the code is correct, edit the playbook; if the playbook is correct, tell the user which code needs fixing, and do not edit code in this skill.

Then continue from step 4 of `SKILL.md`.
