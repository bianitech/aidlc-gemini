---
id: COMMON-SCREENFLOW
type: common-spec
version: 1.0.0
status: draft
traces: [{SRD or SRS}]
read_when:
  - adding a screen or changing navigation
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Screenflow

```mermaid
flowchart LR
    S1[SCR: Screen A] --> S2[SCR: Screen B]
```

| ID | Screen | Application | Entry point | Role | Specification |
|---|---|---|---|---|---|
| {SCR-NNN} | {name} | {web, app} | {menu, previous screen} | {role} | {link to SRS, WF-NN} |
