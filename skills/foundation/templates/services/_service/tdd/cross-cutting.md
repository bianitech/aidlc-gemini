---
id: TDD-{SERVICE}-CROSS-CUTTING
type: tdd
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}]
read_when:
  - handling errors, writing logs, reading config, checking permissions in code
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Cross-cutting

| Topic | How the service does it | Entry point in code |
|---|---|---|
| Authentication, authorization | {how, per SAD-SECURITY} | {file, function} |
| Error handling | {where errors are thrown, where they are caught and converted to a response} | {file, function} |
| Log | {logger, log levels} | {file, function} |
| Config | {the only place allowed to read environment variables} | {file, function} |
