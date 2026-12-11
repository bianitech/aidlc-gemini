# NFR Workflow — Process for writing detailed Non-functional Requirements

## Purpose

Additional guidance for when a screen/feature needs **detailed NFRs with specific metrics** — beyond the level of automatic injection from the domain file. This workflow helps the AI agent write verifiable NFRs, without vague wording.

> **When to activate:** Not mandatory for every SRS. Only activate when:
> - The domain requires special compliance (finance, healthcare, government)
> - The screen has high performance requirements (real-time, high concurrency)
> - The user explicitly requests detailed NFRs
> - The screen processes sensitive data (PII, payment, health records)

---

## Phase 1: NFR Source Identification

### 1.1 Gather NFR sources

NFRs do not come out of nowhere — they must have a source. Determine the source for each NFR:

| Source type | Example | Priority |
|-------------|--------|----------|
| Explicit requirement | "Response time < 2s" in the URD | Highest |
| Domain compliance | PCI-DSS, HIPAA, GDPR | High |
| Business goal/success criteria | "Reduce processing time by 50%" | High |
| Risk mitigation | "The legacy system often times out" | Medium |
| Domain default | Read from `./references/domains/{domain}.md` | Low (can be dropped) |
| AI inference | Inferred from context | Lowest — always `[PROVISIONAL]` |

### 1.2 NFR Candidate List

Before writing the official NFRs, list the candidates:

| Candidate ID | Quality category | Statement (draft) | Source | Confidence |
|-------------|-----------------|-------------------|--------|------------|
| NFR-C-01 | Performance | API response ≤ 500ms | [Inferred from finance domain] | medium |
| NFR-C-02 | Security | Encrypt data in transit (TLS 1.2+) | PCI-DSS requirement | high |
| NFR-C-03 | Availability | Uptime ≥ 99.95% business hours | [Domain default] | low |

**Rules:**
- Candidates with `confidence: low` → convert into `[DOMAIN-DEFAULT]` in the SRS, for user review
- Candidates with `confidence: high` → write directly
- Candidates with no metric → **do not write into the SRS**, turn into an OQ

---

## Phase 2: NFR Writing Standards

### 2.1 Anatomy of a Good NFR

Every NFR must have all 5 components:

```
Under [operating context],
the system shall [measurable behavior]
[threshold/metric]
because [source/rationale];
verify by [method].
```

**Example:**

> Under 100 concurrent users during business hours (9AM-5PM),
> the transfer confirmation API shall respond
> within ≤ 500ms at P95,
> because finance domain requires real-time feedback for transactions;
> verify by load test with k6/JMeter simulating peak traffic.

### 2.2 Quality Categories & Checklist

For each category, verify:

#### Performance
- [ ] Has a response time metric (ms, P95/P99)
- [ ] Has a throughput metric (requests/sec, transactions/min)
- [ ] Has an operating context (concurrent users, data volume)
- [ ] Has a verification method (load test tool, scenario)

#### Security
- [ ] Has a standard/compliance reference (PCI-DSS, OWASP, NIST)
- [ ] Has a specific scope (data at rest, in transit, authentication, authorization)
- [ ] Has a verification method (penetration test, security audit, SAST/DAST)
- [ ] Does not use vague words ("secure", "protected" without context)

#### Availability
- [ ] Has an uptime metric (%, SLA tier)
- [ ] Has a time window (24/7, business hours, maintenance window)
- [ ] Has a recovery target (RTO, RPO)
- [ ] Has a verification method (failover drill, monitoring review)

#### Logging & Auditing
- [ ] Has specific event types (login, data change, transaction)
- [ ] Has the data fields to log
- [ ] Has a retention period (days/months)
- [ ] Has a compliance reference if applicable

#### Monitoring & Alerting
- [ ] Has a specific metric (error rate, latency, queue depth)
- [ ] Has a threshold trigger (≥ X within Y minutes)
- [ ] Has an alert level and channel
- [ ] Has an escalation path if applicable

#### Compatibility
- [ ] Has a specific device/browser list
- [ ] Has version support (fully/partially)
- [ ] Has a verification method (cross-browser testing)

---

## Phase 3: Domain-specific NFR Injection

### 3.1 Read the domain file

Once the domain has been detected at STEP 0:

1. Read `./references/domains/{domain}.md`
2. Filter the NFRs relevant to this screen (do not inject all of them)
3. Mark them `[DOMAIN-DEFAULT]`

### 3.2 Filtering logic

