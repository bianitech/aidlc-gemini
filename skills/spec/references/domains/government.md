# Domain: Government

Citizen portal, case management, document management, procurement, e-government services.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | FISMA (NIST SP 800-53), FedRAMP, Section 508, GDPR / local data sovereignty laws |
| Audit Requirement | Mandatory — FISMA annual assessment, Inspector General audits |
| Data Classification | Controlled Unclassified Information (CUI), Citizen PII, Sensitive But Unclassified (SBU) |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Identity Assurance
Citizen authentication shall meet the appropriate NIST SP 800-63 Identity Assurance Level (minimum IAL2 for sensitive services). MFA is mandatory for government staff.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Data Sovereignty
Citizen data shall be stored in a data center within national territory. No cross-border transfer without a legal basis and approval.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Zero Trust
Every request shall be authenticated and authorized regardless of network location. No implicit trust based on IP range or VPN.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Encryption (FIPS)
Use FIPS 140-2 validated cryptographic modules. AES-256 at-rest, TLS 1.2+ in-transit.
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: government] -->
#### CMP: Section 508 / WCAG
Every citizen-facing interface shall meet Section 508 compliance (WCAG 2.1 Level AA minimum). Keyboard navigable, screen reader compatible, contrast ≥ 4.5:1.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: government] -->
#### AVL: Citizen Services
Citizen-facing services shall achieve uptime ≥ 99.9% during business hours. Planned downtime outside business hours, announced 48h in advance.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: government] -->
#### LOG: Audit Trail (FISMA)
Every access and modification to citizen data shall be logged: user, timestamp, action, resource, result. Logs shall be immutable, retention per policy (minimum 3 years). Continuous monitoring per NIST SP 800-137.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- FOIA: citizens have the right to request records, the system shall support the FOIA workflow
- Case SLA: each case type has its own SLA, alert when approaching the deadline
- Document classification: each document shall be assigned a classification level
- Procurement: transparent bidding, conflict-of-interest check
- Citizen notification: multi-channel (email, SMS, portal inbox)

## Compliance Checklist

- [ ] FISMA: NIST SP 800-53 controls implemented
- [ ] Section 508: WCAG 2.1 AA accessibility
- [ ] Data sovereignty: data stored in-country
- [ ] Identity assurance: NIST SP 800-63 level met
- [ ] MFA: mandatory for government staff
- [ ] FIPS 140-2: validated crypto modules
- [ ] Audit trail: immutable, continuous monitoring
- [ ] FOIA: request handling workflow available
