# Deduplication Rules

Apply before outputting the final test cases.

---

## Detecting duplicates

Two cases are considered **duplicates** when **all** of the following factors are the same:

- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (type of input, not the specific value)
- Expected result

**Different wording ≠ different test case.**

---

## Merge Similar Cases

When several cases test the same behavior and differ only in specific values → merge into 1 case, listing the multiple values in Test Data.

### Example

❌ **Duplicate — 3 separate cases:**
```
TC-01: Verify invalid email "abc" is rejected
TC-02: Verify invalid email "abc@" is rejected
TC-03: Verify invalid email "abc.com" is rejected
```

✅ **Correct — 1 merged case:**
```
TC-01: Verify invalid email format is rejected
Test Data: "abc", "abc@", "abc.com"
```

---

## Keep separate (do NOT merge)

Keep cases separate when **any** of the following factors differs meaningfully:

| Differing factor | Reason | Example |
|--------------|-------|-------|
| Role/permission | Behavior differs by permission | Admin deletes vs User deletes |
| Workflow stage | Different processing logic | Delete Draft vs delete Approved |
| Validation rule | Different error message | Empty email → "Required" vs wrong format → "Invalid" |
| Error message | Each message needs to be verified | |
| Business risk/severity | Different impact | Wrong amount (Critical) vs wrong label (Minor) |
| UI vs Backend validation | 2 layers of checks | Frontend block vs Backend 400 |
| Outcome | Different consequence | Submit OK vs Submit rejected |

---

## State Variant Dedup

### Principle

If a business rule has already been verified by a specific test case, do **not** create additional variants that differ only in the initial data state while verifying the same goal.

### Judgment criteria

**Ask: "WHAT does the new test case verify that differs from the existing case?"**
- If you can answer (verifies a different behavior/rule) → KEEP
- If you cannot answer (verifies the same rule, only the data setup differs) → REMOVE

### Example

✅ Already exists:
```
TC-01: Verify system report shows [System] tag
TC-02: Verify custom report does NOT show [System] tag
```

❌ No need to add:
```
TC-03: Verify when only custom reports exist, no [System] tag shown
TC-04: Verify after adding new system report, [System] tag auto-appears
TC-05: Verify after deleting system report, custom report still has no tag
```
→ TC-03/04/05 verify the same rule as TC-01/02, differing only in initial data state.

---

## Scene Modifier Dedup

### Principle

Do not create a new case by adding "when simultaneously", "when mixed", "when coexisting" to an existing case if it verifies the same goal.

### Example

✅ Already exists:
```
TC-01: Verify system reports sort above custom reports
```

❌ No need to add:
```
TC-02: Verify sort order correct when system and custom reports coexist
```
→ "coexist" is exactly the implicit precondition of TC-01. Same assertion.

### Criteria

Remove the modifier ("simultaneously", "mixed", "coexisting") → if the 2 cases have the same core assertion → merge, keep the more clearly worded case.

---

## Quality Check for each remaining case

After dedup, each case must pass 5 questions:

1. **What does it cover?** — Which requirement/business rule/risk?
2. **Can it be executed?** — Are the steps clear, with no guessing needed?
3. **Can it be verified?** — Is the expected result specific and observable?
4. **Is it unique?** — Has no other case already proven the same behavior?
5. **Is a failure valuable?** — If the case fails, does the information help isolate the bug?
