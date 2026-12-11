# Domain: Productivity

Knowledge management, desktop apps, document management, note-taking, personal tools.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | GDPR (opt-in cloud only), WCAG 2.2 AA, ISO/IEC 25010, ISO/IEC 27001-aligned hygiene |
| Audit Requirement | Privacy self-assessment (DPIA) before shipping a feature that sends data off-device. WCAG conformance is a release gate. |
| Data Classification | User-Owned Content (documents, notes), Catalogue Metadata, Provider Secrets (API keys), AI History & Embeddings |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Cold Start
App cold start ≤ 3s. Catalogue load (≤ 10K items) ≤ 2s. The user should not have to wait before starting to read/write.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Search
Full-text search returns results ≤ 300ms at P95 on a corpus of ≤ 50K documents. Incremental indexing does not block the UI.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Local-First Privacy
By default, all data stays on the local device. Any feature that sends data off-device shall: (1) require explicit opt-in, (2) preview the payload before sending, (3) allow the user to revoke and delete remote data.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: API Key Storage
Provider API keys (AI, cloud services) shall be stored in OS credential storage (Keychain / Credential Manager). Not stored in plaintext in a config file.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Untrusted Documents
When opening a PDF/document from an external source, render it in a sandbox. Do not execute embedded scripts. Do not auto-load external resources.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: productivity] -->
#### AVL: Offline Operation
Core features (reading, writing, searching, organizing) shall work 100% offline. Cloud features degrade gracefully when internet is lost (show cached data, queue actions).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: productivity] -->
#### CMP: WCAG 2.2 AA
Every interface shall be keyboard navigable, screen reader compatible, contrast ≥ 4.5:1, text resizable 200%. Accessibility is a release gate — do not ship if it fails.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: productivity] -->
#### LOG: Local Audit
Log sensitive actions (delete file, share content, change permissions) locally. Logs are not sent to the server without consent. The user can view and clear the local log.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Data portability: export in open format (JSON, CSV, Markdown), no proprietary lock-in
- Destructive operations (delete, bulk edit): shall be reversible (undo/trash) within 30 days
- Auto-save: drafts save automatically at ≤ 5s intervals, no data loss on crash
- AI features: per-tier consent (offline model vs cloud API), no training on user data

## Compliance Checklist

- [ ] Local-first: core features work offline
- [ ] Privacy: explicit opt-in for off-device data
- [ ] WCAG 2.2 AA: accessibility audit passed
- [ ] API keys: stored in OS credential storage
- [ ] Data portability: export in open format
- [ ] Untrusted document: sandboxed rendering
- [ ] Destructive actions: reversible (trash/undo)
