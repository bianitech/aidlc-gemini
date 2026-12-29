# Deployment, runbook

**Scope:** matters involving several services (release order, incidents spreading between services) go in `{docs_dir}/operations/`; matters of a single service go in `services/{service}/runbook.md`. If the system has only one service, use only `operations/`.

**Required input:** real configuration (CI/CD pipeline, Dockerfile, IaC, sample environment files) and the SAD if it exists. If there is no configuration yet, stop and tell the user that there is not enough basis to write. For what only operators know (contacts, access rights, dashboard links), ask the user.

**Safety:**

- For secrets, write only the variable name and where it is stored.
- Do not run deploy commands, rollback commands or commands against a real environment to verify them.

**Acceptance criteria:**

- A person on call who has not read the code can still follow it: every step has a specific command or action, with its expected result.
- Commands that lose data or cause a service outage are clearly marked right at that step.
- Every release step has a rollback method, or states clearly that it cannot be rolled back.
- Every incident states its signs, how to confirm it, how to handle it, and when someone else must be notified.
- Commands that have not been tried are clearly marked as not tried yet.
