# Update Flow — Update existing test cases (step U)

> Read when `SKILL.md` step 0 chooses **Update** mode. Read input per `SKILL.md` step 1 (requirements, Quick Flow files, perspective, Gap Policy) before U.2.

**Goal:** keep TC IDs and executed test results stable. Testers compare across versions by TC ID — renumbering or regenerating everything makes the old results meaningless.

1. **Read the current copy** — `{name}.md` (legacy-style file → handle per `SKILL.md` § Scope first). Before editing in place → per `shared/conventions.md` § Actions requiring confirmation. Collect: the TC list (ID, Requirement, Category), the highest sequence number of each `{MODULE}` (including removed TCs — `scripts/validate_testcase.py` prints the next ID), Open Questions still open, `based-on`.
2. **Compare requirements** — compare the current requirements with the source used for the old copy (`based-on`; if the source file is in git, use git history to see the changes). Classify each requirement: added / modified / deleted / unchanged. An old Open Question that now has an answer → treat it as an added requirement. Changes cannot be determined (source no longer exists, no history) → compare each TC against the current requirements. From the classification, determine the new version per `shared/output-conventions.md` §2.
3. **Modify affected TCs** — edit `{name}.md` in place. Run `SKILL.md` step 2 (only the relevant groups), step 3 and step 4 for added/modified requirements:

   | Requirement | TC handling |
   |-------------|----------|
   | Added | Generate new TCs |
   | Modified | Modify related TCs in place; generate more if the change creates new cases; mark TCs that are no longer valid as removed |
   | Deleted / out of scope | Mark related TCs as removed |
   | Unchanged | Keep everything as-is, including execution fields |

   Rules applied when modifying:
   - **ID:** old TCs keep their ID even when their content, priority or Category changes. New TCs continue numbering from the module's highest number found in U.1. Do not fill gaps, do not reuse IDs of removed TCs.
   - **Modified TC:** reset `Status: Not Run`, clear `Actual Result` and `Tester` (old results no longer apply to the new case); add to Notes `Updated in v{new version} — {what changed}`.
   - **New TC:** default execution fields; add to Notes `Added in v{new version}`.
   - **Removed TC** (not deleted from the file): prefix the title with `[REMOVED]`, set `Status: Skipped`, add to Notes `Removed in v{new version} — {reason + related requirement}`. Keep its position. TCs removed in a previous version stay as-is and are not counted toward coverage.
   - **Step 3:** only assign priority to new/modified TCs, do not change old TCs' priority.
   - **Step 4:** dedup new/modified TCs against old TCs in the same Category.
4. **Update the shared sections** — Requirement Summary, Open Questions, Test Coverage Strategy match the current requirements; frontmatter: new `version` (U.2), `based-on` if the source changed.
5. **Check and finish** — run `SKILL.md` step 5 (Quality Gate) for the whole file; issues found → go back to U.3 or U.4. Then step 6 → 7 (if requested) → 8.
