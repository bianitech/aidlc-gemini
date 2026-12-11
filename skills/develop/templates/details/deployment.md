---
name: deployment-{project name, kebab-case}
version: 1.0.0
description: Build, packaging and deployment — read when changing build, Docker, CI/CD or deployment environment configuration
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Deployment

## Build & Artifact

<!--
Keep the line matching the project type, delete the rest.
-->

```
Backend:  npm run build → dist/ → Docker image
Frontend: npm run build → dist/ → CDN / static hosting
Mobile:   flutter build apk/ipa → App store
Desktop:  npm run make → out/ → Installer
```

## Deployment Files

```
project-root/
├── Dockerfile
├── Dockerfile.dev
├── docker-compose.yml       # Local dev
└── docker-compose.test.yml  # Test env
```
