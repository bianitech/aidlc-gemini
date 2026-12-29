# Re-review

Read `report-flow.md` to keep the format correct. Update the old report, do not create a new file, so that it is visible how many rounds of fixing an issue has gone through. If there are several reports, choose the newest one with the same scope that still has unresolved findings.

1. **Scope:** the diff from the commit recorded in the report to the current state, including uncommitted changes. If the report says "kèm thay đổi chưa commit" / "with uncommitted changes" or "không có git" / "no git", reread the files related to each finding instead of relying on the diff.
2. **Re-check:**
   - Every ❌ finding not yet `[x]`, and every ⚠️ finding that already has an Action. Check using code and tests, do not rely on what the Action says.
   - A ⚠️ finding whose Action gives a reasonable justification for not fixing counts as resolved; do not raise it again.
   - A ❌ finding whose Action declines to fix: if the justification is right, lower the severity and record the reason; if it is wrong, keep the finding and reply to that justification.
   - New code: run steps 3 and 4 of `SKILL.md` for this part only.
3. **Update the report:**
   - Passed: `[ ]` becomes `[x]`, the icon becomes ✅. For each finding re-checked, add a line `**Round {N}** ({YYYY-MM-DD HH:mm}): passed` or `not passed, {reason}`; the first review is round 1, so re-reviews start from round 2. Do not delete old lines. For a finding that has not passed, fix the link to match the current line of code.
   - New issue: add a new finding with the next number.
   - The Commit, Date (add the re-review date), Verification, Checked against, Not checked and Summary lines.
4. No ❌ findings left and the flow is Full: write the Domain Review and Architecture Review if they do not exist yet; if they do, only add items for the new code. Include the questions kept from previous rounds.
5. Report the results per step 5 of `SKILL.md`.
