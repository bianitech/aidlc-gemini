---
id: SAD-FLOWS
type: sad
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - editing a flow that passes through two or more services
  - handling errors, retries or data consistency between services
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Main data flows

## {Flow name}

Serves: {SRD-FN-NNN}

```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: step
```

| Failed step | Consequence | Handling | Data after handling |
|---|---|---|---|
| {step} | {consequence} | {retry / compensate / report an error} | {state} |
