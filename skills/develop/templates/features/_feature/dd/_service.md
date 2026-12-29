---
id: DD-{FEATURE}-{SERVICE}
type: dd
service: {service}
version: 1.0.0
status: draft
traces: [BD-{FEATURE}, SRS-{FEATURE}]
read_when:
  - coding or editing {feature name} in {service}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# DD: {Feature name}, {service}

## 1. Approach

{3–5 sentences: which modules take part, which pattern is followed, where the hard part is.}

**Design decisions**

<!-- Record only decisions with two or more options worth considering. None → remove the table. -->

| Decision | Reason | Rejected options |
|---|---|---|
| {what is chosen} | {why} | {option, why it was rejected} |

## 2. Code structure

| File | New / Edit | Responsibility, main functions |
|---|---|---|
| {path} | {New / Edit} | {what it does; function name, input, output when other files call it} |

## 3. Processing

### 3.1 {Flow name} ({FR-NN})

1. {Step, where it is done, BR applied}
2. {Condition not met → error code}

- **Transaction:** {from which step to which step; what happens on an error}
- **Concurrency, repeated calls:** {how to lock or check; the result of the second call}
- **Permissions:** {where they are checked, based on which data}

## 4. Screens

<!-- Frontend and mobile only. -->

| Screen, component | Data, where state is kept | Loading, empty and error states |
|---|---|---|
| {name, UI-NN} | {API, store} | {what is displayed} |

## 5. Data

<!-- Keep if there is a migration, a difficult query or a cache. For columns and indexes, refer to interfaces/databases/. -->

- **Migration:** {order, whether it can run alongside the old code, rollback}
- **Queries to watch:** {query, index used}

## 6. Errors, logs, security

<!-- Record only what differs from or adds to the TDD. None → remove this section. -->

- {content}

## 7. Test

| Target | Case | Type |
|---|---|---|
| {function, API} | {condition and result; cite FR, BR} | {unit / integration / e2e} |
