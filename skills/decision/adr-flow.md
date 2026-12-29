# ADR: recording a decision

**Used to** let later readers know whether the decision is still in effect, why it was chosen, and when it should be revisited.

**Required input:** the decision, the reason, the rejected options. Take them from the SDD, the RFC or the conversation; if the reason or the rejected options are missing, ask the user; do not infer them from the general advantages of the technology. Constraints the user stated earlier may be used as the reason, and you must ask the user to confirm them when presenting. If the user says no other option was considered, write exactly that.

**Recording an old decision:** code shows what was chosen, not why. Look for the reason in the documents and `git log`, and ask the user. If nobody remembers, write `The reason is no longer known` and describe only the constraints that can be observed today. `decided-at` is the actual date of the decision; if it is unknown, leave it empty and say so in Context.

Follow `templates/decisions/adr/_name.md`, at most about one page; long analysis belongs to the SDD. `read_when` states the work in which someone would unknowingly break this decision. Right: `adding a synchronous call between two services`. Wrong: `learning about message queues`.

**Acceptance criteria:**

- The title is an affirmative sentence that can be understood on its own. Right: `Services send events to each other through RabbitMQ`. Wrong: `Choice of message broker`.
- Every rejected option has a reason tied to the context of the project.
- Consequences include what is lost or the technical debt that must be accepted.
- Must match names specific documents and code, found by searching `{docs_dir}` and the code, not by guessing.
- No open question remains that could change the decision. If one remains, keep `Proposed`. Other questions may stay open.
- The Revisit when condition is derived from the reason and the rejected options; state it when presenting so that the user can confirm it.

## Replace or retire

Do not edit the content of an ADR that is `Accepted`, except for typos, broken links and the conclusion of an Open Question: documents and code already rely on it, and editing in place loses the trace of why things were done differently before. If the user asks "sửa ADR-0003 thành..." / "change ADR-0003 to...", explain in one line and follow this section.

**Replacing with another decision:**

1. Write a new ADR, `supersedes: [ADR-0003]`, whose Context states what has changed so that the old decision is no longer right. The new ADR also copies over the parts of the old one that are still in effect, because the old ADR will cease to be in effect entirely.
2. Find the places that rely on the old ADR: grep `ADR-0003` and the keywords of the decision in `{docs_dir}` (except `changes/archive/`) and the code. Record them in Must match.
3. The old ADR stays `Accepted` until the user approves the new ADR. Only then change the old ADR: `status: Superseded`, `superseded-by: ADR-0007`.

### Retire

When it no longer applies and nothing replaces it, or the proposal is rejected: present to the user the list of places that rely on it (as in step 2); once the user confirms, change to `status: Deprecated` and add one line right below the title, `> Retired on {date}: {reason}` (for a rejected proposal: `> Rejected on {date}: {reason}`). If the user has not given a reason, ask the user.
