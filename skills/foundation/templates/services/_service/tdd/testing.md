---
id: TDD-{SERVICE}-TESTING
type: tdd
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}]
read_when:
  - writing or editing unit tests, integration tests
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test strategy in code

| Level | Tool | Location, naming | What to test | What to mock |
|---|---|---|---|---|
| Unit | {tool} | {pattern} | {scope} | {scope} |
| Integration | {tool} | {pattern} | {scope} | {scope} |

- **Coverage:** {threshold, or: no threshold set}
- **Test data:** {how to create it, how to clean it up}
