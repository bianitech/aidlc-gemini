# Domain: Finance

Banking, fintech, payment, insurance, lending, accounting systems.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | PCI-DSS v4.0, SOX Sections 302/404, AML (BSA), KYC (FinCEN), Basel III |
| Audit Requirement | Mandatory — SOX requires immutable audit trails |
| Data Classification | Financial Account Data, Cardholder Data (CHD), PII |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Audit Trail (SOX)
The system shall maintain an immutable audit log for every CRUD operation on financial data. Log entries contain: user_id, timestamp, action, transaction_id, account_id, amount, outcome. Logs shall not be edited or deleted.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Card Data (PCI-DSS)
The system shall not store the PAN (Primary Account Number) in plaintext outside the CDE (Cardholder Data Environment). Every stored PAN shall be tokenized or encrypted with AES-256.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Encryption
Sensitive data (PII, account, balance) shall be encrypted at-rest (AES-256) and in-transit (TLS 1.2+). Key management via HSM or KMS.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Maker-Checker
Transactions with a value ≥ threshold (configurable) shall go through a maker-checker approval process. The maker cannot approve the transaction they created.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: finance] -->
#### PERF: Transaction Processing
The system shall process and respond to payment transactions within ≤ 200ms at P99 under normal production load.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: finance] -->
#### AVL: Transaction Module
The transaction processing module shall achieve uptime ≥ 99.99% (≤ 52.6 minutes downtime/year), measured on a rolling 12-month basis.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: finance] -->
#### LOG: Financial Transaction
Every financial transaction shall be fully logged: timestamp, user, account_from, account_to, amount, currency, status, approval_chain. Retention ≥ 7 years (SOX requirement).
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Transaction atomicity: ACID — if 1 leg fails, the entire transaction rolls back
- Amount format: always specify currency, decimal places (VND: 0 decimal, USD: 2 decimal)
- Session timeout: ≤ 15 minutes for banking web
- Failed login 5 times → lock the account for 30 minutes
- OTP expires after 3 minutes, maximum 3 incorrect attempts

## Compliance Checklist

- [ ] PCI-DSS: PAN not stored in plaintext
- [ ] SOX: Immutable audit trail, retention ≥ 7 years
- [ ] AML: Unusual transactions flagged for review
- [ ] KYC: Identity verification before opening an account
- [ ] Maker-Checker for high-value transactions
- [ ] Session timeout ≤ 15 minutes
- [ ] AES-256 encryption at-rest for financial data
