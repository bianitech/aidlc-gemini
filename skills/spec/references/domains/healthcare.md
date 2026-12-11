# Domain: Healthcare

Hospital, clinic, pharmacy, telehealth, health records, medical devices.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | HIPAA Privacy/Security Rule, HL7 FHIR R4, ICD-10, FDA 21 CFR Part 11 |
| Audit Requirement | Mandatory — all PHI access must be logged |
| Data Classification | Protected Health Information (PHI), PII |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: PHI Access Logging
The system shall log every access to PHI (Protected Health Information): user_id, timestamp, patient_id, data_accessed, action, reason. Log retention ≥ 6 years (HIPAA requirement).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: PHI Encryption
PHI shall be encrypted at-rest (AES-256) and in-transit (TLS 1.2+). Backups containing PHI shall also be encrypted.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: Role-Based Access
Access to PHI shall be based on role + relationship (treating physician, assigned nurse...). Break-the-glass access shall log the reason and notify the admin.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: Session Management
Session timeout ≤ 10 minutes for workstations accessing PHI. Auto-lock screen when idle.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### AVL: Clinical Systems
Clinical systems (EMR, medication ordering) shall achieve uptime ≥ 99.9%. Planned downtime only within the maintenance window (2AM–5AM).
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### LOG: Patient Data Access
Every view/edit/export on a patient record shall be logged: who, when, which patient, what data, why (purpose). Patients have the right to view their own access log.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Patient consent must be recorded before sharing PHI with a third party
- Minimum Necessary Rule: only display the PHI necessary for the current task
- Patients have the right to request an export of their entire health record (Right of Access)
- Medication orders require a double-check (prescriber + pharmacist verify)
- Allergies/alerts must display prominently on every clinical screen

## Compliance Checklist

- [ ] HIPAA: PHI encrypted at-rest and in-transit
- [ ] HIPAA: Access log for every PHI access, retention ≥ 6 years
- [ ] HIPAA: Consent management before sharing PHI
- [ ] HIPAA: Minimum Necessary principle applied
- [ ] HIPAA: Break-the-glass procedure with logging
- [ ] Patients have the right to view the audit log and export data
- [ ] Session timeout ≤ 10 minutes for PHI workstations
