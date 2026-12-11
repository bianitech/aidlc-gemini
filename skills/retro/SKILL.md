---
name: retro
version: 1.1.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  AIDLC self-improvement skill: writes a retro log when the user corrects or criticizes output of an aidlc skill, and moves lessons into perspectives when /aidlc:retro is called.
---

# aidlc:retro

## When to use

Writes a retro log when the user corrects, criticizes, or asks to redo output (documents or code) produced by an aidlc skill (called automatically by the Stop hook, without asking the user); when the user calls /aidlc:retro, it moves lessons from the retro log into the project's perspective files and writes feedback for the plugin owner. Keywords: "retro", "aidlc retro", "tổng hợp retro", "cập nhật perspective từ retro", "rút kinh nghiệm", "ghi retro", "feedback cho skill".

## Path variables

Read `../../shared/conventions.md` (relative to this skill's directory) first. This skill uses `{retro_dir}` and `{perspective_dir}`.

## Two modes

| Mode | Triggered by | What it does |
|------|--------------|--------------|
| **Log** | Called automatically by the Stop hook, or the user says "ghi retro" | Follow `references/log.md` |
| **Reflect** | The user calls `/aidlc:retro` (any retro request other than "ghi retro") | Follow the process below |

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
| `add` | The target file has no equivalent point yet |
| `exists` | The perspective already has an equivalent point → do not write |
| `bump` | `feedback.md` already has an entry for the same skill and the same problem → only update **Source** and the count |
| `conflict` | Contradicts an existing point in the perspective → do not write, ask the user in step 7 |
| `skip` | `target: none` |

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
| `conflict` | Keep `status: new` so it is handled again next time |

### 7. Report

Short report: the perspective files edited along with the lessons added, the number of new or updated feedback entries, the number of skipped issues, and a question for each `conflict` group.
