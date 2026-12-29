---
id: SAD-SECURITY
type: sad
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - working with login, authorization, tokens or secrets
  - processing personal or sensitive data
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Security

| Topic | Decision | Applied in |
|---|---|---|
| User authentication | {mechanism, session lifetime} | {component} |
| Permission checks | {in which layer, based on what} | {component} |
| Between services | {token / mTLS / internal network} | {component} |
| Secret | {where stored, how rotated} | {component} |
| Sensitive data | {data types, how they are encrypted, masked, deleted} | {component} |
