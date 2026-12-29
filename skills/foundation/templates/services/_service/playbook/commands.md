---
id: PLAYBOOK-{SERVICE}-COMMANDS
type: playbook
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}]
read_when:
  - need to run, build, test, lint or migrate
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Commands

Run from: {directory}

| Task | Command | Notes |
|---|---|---|
| {Install / Run locally / Build / Lint / Test / Migrate} | {command} | {prerequisites; side effects; if not tried yet, say so} |
