# Domain: General

Defaults that apply to any domain when there is no specific requirement.

## NFR Defaults

### Security Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Input Validation
The system shall validate and sanitize all user input before processing. SQL injection, XSS, and command injection are not permitted.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: HTTPS
All communication between client and server shall use HTTPS (TLS 1.2+). Plaintext HTTP is not permitted in production.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Authentication Token
Session tokens / JWTs shall have an expiry. Access token ≤ 30 minutes, refresh token ≤ 7 days.
<!-- [END DOMAIN-DEFAULT] -->

### Logging Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Audit Trail
The system shall log the following events: login/logout, changes to important data, permission changes. Log entries contain: user_id, timestamp, action, resource, result (success/fail).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Retention
Logs shall be retained for at least 90 days. Logs shall not be edited or deleted during the retention period.
<!-- [END DOMAIN-DEFAULT] -->

### Availability Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Uptime
The system shall achieve uptime ≥ 99.5% (≤ 43.8 hours downtime/year), measured on a rolling 30-day basis.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Recovery
Upon an incident, the system shall recover within RTO ≤ 4 hours. Maximum data loss RPO ≤ 1 hour.
<!-- [END DOMAIN-DEFAULT] -->

### Performance Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### PERF: Response Time
API response time ≤ 500ms at P95 under normal load. Page load time ≤ 3s on a 4G connection.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Default pagination: 20 items/page, maximum 100 items/page
- Default date format: ISO 8601 (YYYY-MM-DD) for storage, local format for display
- Soft delete instead of hard delete for business data

## Compliance Checklist

- [ ] Input validation for every form field
- [ ] HTTPS enforced
- [ ] Authentication required for protected routes
- [ ] Audit log for CRUD operations on important data
- [ ] Error messages don't expose internal information (stack trace, DB schema)
