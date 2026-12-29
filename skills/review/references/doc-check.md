# Checking code against documents

Documents are useful only when they match the running code. This step finds where the two sides differ. When you find a difference, report it in the review results and continue; do not stop to ask.

## What to use as the standard

1. `D-NN` in the `scope.md` of the change, when the scope is `approved` or `implemented`.
2. For the rest, follow the Living Docs: SRS, API contract, table design, and then DD, BD.
3. Documents still in `draft` are not a standard: if the code differs, only raise a question.

## What to check

| Document | Compare with the code |
|---|---|
| SRS | Each FR and BR in scope: conditions, thresholds and comparison operators (`<` or `≤`), error branches, order of checks, exact message text, permissions |
| API contract | Method, path, field names and types, required or not, nullable or not, HTTP status, error codes |
| Table design | Migration and model: column names, types, null, defaults, indexes, foreign keys, unique |
| DD | Transaction scope, locking, retry, responsible component |
| `scope.md` | Whether the code does everything in scope and only what is in scope |

Compare by reading both sides for each item; do not conclude from function names or test names.

## Conclusion

| Situation | Resolution |
|---|---|
| Code differs from the standard | ❌ Required (Critical if the consequence is at that level). **Fix:** fix the code; if the change is intentional, get the user's approval and add a `D-NN` first |
| Clearly wrong logic, even when the documents do not mention it | Rate it like an ordinary logic error; no document is needed as a basis |
| Code changes behavior, a contract or a table without a `D-NN`, and the documents do not describe it yet | ❌ Required when there is a change, because closing the change would miss the documents. Without a change: ⚠️ Consider, state which documents need to be updated |
| An FR or `D-NN` in scope has no code yet | ❌ Required if the change is already `implemented`; if work is still in progress, record it in Not checked |
| There is a `D-NN`, but another document that must also change was missed (DD, BD) | ⚠️ Consider |
| The documents do not mention it, and it is unclear which behavior is right | A question for the dev in Domain Review, not an error |
| Two documents contradict each other | Present both sides and ask the user; do not choose on your own |
| The difference existed before this change | ⚠️ Pre-existing |

Record the documents compared (with versions) in the **Checked against** line. If there are no documents to compare, state that too, so that the reader knows this part has not been checked.
