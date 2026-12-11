# Examples — Good vs Bad

Reference document illustrating correct and incorrect writing for each type of artifact in the SRS.
Read this file when you need to check output quality or are unsure about the format.

---

## Business Rule

> Full BR → FR definitions, rules and patterns: `./br-fr-guidelines.md`.

❌ **Bad — vague, describes the system instead of a rule:**
```
### BR-001
- **Rule:** The system shall handle login in a safe and reasonable way
- **Note:**
```

❌ **Bad — UI behavior in a BR:**
```
### BR-001
- **Rule:** When the user enters the wrong password 5 times, the system displays a popup announcing the account lock.
```

✅ **Good — business rule, clear boundary and reset condition:**
```
### BR-001
- **Rule:** The account is locked for 30 minutes after 5 consecutive wrong password entries. The failed-attempt count is reset to 0 after each successful login.
- **Source:** URD section 3.2 "Security Requirements"
- **Note:** Applies to all login methods.
```

✅ **FR enforcing BR-001 — reference it, do not copy the numbers:**
```
### FR-02
- **Trigger:** User presses "Log in" (UI-03)
- **Main Flow:**
  1. Check the login credentials
  2. If correct → take the user to the Home screen
- **Alternative / Error:**
  - Wrong password → display ERR-001
  - Account is currently locked (per BR-001) → display ERR-002, do not allow login
```

---

## Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submits the form
- **Main Flow:** The system processes the data and returns a result
- **Alternative / Error:** No exceptions
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User clicks the "Register" button (UI-05)
- **Main Flow:**
  1. Check all fields against the validation of UI-01 → UI-04
  2. Submit registration information to the system (email address, password, full name)
  3. If registration succeeds → show the "Registration successful" screen
  4. Send a confirmation email to the registered email address (per BR-003)
- **Alternative / Error:**
  - Email already exists → show ERR-002
  - System error → show ERR-003, record the error event (LOG-01)
  - No response received after 10 seconds → show ERR-004, allow retry
- **Source:** URD section 2.1 "User Registration"
- **Note:** Password must be encrypted before storage (mandatory tech constraint from the security team)
```

---

## UI Component

❌ **Bad — Format field contains CSS style, and multiple sub-elements grouped into 1 UI-NN:**
```
### UI-16
- **Desc:** List item in Coming Next
- **Label:** N/A
- **Value:** album_cover_url (64×64px), date_time (format "YYYY/MM/DD HH:MM ~"), party_title
- **Control type:** list item (tappable)
- **Format:** White card background, 12px corner radius, gray-200 border, shadow-sm, 8px padding, 64×64px thumbnail on the left
- **Behavior:** FR-05 (tap → view party details)
- **Note:** Date format shows full date and time per wireframe.
```

✅ **Good — container + sub-elements separated, Format is data format only:**
```
### UI-16
- **Desc:** Card item in Coming Next list — tappable container holding party information
- **Label:** N/A
- **Value:** N/A (container)
- **Control type:** list item (tappable)
- **Format:**
- **Behavior:** FR-05 (tap → view party details)
- **Note:** White background, 12px corner radius, gray-200 border, shadow-sm, 8px padding

### UI-17
- **Desc:** Party album cover image, displayed on the left of the card
- **Label:** N/A
- **Value:** Party album cover image
- **Control type:** image
- **Format:**
- **Behavior:** N/A
- **Note:** Display size 64×64px, object-fit cover

### UI-18
- **Desc:** Party title
- **Label:** N/A
- **Value:** Party name
- **Control type:** text
- **Format:**
- **Behavior:** N/A
- **Note:**

### UI-19
- **Desc:** Date and time of the party
- **Label:** N/A
- **Value:** Date and time of the party
- **Control type:** text
- **Format:** YYYY/MM/DD HH:MM ~
- **Behavior:** N/A
- **Note:**
```

✅ **Good — single input:**
```
### UI-01
- **Desc:** Email input field for registration
- **Label:** Email
- **Value:** Empty on load. Value entered by the user. If arriving from an invite link → automatically pre-filled with the invited email address.
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Validation:** On blur: Must not be empty → ERR-005<br>On blur: Invalid email format → ERR-006
- **Behavior:** FR-01 (submit registration form)
- **Note:** Autofocus on page load
```

---

## NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** The system shall be fast
- **Requirement:** Respond promptly
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submits the registration form (FR-01) during peak hours (100 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI feedback (loading indicator) shown within ≤ 100ms after click.
- **Note:** Measured on the production environment, excluding client-side network latency.
```

---

## State / Enum — Converting from implementation to UI label

> Displaying a badge is UI behavior → it belongs to UI Behavior / FR, not BR.

❌ **Bad:**
```
### UI-04
- **Behavior:** When state is `ON_AIR`, display a status badge.
```

✅ **Good:**
```
### UI-04
- **Behavior:** When the program is broadcasting, display the "NOW ON AIR" badge.
```

---

## Value — Data meaning, not field name

❌ **Bad:**
```
### UI-05
- **Value:** artistName
```

✅ **Good:**
```
### UI-05
- **Value:** Artist name
```

---

## Technical term → Observable behavior

❌ **Bad:**
```
### FR-04
- **Main Flow:**
  1. Use debounce 500ms on user input to avoid querying too frequently.
```

✅ **Good:**
```
### FR-04
- **Main Flow:**
  1. When the user stops typing for at least 500ms, the system performs the search.
```

---

❌ **Bad:**
```
### BR-011
- **Rule:** Apply FIFO when queue exceeds 1,000 items — removeAt(0) to remove the oldest item.
```

✅ **Good — retention policy, does not describe the mechanism:**
```
### BR-011
- **Rule:** The comment list keeps at most the 1,000 most recent comments.
```

---

## Platform Difference — User experience, not implementation

❌ **Bad:**
```
Android uses removeAt(0), iOS appends to array and truncates.
```

✅ **Good:**
```
Android displays up to 1,000 comments; when the limit is exceeded, the oldest comment disappears automatically.
iOS displays up to 1,000 comments; the newest comment always appears at the top of the list.
```

---

## NFR — User-perceivable metric, not internal metric

❌ **Bad:**
```
### PERF-02
- **Scenario:** Timer interval
- **Requirement:** Timer updates every 200ms.
```

✅ **Good:**
```
### PERF-02
- **Scenario:** Music playback progress bar updates while playing
- **Requirement:** The progress bar updates smoothly (refreshing every 200ms), with no perceived jitter or lag.
```

---

## Source field — Traceability without polluting the requirement

❌ **Bad (function name in Main Flow):**
```
### FR-03
- **Main Flow:**
  1. Call `refreshData()` to reload data.
  2. ViewModel updates state and notifies observer.
```

✅ **Good:**
```
### FR-03
- **Main Flow:**
  1. The system reloads the latest data.
  2. The UI updates to reflect the newly loaded data.
- **Source:** `OnAirViewModel.refreshData()`
```
