# Boundary Cases — Suggestion File

Used to **look up specific boundary values** for each field type in step 2.5 — Case invalid, item c (BVA).

**How to use**: Determine the field type and boundary from the requirement → Look up the table → Take the 4 boundary points: `min-1`, `min`, `max`, `max+1`.

- `min-1` and `max+1` → **Invalid boundary case** (in the Logic > Case invalid group)
- `min` and `max` → **Happy case** (in the Logic > Happy case group)

---

## Number (Integer)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [1, 100] | `0` | `1` | `100` | `101` |
| Range [0, 999] | `-1` | `0` | `999` | `1000` |
| Range [-10, 10] | `-11` | `-10` | `10` | `11` |
| Positive only (>0) | `0` | `1` | From spec | — |
| Non-negative (≥0) | `-1` | `0` | From spec | — |

**Special points to test additionally (if not within the ranges above):**
- `0` (zero)
- `-1` (negative one)
- `2147483647` (INT_MAX)
- `2147483648` (INT_MAX + 1, overflow)
- `-2147483648` (INT_MIN)

---

## Number (Decimal / Float)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [0.0, 100.0] | `-0.01` | `0.0` | `100.0` | `100.01` |
| Range [0.01, 99.99] | `0.00` | `0.01` | `99.99` | `100.00` |
| Precision of 2 decimal places | `min - 0.01` | `min` | `max` | `max + 0.01` |

**Special points:**
- `0.1 + 0.2 = 0.30000000000000004` (floating point precision)
- Small negative value: `-0.01`
- Very many decimal places: `1.123456789`

---

## String Length

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Length [3, 50] | 2 characters | 3 characters | 50 characters | 51 characters |
| Length [0, 255] | — | 0 characters (empty) | 255 characters | 256 characters |
| Length [1, 100] | 0 characters (empty) | 1 character | 100 characters | 101 characters |

**Notes:**
- String length min = the min boundary value: test with exactly that number of characters
- Use ordinary representative characters (a-z, A-Z, 0-9) for boundary data
- Also test with multi-byte characters (Vietnamese, Japanese) if the field supports Unicode — 1 Unicode character may take 2-4 bytes but is usually counted as 1 character

---

## Date Range

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Date [2024-01-01, 2024-12-31] | `2023-12-31` | `2024-01-01` | `2024-12-31` | `2025-01-01` |
| From today onward | Yesterday | Today | From spec or unlimited | — |
| Future not accepted | — | — | Today | Tomorrow |

**Special dates to test:**
- End-of-month dates: 28, 29, 30, 31 (depending on the month)
- End of February: `2024-02-29` (leap year), `2023-02-28` (non-leap year)
- First/last day of the year: `2024-01-01`, `2024-12-31`
- Timezone boundary: dates that include a timezone change (if the system is multi-timezone)

---

## Time (hour:minute)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [08:00, 17:00] | `07:59` | `08:00` | `17:00` | `17:01` |
| [00:00, 23:59] | — | `00:00` | `23:59` | — |

**Special points:**
- `24:00` (invalid per ISO)
- `12:00 AM` vs `12:00 PM` (when using 12h format)
- Midnight: `00:00` and `24:00`

---

## Quantity / Count

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Cart [1, 99] items | `0` | `1` | `99` | `100` |
| Upload [1, 10] files | `0` | `1` | `10` | `11` |

---

## Percentage

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [0%, 100%] | `-1%` | `0%` | `100%` | `101%` |
| [1%, 99%] | `0%` | `1%` | `99%` | `100%` |

---

## File Size

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Max 10 MB | 9.99 MB | — | 10 MB (10,240 KB) | 10 MB + 1 byte |
| Max 5 MB | 4.99 MB | — | 5 MB (5,120 KB) | 5 MB + 1 byte |
| Min 1 KB (empty files not accepted) | 0 byte | 1 KB | — | — |

**Note:** 1 MB = 1,024 KB = 1,048,576 bytes (binary) or 1,000,000 bytes (decimal) — check the spec to know which definition the system uses.

---

## Pagination

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Page size [10, 100] | `9` | `10` | `100` | `101` |
| Page number starting from 1 | `0` | `1` | Total pages | Total pages + 1 |

---

## How to apply

1. Identify fields with range/length/size constraints from the requirement
2. Look up the matching table → take the 4 boundary values
3. Create invalid test cases for `min-1` and `max+1`
4. Create happy case test cases for `min` and `max` (in step 2.5 — Happy case)
5. Assign the `BVA` tag to the Design Method of these cases
