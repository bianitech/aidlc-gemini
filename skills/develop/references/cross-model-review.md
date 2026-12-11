# Cross-Model Quality Gate — Process Details

## 1. Gate process (3 steps)

After completing a draft (steering file or spec artifact), before presenting it to the user for approval:

1. **Self-Review** — Re-read the output with the prompt below. The caller passes the appropriate checklist into the `=== REFERENCE ===` part.

   ```text
   You are a QA reviewer for an AIDLC artifact. Review the following [artifact type]
   against the provided reference documents.

   Check for:
   - Logical inconsistencies or contradictions
   - Missing edge cases or error paths
   - Terminology drift from the glossary
   - Over-engineering or under-specification
   - Boundary violations (feature content in steering, or project content in spec)
   - Traceability gaps (unreferenced IDs, orphaned rules)

   Return a numbered list of issues with severity (BLOCKER / MAJOR / MINOR).
   If no issues are found, write "No issues detected."

   === ARTIFACT ===
   [paste draft]

   === REFERENCE ===
   [checklist provided by the caller]
   [related steering or upstream spec]
   ```

   - **Preferred:** Spawn a new sub-agent with the prompt above + the artifact + reference documents as input — removes the context bias accumulated during the drafting session.
   - **Fallback:** If the environment does not support sub-agents, the current model reviews itself in the same session.

2. **Resolve** — Fix BLOCKER and MAJOR before presenting to the user. Put MINOR into `Open Questions` or fix inline.

3. **Disclose** — When presenting the artifact to the user, briefly note:
   - Whether self-review was performed (sub-agent or same session)
   - The number of issues found and resolved
   - Which MINOR issues were moved to Open Questions
