---
id: SRD-ACTORS
type: srd
version: 1.0.0
status: draft
traces: [{source}]
read_when:
  - adding or changing permissions
  - adding a user role
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Actors and permissions

## Actor

| ID | Actor | Description |
|---|---|---|
| {SRD-ACT-NNN} | {name} | {who they are, what they use the system for} |

## Permission matrix

Each cell states the data scope on which the actor may perform the function. `A`: all. `D`: within the unit they are responsible for. `O`: their own. `-`: no permission. For other conditions, add a note below the table.

| Function | {Actor 1} | {Actor 2} |
|---|---|---|
| {SRD-FN-NNN} {name} | {A / D / O / -} | {A / D / O / -} |
