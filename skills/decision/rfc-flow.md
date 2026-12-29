# RFC: collecting opinions from the parties

**Used to** let the affected teams know what they have to change, challenge the proposal, and agree or object before the change is made.

**Required input:** a specific proposal, the reason the change is needed now, the affected parties, who must agree, and the feedback deadline. Find the affected parties yourself first (the Services table, the places in the code that call the API, `interfaces/`), then have the user confirm them; ask the user for the reason, who must agree and the feedback deadline. If the user wants to write first and work these out later: record these places as `OQ-NN`.

Follow `templates/decisions/rfc/_name.md`. If there is already an SDD, cite it for the other options; do not copy it.

**Boundaries:** this skill never sends the RFC to anyone on its own. When the writing is done, tell the user which file to send and which questions must be resolved before sending: every question that the proposing side itself must answer, because recipients cannot challenge a proposal that still has blanks. Questions meant for the other parties stay in the RFC.

**Acceptance criteria** (a place that is still `OQ-NN` does not meet them yet; state this when presenting):

- A person from each party can find their own row in Affected parties: what they must do, by when, and what breaks if they do not.
- The proposal is specific enough to be objected to. Right: `Remove API v1 from 2027-03-01, clients calling v1 receive 410`. Wrong: `Gradually standardize the old APIs`.
- There is a way to roll back if things break after the change is applied, or it is clearly stated that rolling back is not possible.
- The approval conditions can be checked: names of the people or parties, the deadline, and how no reply after the deadline is counted.

## Feedback

1. Each objection, question or requested edit is one `FB-NN` row in the Feedback table, recording exactly what was meant and the correct name of the person who raised it. If one person raises several points, split them into separate rows. If it is unclear who raised it, ask the user. An agreement without comments is recorded only in step 4.
2. Propose how to resolve each point (take it, do not take it with a reason, needs clarification) in the chat, and leave it `Open` in the file until the user decides, because the parties read this file and the user is the one who answers them. If the user has already stated how to resolve it, record it right away.
3. For points that are taken, edit the content of the proposal and increase `version` (`docs-conventions.md` § 3), even when it is still `Proposed`. On a minor or major increase, parties that agreed to an older version must confirm again if the edit touches them; tell the user which parties those are.
4. When a party agrees, fill in the version they agreed to in the Approval conditions table. Record it only when the user explicitly says that the party has agreed.
5. Tell the user: the feedback still open, the parties that have not replied yet, and whether the conditions to decide are met.

`Blocking` is feedback whose author does not agree with the RFC unless it is resolved. If it is unclear whether it is blocking, ask the user.
