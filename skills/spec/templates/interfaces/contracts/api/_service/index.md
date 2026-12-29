---
id: API-{SERVICE}
type: api
service: {service}
version: 1.0.0
status: draft
traces: [{SAD or SRS}]
read_when:
  - calling, adding or modifying an API of {service}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# API: {service}

## Common conventions

| Topic | Convention |
|---|---|
| Base path | {base path} |
| Authentication | {mechanism, per SAD-SECURITY} |
| Error format | {structure of the error response} |
| Pagination | {parameters, limits} |
| Time | {format, time zone} |
| Versioning | {how versions are set, how old APIs are retired} |

## API list

<!-- index:start -->
<!-- index:end -->

## Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
