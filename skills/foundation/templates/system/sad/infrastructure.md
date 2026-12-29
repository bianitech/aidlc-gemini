---
id: SAD-INFRA
type: sad
version: 1.0.0
status: draft
traces: [SAD]
read_when:
  - adding or changing a database, cache, message broker or network
  - changing scalability or fault tolerance
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Infrastructure

## Environments

| Environment | Purpose | Differences from production |
|---|---|---|
| {name} | {purpose} | {differences} |

## Infrastructure components

| Component | Technology | Used for | Scaling | On failure |
|---|---|---|---|---|
| {name} | {technology} | {service, purpose} | {how it scales} | {impact and fault tolerance mechanism} |

## Communication

| From | To | Protocol | Synchronous | Notes |
|---|---|---|---|---|
| {service} | {service or SRD-EXT-NNN} | {REST / gRPC / event} | {Yes / No} | {timeout, retry} |
