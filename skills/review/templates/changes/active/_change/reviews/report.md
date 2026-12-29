# Review: {CHANGE-ID} {scope}

- **Scope:** {branch or commit range}, {N} files
- **Commit:** `{HEAD hash}` {with uncommitted changes, if any}
- **Date:** {YYYY-MM-DD HH:mm} · **Reviewer:** {model} · **Flow:** {Full / Light}
- **Assumed load:** {e.g. API with many users, 3 instances; source: SRD-NFR-003 / own assumption}
- **Verification:** {e.g. `npm test` 124 pass, `npm run lint` pass; or the reason for not running}
- **Checked against:** {e.g. SRS-LEAVE-APPROVAL 1.0.1, API-LEAVE-API-APPROVE 1.0.0; or: no documents to compare}
- **Not checked:** {important things that could not be checked and why; if none, remove this line}

## Code Review

**Summary:** {e.g. ❌ 1 Critical · ❌ 2 Required · ⚠️ 3 Consider, counting only unresolved findings; if there are no findings, "✅ No issues found.", if all are resolved, "✅ No unresolved findings left."}

- [ ] #1 ❌ **Required**: {issue or consequence} · [{file}:{line}]({url})
  {1–3 sentences}
  **Fix:** {how to fix}
  **Action:** _(filled in by the fixer)_

### Impact scope

<!-- Only when the impact scope was analyzed; otherwise remove this section. -->

| # | Affected features | Basis |
|---|---|---|
| 1 | {Screen (URL) or METHOD /path} > {logic} | {link} → {link} |

## Domain Review

> The dev checks each item, ticks `[x]` and fills in Action before merging.

- [ ] #2: {what the dev needs to confirm}
  {what was seen in the code, the risk, how to check} · [{file}:{line}]({url})
  **Action:** _(filled in by the dev)_

## Architecture Review

> Suggestions for the reviewer. Tick `[x]` and fill in Action once considered.

- [ ] #3: {question}
  {what was seen in the diff that makes this question worth asking} · [{file}:{line}]({url})
  **Action:** _(filled in by the reviewer)_
