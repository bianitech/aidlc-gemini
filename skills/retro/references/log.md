# aidlc:retro — Write retro log

The Stop hook calls this file when the last turn re-edited a file edited in an earlier turn in a session that used an aidlc skill, or edited code while the whole session has not read steering. The user can also request it directly ("ghi retro").

**Write silently:** do not ask the user, do not explain. When done, report only one line: `Retro logged: {file path}`. If nothing is written, finish without saying anything.

## When to write

Write when the user's latest message points out that output (documents or code) produced by an aidlc skill in this session is wrong, missing something, has something extra, or is not what they meant, and the AI has to fix it.

When the Stop hook reports a **steering violation** (code edited while the session has not read steering) → always write one issue, no user correction needed: `skill: steering-rule`, `artifact`: the edited code files, `what: Edited code without reading steering`, `evidence: "Stop hook: steering not read"`, `root_cause: not-followed`, `target: feedback`. The purpose is to track how often this happens.

Do not write when:
- The user changes their mind or adds a new requirement. The output is not wrong; the request just changed.
- The user only asks a question, or approves the output ("ok", "tiếp đi").
- The issue is already in this session's log file.

## File

- `{retro_dir}`: the `retro_dir` key in `aidlc.config.yml` at the project root. Defaults to `docs/retro`.
- Look for `{retro_dir}/*-{session}.yml`. If it exists, append the issue to the end of `issues`. If not, create `{retro_dir}/{YYYY-MM-DD}-{session}.yml`.

```yaml
session: abcdef12
date: 2026-11-04
issues:
  - id: 1
    date: 2026-11-04
    skill: develop/fixbug            # skill/flow that produced the corrected output
    skill_version: 3.2.0             # version in the front-matter of the loaded SKILL.md
    artifact: docs/specs/auth/details/web/fixbug_login.md
    what: Did not check for a null token before proposing a fix
    evidence: "what about the case where the token is null?"
    root_cause: skill-gap            # project-pref | skill-gap | not-followed | one-off
    lesson: List edge cases (null, empty, boundary values) before proposing a fix
    target: feedback                 # perspective:<file> | feedback | none
    status: new                      # new | applied | skipped
```

If the user corrects several different points in one turn, record each point as a separate issue.

## Classification

| `root_cause` | When | `target` |
|--------------|------|----------|
| `project-pref` | This project's own way of doing things: terminology, level of detail, conventions, focus | `perspective:<file>`, with the file taken from the table in `shared/conventions.md` § Perspective (e.g. `perspective:spec/fixbug.md`) |
| `skill-gap` | The skill is missing something or is ambiguous; any project using this skill would hit it | `feedback` |
| `not-followed` | The skill already specifies it but the AI did not follow it | `feedback` |
| `one-off` | Only true for this feature, or a wrong requirement/business data (e.g. "max 50 characters, not 100"; see `shared/conventions.md` § Perspective) | `none`, and set `status: skipped` |

## How to write

- `evidence`: a short verbatim quote of the user's sentence. Do not copy passwords, tokens or customer data.
- `lesson`: one sentence in rule form, reusable next time, not tied to a feature name.
- `what`: where the output was wrong, in one sentence.
