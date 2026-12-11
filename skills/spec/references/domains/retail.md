# Domain: Retail

E-commerce, POS, inventory, loyalty, omnichannel, store operations.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium–High |
| Key Standards | PCI-DSS v4.0, GDPR/CCPA, WCAG 2.2 AA, consumer protection law |
| Audit Requirement | PCI-DSS scope review, payment evidence, inventory reconciliation |
| Data Classification | Cardholder data, consumer PII, order history, loyalty data, inventory value |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: retail] -->
#### SEC: Payment Tokenization
The system shall not store card data directly. Use payment gateway tokenization. The PAN shall only display the last 4 digits (masked).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### SEC: Consumer Data Protection
The system shall support consumer data rights: viewing personal data, requesting deletion, opting out of marketing. Cookie consent shall display before collecting data.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Checkout
The checkout flow (add to cart → payment confirmation) shall complete ≤ 3s at P95. The cart shall not lose data on a network timeout.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Search & Catalog
Product search shall return results ≤ 500ms at P95 with a catalog of ≤ 100K SKUs.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: retail] -->
#### AVL: E-commerce
The storefront shall achieve uptime ≥ 99.9% during peak sales periods (flash sale, seasonal events). Planned downtime only during off-peak hours.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: retail] -->
#### LOG: Transaction & Inventory
Every purchase/sale/return transaction shall be logged: order_id, timestamp, items, amounts, payment_method, user. Inventory adjustments shall be logged: who, when, item, qty_change, reason.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Price display: always show the price after tax (or clearly state "excl. VAT")
- Stock: purchases not allowed when quantity = 0 (except pre-order)
- Return policy: return window (7/14/30 days), conditions (unused, has receipt)
- Promotion: no stacking multiple coupons unless the rule allows it
- Cart expiry: hold the cart for 30 minutes, release reserved stock after expiry

## Compliance Checklist

- [ ] PCI-DSS: Payment tokenization, no card data stored
- [ ] GDPR/CCPA: Cookie consent, data export/deletion rights
- [ ] Price accuracy: displayed price = charged price
- [ ] Inventory sync: real-time stock level ± 5 minutes
- [ ] Return/refund has an approval workflow
- [ ] Promotion stacking rules enforced
