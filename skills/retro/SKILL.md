---
name: retro
version: 3.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Improves the aidlc skills themselves: writes a retro log when the user corrects output of an aidlc skill, moves lessons into the project's perspectives, writes feedback for the plugin owner.
  Keywords: "/aidlc:retro", "ghi retro log" / "write retro log", "tổng hợp retro log" / "summarize retro logs", "cập nhật perspective từ retro" / "update perspective from retro", "góp ý cho skill aidlc" / "feedback for an aidlc skill",
  "từ giờ SRS/test case của dự án viết thế này, lưu lại" / "from now on write this project's SRS/test cases like this, save it", "dọn perspective" / "clean up perspectives".
  Do not use for sprint retro meetings, incident postmortems, or lessons learned about the project in general.
---

# aidlc:retro

The user should not have to correct the same output mistake a second time. This skill records the correction, then takes the lesson to the right place: the project's own views into a perspective, the skill's shortcomings into `feedback.md` for the plugin owner.

**Do not use when** (often confused): sprint retro meetings, postmortems, project lessons learned; fixing the wrong output (the skill that created that output does this).

## Locations

| File | Content | Who reads it |
|---|---|---|
| `.aidlc/retro/{YYYY-MM-DD}-{session}.yml` | Retro log of each session | This skill |
| `.aidlc/retro/feedback.md` | Feedback for the aidlc skills | The plugin owner, who knows nothing about the project |
| `.aidlc/perspectives/{type}.md` | The project's view on one type of document; `{type}` as in the frontmatter of that document, and `review` for review results | The aidlc skills, before writing |

How the skills use perspectives: `../../shared/docs-conventions.md` § 8 (relative to this skill's directory).

## Choose the task

| Situation | Action |
|---|---|
| Called by the Stop hook, or the user says "ghi retro" / "write a retro log" | `references/log.md` |
| The user gives feedback on an aidlc skill (e.g. "skill testcase nên hỗ trợ Gherkin" / "the testcase skill should support Gherkin") | § Direct feedback |
| The user states a convention for how to write a type of document and wants to save it for the project | Write it straight into the perspective per § Reflect step 3; if it contradicts what is already there, ask the user. For code conventions: propose `aidlc:foundation` to the user |
| The user asks to clean up the perspectives | § Clean up perspectives |
| Everything else (`/aidlc:retro`, summarizing logs, updating perspectives) | § Reflect |

## Reflect

### 1. Collect and reclassify

Search for `status: new` in `.aidlc/retro/*.yml` and read only the files with matches. If there are none, report "No new retro" to the user and stop.

The classification made when logging was done in a hurry in the middle of other work, so review the `root_cause` and `target` of each issue against `references/log.md` § Classification. For `skill-gap` and `not-followed` issues: search the files of that skill to see whether it is already specified, because these two kinds need different fixes.

### 2. Decide

Merge the lessons with the same `target` and the same idea into one group, keeping the repeat count and the sources `{file}#{id}`. Read the target file, then assign each group one action:

| Action | When | Write to the issue |
|---|---|---|
| `add` | The target file does not have this idea yet | `status: applied`, `applied_to: {target file}` |
| `bump` | `feedback.md` already has an entry for the same skill and the same problem: update Source, the count and Severity | `status: applied`, `applied_to` |
| `exists` | The perspective already has this idea | `status: applied`, `applied_to` |
| `conflict` | Contradicts what is already in the perspective | Keep `status: new`, ask the user |
| `handoff` | `target: foundation` | Keep `status: new`, propose it to the user (step 4) |
| `skip` | Reclassified as `target: none` | `status: skipped` |

**A mistake repeated 3 times or more** (the total count of the entry in `feedback.md`): besides the feedback, also write the lesson into the perspective of that document type, because the project keeps hitting the mistake until the plugin is fixed. Below 3 times, do not write it, because the perspective is loaded into every skill run and unnecessary rules dilute the context.

### 3. Write

- **Perspective:** add to a suitable section; if there is none, add at the end. A new file starts with `# Perspective: {type}`. Write anything that can be checked as a checklist item.
- **Feedback:** add to `.aidlc/retro/feedback.md`; a new file starts with `# Feedback for the aidlc plugin`:

  ```markdown
  ## {skill} v{skill_version}: {short title}

  - **Type:** skill-gap / not-followed
  - **Severity:** high / medium / low
  - **Problem:** {how the output was wrong}
  - **Evidence:** {evidence, with project data anonymized}
  - **Suggested fix:** {file in the skill if identifiable}: {content to add or change}
  - **Source:** {file}#{id}, ... ({n} times)
  ```

  - This file leaves the project: replace customer names, system names, business logic and real data with generic descriptions.
  - Severity `high`: the wrong output causes a functional or security bug, or is repeated 3 times or more. `low`: only about presentation. Everything else, and direct feedback, is `medium`.
  - `not-followed`: state where the skill already specifies it, and suggest making that rule easier to notice instead of writing it once more.
- **Log:** write the changed `root_cause` and `target`, and the `status` per the table in step 2.

### 4. Report

Report to the user: the perspective files edited with the content added; the number of new and updated feedback entries; the number of issues skipped; a question for each `conflict` group. When the user answers a `conflict`: if the user chooses the new way, edit the old item in the perspective and the issue becomes `applied`; if the user keeps the old way, the issue becomes `skipped`. For the `handoff` groups: state each convention and ask the user whether to record it in the TDD, playbook with `aidlc:foundation`; once it is recorded the issue becomes `applied`, and if the user declines it becomes `skipped`.

## Direct feedback

1. Identify the skill and the `version` in the frontmatter of that skill's `SKILL.md`. If it is unclear which skill, ask the user one question. If the skill already has what the user wants, just show the user where it is; if the user still wants to give feedback, record the part that is missing.
2. Write to `feedback.md` in the format above (if there is already an entry for the same problem, update that entry): Type is `skill-gap`, Evidence is the feedback sentence with project data anonymized, Source is `user, {YYYY-MM-DD}`.
3. Tell the user in one line: the file and the entry written.

## Clean up perspectives

Newer models often avoid the mistakes of older models on their own; unnecessary rules only dilute the context.

1. Read the files in `.aidlc/perspectives/`. For each item of the kind "AI mistake to avoid": propose keeping or deleting it, with a reason (e.g. keep it if recent retro logs still show this mistake). Always keep the project's conventions and facts; do not put them in the list.
2. Present the list to the user. Delete only the items the user confirms.
3. Report to the user the files edited and the items deleted.
