---
id: OPS-DEPLOYMENT
type: deployment
version: 1.0.0
status: draft
traces: [SAD-INFRA]
read_when:
  - system-wide release or rollback
  - editing CI/CD, adding an environment variable or secret
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Deployment

## Pipeline

| Stage | Triggered when | Task | Configuration file |
|---|---|---|---|
| {name} | {condition} | {task} | {path} |

## Release order

| Step | Service | Task | Condition to move to the next step | Rollback |
|---|---|---|---|---|
| 1 | {service} | {task} | {check} | {how to roll back, or: Cannot be rolled back} |

## Environment variables and secrets

Write only the name and where it is stored, not the value.

| Name | Service | Secret | Stored in |
|---|---|---|---|
| {name} | {service} | {Yes / No} | {storage location} |
