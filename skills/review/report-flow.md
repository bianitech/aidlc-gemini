# Review report of a change

| Part | Written as | Readers | Readers do not know yet | Used to |
|---|---|---|---|---|
| Code Review | Reviewer | Dev | Where the issue is, what the consequence is | Fix |
| Domain Review | A colleague who understands the weaknesses of AI | Dev | Which points AI cannot confirm by itself | Self-check before merging |
| Architecture Review | The person preparing the review session | Tech lead, or the dev when there is no reviewer | The diff | Know what to look at, decide on the merge |

## Create the file

Template `templates/changes/active/_change/reviews/report.md`. The report is a record of the change and has no frontmatter.

- **File name:** `{scope}` is `full` when reviewing the whole change, or a short name of the part under review (e.g. `leave-api-261229-1530.md`).
- **Commit:** the HEAD hash; if there are uncommitted changes, add "with uncommitted changes"; if there is no git, write "no git".
- Number `#1`, `#2`... continuously across all three parts. In Code Review, order by severity; within the same severity, wrong logic and security come first.

While ❌ findings remain, **do not write** the Domain Review and Architecture Review yet, because the code is about to change. These two parts are written in the re-review where no ❌ is left. Replacement content:

| When | Write in those two parts |
|---|---|
| ❌ findings remain | `_Not written yet: will be written when no ❌ findings are left._` Questions that have come up but lack evidence are written as bullets right below this sentence, so that they are not lost next time |
| Light | `_Skipped: small change, low risk._` |

## Code Review

```
- [ ] #{n} ❌ **Required**: {issue or consequence} · [{file}:{line}]({url})
  {1–3 sentences: what the code is doing, why it is an issue, what the consequence is.}
  **Fix:** {concrete fix; if not certain, state what the dev needs to confirm}
  **Action:** _(filled in by the fixer: what was done, or the reason for not fixing)_
```

- Write per `references/writing-principles.md`. FYI findings omit Fix and Action.
- The fixer fills in **Action**. Only a re-review may change `[ ]` to `[x]`, because if the fixer confirms their own work, the second layer of checking is lost.
- **Link:** short text (`leave-service.js:42`); URL relative from the `reviews/` directory to the file, with `#L{line}`. Compute the path with a command, do not count by hand:

  ```bash
  python -c "import os,sys; print(os.path.relpath(sys.argv[1], sys.argv[2]).replace(os.sep,'/'))" {file} {docs_dir}/changes/active/{change}/reviews
  ```
- An ID in a document always comes with a short description: `SRS-CART#BR-014 (at most 99 products per order)`.

## Domain Review

A checklist of points only a human can confirm. Read `references/domain-review-guide.md`; at most 10 items, prioritizing concrete risks seen in the code over generic items.

```
- [ ] #{n}: {what the dev needs to confirm}
  {What was seen in the code, the risk if it is wrong, how to check.} · [{file}:{line}]({url})
  **Action:** _(filled in by the dev)_
```

## Architecture Review

2–4 questions from a system perspective, chosen per `references/architecture-review-guide.md`. Same format as Domain Review; the first line is the question, and the Action is filled in by the reviewer.

## Acceptance criteria

- Every ❌ finding has a line of code, a concrete scenario and a fix.
- The **Checked against** line lists the documents that were actually compared.
- No part is left empty: it has content or the replacement sentence from the table above.
- Every link opens from the location of the report.
