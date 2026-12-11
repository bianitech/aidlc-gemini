# Quality Gate Checklist

Run the entire checklist at step 5 of the Workflow (after step 4 — Deduplicate). If problems are found → **fix them before output**, do not write the results into the output file.

---

## A. Coverage

```
□ Coverage ≥ 95% — each requirement has ≥1 test case
□ All 8 test groups have been considered (have cases or clearly state the reason for skipping):
    □ Navigation
    □ Permission
    □ UI
    □ State / Flow
    □ Logic > Case invalid
    □ Logic > Case error
    □ Logic > Happy case
    □ Performance / Security / Impact (the groups that apply)
□ Each requirement is covered by ≥1 design method (EP/BVA/ST/EG)
□ No "made-up" test cases outside the requirements
□ Requirements that are not covered → have been added to Open Questions
```

---

## B. Priority & Distribution

```
□ P0 within 10–15%
□ P1 within 30–40%
□ P2 within 30–40%
□ P3 within 10–15%
□ No case is missing a Priority
□ P0 assigned only to core basic flows or security/money-critical cases
    (Do not assign P0 to every "important" case)
```

---

## C. Test Case Format

```
□ No placeholders: {email}, {username}, {password}, {value}... — must use concrete data
□ Number of Test Steps = Number of Expected Results (for each case)
□ Each step contains only 1 action (do not combine action + verify)
□ Expected Results: observable + verifiable (not "the system handles it correctly")
□ Title: describes a specific behavior (not "test login correctly", "check valid")
□ Each test case has exactly 1 clear purpose
```

---

## D. Category & Organisation

```
□ Each test case has a valid Category (not empty, correct Level1 > Level2 format)
□ Test cases with the same Category are placed adjacent in the output
□ Each Category groups ≥2 test cases (no single-case categories)
□ Category names in English, Title Case
□ Order within the same Category: main case → variant cases → by frequency → natural flow
```

---

## E. Traceability

```
□ Each test case has a Requirement field pointing correctly to the source requirement
□ Traceability matrix: each requirement ID ↔ complete list of test case IDs
□ No orphan test cases (not pointing to any requirement)
```

---

## F. Deduplication (spot-check)

```
□ No test cases with different titles that test the same behavior
□ The 3 overlap zones have been checked:
    □ EP ↔ BVA in Logic > Case invalid
    □ Permission ↔ Security
    □ Happy case ↔ Impact
□ Data-merged cases (e.g., multiple invalid email formats merged into 1 case) are merged correctly
```

---

## Handling problems found

| Severity | Problem | Action |
|--------|--------|-----------|
| **Severe** | Coverage < 80%, placeholders remaining, missing traceability | Fix immediately before output |
| **Medium** | Distribution P0 > 20% or < 5%, category errors | Fix before output |
| **Minor** | Some case titles not specific enough, category order | Fix if possible, note it if not |

Quality gate results are **not written into the output file**.
