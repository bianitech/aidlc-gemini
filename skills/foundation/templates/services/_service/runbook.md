---
id: RUNBOOK-{SERVICE}
type: runbook
service: {service}
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - handling an incident or a release of this service only
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Runbook: {service}

## Releasing this service only

| Step | Command | Expected result | Rollback |
|---|---|---|---|
| 1 | {command} | {result} | {how to roll back, or: Cannot be rolled back} |

## Health check

| Check | Command or address | Normal when |
|---|---|---|
| {name} | {command} | {result} |

## Viewing logs and traces

{Address or command, how to filter by trace ID.}

## Incidents

### {Signs}

1. **Confirm:** {command}, result {result showing that it is this incident}
2. **Handle:** {steps; mark **[Data loss]** or **[Service outage]** if applicable}
3. **Check again:** {expected result}
4. **Notify someone else when:** {condition, whom to contact}
