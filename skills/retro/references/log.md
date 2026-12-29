# Write a retro log

The Stop hook calls this file when the last turn re-edited a file edited in an earlier turn of a session that used an aidlc skill, or edited code while the whole session has not read the project documents. The user can also request it directly ("ghi retro" / "write a retro log").

**Write silently:** do not ask the user, do not explain. When done, report only one line: `Retro logged: {file path}`. If there is nothing to write, finish without saying anything; except that when the user requested it directly, give the reason in one line.

## When to write

Write when the user's latest message points out that output (documents or code) created by an aidlc skill in this session is wrong, missing something, has something extra or is not what they meant, and the AI has to fix it.

When the hook reports that code was edited before the project documents were read, always write one issue, to track how often this violation happens: `skill: docs-rule`, `artifact`: the code files edited, `what: Edited code before reading the project documents`, `evidence: "Stop hook"`, `root_cause: not-followed`, `target: feedback`.

Do not write when:

- The user changes their mind or adds a requirement. The output is not wrong; the request is just different now.
- The user only asks a question, or approves the output ("ok", "tiếp đi" / "go on").
- The issue is already in this session's log file.

## File

`{session}` is the first 8 characters of the session id provided by the hook; if the user requested it directly and the session id is unknown, use the current time `HHmm`. If `.aidlc/retro/*-{session}.yml` already exists, append the issue to the end of `issues`; if not, create `.aidlc/retro/{YYYY-MM-DD}-{session}.yml`:

```yaml
session: abcdef12
date: 2026-11-04
issues:
  - id: 1
    date: 2026-11-04
    skill: develop/plan-flow         # skill and flow that produced the corrected output
    skill_version: 13.0.0            # version in the frontmatter of the loaded SKILL.md
    artifact: docs/changes/active/bug-021-login/scope.md
    what: Did not check for a null token before proposing a fix
    evidence: "what about the case where the token is null?"
    root_cause: skill-gap            # project-pref | skill-gap | not-followed | one-off
    lesson: List edge cases (null, empty, values close to a threshold) before proposing a fix
    target: feedback                 # perspective:{type} | foundation | feedback | none
    status: new                      # new | applied | skipped; when applied, also add applied_to: {target file}
```

If the user corrects several different points in one turn, write one issue per point.

## Classification

| `root_cause` | When | `target` |
|---|---|---|
| `project-pref` | The project's own way of writing a type of document: level of detail, presentation, focus, things they do not want to see | `perspective:{type}`, e.g. `perspective:srs` |
| `project-pref` | The project's code conventions, libraries, patterns, terminology | `foundation`, because devs also need to read this convention in the TDD, playbook, glossary |
| `skill-gap` | The skill is missing something or is ambiguous; any project using it would hit this | `feedback` |
| `not-followed` | The skill or the project documents already specify it but the AI did not follow it | `feedback` |
| `one-off` | Only true for this feature, or the output got a requirement or business data wrong (e.g. "max 50 characters, not 100") | `none`, and `status: skipped` |

## How to write

- `evidence`: a short verbatim quote of the user's sentence. Do not copy passwords, tokens or customer data.
- `lesson`: one sentence in the form of a rule, usable next time, not tied to a feature name.
- `what`: where the output is wrong, in one sentence.
