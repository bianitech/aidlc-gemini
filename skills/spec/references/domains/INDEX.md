# Domain Knowledge Index

Each domain file provides default NFRs, common business rules, a security baseline, and a compliance checklist to inject into the SRS when the domain is detected.

## How to use

1. AI detects the domain from input/context at STEP 0
2. Read the corresponding domain file
3. Inject relevant items into section 2 (BR) with tag `[DOMAIN-DEFAULT]`; into section 5 (NFR) only when the SRS has Section 5 (there are NFR requirements or the domain mandates it — see `srs-flow.md` STEP 3)
4. User reviews → keep / remove / edit

## Available Domains

| Domain | File | Risk Level | Key Standards |
|--------|------|-----------|---------------|
| General | [general.md](general.md) | Low–Medium | Logging, availability, security baseline |
| Finance | [finance.md](finance.md) | High | PCI-DSS, SOX, AML/KYC |
| Healthcare | [healthcare.md](healthcare.md) | High | HIPAA, HL7/FHIR, FDA 21 CFR |
| Retail | [retail.md](retail.md) | Medium–High | PCI-DSS, GDPR, consumer protection |
| Education | [education.md](education.md) | Medium | FERPA, COPPA, WCAG |
| Logistics | [logistics.md](logistics.md) | Medium | DOT, ISO 28000, IATA DGR |
| Agriculture | [agriculture.md](agriculture.md) | Medium | Uganda DPA, EUDR, GlobalGAP, offline-first |
| Automotive | [automotive.md](automotive.md) | Medium | PCI-DSS, OBD-II, VIN ISO 3779, e-invoicing |
| Government | [government.md](government.md) | High | FISMA, NIST SP 800-53, FedRAMP, Section 508 |
| Productivity | [productivity.md](productivity.md) | Medium | GDPR (opt-in cloud), WCAG 2.2 AA, local-first |
