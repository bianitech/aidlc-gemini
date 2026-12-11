# Review Report — {spec} / {detail} — {task}

**Scope:** {feature / PR / ticket name} — {commit range or branch}, {N} files
**Commit:** `{HEAD hash at review time — update on each re-review}`
**Review date:** {YYYY-MM-DD HH:MM}
**AI Reviewer:** {model-name}
**Flow:** {Full review | Light review — Domain Review and Architecture Review skipped (small change, low risk).}
**Assumed load:** {e.g. one person running a script | multi-user API, 3 replicas — source: `tech.md` / deploy config / assumed by AI}

---

## Code Review

**Verification:** {e.g. `npm test` pass (124 tests) · `npm run lint` pass | Not run: {reason}}
**Not checked:** {something important that could not be checked — e.g. callers in the `billing-service` repo are outside the workspace. None → delete this line.}

### Impact scope

_{Only present when `review_impact_analysis: true`; `false` → delete this whole section.}_

> AI analysis based on evidence from the codebase. The dev confirms it in the Domain Review part.

| # | Affected feature | Refer |
|---|------------------|-------|
| 1 | {`Screen name (Url)` or `API name (HTTP Method /endpoint)`} > {Affected logic name} | [{file}:{line}]({url}) → [{evidence file}:{line}]({url}) |

_{No impact found: replace the table with "No affected dependency could be identified from the code change based on the available evidence."}_

### Review results

**Summary:** {e.g. ❌ 1 Critical · ❌ 2 Required · ⚠️ 3 Consider — count only unresolved findings, omit levels with zero}

_{No findings: replace the summary line and everything below it with **"✅ No issues found."**}_

_{Findings per SKILL.md § Finding format, sorted by severity (❌ Critical → ❌ Required → ⚠️ Consider → ⚠️ Nit → ⚠️ FYI), numbered #1, #2… Each finding links only where the issue originates.}_

> The dev or agent who performs the fix must clearly record **Action**; the reviewer only changes `[ ]` → `[x]` after verifying.

- [ ] #1 ❌ **Required** — {issue / consequence} · [{file}:{line}]({url})
  {1–3 sentences: what the code does → why it is a problem, what the consequence is.}
  **Fix:** {concrete fix}
  **Action:** _(dev/agent records: action — reason)_

---

## Domain Review

_{Real content, or one placeholder per SKILL.md § Creating the report file.}_

> Tick **[x]** once you have verified each item. This is required before creating the MR or merging.

### Confirm impact scope

_{Only present when `review_impact_analysis: true`; `false` → delete this whole section.}_

- [ ] The impact scope analyzed by the AI in the Code Review part is accurate and complete
  - **Correction:** _{leave empty if you agree}_

_{Checklist per SKILL.md § 5. Domain Review — filtered by scope, at most 10 items, sequence numbers continue from the Code Review part.}_

{checklist}

---

## Architecture Review

_{Real content, or one placeholder per SKILL.md § Creating the report file.}_

> System-level focus point suggestions for the reviewer. Tick **[x]** and record **Action** once you have considered each item.

**Gate (check first):** the change contains all deliverables required by team rules, CI passes, Domain Review is done, and the relevant stakeholders have confirmed (with an MR → also the MR workflow required by team rules, e.g. linked ticket). If not → complete it first, do not continue reviewing.

_{AI picks 2–4 specific questions based on the diff — see `references/architecture-review-guide.md`. Format per SKILL.md § 6. Architecture Review, numbering continues from the Domain Review part.}_

{checklist}
