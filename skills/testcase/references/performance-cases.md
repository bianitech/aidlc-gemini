# Performance Cases — Suggestion File

Used to generate the **Performance group** (step 2.6).

Only apply when the feature has explicit performance requirements, high traffic, or processes large data. Skip if the spec does not mention performance.

---

## Page Load Time

| Case | Description | Typical benchmark | Priority |
|------|-------|----------------------|----------|
| First load of the main page (cold load) | Load the page with an empty cache | < 3s | P1 |
| Load the page after caching | Second load onward | < 1s | P2 |
| Load the page on a slow connection | Simulate 3G (1-2 Mbps) | < 8s | P2 |
| Time to Interactive (TTI) | Time until the user can interact | < 5s | P1 |

> If the spec has a specific SLA (e.g., "page loads within 2s") → use that threshold instead of the benchmark above.

---

## API Response Time

| Case | Description | Typical benchmark | Priority |
|------|-------|----------------------|----------|
| Search/filter API with a medium dataset | Response time with a normal dataset | < 500ms | P1 |
| Search/filter API with a large dataset | Dataset of 100K+ records | < 2s | P1 |
| Simple form submit API | POST request without heavy processing | < 1s | P1 |
| Report/export generation API | Process and generate a file | < 10s or async | P2 |

---

## Large Dataset Handling

| Case | Description | Priority |
|------|-------|----------|
| List with 1000+ records | Correct pagination, no crash, acceptable load time | P1 |
| Search in a large dataset | Search with a keyword → results within the SLA time | P1 |
| Export all records | Export 10K+ records → no timeout, correct file | P2 |
| Display a large file attachment | Preview or download a 100MB+ file | P2 |
| Import a large file | Import a CSV with 10K+ rows → processed correctly, no crash | P2 |

---

## Concurrent Users

| Case | Description | Priority |
|------|-------|----------|
| N users viewing the list at the same time | Concurrent load, no interference with each other | P2 |
| N users submitting the form at the same time | Race condition, no duplicates created | P2 |
| N users searching at the same time | Search does not slow down under concurrency | P2 |
| Spike traffic | Sudden traffic surge in a short time → the system does not crash | P2 |

> N = per the requirement; if none → use a reasonable value from context (e.g., 50 concurrent users)

---

## Pagination & Infinite Scroll

| Case | Description | Priority |
|------|-------|----------|
| Moving from page 1 → page N | Page N load time is not significantly slower than page 1 | P2 |
| Scrolling to the end of a long list | No memory leak, no gradual slowdown over time | P2 |
| Jumping to a middle page (e.g., page 50/100) | Does not have to load all previous pages | P2 |

---

## File Upload & Download

| Case | Description | Priority |
|------|-------|----------|
| Upload a large file (near max size) | Correct progress indicator, completes within a reasonable time | P1 |
| Download a large file | Download does not time out, stable speed | P1 |
| Upload multiple files at once | Concurrent upload, no conflicts | P2 |

---

## Real-time Features (if any)

| Case | Description | Priority |
|------|-------|----------|
| Stable WebSocket connection | Connection does not drop after a long time | P1 |
| Receiving realtime notifications | Latency from trigger → notification displayed | P2 |
| Dashboard auto-refresh | Data refreshes at the correct interval, no memory leak | P2 |

---

## Resource Usage (Client-side)

| Case | Description | Priority |
|------|-------|----------|
| Memory usage during long use | After 1 hour of continuous use → no significant memory leak | P3 |
| CPU spike during processing | Processing a heavy task does not freeze the UI | P2 |
| Battery drain (mobile) | The feature does not cause abnormal battery drain | P3 |

---

## Notes

- Performance cases usually have **no absolute pass/fail** — a threshold from the spec or SLA is needed
- If the spec has no SLA → write the typical benchmark in Notes, do not leave Expected Results empty
- Design Method: `ST` for multi-step tests; `EG` for single-trigger tests
- Usually assign P2 or P3 unless the spec has a specific SLA or the feature is high-traffic → P1
