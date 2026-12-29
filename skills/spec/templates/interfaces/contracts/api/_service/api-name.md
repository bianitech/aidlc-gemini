---
id: API-{SERVICE}-{API-NAME}
type: api
service: {service}
version: 1.0.0
status: draft
traces: [{SRS-FEATURE#FR-NN}]
read_when:
  - {calling or modifying} `METHOD /path/{id}`
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# {API name}

`METHOD /path/{id}`

{One sentence: what the API does.}

- **Called by:** {client, service}
- **Permission:** {role, data scope; cite SRD-FN-NNN}

## Request

| Field | Location | Type | Required | Constraints | Meaning |
|---|---|---|---|---|---|
| {name} | {path / query / header / body} | {data type} | {Yes / No} | {constraints, cite the BR if it is a business rule} | {meaning} |

## Response

HTTP {status}

| Field | Type | Nullable | Meaning |
|---|---|---|---|
| {name} | {data type} | {Yes / No} | {meaning} |

## Errors

| HTTP | Error code | When |
|---|---|---|
| {status} | {code} | {condition} |

## Behavior to know

<!-- Remove the lines that do not apply. -->

- **Second call:** {result}
- **Concurrent calls:** {result}
- **Limits:** {rate limit, size}

## Example

{Real request and response, placed in a json code block.}
