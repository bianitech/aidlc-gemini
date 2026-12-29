---
name: decision
version: 1.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Write and manage technical decision documents: SDD (option analysis), RFC (collecting opinions from several parties), ADR (recording a decision and its reason); decide, replace or retire old decisions.
  Keywords: "ADR", "RFC", "SDD", "viết tài liệu so sánh phương án", "write an option comparison", "ghi lại quyết định kiến trúc", "record an architecture decision", "xin ý kiến các team về đề xuất", "ask teams for feedback on a proposal",
  "ghi phản hồi RFC", "record RFC feedback", "chốt phương án", "decide on an option", "đổi quyết định trong ADR", "change an ADR decision", "thay ADR", "replace an ADR".
  Do not use to write a SAD, TDD, BD, detail design or the solution for a single screen, or to quickly answer "nên dùng A hay B" / "should we use A or B".
---

# aidlc:decision

Keeps the reasons behind important technical decisions, so that people who come later do not reopen the debate from scratch and do not unknowingly break a decision they are not aware of. **The decision maker is always the user or a person the user names**; this skill analyzes, proposes and records.

**Do not use when** (often confused):

- A quick question "nên dùng A hay B" / "should we use A or B": answer in the chat, do not create a file.
- Describing the current architecture or code conventions: `aidlc:foundation`. The solution or detail design of a feature: `aidlc:spec`, `aidlc:develop`.
- Carrying out a decision in code: `aidlc:develop`.

## Documents and readers

| Document | Location in `{docs_dir}/` | Question it answers | Written as | Readers: already know / do not know yet | Read when writing |
|---|---|---|---|---|---|
| SDD | `decisions/sdd/sdd-{NNNN}-{slug}.md` | What options are there, and what are the trade-offs? | Architect | Decision maker: knows the system, does not know each option yet | `sdd-flow.md` |
| RFC | `decisions/rfc/rfc-{NNNN}-{slug}.md` | Do the parties agree with this proposal? | Proposer | Affected teams: know their own part, do not know the context of the proposal yet | `rfc-flow.md` |
| ADR | `decisions/adr/adr-{NNNN}-{slug}.md` | What was decided, and why? | Recorder of the decision | Future devs, AI agents: can read the code, do not know the reason | `adr-flow.md` |

The ADR is the only place that records a decision; the SDD and RFC are only the path to it and are not mandatory. The rules currently in effect are in the SAD and TDD; the ADR keeps the reason.

`templates/` has the same directory tree as `{docs_dir}/`; `_name` corresponds to the real name.

## Process

### 1. Prepare

Read `../../shared/docs-conventions.md` (relative to this skill's directory) and `{docs_dir}/decisions/README.md` if it exists. Search `decisions/` to see whether this problem already has a document. If a request contains several decisions, look up the table separately for each decision. If one message adds information, contains feedback and asks to decide all at once, handle them in exactly that order, so that the decision is considered on the latest version. Take the first matching row:

| Situation | Action |
|---|---|
| Decide on or reject an SDD or RFC; approve an ADR | § Closing a decision |
| Record feedback for an RFC | `rfc-flow.md` § Feedback |
| Want to do something different from an `Accepted` ADR, or retire it | `adr-flow.md` § Replace or retire |
| Edit a document that is still `Proposed` | Edit in place following the corresponding flow file, then do steps 3 and 4 |
| The user names the document type explicitly | The corresponding flow file. If the user calls it an ADR or RFC but has not chosen a direction yet: tell the user in one line and write an SDD. If the direction is chosen and only the transition method is unclear, still write an RFC, propose one method and record the other methods in Other options |
| The decision has already been made and needs to be recorded | `adr-flow.md` |
| There is already a proposal, and several teams need to agree | `rfc-flow.md` |
| Not known yet which option to choose | `sdd-flow.md` |

**Is it worth writing:** it is worth it when reversing the decision would be costly, or when it affects two or more features or two or more services. When in doubt, write it. If it clearly does not qualify, then even when the user names the document type, say so once, propose a more compact place to record it (the DD of the feature, the TDD of the service) and ask the user; if the user still wants it, write it. One decision per document, because later each decision is replaced at a different time.

### 2. Write

- Follow the flow file and the template. `{NNNN}` is the largest number in that directory plus one, starting from `0001`; do not reuse old numbers. `{slug}` is in English and states the topic. If two git branches create the same number, change the number of the one that is not `Accepted` yet.
- The first time a document is created: create `decisions/README.md` from the template in the same turn.
- Do not invent reasons, measurements, costs, decision makers or the opinion of a team. For numbers taken from outside the project, link to the official documentation; for numbers you calculate yourself, write `estimate` with the calculation. If a number cannot be verified, put it in Open Questions.
- If the proposal or what the user says differs from approved documents (SRD, SAD, BD, `interfaces/`, other ADRs): state it in the document and when presenting to the user, then continue writing, because decision documents usually exist to change something already approved. Stop to ask the user only when that difference changes the comparison result or changes the decision.

### 3. Check

Run `index` and then `check` (`docs-conventions.md` § 6) until there are no errors left within the current scope, then compare against § Acceptance criteria of the flow file. If the script cannot be run, tell the user; do not treat the check as passed.

### 4. Gate

A new document is always at `Proposed`. Present it to the user and stop: the file path, the main content in 2–3 sentences, at most 5 points the user needs to decide. Present an ADR too, even though the user stated the decision earlier, because the content of an ADR is locked once it is `Accepted`.

## Closing a decision

Close a decision only when the user says so explicitly. The user moving on to other work does not close it.

| The user says | Action |
|---|---|
| Chooses an option of an SDD, or decides to go with an RFC that meets its approval conditions | Write an ADR following `adr-flow.md`, leave it at `Proposed`, present it to the user. The SDD and RFC stay `Proposed` until the user approves the ADR |
| Decides to go with an RFC that does not meet its approval conditions yet or still has blocking feedback | State what is missing and stop. If the user decides to go ahead anyway, continue, and record in the ADR who decided and which conditions were not met |
| Approves an ADR | Do the steps below |
| Approves an ADR with requested edits, or with an answer to an Open Question | Edit every related place in the ADR before changing `status`, because the content is locked afterwards. If you edit exactly as the user stated, treat it as approved right away. If you must add content the user has not seen, keep `Proposed` and present the added part to the user again |
| Rejects an SDD, RFC or ADR that is `Proposed` | `status: Deprecated`, record the date and reason per § Retire of `adr-flow.md`. Do not delete the file, so that this proposal is not raised again without the old reason |

When the user approves the ADR:

1. ADR: `status: Accepted`, fill in `deciders`, `decided-at`. If the user does not say who decided, write the user. Source SDD, RFC: `Accepted`, fill in these two fields, and the Conclusion section cites the ADR.
2. If the ADR has `supersedes`: update the old ADR per `adr-flow.md` § Replace or retire.
3. If `decisions/README.md` is still `draft`, change it to `approved`. If the Key decisions table of the SAD already has a row for this decision, fill in the ADR column.
4. Add a line to `{docs_dir}/CHANGELOG.md`, run `index` and `check` again.
5. Tell the user what must be done according to the Must match section of the ADR, with the corresponding skill: SAD, TDD, SRD use `aidlc:foundation`; specifications of parts not coded yet use `aidlc:spec`; code and specifications of parts already coded use `aidlc:develop`. Do not edit those places on your own; if an approved document contradicts the ADR, warn the user: do not code from that document until it has been corrected.
