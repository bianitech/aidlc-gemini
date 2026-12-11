---
name: srs-{screen / feature name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which screen/feature is being specified — do not repeat Section 1.2 Scope / Impact content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# SRS: {Screen / feature name}

> **Intended readers:** BrSE, customer, leader.

## 1. Overview

### 1.1 Customer Request

<!-- The core need or change the customer is requesting. Use business language, not implementation details.
     - The business desire or problem to be solved.
     - The audience or function affected.
     Do not repeat this content in subsequent sections. -->

### 1.2 Scope / Impact

<!-- Scope of change:
     - Screens, functions, or modules affected.
     - Existing functions to adjust / new functions to add — at the high-level function level only, do not list individual cases or sub-steps.
     - Related systems / modules that the screen/feature depends on or interacts with (if any).
     - Related data objects or user groups.
     - Content outside scope (if clarification is needed).
     Describe scope and impact only — do not write processing details. -->

### 1.3 Definitions

<!-- Terms, keywords, abbreviations that need explanation in this document. Do not include business logic, FR, or validation here. -->

- **{Term}:** {Definition}

### 1.4 Navigation

- **URL:** <!-- Web only. Leave blank if not applicable -->
- **Menu:** <!-- e.g., Left menu > List product. Leave blank if none -->
- **Screen Flow:** <!-- Navigation between screens/pages. Do not describe UI interactions within the screen. -->

### 1.5 Access Control

- **Authentication:** <!-- Whether login is required -->
- **Authorization:** <!-- Required permissions / role -->

### 1.6 References

<!-- Links to related documents: URD, mockup, other SRS... -->

- 

---

## 2. Business Rules

<!-- Business policies / constraints: what must hold true, independent of the system. This is the ONLY place where business thresholds, limits, and formulas are defined.
     Do not describe what the system/UI does. Do not split BRs by option/case. No business constraints → write "None". -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- Clear scope, conditions, boundary (≥ / >), exceptions. E.g., "Orders with a total value ≥ 10,000,000 VND must be approved by a manager before delivery." --> | <!-- URD section X, ticket #Y, user request, or [ASSUMPTION] --> | |

---

## 3. Screen Specification

<!-- Specify per screen, one sub-section per wireframe in this order: Wireframe → UI Components → Functional Requirements of that screen.
     IDs are numbered continuously across screens (WF-02 continues UI-NN, FR-NN after WF-01), not restarted from 01.
     No wireframe → each screen is still a sub-section, omit the Wireframe table. FRs not tied to any screen (timer, batch, system event) → a final sub-section "Common Processing", containing only the FR table. -->

### 3.1 WF-01: {Screen name}

#### Wireframe

<!-- Reference / Image: use markdown image for images `![Description](wireframes/file.ext)`, markdown link for other formats `[file.ext](wireframes/file.ext)`. HTML: always point to `{name}_marked.html`. -->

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
| FR-01 | <!-- Triggering event/condition. E.g., User clicks the "Save" button (UI-05) --> | 1. <br>2. <br>3. <!-- The last step is an observable result --> | <!-- Behavior when a condition/BR is not satisfied (e.g., reject, display ERR-xxx). Write "No exceptions" if none --> | <!-- URD section X, ticket #Y, user request, or [ASSUMPTION] --> | <!-- Tech constraint if mandatory. Main Flow describes WHAT only, not HOW --> |

### 3.2 WF-02: {Screen name}

<!-- Repeat the 3.1 structure for each screen. -->

---

## 4. Error Messages

<!-- List of messages shared across all screens. The Validation column and FRs only reference the ERR-ID, do not copy the content. -->

| ID | Message | Note |
|----|---------|------|
| ERR-001 | | |

---

## 5. Non-functional Requirements

<!-- Only write when there is a specific requirement. Hide categories with no content. Each NFR must have a specific metric (ms, %, times...). -->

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

<!-- Truly necessary supplementary information: supplementary reference, Technical Appendix (Message Catalog, Resource Key Mapping, Code Reference, Traceability Matrix).
     Do not repeat or rephrase BRs/FRs already fully covered in the main sections. Leave blank if none. -->

---

## 7. Open Questions

<!-- List of unanswered questions and proposals that need user confirmation.
     Each item needs a user answer/decision before the SRS is considered complete. -->

| ID | Question / Proposal | Related to | Answer |
|----|---------------------|------------|--------|
| OQ-01 | | <!-- BR-xx, FR-xx, UI-xx... --> | <!-- Leave blank until resolved --> |
