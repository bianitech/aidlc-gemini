# Domain: Education

LMS, student information system, e-learning, assessment, school management.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | FERPA (20 U.S.C. §1232g), COPPA (15 U.S.C. §6501), WCAG 2.1 AA, Section 508 |
| Audit Requirement | Required for FERPA compliance |
| Data Classification | Education Records (FERPA), Student PII, Child Online Data (COPPA) |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Student Record Confidentiality
The system shall restrict access to education records per FERPA: only "school officials with legitimate educational interest" may access them. Parents/students have the right to view and request amendment of records.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Parental Consent (COPPA)
If a user is under 13, the system shall obtain verifiable parental consent before collecting any personal information.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Data Sharing
Student data shall not be shared with a third party without consent (except for FERPA exceptions: health/safety emergency, judicial order, directory information with opt-out).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: education] -->
#### CMP: WCAG 2.1 AA
Every interface shall meet WCAG 2.1 Level AA: keyboard navigable, screen reader compatible, contrast ratio ≥ 4.5:1, text resizable 200%.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: education] -->
#### AVL: Learning Platform
The LMS shall achieve uptime ≥ 99.5% during school hours (7AM–10PM local time). Submission deadlines shall not be affected by downtime.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: education] -->
#### LOG: Access to Education Records
Every access to education records shall be logged: who, when, which student, what record, purpose. The log shall be available for parent/student review per FERPA.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Grade calculation: clearly define weighting and rounding method
- Late submission policy: clear penalty (% deducted/day, hard/soft deadline)
- Attendance: alert threshold (absent X sessions → notify guardian)
- Academic integrity: plagiarism check before grading
- Directory information: students have the right to opt out of the public directory

## Compliance Checklist

- [ ] FERPA: Education records restricted by role + legitimate interest
- [ ] FERPA: Student/parent has the right to access and request amendment
- [ ] COPPA: Parental consent for users under 13
- [ ] WCAG 2.1 AA: Accessibility audit passed
- [ ] Data sharing: student data not shared with third parties without consent
- [ ] Audit log for access to education records
