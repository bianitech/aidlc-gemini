---
name: retro
version: 2.1.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  AIDLC self-improvement skill: writes a retro log when the user corrects or criticizes output of an aidlc skill, and moves lessons into perspectives when /aidlc:retro is called.
  Keywords: "/aidlc:retro", "aidlc retro", "ghi retro log", "tổng hợp retro log", "cập nhật perspective từ retro",
  "góp ý cho skill aidlc", "dọn perspective".
---

# aidlc:retro

## Overview

Writes a retro log when the user corrects, criticizes, or asks to redo output (documents or code) produced by an aidlc skill (called automatically by the Stop hook, without asking the user); when the user calls /aidlc:retro, it moves lessons from the retro log into the project's perspective files and writes feedback for the plugin owner.

**Do not use when:** a sprint retro meeting, an incident postmortem, "rút kinh nghiệm" (lessons learned) about the project in general — this skill only handles output of aidlc skills and feedback for those skills themselves.

## Path variables

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{retro_dir}` and `{perspective_dir}`.

## Four modes

| Mode | Triggered by | What it does |
|------|--------------|--------------|
| **Log** | Called automatically by the Stop hook, or the user says "ghi retro" | Follow `references/log.md` |
| **Reflect** | The user calls `/aidlc:retro` (any retro request other than "ghi retro", "góp ý" (feedback) and "dọn" (prune)) | Follow the process below |
| **Direct feedback** | The user gives feedback on an aidlc skill (e.g. "the testcase skill should support Gherkin") | Follow § Direct feedback |
| **Prune** | The user asks to prune the perspective (e.g. after upgrading the model) | Follow § Prune perspective |

---

## Reflect process

Each step does one thing. Steps 1–3 only read and decide; files are written only in steps 4–6.

```
1. Collect      → list of issues with status: new      (none: report and STOP)
2. Reclassify   → root_cause/target checked
3. Reconcile    → each lesson group has one action
4. Write perspective
5. Write feedback
6. Update log
7. Report
```

### 1. Collect

Grep `status: new` in `{retro_dir}/*.yml`, then read only the files with matches.

→ No issues: report "No new retro" and STOP.

### 2. Reclassify

The classification was set by Log mode in the middle of the work, so it may be wrong. Review each issue against § Classification in `references/log.md` and remember which issues change `root_cause`/`target`. Do not edit files in this step; step 6 writes them.

### 3. Reconcile

Merge lessons with the same `target` and the same idea (including from multiple log files) into one group. Each group keeps its repeat count and its list of sources `{file}#{id}`. Read the target files (perspective, `{retro_dir}/feedback.md`) and assign each group one action:

| Action | When |
|--------|------|
| `add` | The target file has no equivalent point yet, and the group meets the write threshold (below the table) |
| `wait` | The write threshold is not met yet → do not write, let it accumulate for the next retro |
| `exists` | The perspective already has an equivalent point → do not write |
| `bump` | `feedback.md` already has an entry for the same skill and the same problem → only update **Source** and the count |
| `conflict` | Contradicts an existing point in the perspective → do not write, ask the user in step 7 |
| `skip` | `target: none` |

**Write threshold for perspective** (`target: perspective:<file>`) — the perspective is a guardrail loaded into every skill run, so only write what is certainly useful:

- The lesson is a **project convention or fact** that the user stated explicitly (terminology, level of detail, naming conventions, focus) → write it immediately.
- The lesson is a **recurring AI mistake** (output wrong in this way, so avoid it) → only write it when the group has **3 occurrences** or more, counting issues still at `status: new` from previous retros. Not enough yet → `wait`.

`target: feedback` has no threshold — the repeat count is already reflected in the entry's **Severity**.

### 4. Write perspective

Apply the `add` groups with `target: perspective:<file>` to `{perspective_dir}/<file>`. If the file does not exist, create it with the heading `# Perspective — {artifact}`. Add the lesson to a suitable existing section; if there is none, add it at the end. Lessons that can be checked go into the checklist section.

### 5. Write feedback

Apply the `add` and `bump` groups with `target: feedback` to `{retro_dir}/feedback.md` (create it if missing). The plugin owner collects this file. Each new entry follows this format:

```markdown
## {skill} v{skill_version} — {short title}

- **Type:** skill-gap | not-followed
- **Severity:** high | medium | low
- **Problem:** {how the output was wrong}
- **Evidence:** {evidence, with project data anonymized}
- **Suggested fix:** {file in the skill if identifiable} — {what to add/change}
- **Source:** {file}#{id}, … ({n} times)
```

- **Anonymize project data:** this file leaves the project, so replace customer names, system names, business logic and real data with generic descriptions.
- **Severity:** `high` when the wrong output causes a functional/security bug, or repeats 3 times or more. `low` when it is only about presentation. Otherwise `medium`.
- **`not-followed`:** record where the skill already specifies it. The suggested fix should make that instruction more prominent (move it into Red Flags/Gate, place it near the step that uses it) rather than repeat the instruction.

### 6. Update log

In each log file, write the `root_cause`/`target` changed in step 2 and set `status` according to the action from step 3:

| Action | Write to the issue |
|--------|--------------------|
| `add`, `exists`, `bump` | `status: applied`, `applied_to: <target file>` |
| `skip` | `status: skipped` |
| `conflict`, `wait` | Keep `status: new` so it is handled again next time |

### 7. Report

Short report: the perspective files edited along with the lessons added, the number of new or updated feedback entries, the number of `wait` groups (with their current count), the number of skipped issues, and a question for each `conflict` group.

---

## Direct feedback

Feedback that does not come from a corrected output, so it does not go through the retro log.

1. Identify the skill the feedback is about and the `version` in that skill's `SKILL.md` front-matter. Unclear which skill → ask the user one question.
2. Read `{retro_dir}/feedback.md`: an entry with the same skill and the same problem already exists → update **Source** (add `user, {YYYY-MM-DD}`) and the count; none yet → add an entry following the format in § 5. Write feedback, with **Type:** `skill-gap`, **Evidence:** the user's feedback sentence (with project data anonymized), **Source:** `user, {YYYY-MM-DD}`.
3. Tell the user in one line: the file and the entry written.

---

## Prune perspective

A new model often fixes the old model's mistakes on its own; outdated guardrails only dilute the context.

1. Read the files in `{perspective_dir}/`. For each item of the **AI mistake to avoid** kind, propose `keep` or `delete` with a short reason (e.g. there are still new issues with the same idea in recent retro logs → keep). Items that are a project convention or fact → always keep, do not put them in the list.
2. Present the list to the user. **Only delete the items the user confirms.**
3. Report the files edited and the items deleted.
