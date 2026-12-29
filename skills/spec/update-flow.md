# Updating an existing document

Edit in place, do not regenerate the whole file, because the BD, test cases and Detail Design point to IDs in it.

1. **Look at `status`.** If the part to edit is already `implemented` and the user wants to change its behavior, this is a CR: do not edit the file; do step 3, then present to the user the old content, the new content and the affected places, and propose switching to `aidlc:develop` to write it into `scope.md` (`docs-conventions.md` § 4). If the edit only makes the document match the running system, continue here.
2. **Read** the file to edit, the corresponding flow file and template, and the source of the change. If the file is not in git: ask the user before editing (`docs-conventions.md` § 9).
3. **Find the affected places**, in the file and in `{docs_dir}` (except `changes/archive/`):

   | Edit | Review |
   |---|---|
   | BR | FRs and Validation that point to that BR; `ERR` that contains the old value |
   | FR | UI Behavior that points to it; flows in the BD; test cases |
   | Adding or removing a field on the UI | Validation, `ERR`; fields of the API; columns of the table |
   | A flow in the BD | APIs and tables that the flow uses; Detail Design |
   | API, table | BD and Detail Design of every feature that refers to it |
   | An item in the common spec | Every SRS, BD and API that cites that ID |

4. **Present to the user before editing** if the change removes `approved` content or changes the meaning of an ID: the old content, the new content, the affected places. If the user has already stated the new content clearly, edit right away.
5. **Edit.** New items continue the numbering. A dropped item keeps its row, marked `[REMOVED] reason`. If an Open Question has been answered, write the conclusion and update the related content. `version` and `status` follow `docs-conventions.md` § 3, § 4.
6. **Propagate the change:** edit the documents owned by `spec` in the same round; for documents of other skills, only list them for the user.

Then continue from step 3 of `SKILL.md`.
