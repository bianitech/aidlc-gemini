# Security Cases — Suggestion File

Used to generate the **Security group** (step 2.7).

Only apply when the feature handles sensitive data, user-generated content, or has access control. Do not apply mechanically — choose cases that fit the spec's actual attack surface.

---

## Input Validation & Injection

| Case | Description | Applies when | Priority |
|------|-------|-------------|----------|
| SQL Injection — basic | `' OR 1=1 --` into a search/filter field | Input field is used in a DB query | P1 |
| SQL Injection — advanced | `'; DROP TABLE users; --` | Input field used in a DB query | P1 |
| XSS — stored | `<script>alert('xss')</script>` into a text field that is saved and displayed again | Field saves and renders user content | P1 |
| XSS — reflected | `<script>alert(1)</script>` in a URL param | URL param is rendered into HTML | P1 |
| XSS — DOM-based | Payload via hash/fragment | SPA with DOM manipulation | P2 |
| Command injection | `; ls -la` in a field | Field value used in a shell command | P1 |
| LDAP injection | `*)(uid=*)` | Field used in an LDAP query | P2 |
| Template injection | `{{7*7}}`, `${7*7}` | Template rendering with user input | P2 |

---

## Authentication & Session

| Case | Description | Priority |
|------|-------|----------|
| Brute force login | Try many passwords in a row → account lock or rate limit | P1 |
| Credential enumeration | Distinguishing "email does not exist" vs "wrong password" leaks information | P1 |
| Session fixation | Inject a session ID before login → after login the session ID is unchanged | P2 |
| Session hijacking via cookie | Cookie without the HttpOnly flag → can be read via JS | P1 |
| CSRF | Form submitted from another domain is not blocked | P1 |
| Expired token still accepted | Use an expired JWT/session | P1 |
| Token in URL | Token passed via URL param → appears in the server log | P2 |
| Logout does not invalidate the server-side session | After logout, reuse the old cookie → still has access | P1 |

---

## Authorization (IDOR & Privilege Escalation)

| Case | Description | Priority |
|------|-------|----------|
| IDOR — read | Change the ID in the URL to view another user's record: `/orders/123` → `/orders/124` | P0 |
| IDOR — update | Send PUT/PATCH with the ID of another user's record | P0 |
| IDOR — delete | Send DELETE with the ID of another user's record | P0 |
| Horizontal privilege escalation | User A accesses resources of User B with the same role | P1 |
| Vertical privilege escalation | Regular user calls an admin API: POST /admin/users | P1 |
| Mass assignment | Send an extra field `role: "admin"` in the request body | P1 |

---

## Data Exposure

| Case | Description | Priority |
|------|-------|----------|
| Sensitive data in the response | API response contains password hash, full card number, SSN unnecessarily | P1 |
| Sensitive data in the URL | Password, token in the query string: `?token=xxxxx` | P1 |
| Sensitive data in logs | Request/response log contains sensitive information | P2 |
| Directory listing | Access `/uploads/` → see the file list | P2 |
| Stack trace in the response | Error 500 returns the full stack trace | P2 |
| Version disclosure | Response header reveals the server/framework version | P3 |

---

## File Upload Security

| Case | Description | Priority |
|------|-------|----------|
| Upload an executable file | Upload `.php`, `.exe`, `.sh` → must not be executed | P1 |
| Upload with a fake Content-Type | `.exe` file with its extension changed to `.jpg` | P1 |
| Path traversal in filename | Filename: `../../etc/passwd` | P1 |
| Upload a malicious image | Image containing an embedded script (EXIF data) | P2 |
| Stored XSS via SVG | Upload an SVG with JavaScript | P1 |

---

## Transport Security

| Case | Description | Priority |
|------|-------|----------|
| HTTP → HTTPS redirect | Access via HTTP → automatically redirected to HTTPS | P1 |
| Mixed content | HTTPS page loads a resource over HTTP | P1 |
| Sensitive API only over HTTPS | API endpoint that receives credentials does not work over HTTP | P1 |

---

## Rate Limiting & Abuse Prevention

| Case | Description | Priority |
|------|-------|----------|
| Rate limit on sensitive API endpoints | Login, register, OTP sending: limited after N requests | P1 |
| Rate limit after exceeding the threshold | Receive HTTP 429, clear message, with retry-after | P1 |
| Account lockout after failed logins | After N failures → account locked, notification email | P1 |

---

## Distinguishing from Permission Cases

| Aspect | Permission case | Security case |
|-----------|----------------|---------------|
| **Perspective** | Legitimate user is denied for lacking permission | Attacker deliberately bypasses access control |
| **Method** | Test via the UI with the proper user | Test via API manipulation, URL tampering |
| **Example** | User with role "Viewer" does not see the Delete button | User sends a DELETE API request with another person's ID |

If a case can be tested from both perspectives → create 2 separate cases (different angle and specific expected result).

---

## Notes

- These are **EG cases** — there is no separate suggestion file by EP/BVA
- Design Method: `EG` for all security cases
- Priority: usually P1 for IDOR, injection; P2 for information disclosure
- For injection: do not only test frontend validation — must test API bypassing the frontend