Not every NFR in the domain file applies to every screen. Filter by:

| Criterion | Applies when |
|-----------|-------------|
| Performance | The screen has user interaction (form, search, listing) |
| Security — encryption | The screen processes sensitive data (password, payment, PII) |
| Security — auth | The screen has access control |
| Logging | The screen has a write operation (create/update/delete) |
| Monitoring | The screen is on a critical path (login, payment, checkout) |
| Availability | The screen is customer-facing |
| Compatibility | The screen is web-based |

### 3.3 Override rules

- An NFR from an explicit requirement (source: URD/ticket) → **overrides** the domain default
- An NFR from a domain default that contradicts an explicit requirement → **drop the domain default**
- An NFR from a domain default that is not relevant → **do not inject**

---

## Phase 4: Measurability Audit

### 4.1 Banned vague patterns

Review every NFR draft. If it matches one of the following patterns → rewrite it or turn it into an OQ:

| Vague pattern | Rewrite as |
|----------------|---------------|
| "nhanh" / "fast" | ≤ Xms at P95 under Y concurrent users |
| "bảo mật" / "secure" | [specific security control] per [standard] |
| "available" / "sẵn sàng" | ≥ X% uptime in [time window], RTO ≤ Y min |
| "scalable" | Handle X→Y users with ≤ Z% latency increase |
| "reliable" / "ổn định" | Error rate ≤ X% over Y period |
| "user-friendly" | WCAG 2.2 AA compliant, task completion ≤ X clicks |
| "real-time" | Latency ≤ Xms end-to-end |

### 4.2 Metric estimation

When the input does not provide a specific metric, the AI estimates based on:

| Domain | Typical response time | Typical availability | Source |
|--------|----------------------|---------------------|--------|
| Finance (transaction) | ≤ 500ms P95 | ≥ 99.95% | Industry standard |
| Healthcare (record access) | ≤ 2s P95 | ≥ 99.9% | HIPAA operational |
| Retail (checkout) | ≤ 1s P95 | ≥ 99.9% | E-commerce benchmark |
| General (CRUD) | ≤ 2s P95 | ≥ 99.5% | Baseline |

→ Note the estimate + mark `[PROVISIONAL]` + OQ for the user to confirm.

---

## Phase 5: Feed into SRS

| Output | Feeds into SRS section |
|--------|-------------------|
| Official NFR (confidence: high) | Section 5 — write directly |
| Domain-default NFR (confidence: medium) | Section 5 — tag `[DOMAIN-DEFAULT]` |
| Provisional NFR (confidence: low) | Section 5 — tag `[PROVISIONAL]` + OQ |
| NFR with no metric | Section 7 — Open Questions (not written into section 5) |
| Security compliance notes | Section 5 Security + Section 2 BR (if it is a business rule) |

---

## Example output for the "Internal money transfer" screen (domain: finance)

### Performance

#### PERF-01
- **Scenario:** User submits the money transfer form (FR-01) during peak hours (500 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI loading indicator displayed within ≤ 100ms after click.
- **Source:** [PROVISIONAL — finance domain benchmark]
- **Note:** Measured on production, excluding client-side network latency.

### Security

#### SEC-01
- **Category:** Data encryption
- **Requirement:** All data transmitted between client and server must use TLS 1.2+. Payloads containing the OTP and account numbers must be masked in logs.
- **Source:** PCI-DSS requirement 4.1 `[DOMAIN-DEFAULT]`
- **Note:** —

#### SEC-02
- **Category:** Transaction integrity
- **Requirement:** Each money transfer transaction must be atomic — if debiting the source account succeeds but crediting the destination account fails → roll back everything within ≤ 30s.
- **Source:** Finance domain — transaction atomicity `[DOMAIN-DEFAULT]`
- **Note:** —

### Logging & Auditing

#### LOG-01
- **Event:** Transfer created, Transfer completed, Transfer failed
- **Data:** transfer_id, user_id, source_account, dest_account, amount, status, timestamp, IP address
- **Retention:** 7 years (SOX compliance)
- **Source:** SOX requirement `[DOMAIN-DEFAULT]`
- **Note:** Do not log the OTP value. Mask the last 4 digits of the account number in log display.

---

## Notes

- This workflow **supplements**, not replaces, the default domain injection logic in SKILL.md
- If the screen is not on a critical path and there is no explicit NFR request → use the domain defaults directly, no need to run the full workflow
- Output is an internal analysis format — the final result must still follow the section 5 format in the SRS template
