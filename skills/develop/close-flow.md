# Closing a change

Closing a change is when the documents change to follow the code. If this step is skipped, every skill will read outdated information next time.

## 1. Conditions

- `scope.md` is `implemented` and every task is ticked.
- The latest report in `reviews/` has no ❌ finding left that is not `[x]`; if a finding already has an Action but has not been re-reviewed yet, propose a re-review to the user. If the Domain Review part still has unticked items, remind the user. If there has been no review at all, remind the user once, unless the user has already said it is not needed.
- The questions still open do not change the behavior already coded.
- The user knows about the work that remains outside this repo (e.g. a mobile app in another repo) and has agreed to track it, because nobody rereads a record once it is archived.

If the conditions are not met: state what is missing and ask the user. Cancelling a change: do not update the documents, record the reason in the scope, then move it to the archive; if test cases were already written for the change, tell the user to drop them with `aidlc:testcase`. Ask the user what to do with the code already written.

## 2. Check against the code

If the coding was just finished in this same session, use the results of `implement-flow.md` § Final check. Otherwise reread the code that changed. If the code differs from a `D-NN`, determine with the user which side is right before writing to the documents: documents must describe the running code.

## 3. Update the Living Docs

Edit exactly the items affected, following the existing structure and IDs of each file; `version` per `docs-conventions.md` § 3.

| Case | Action |
|---|---|
| Each `D-NN` | Write the new content in the right place and keep the current `status`. The Source column records the real source together with the change code, e.g. `Customer, 2026-12-29 (CR-018)`; if the table has no Source column, record it at the FR or BR that refers to that item. Give a new item the next ID and fill that ID in on the `D-NN` row. Mark a dropped item `[REMOVED] reason` |
| A `feat` that completes all FRs of the SRS | The feature's SRS, BD, DD, API and tables become `implemented`. The API must be callable and the table must have a migration; if not yet, keep `approved` |
| A `feat` that completes part of the FRs | A file whose content is fully coded becomes `implemented`. A file with parts not coded yet stays `approved`; add the line `Implemented: FR-01, FR-03 (feat-012)` below the title, and for an FR that is only partly done, say so (`FR-05: backend`); once all FRs are done, remove this line and change to `implemented` |
| DD, BD or test cases still cite `D-NN`, `qa.md` or the change code | Replace them with the ID in the Living Docs; if the receiving place has no item ID, use the document's `id`. Keep the change code in the Notes of a test case. Test cases get a patch increase and keep their `status` |
| Questions still Open in the scope or `qa.md` | Move them to the Open Questions of the related document, together with the option currently running |
| The BD has the section "Changes to live interfaces" | Apply it to the files in `interfaces/` |
| `erd.md` has the line "Not in the DB yet" | Remove the names of the tables already created |
| There is no SRS yet (the user chose to code right away) | Propose writing one with `aidlc:spec`, with the scope and the code as input |

Other bugs or CRs found along the way: list them for the user and ask whether to open a change. If something belongs to another skill, only tell the user: new conventions or patterns of the service (`aidlc:foundation`), affected test cases (`aidlc:testcase`).

## 4. Check

Run `index` and `check`. If the feature has `srs.md`, also run:

```bash
python <plugin-dir>/skills/spec/scripts/validate_spec.py {docs_dir}/features/{feature}
python <plugin-dir>/skills/testcase/scripts/validate_testcase.py {docs_dir}/features/{feature}   # when testcases/ exists
```

Search for the old values and names in `{docs_dir}` (except `changes/`) to make sure nothing was missed.

## 5. Present and archive

Present to the user the list of document files edited, one line per file stating the change. When the user agrees:

1. Add to `{docs_dir}/CHANGELOG.md` one line for each document whose content changed, citing the change code; documents where only `status` changed are merged into one line.
2. Move the change directory from `changes/active/` to `changes/archive/`.
3. Run `check` again.

If the user has already asked to close it right away without looking, continue through all three steps and include that list in the final report.

## Acceptance criteria

- Each `D-NN` is in the Living Docs or has a reason for not being updated.
- Someone who reads only the SRS, API and tables understands the running system correctly without opening the change.
- The Living Docs contain no wording like "trước đây" / "previously", "CR này đổi thành" / "this CR changes it to"; history lives in the archive and the CHANGELOG.
