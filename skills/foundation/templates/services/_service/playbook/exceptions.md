---
id: PLAYBOOK-{SERVICE}-EXCEPTIONS
type: playbook
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}]
read_when:
  - seeing code that does not follow the common conventions
  - editing a part that is in the exception list
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Intentional exceptions

Do not "fix to match the conventions" in the places below.

| Location | Which convention it deviates from | Reason | When to remove |
|---|---|---|---|
| {path} | {convention} | {reason} | {condition, or: Keep long term} |
