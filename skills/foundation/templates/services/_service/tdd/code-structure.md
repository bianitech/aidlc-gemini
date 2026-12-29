---
id: TDD-{SERVICE}-STRUCTURE
type: tdd
service: {service}
version: 1.0.0
status: draft
traces: [TDD-{SERVICE}]
read_when:
  - creating a new file, directory or module
  - importing between modules
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Source code structure

```text
{Directory tree down to the component type level, using [feature]/ instead of real names}
```

## Component types

| Type | Location | Naming | Responsibility | May import |
|---|---|---|---|---|
| {e.g. service} | {path pattern} | {name pattern} | {what it does, what it does not do} | {component types} |
