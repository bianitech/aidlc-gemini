# Updating test cases

Read `case-flow.md` first. Testers compare results between runs by ID, so keep the IDs and the unchanged parts; do not rewrite the whole file.

1. **Find what changed.** Compare the current SRS with the version recorded in the Source line of Requirement Summary (use `git log`, `git diff` of `srs.md` if available). If the old version is unknown, check each test case against the SRS. For a change, take the `D-NN` items and the Impact section in `scope.md`.
2. **Edit exactly the affected test cases:**

   | Requirement | Test case |
   |---|---|
   | Added, or an open question has just been answered | Add a new one, with the ID following the highest number (the script prints it in the `Next ID` line, counting removed cases too) |
   | Changed | Edit in place, keep the ID. Reset to `Status: Not Run` and clear Actual Result and Tester, because the old result is no longer valid |
   | Removed | Add `[REMOVED]` at the start of the title, `Status: Skipped`, and write the reason in Notes. Do not delete it from the file |
   | Unchanged | Keep as is, including results already recorded |

3. **Remove duplicates** among new cases, cases just edited and old cases in the same Category.
4. **Update the top part of the file:** Source, Not Covered, Open Questions.
5. **`version`, `status`** per `docs-conventions.md` § 3, § 4; filling in run results does not increase the version. If the file has ever been approved, write in the Notes of each added, edited or removed case `Added / Updated / Removed in v[new version]: [reason]`.

When presenting to the user, list the IDs added, edited and removed with a one-line reason, so that testers know which parts to run again. Also list the cases whose content did not change but that pass through the part just edited and should be run again; their old results are still kept.
