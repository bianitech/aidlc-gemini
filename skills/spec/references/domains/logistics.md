# Domain: Logistics

Fleet management, shipment tracking, warehouse, route optimization, supply chain.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | DOT FMCSA, ISO 28000, IATA DGR, C-TPAT, Incoterms 2020 |
| Audit Requirement | DOT and customs compliance audits |
| Data Classification | Shipment Records, Driver Records, Dangerous Goods Manifests, Customs Declarations |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: logistics] -->
#### PERF: Real-time Tracking
The system shall update shipment location within ≤ 30 seconds delay relative to the GPS device. Map rendering ≤ 2s when zooming/panning.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: logistics] -->
#### PERF: ETA Accuracy
ETA predictions shall be accurate within ± 15% of the actual arrival time for 90% of shipments.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: logistics] -->
#### AVL: Tracking System
The tracking module shall achieve uptime ≥ 99.9%. GPS data ingestion shall not lose more than 0.1% of packets within 24h.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: logistics] -->
#### SEC: Chain of Custody
Each handoff (pickup, transfer, delivery) shall have digital proof: timestamp, GPS coordinates, photo evidence, signature. Data shall be tamper-proof (hash chain).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: logistics] -->
#### SEC: Driver Identity
Drivers shall authenticate before receiving a shipment. Identity verification: photo + license number match.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: logistics] -->
#### LOG: Shipment Events
Every status change shall be logged: shipment_id, timestamp, event_type (picked_up, in_transit, delivered, exception), location, actor. Retention ≥ 3 years.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Dangerous goods: mandatory pre-booking check, IATA DGR classification
- Hours of Service: drivers shall not exceed 11h driving / 14h on-duty (DOT FMCSA)
- Temperature-sensitive: alert when the temperature threshold for cold chain is exceeded
- Customs documentation: must be complete before the shipment crosses the border
- POD (Proof of Delivery): mandatory photo + signature for high-value items

## Compliance Checklist

- [ ] DOT: Hours of Service tracking for drivers
- [ ] IATA DGR: Dangerous goods classification check
- [ ] Chain of Custody: Digital proof for each handoff
- [ ] GPS tracking update ≤ 30s delay
- [ ] Customs documents complete before border crossing
- [ ] Temperature monitoring alert for cold chain
- [ ] POD evidence (photo + signature) for high-value shipments
