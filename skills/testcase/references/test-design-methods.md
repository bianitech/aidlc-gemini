# 4 test case design methods

## Order of application

```
EP → BVA → ST → EG
```

Each method complements the previous one. Apply them sequentially, without skipping steps.

---

## 1. EP — Equivalence Partitioning

### Definition

Divide the input domain into groups (classes) where, within the same class, every value is equally effective at detecting defects. Only 1 representative per class needs to be tested.

### Classification

- **Valid class**: values the system must handle correctly
- **Invalid class**: values the system must reject + show an error message

### Partitioning rules

| Input condition | Valid class | Invalid class |
|-----------------|-------------|-------------------|
| Range [a, b] | Value within [a, b] | < a, > b |
| Set {A, B, C} | Each element | Outside the set |
| Boolean | true, false | Non-boolean |
| Format (e.g., email) | Correct format | Wrong format |
| Required | Has a valid value | Empty, null, undefined |
| Length [m, n] | Within [m, n] | < m or > n |

### Case generation principles

- Multiple valid classes → merge into 1 test case (reduce the count)
- Each invalid class → **its own** test case (isolate the cause)

### Identifying from requirements

Keyword: `phạm vi`, `trong khoảng`, `không vượt quá`, `tối thiểu`, `chỉ chấp nhận`, `bắt buộc`, `format`, `định dạng`

---

## 2. BVA — Boundary Value Analysis

### Definition

Focus testing on the boundaries between equivalence classes — where defects occur most often.

### 3 types of points

- **On Point**: exactly on the boundary
- **Off Point**: just outside the boundary
- **In Point**: any point inside the domain

### Test value table

| Boundary type | Test points | Example (range 1-100) |
|-----------|-----------|---------------------|
| [a, b] closed | a-1, a, b, b+1 | 0, 1, 100, 101 |
| (a, b) open | a, a+1, b-1, b | 1, 2, 99, 100 |
| Max length N | N-1, N, N+1 | — |
| Min length M | M-1, M, M+1 | — |

### Relationship with EP

BVA always comes after EP — take the boundaries of each equivalence class, then test the points around them.

### Identifying from requirements

Keyword: `tối thiểu`, `tối đa`, `không quá`, `ít nhất`, `≤`, `≥`, `<`, `>`, `ký tự`, `độ dài`, `số lượng`

---

## 3. ST — Scenario Testing

### Definition

Simulate real end-to-end usage flows.

### 3 types of flows

| Type | Definition | Default priority |
|------|-----------|-------------------|
| **Basic Flow** | Happy path — the main successful flow | P0 |
| **Alternate Flow** | Valid alternative path that still achieves the goal | P1 |
| **Exception Flow** | Error flow, exception handling | P2 |

### How to determine flows

1. Extract from the requirement: user story, precondition, postcondition, steps
2. Identify branches: `khi`, `nếu...thì`, `ngược lại`, `hoặc`, `thất bại khi`
3. Each branch = 1 scenario test case

### Case generation rules

| Scenario type | Requirement |
|---------------|----------|
| Basic flow | ≥1 case covering the entire main flow |
| Alternate flow | Basic flow + alternative branch |
| Exception flow | Trigger point + error handling |

### Identifying from requirements

Keyword: `bước`, `quy trình`, `flow`, `khi...thì`, `nếu...thì`, `sau khi`, `trước khi`, `điều kiện`

---

## 4. EG — Error Guessing

### Definition

Based on experience, guess where the system may fail. Complements the 3 methods above.

### Common defect patterns

#### Special input

| Type | Test data |
|------|-----------|
| Empty | null, undefined, "", spaces only |
| Special characters | `' " < > & \ / # @ ! $ % ^ * ( )` |
| Extreme | 0, -1, MAX_INT, string of 10000+ characters |
| Injection | `' OR 1=1 --`, `<script>alert(1)</script>` |
| Unicode | Vietnamese, 日本語, emoji 🔥, special Unicode characters |

#### Abnormal operations

| Type | Scenario |
|------|----------|
| Double submit | Click the submit button rapidly in succession |
| Concurrent | 2 tabs/users edit the same record |
| Interrupt | Refresh, close the browser mid-way |
| Skip step | Directly access a later step's URL |
| Back button | Press back after a successful submit |

#### Edge data

| Type | Scenario |
|------|----------|
| Empty list | Page with no data |
| First/Last record | First record, last record |
| Duplicate | Submit duplicate data |
| Referenced data | Delete a record that is being referenced |
| Expired data | Expired data |

### Trigger condition

- High-risk module (many historical defects)
- Input may contain user-generated content
- Feature involves payment/security
- Has concurrent access

---

## Method → Priority mapping

| Priority | Source |
|----------|-------|
| P0 | Basic flow (ST) + core valid class (EP) |
| P1 | Alternate flow (ST) + BVA + main invalid class (EP) |
| P2 | Exception flow (ST) + common EG + negative cases |
| P3 | Edge EG + compatibility + minor UX |

## Design Method Tag

Each test case records the tag of the method used:
- `EP` — Equivalence Partitioning
- `BVA` — Boundary Value Analysis
- `ST` — Scenario Testing
- `EG` — Error Guessing
- Combined: `EP+BVA`, `ST+EG`, etc.
