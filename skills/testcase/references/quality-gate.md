# Quality Gate Checklist

Go through it at step 5 of the Workflow (after step 4 — Deduplicate). Problems found → **fix them before writing**, do not write the results into the output file.

Format is checked by `scripts/validate_testcase.py` in step 6 — do not check it by hand: TC parses, unique ID, required fields, valid Test Type, valid Status, number of Steps = number of Expected Results, Test Data has no `{...}` placeholder, each Category groups ≥2 cases.

---

## A. Coverage

```
□ Coverage ≥ 95% — each requirement has ≥1 test case
□ All 8 test groups have been considered (have cases or record the reason for skipping in Test Coverage Strategy)
□ No "made-up" test cases outside the requirements
□ Requirements that are not covered → have been added to Open Questions
```

---

## B. Priority

```
□ P0 assigned only to core basic flows or security/money-critical cases
    (Do not assign P0 to every "important" case)
```

---

## C. Test case content

```
□ Each step contains only 1 action (do not combine action + verify)
□ Expected Results: observable + verifiable (not "the system handles it correctly")
□ Title: describes a specific behavior (not "test login correctly", "check valid")
□ Each test case has exactly 1 clear purpose
```

---

## D. Category & Organisation

```
□ Category names in English, Title Case, correct Level1 > Level2 format
□ Test cases with the same Category are placed adjacent in the output
□ Order within the same Category: main case → variant cases → by frequency → natural flow
```

---

## E. Traceability

```
□ Requirement field points correctly to the source requirement
□ Traceability matrix: each requirement ID ↔ complete list of test case IDs
```

---

## F. Deduplication

```
□ No test cases with different titles that test the same behavior
□ The 3 overlap zones have been checked: EP ↔ BVA · Permission ↔ Security · Happy case ↔ Impact
□ Cases that differ only in value (e.g., multiple wrongly formatted emails) have been merged into 1 case
```
