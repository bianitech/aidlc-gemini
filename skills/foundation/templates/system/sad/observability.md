---
id: SAD-OBSERVABILITY
type: sad
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - adding logs, traces, metrics or alerts
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Monitoring

| Type | Tool | Mandatory fields or labels | Retention |
|---|---|---|---|
| Log | {tool} | {e.g. trace ID, user ID} | {duration} |
| Trace | {tool} | {how the trace ID is passed between services} | {duration} |
| Metric | {tool} | {labels} | {duration} |

## Alerts

| Condition | Severity | Sent to |
|---|---|---|
| {threshold, citing SRD-NFR-NNN if there is one} | {severity} | {channel} |
