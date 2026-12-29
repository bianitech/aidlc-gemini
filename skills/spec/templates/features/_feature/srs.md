---
id: SRS-{FEATURE}
type: srs
version: 1.0.0
status: draft
traces: [{SRD-FN-NNN}, {HLR path}, {brief.md path if any}]
read_when:
  - designing, coding or writing test cases for {feature name}
author: {git user.name}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SRS: {Feature name}

> **Intended readers:** BrSE, customer, leader.

## 1. Overview

### 1.1 Customer Request

<!-- The core need or change the customer is requesting. Use business language, not implementation details.
     - The business desire or problem to be solved.
     - The audience or function affected.
     Do not turn each UI detail/processing case into a separate customer request. Do not repeat in subsequent sections. -->

### 1.2 Scope / Impact

<!-- Scope of change:
     - Functions in scope (Scope): new functions to add or existing functions to adjust directly — at the high-level function level only, do not list individual cases or sub-steps.
     - Other screens, functions, or modules indirectly affected (Impact): parts not in the direct request but impacted by the change above (do not repeat functions already listed above; none → drop this item entirely).
     - Related external systems (only when there is interaction with an external system; none → drop this item entirely, do not repeat internal screens/functions).
     - Related user groups.
     - Out of scope (only when needed to avoid misunderstanding: if not explicitly excluded, readers would assume it is in scope; do not list items that are obviously unrelated. None → drop this item entirely).
     Describe scope and impact only — do not write processing details, do not list data objects. -->

### 1.3 Definitions

<!-- Only terms specific to this feature; shared terms are in the glossary of the SRD. None → remove this section. Keep keywords from the input as-is, do not rename/translate them without basis. Do not include business logic, FR, or validation here. -->

- **{Term}:** {Definition}

### 1.4 Navigation

- **URL:** <!-- Web only. Not applicable → remove this line; not known yet → OQ-NN -->
- **Menu:** <!-- e.g., Left menu > List product. None → remove this line; not known yet → OQ-NN -->
- **Screen Flow:** <!-- Navigation between screens/pages. Do not describe UI interactions within the screen. -->

### 1.5 Access Control

<!-- Roles and data scope follow the permission matrix of the SRD: cite SRD-FN-NNN. Add only the conditions specific to this feature. -->

- **Authentication:** <!-- Whether login is required -->
- **Authorization:** <!-- Required permissions / role -->

### 1.6 References

<!-- HLR, brief, mockup, other SRS... -->

- 

---

## 2. Business Rules

<!-- Business policies / constraints: what must hold true, independent of the system. This is the ONLY place where the thresholds, limits, and formulas of the feature are defined. For a rule used by two or more features: cite GBR-NNN of the SRD, do not copy it.
     Do not describe what the system/UI does. Do not split BRs by option/case. No business constraints → write "None". -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- Clear scope, conditions, boundary (≥ / >), exceptions. E.g., "Orders with a total value ≥ 10,000,000 VND must be approved by a manager before delivery." --> | <!-- HLR section X, brief, ticket #Y, user request, or OQ-NN if it is an assumption --> | |

---

## 3. Screen Specification

<!-- Specify per screen, one sub-section per wireframe in this order: Wireframe → UI Components → Functional Requirements of that screen.
     IDs are numbered continuously across screens (WF-02 continues UI-NN, FR-NN after WF-01), not restarted from 01.
     No wireframe → each screen is still a sub-section with WF-NN in its heading, omit the Wireframe table. FRs not tied to any screen (timer, batch, system event) → a final sub-section "Common Processing", containing only the FR table. -->

### 3.1 WF-01: {Screen name}

#### Wireframe

<!-- Reference / Image: use markdown image for images `![Description](assets/file.ext)`, markdown link for other formats `[file.ext](assets/file.ext)`. HTML: always point to `{name}_marked.html`. -->

| ID | Desc | Version | Format | Reference / Image | Note |
|----|------|---------|--------|-------------------|------|
| WF-01 | | | <!-- HTML / IMAGE / Figma / PDF / ... --> | | |

#### UI Components

<!-- Each sub-element with its own Desc/Format/Behavior → create a separate UI-NN row. Format describes data format only, do not write CSS/visual style. -->

