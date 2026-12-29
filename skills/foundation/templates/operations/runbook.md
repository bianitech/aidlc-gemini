---
id: OPS-RUNBOOK
type: runbook
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - handling an incident that affects several services or where the service is not known yet
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# System-wide runbook

## Narrowing down

| Sign | Suspected service | Read next |
|---|---|---|
| {sign} | {service} | {link to the service runbook} |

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
