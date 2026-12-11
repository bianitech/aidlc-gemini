# Domain: Automotive

Workshop management, vehicle inspection, fleet management, parts inventory, customer portal.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | PCI-DSS v4.0, OBD-II (SAE J1979), VIN (ISO 3779/3780), GDPR, e-invoicing (EFRIS/ZATCA/KRA TIMS) |
| Audit Requirement | PCI-DSS when handling card data, e-invoicing certifications |
| Data Classification | Cardholder Data, Consumer PII, Vehicle ID (VIN, plate), Service History, Parts Inventory Valuation |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: automotive] -->
#### PERF: Workshop Mobile
Status updates and inspection photo uploads shall complete ≤ 30s round-trip on mobile (including network). Camera capture → upload → confirm must be smooth on low-end Android devices.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### PERF: Barcode Scan
Barcode/QR scanning for parts shall recognize within ≤ 2s. Fallback to manual entry when scanning fails.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Payment Tokenization
Card data shall be tokenized via the payment gateway. Card numbers shall not be stored. PCI scope minimization.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Vehicle Data
Vehicle service history and owner info shall be restricted by tenant + role. Technicians only see job cards assigned to them. Customers only see their own vehicles.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Photo Evidence Integrity
Inspection photos shall have metadata: timestamp, GPS (if available), technician_id. Photos shall not be editable after upload (append-only).
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: automotive] -->
#### AVL: Offline Workshop
The workshop bay board and job card updates shall function offline. Sync when a connection is available. Do not block the technician's workflow when internet is lost.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: automotive] -->
#### LOG: Job Card Lifecycle
Every job card status change shall be logged: job_id, timestamp, from_status, to_status, actor, reason. Skipping statuses is not permitted (state machine enforced).
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- VIN: validate format (17 chars, ISO 3779), decode make/model/year
- Odometer: monotonically increasing — flag if the reading decreases
- Job card states: Created → Assigned → In-Progress → QC → Ready → Delivered
- Parts reservation: reserve stock when the estimate is approved, release if cancelled
- Warranty: track the warranty end date, alert when it's about to expire

## Compliance Checklist

- [ ] PCI-DSS: Card data tokenized
- [ ] VIN validation: ISO 3779 format check
- [ ] Odometer monotonicity enforced
- [ ] Job card state machine: no skip-status
- [ ] Photo evidence: immutable after upload
- [ ] E-invoicing: compliant with the local authority (EFRIS/ZATCA/...)
- [ ] Multi-tenant data isolation
