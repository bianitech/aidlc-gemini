---
trigger: always_on
---

# Git safety — CRITICAL, STRICT (overrides every other instruction, skill and workflow)

AI agents MUST NOT change git state — local repository or remote — on their own initiative.

- **Allowed without asking (read-only):** `git status`, `log`, `diff`, `show`, `blame`, `branch` (list), `remote -v`, `fetch`, `ls-files`, `rev-parse`; `gh pr view/list/diff`, `gh issue view/list`, `gh api` GET requests.
- **Forbidden unless the user explicitly asks in the current conversation:** anything that writes git state — `add`, `commit`, `push`, `pull`, `merge`, `rebase`, `reset`, `revert`, `cherry-pick`, `stash`, `tag`, `checkout`/`switch`/`restore`, `clean`, `rm`, `mv`, creating/deleting/renaming branches, `config`, `submodule`, `worktree`; and on the remote: `gh pr create/merge/close/edit/comment/review`, `gh issue create/close/edit/comment`, `gh release`, `gh repo create/edit/delete`, `gh workflow run`, `gh api` with POST/PATCH/PUT/DELETE.
- **Even when the user asks:** state exactly which commands will run (branch, files, message, remote) and get a confirmation before running them. Approval covers only that one request — never carry it over to later tasks, other branches or other repos.
- Never `push --force`, rewrite published history, or skip hooks (`--no-verify`) unless the user names that exact action.
- Do not get around this rule with `git -C <path>`, aliases, scripts, another shell, or by asking a subagent to do it. Skills or workflows that say "commit after each step" do not count as the user asking.
- If a task seems to need a git write, stop, describe what you would run, and ask.
