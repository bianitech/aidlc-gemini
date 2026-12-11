# Writing principles for review reports

> Finding format, severity labels and how to write links are in `SKILL.md` (§ Finding format, § Output writing rules). This file only covers how to write sentences.

## 1. Goal

The reader understands the issue correctly, understands the consequence, and knows what to do — without having to decode how the AI phrased it. Priority order: **easy to understand → correct and complete → short → keep the right technical context**.

Include only information that helps the reader understand, decide, or act. Do not write to show that the AI has read a lot.

## 2. Write for the reader, do not copy the reasoning process

Each part of the report has its own reader:

| Part | Written from the viewpoint of | Reader | Used to | Already knows |
|------|-------------------------------|--------|---------|---------------|
| Code Review | A reviewer | Dev | Fix findings | The code change; not the issue |
| Domain Review | The author of a checklist for the dev | Dev | Self-check and confirm before creating the MR or merging | The code change |
| Architecture Review | Someone giving hints to the reviewer | Tech lead on the MR, or the dev when not using MRs | Know what to look at from a system-level perspective, decide on the merge | The system; may not have read the diff |

- **Most important thing first:** issue and consequence → necessary explanation → technical details. Do not open with implementation details when the reader does not yet know what the issue is.
- **Do not copy the internal reasoning chain** in the form `A` → `B` → `C`. Write natural sentences, keeping only the steps the reader needs.
- **Do not dump evidence.** If removing a detail still lets the reader understand "what the issue is → why → what needs to be done", remove that detail.
- **Do not mix several layers in one paragraph** (business → DB internals → UI → deployment). If several layers are needed, split sentences in this order: behavior → technical cause → consequence → what needs to be done.

## 3. Sentences

- **One idea per sentence.** Split sentences when moving from current state → exception → consequence → question. Do not join several independent ideas with commas, `;`, "nhưng", "đồng thời".
- **Clear subject, active voice:** say clearly who does what — the system, the function, the DB, the client, the team.

## 4. Terminology and language

- **Keep as-is** common technical terms (`API`, `cache`, `queue`, `GSI`, `RCU`, `endpoint`, `latency`…) and every identifier in code (`is_limit_reached`, `ERR_BUSINESS_DSP_LIMIT_BLOCKED`) — exact to the character.
- **The rest of the sentence uses the output language** for verbs, relations, and behavior descriptions.
- Avoid two opposite mistakes:
  - Mechanical translation: `party` (listening party) → "phòng tiệc".
  - Keeping too much English: "Khi party chưa full, function vẫn scan all pages để accumulate Count." → "Khi phòng còn vắng, function vẫn phải quét toàn bộ các trang để cộng dồn sĩ số."
- **One concept, one name** throughout the report: once you call it "phòng", do not switch to "party", "room"; `Fan` does not switch to `user`; `limit` does not switch to `threshold` — unless it is a different concept.

## 5. Fact, inference, question — say it at the right level

| Type | How to write | Example |
|------|--------------|---------|
| **Fact** — has evidence from code/config/test | State firmly | `prod.yaml` không có `s3.paths.limit`. |
| **Inference** — a derived consequence | Conditionally: "khi…", "sẽ… nếu…", "có thể…" | Khi deploy production với config này, handler có thể trả HTTP 500. |
| **Not enough evidence** | A question to confirm | Cần xác nhận RCU có nằm trong budget khi nhiều Fan cùng gọi `check-limit` không. |

- Do not use "chắc chắn", "rất nghiêm trọng", "ảnh hưởng lớn" when the evidence does not prove that level.
- If you have numbers, state them: "thêm ~50ms mỗi item" is better than "có thể chậm".
- **Do not call it a bug when the behavior is not wrong.** Code that is correct but hard to read is ⚠️ Nit/Consider; say clearly "không sai behavior, nhưng…".
- **Consequence** answers "if this happens, what changes?", not a restatement of the implementation ("query nhiều page nên query nhiều page").
- **A good question** has all of: the condition under which it happens + the worrying behavior + the criterion to confirm.
- **A ❌ finding must have a fact and a concrete scenario** (which input/state → which wrong result). Only a question, no fact → not an Code Review finding; put it in Domain Review or Architecture Review (SKILL.md step 3.4).

## 6. Fix suggestions

- Tie it directly to the issue. "Tối ưu DynamoDB" is too generic.
- Structural issue → state a concrete restructuring, preferring approaches that remove components rather than moving complexity elsewhere:
  - Replace a chain of conditions with a typed model or an explicit dispatcher.
  - Merge duplicate branches into one flow.
  - Separate orchestration from business logic.
  - Move feature-specific logic out of the shared module.
  - Use an existing standard helper instead of a hand-written near-duplicate.
  - Delete wrappers that only forward calls without making the API clearer.
- If there is an important trade-off, present a few options, but do not present one option as the conclusion when there is not enough information.

## 7. Examples

Don't — one long sentence, internal reasoning chain, overclaiming, long path:

```markdown
- [ ] #2 ⚠️: Scalability
  - **Hiện trạng:** [`src/check_limit/lambda_function.py:is_limit_reached`](../../../../../../src/check_limit/lambda_function.py#L243) early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng, mỗi call vẫn scan toàn bộ pages GSI để accumulate `Count`, RCU per call ~ Fan connected.
  - **Vấn đề / Rủi ro:** Tải cao sẽ vượt RCU budget.
```

Do:

```markdown
- [ ] #2 ⚠️ **Consider** — Mỗi lần kiểm tra giới hạn phải đọc toàn bộ danh sách Fan khi phòng còn vắng · [lambda_function.py:243](../../../../../../src/check_limit/lambda_function.py#L243)
  `is_limit_reached` dừng sớm khi đủ `limit`. Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ 50/1000 Fan — hàm vẫn quét từng trang của GSI để cộng dồn sĩ số, nên RCU mỗi lần gọi tăng theo số Fan trong phòng. Cần xác nhận mức RCU này có nằm trong budget khi nhiều Fan cùng gọi `check-limit` trước khi connect không.
  **Sửa:** Nếu vượt budget, thay cách đếm bằng một counter cập nhật khi Fan connect/disconnect.
  **Action:** _(dev ghi)_
```

## 8. Self-check before writing

Read each finding aloud. Technically correct but hard to read → rewrite it. The goal is to convey the same insight with the least reading effort without losing accuracy.