| ID | Desc | Label | Value | Control type | Format | Validation | Behavior | Note |
|----|------|-------|-------|--------------|--------|------------|----------|------|
| UI-01 | | | <!-- Data meaning in business language. E.g., "Song name", "Order date". Do NOT use technical field names (userId, roomName...) --> | <!-- text, input, checkbox, dropdown, button, date-picker... --> | <!-- Data format. E.g., YYYY/MM/DD HH:MM, #,###.##. Leave blank if none. Do NOT write CSS --> | <!-- One rule per line `{Trigger}: {Condition} → ERR-xxx`, multiple rules separated by `<br>`. E.g., "On blur: Must not be empty → ERR-001<br>On submit: Maximum 100 characters → ERR-002". Leave blank if the control has no input constraints --> | <!-- Event bound to the element. E.g., FR-01 (click → submit form) --> | |

#### Functional Requirements

<!-- 1 FR = 1 trigger / 1 user goal. Describe WHAT, not HOW. Place the FR under the screen where the trigger occurs.
     Write "per BR-xxx" at the step where the rule applies — do not copy the BR's threshold/condition/formula. -->

| ID | Trigger | Main Flow | Alternative / Error | Source | Note |
|----|---------|-----------|---------------------|--------|------|
| FR-01 | <!-- Triggering event/condition. E.g., User clicks the "Save" button (UI-05) --> | 1. <br>2. <br>3. <!-- The last step is an observable result --> | <!-- Behavior when a condition/BR is not satisfied (e.g., reject, display ERR-xxx). Write "No exceptions" if none --> | <!-- HLR section X, brief, ticket #Y, user request, or OQ-NN if it is an assumption --> | <!-- Tech constraint if mandatory. Main Flow describes WHAT only, not HOW --> |

### 3.2 WF-02: {Screen name}

<!-- Repeat the 3.1 structure for each screen. -->

---

## 4. Error Messages

<!-- Only error messages specific to this feature. For messages used by two or more features: cite MSG-NNN of the common spec. -->

| ID | Message | Note |
|----|---------|------|
| ERR-001 | | |

---

## 5. Non-functional Requirements

<!-- Write only requirements specific to this feature; system-wide NFRs are in the SRD. None → remove Section 5. Remove categories with no content.
     Each NFR has a user-perceivable metric (ms, %, times...), a measurement context and a verification method; no metric yet → OQ. -->

### Performance

| ID | Scenario | Requirement | Note |
|----|----------|-------------|------|
| PERF-01 | <!-- e.g., Load a list of 1000 records --> | <!-- Specific metric. E.g., Response time ≤ 2s --> | |

### Security

| ID | Category | Requirement | Note |
|----|----------|-------------|------|
| SEC-01 | <!-- e.g., Data encryption, Input sanitization --> | | |

### Logging & Auditing

| ID | Event | Data | Retention | Note |
|----|-------|------|-----------|------|
| LOG-01 | <!-- e.g., User login, Record updated --> | <!-- Data to log --> | <!-- Retention period. E.g., 90 days --> | |

### Monitoring & Alerting

| ID | Metric | Condition | Alert Level | Alert Channel | Scope |
|----|--------|-----------|-------------|---------------|-------|
| MON-01 | <!-- e.g., Login failure rate --> | <!-- e.g., fail ≥ 5 times within 10 minutes --> | <!-- Warning / Critical --> | <!-- e.g., Email, Slack --> | |

### Availability

| ID | Requirement | Note |
|----|-------------|------|
| AVL-01 | <!-- e.g., Uptime ≥ 99.9% --> | |

### Compatibility

| ID | Name | Version | Support | Note |
|----|------|---------|---------|------|
| CMP-01 | <!-- Device, Browser name --> | | <!-- Fully / Partially --> | |

---

## 6. Appendix

<!-- Supplementary information the dev needs: resource key, code reference... Do not repeat BRs or FRs. None → remove this section. -->

---

## 7. Open Questions

| ID | Question | Who answers | Status |
|---|---|---|---|
| OQ-01 | {Question} | {Person or role} | {Open / Resolved: conclusion} |
