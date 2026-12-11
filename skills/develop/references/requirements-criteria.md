# Requirements Criteria (embed when drafting requirements.md)

> Applies when writing User Stories and Acceptance Criteria in `requirements.md`. Goal: a document that is easy for people to read, yet precise enough for AI to generate tests and code 1-1. These are content criteria, not a rigid sentence pattern: write natural sentences in the document's language as long as they meet the criteria.

## 1. User Story

| # | Criterion |
|---|---|
| U1 | Write one natural sentence in the document's language, with 3 parts: **actor + what they want + what they achieve**. Non-English documents do not use the "As a / I want to / so that" template |
| U2 | The actor is **always stated**, even when the spec has only one actor, using the exact persona name from `product.md` |
| U3 | Keep the "what they want" part short. If it already matches the title, do not elaborate |
| U4 | The "so that…" part (WHY) is mandatory. It states the outcome or value the user gets, not a restatement of the action |
| U5 | **WHY check:** when facing a case not covered by the criteria, reading the WHY part must tell you which way to go. If it does not, rewrite it |

## 2. Acceptance Criteria

### 2.1. Sentence structure

| # | Criterion |
|---|---|
| C1 | Each criterion is one sentence with 3 parts in order: **condition → subject → outcome**. The condition comes first. A criterion that always holds (no condition) starts with the subject |
| C2 | **One condition:** only one event, or one state, or one error, or one configuration. The only exception: an event occurring within a state is combined as "When [event] while [state]" |
| C3 | **One subject** |
| C4 | **One outcome**, i.e. one thing verifiable in a single test. Details of the same outcome are grouped, e.g. a list of menu items in order. If a different action or a separate test is needed, split it into its own criterion |

### 2.2. Condition

| # | Criterion |
|---|---|
| C5 | Each condition type has **its own marker word**, not shared between types. Errors or exceptions always use the "Error" type's word, even when the error happens like an event |
| C6 | Place the marker according to the natural grammar of the document's language: at the start, at the end, or around the condition clause |
| C7 | The condition is a **full clause** (with subject and predicate), not just a name |
| C8 | If the condition can be described briefly, **state the fact directly** (measurement, action). Use a Glossary term only when the definition is long or repeated many times |

Example markers for Vietnamese:

| Loại điều kiện | Từ đánh dấu |
|---|---|
| Sự kiện | Khi |
| Trạng thái | Trong lúc |
| Lỗi / ngoại lệ | Nếu |
| Cấu hình | Với |

### 2.3. Subject and terminology

| # | Criterion |
|---|---|
| C9 | The subject uses the exact name from the spec's Glossary, or a term from `product.md` (case-insensitive). Do not use pronouns or generic names ("it", "the system", "the screen") |
| C10 | New terms added to the Glossary must be **self-explanatory** in the document's language: readers can roughly guess the meaning without looking it up |

### 2.4. Outcome

| # | Criterion |
|---|---|
| C11 | The outcome is **observable**: what the user sees, or a verifiable state. Do not use subjective adjectives ("correct", "reasonable", "fast") without a number or measurable criterion |
| C12 | Do not use "PHẢI/SHALL"; write with ordinary verbs |
| C13 | References (GBR, other Requirements) go at the end of the sentence, in parentheses. A reference replaces copying the content |

### 2.5. Emphasis

| # | Criterion |
|---|---|
| C14 | Emphasize with **bold** only, no capitalization |
| C15 | Each emphasized phrase carries exactly **one unit of meaning** (one state, one element, one value…), not a whole clause. Two adjacent units of meaning are split into two phrases, not merged into one long phrase |
| C16 | **Emphasize only within the outcome.** The condition (including its marker), subject, connectors and references are written normally |
| C17 | Emphasize phrases carrying information that must be verified, distinguishing this outcome from the current state or other outcomes: resulting action / state (**đóng**, **nổi đè**, **cuộn tới**); form, position, element (**ngăn kéo**, **mép trái**, **nút đóng**); quantitative parameters: measured values, counts, durations (**16px**, **tối đa 3**, **5 giây**); negation, default, scope (**không bị đẩy**, **mặc định**, **chỉ**, **duy nhất**). Do not emphasize secondary descriptive words ("phía sau", "theo chiều ngang") or linking verbs ("mở ra dạng") |
| C18 | **Density:** each criterion usually has 1–3 emphasized phrases. More is fine when every phrase is a detail to verify of the same outcome (C4) and passes the C19 test; do not drop emphasis on information to verify just to keep the count. Signs of over-emphasis to review: the emphasized part is longer than the plain part of the outcome; connectors or prepositions are also emphasized to join phrases into a clause; several emphasized phrases belong to different outcomes (split the criterion per C4) |
| C19 | **Test:** reading only the emphasized phrases of a criterion must convey what to verify; if something is missing, emphasize more. If removing emphasis from a phrase still conveys it, that phrase is over-emphasized |

### 2.6. Consistency

| # | Criterion |
|---|---|
| C20 | Before writing, read the existing `requirements.md` files in the same language in the project and reuse their markers. If none exist, choose them per C5–C6, then keep them fixed throughout the document |

### 2.7. Applied example

> **User Story:** Người dùng muốn mở Outline khi cần, để màn hình hẹp vẫn dành chỗ cho nội dung.
>
> 1. Trong lúc viewport rộng ≤ 960px, Outline **mặc định** **đóng**.
> 2. Khi người dùng mở Outline trong lúc viewport rộng ≤ 960px, Outline **nổi đè** lên nội dung kèm **lớp nền mờ** phía sau, vùng Document **không bị đẩy** sang bên.
> 3. Trong lúc viewport rộng ≤ 640px, Outline mở ra dạng **bảng nổi**, **căn giữa** theo chiều ngang, mép trên cách Tab bar **16px**, có **nút đóng** ở đầu bảng.
> 4. Khi người dùng chạm lớp nền mờ, Outline **đóng**.
> 5. Khi người dùng chạm nút đóng, Outline **đóng**.
> 6. Khi người dùng nhấn Esc, Outline **đóng**.

## 3. Edge case suggestions

For each requirement, consider adding criteria (usually with an Error-type condition) for the following cases if applicable — not mandatory if the component cannot encounter the case:

- Empty, null input, or missing required fields
- Boundary values (min/max, maximum length, 0 items / N items)
- Operation failing midway (network error, transaction rollback)
- Actor without access permission performing the action
- Multiple actors acting on the same data (concurrent access)
- Empty collection/list when displayed
