---
id: TDD-{SERVICE}-NFR
type: tdd
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}, SRD-NFR]
read_when:
  - a change that may affect the performance or availability of the service
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# NFR of the service

| Original requirement | Target of the service | How to achieve it | How to measure |
|---|---|---|---|
| {SRD-NFR-NNN} | {number} | {solution} | {tool, conditions} |
