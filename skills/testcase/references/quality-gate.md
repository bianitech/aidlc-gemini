# Quality Gate Checklist

Go through it at step 5 of the Workflow (after step 4 — Deduplicate). Problems found → **fix them before writing**, do not write the results into the output file.

Format and coverage are checked by `scripts/validate_testcase.py` in step 6 — do not check them by hand: TC parses, unique ID, required fields, valid Test Type, valid Status, number of Steps = number of Expected Results, Test Data has no `{...}` placeholder, each Category groups ≥2 cases, requirements not yet covered (when `--source`/`--ids` is given).

---

## A. Coverage

```
□ Coverage per SKILL.md § Requirement ID (only check by hand when the requirement source has no IDs to run `--source`/`--ids`)
□ All 8 test groups have been considered (applicable groups have cases; skipped groups are noted in Test Coverage Strategy only when easily mistaken as in-scope — no obviously irrelevant groups listed)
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
□ Written for testers, in the right language and with foreign-language text annotated per references/writing-principles.md
□ Each test case has exactly 1 clear purpose
```

---

## D. Category & Organisation

```
□ Category names in English, Title Case, correct Level1 > Level2 format
□ Test cases with the same Category are placed adjacent in the output
□ Order per SKILL.md § Category > Order in output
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
□ The 3 overlap zones in SKILL.md step 4 have been checked
□ Cases that differ only in value (e.g., multiple wrongly formatted emails) have been merged into 1 case
```
