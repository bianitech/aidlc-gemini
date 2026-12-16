# Quick Flow (one plan file → implementation)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — see `shared/conventions.md` § Spec directory structure.

## Scope

Quick Flow replaces Spec Flow's full `requirements.md` + `design.md` + `tasks.md` flow with **a single plan file** for small tasks. There are 3 flows:

| Flow | When | Output file | Template |
| --- | --- | --- | --- |
| **fixbug** | Bug/error/crash in existing functionality | `{detail_dir}/fixbug_{bug}.md` | `templates/fixbug.md` |
| **cr** | Small change request (≤ ~30% of existing feature logic) | `{detail_dir}/cr_{cr}.md` | `templates/cr.md` |
| **plan** | Small new feature, no spec yet, full flow not needed | `{detail_dir}/plan_{plan}.md` | `templates/plan.md` |

Names `{plan}` / `{cr}` / `{bug}` (kebab-case) are unique across the whole spec: before creating, check that `{spec_dir}/details/*/` has no file with the same name (`shared/conventions.md` § Derived variables).

The AI stops after creating the plan file and waits for the user to approve before coding (approval gate at Q2).

> **Entry condition:** the sub-flow has been confirmed at SKILL.md step 3 (clarify + explore per § Clarify and explore by sub-flow below). This file handles drafting the plan → approval → implementation → reporting. Plan file already exists → § Update mode.

## Clarify and explore by sub-flow

Used at SKILL.md step 2 when the provisional flow is Quick Flow — supplements the two general clarify and explore steps there.

| Provisional sub-flow | Clarify | Exploration focus |
| --- | --- | --- |
| **fixbug** | Symptoms: how it happens, when, actual input/output · Environment if needed (browser, OS, version) · Related spec/feature to determine `{spec}` | Trace from symptom → root cause · File and line of code to fix |
| **cr** | What exactly changes · Affected functionality/component · Any breaking change for other parts | Read the existing functionality to understand its structure · Estimate the share of logic being changed (~30% threshold in SKILL.md § Decision tree) |
| **plan** | What the feature does, for whom · Special constraints/technical requirements · Which parts of the system it integrates with | Related modules, existing patterns · Where new code needs to be added |

---

## General process (applies to all 3 flows)

```
[SKILL.md steps 2–3: Prerequisite steps + confirm sub-flow]
  → Q1 — Draft the plan file using the matching template
  → Q2 — Approval gate
  → Q3 — Implement after approval
  → Q4 — Final check
  → Q5 — Report results
```

---

### Q1 — Draft the plan file

Before drafting, read the perspective of the flow being run (if present): `{perspective_dir}/spec/fixbug.md`, `{perspective_dir}/spec/cr.md` or `{perspective_dir}/spec/plan.md` — apply per `shared/conventions.md` § Perspective.

**Viewpoint and readers** per flow:
- `plan`: written from the viewpoint of a dev proposing an approach. Primary reader: the plan approver (secondary: the AI executing) — used to approve the approach, then execute it. They know the codebase and the request, and do not know the chosen approach.
- `fixbug`: written from the viewpoint of a dev investigating, following symptom → cause → fix. Primary reader: the tech lead reviewing (secondary: QA retesting) — used to approve the fix; QA knows what to retest and the affected area. They know the system, and do not know this bug and its cause.
- `cr`: written from the viewpoint of a BA / dev describing the change against the original. Primary reader: the CR approver — PM, customer (secondary: dev, QA) — used to decide on approval; dev and QA know what changes. They know the original spec, and do not know the change.

Fill in the template matching the flow completely, per `references/document-conventions.md` (the Quick Flow part).

Declare `projects` in the frontmatter (`shared/conventions.md` § Cross-project documents). Plan touching several projects → one plan file, a `[{project}]` label on each step.

Before presenting to the user, run `scripts/check_doc.py` on the plan file and check it against `references/plan-quality-checklist.md` yourself in the same session — do not spawn a sub-agent (plan files are small and run often). If any item does not pass — fix the plan file first, do not present it until it is clean.

---

### Q2 — Approval gate (mandatory)

Once the plan file is clean, notify:

> _"Done drafting `{file path}`. Take a look and let me know whether I can start?"_

**Stop here** until the user confirms. Do not write code first.

If the user asks for changes to the plan → update the file → notify again → keep waiting.

---

### Q3 — Implementation

> Only perform after the user approves. The plan file is the single source of truth — do not improvise beyond the plan.

1. Re-read the plan file once before starting.
2. Do each step in the order written.
3. Mark `- [x]` in the plan file after each step is complete.
4. At each **Checkpoint**, verify against the stated conditions before moving to the next step.
5. If a problem arises or the plan is not feasible in actual implementation: record it in `Notes` in the plan file and ask the user — do not change the approach on your own.
6. If the plan is found to require breaking steering (naming, stack, folder, security): stop, record the conflict, ask the user.
7. If the scope turns out larger than expected: stop, ask whether to switch to Spec Flow.

---

### Q4 — Final check

After all steps are done, before reporting completion:

1. Review each step in the plan — confirm it was implemented correctly.
2. Run the final verify command if the plan specifies one (lint, test, build).
3. If there is any deviation from the approved plan → notify the user before closing the task.
4. **Move status:** every step in the plan is `[x]` and the verify command passes → set `status: implemented` in the plan file's frontmatter (do not bump `version`). Steps still open or verify not passing → leave `status` unchanged.

---

### Q5 — Report results

A short report, once at the end of the run — after Q4, or after Q2 if the user has not yet allowed implementation:

1. The plan file and the code files edited.
2. Verify results from Q4 (lint, test, build); deviations from the approved plan (if any).
3. Suggested next steps (if the skill is available in the project), listing only steps not yet done:
   - Review with `aidlc:review` in a **new session** for an independent check.
   - Generate test cases with `aidlc:testcase` from the plan file — fixbug/cr: tests that reproduce the bug (regression) and the impact scope; plan: tests for the new feature.

---

## Update mode — editing an existing plan file

Use when `fixbug_{bug}.md` / `cr_{cr}.md` / `plan_{plan}.md` already exists and the user wants to edit the plan, change the requirements, or reports that the fix did not work. Edit in place — do not create a new plan file for the same bug/CR, so the decision history stays in one place.

1. **Read the current plan file** — the steps already `[x]`, `Notes`, `status`.
2. **Check the threshold** — the change touches § New feature classification criteria (SKILL.md), or the CR exceeds ~30% of existing feature logic (excluding test code) → stop, ask whether to switch to Spec Flow.
3. **Edit the plan** — affected steps already `[x]` → untick them, record the reason in `Notes`. Bump `version` per `shared/output-conventions.md` §2; set `status` back to `draft`. A change that makes the plan touch more/fewer projects → fix `projects` and the `[{project}]` labels to match.
4. **Continue the general process** — self-review as in Q1 → Q2 (approval gate) → Q3 from the first unticked step → Q4 → Q5.
