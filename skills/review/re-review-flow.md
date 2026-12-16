# Re-review Flow — Reviewing again after a fix (step R)

> Read when `SKILL.md` step 0 selects **Re-review**. The step numbers mentioned (steps 3.1, 3.3–3.5, 4, 5, 7) are steps in `SKILL.md`; finding format, severity levels and writing rules also follow `SKILL.md`.

1. **Read the report** selected in step 0.
2. **Determine what to check** — the diff from the commit recorded in the **Commit** line to HEAD. Report has no Commit line → ask the user for the scope of code that changed.
3. **Re-check:**
   - ❌ findings not yet `[x]`, and ⚠️ findings that already have an **Action**.
   - Existing findings keep their severity. Change it only with new evidence (code changed, a new concrete scenario found) — record the reason in History.
   - ⚠️ findings whose **Action** declines with a reasonable justification → count as passed; do not raise the severity, do not re-raise them as new findings.
   - New code in the diff: re-run step 3.1 (test/lint), 3.3–3.5 for this part only — new findings must also pass the 3 questions in step 3.4.
   - Resolved findings and findings unrelated to the diff stay unchanged, not re-checked.
4. **Update the report** (same file, do not create a new file):
   - Passed → resolve + History `Round {N} (…): passed`. Not passed → History `Round {N} (…): not passed — {reason}`.
   - New bug → new finding, next sequence number.
   - Update the **Commit**, **Verification**, **Not checked** lines and the summary line.
5. Unresolved ❌ findings remain → step 4. None left → step 5 (generate the Domain Review / Architecture Review parts if they still have placeholders; if already present, keep them unchanged) → step 7. Keep the flow per the **Flow** line in the report: Light review → keep the Light review placeholders, do not generate these two parts.
