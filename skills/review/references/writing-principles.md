# How to write review results

- **Issue and consequence first, technical details after.** A reader who does not know what the issue is does not need to know yet which function calls which.
- **Write the conclusion, do not copy the reasoning process** in the form `A` → `B` → `C`. If the issue, the reason and the fix are still clear without a detail, remove that detail.
- **One idea per sentence, with a clear subject** (the system, the function, the client). One concept, one name throughout the report.
- **Keep as is** common IT terms and identifiers; write the rest in the reader's language, do not mix in half-sentences of English.
- **State the right level of certainty:** with evidence, assert it; write a derived consequence conditionally ("khi hai instance cùng chạy, ..." / "when two instances run at the same time, ..."); without enough evidence, write a question stating what needs to be confirmed. If there are figures, state them.
- **If the code's behavior is not wrong, do not call it an error.** Hard to read is Consider or Nit.
- **Concrete fix:** state what to replace with what. "Tối ưu query" / "Optimize the query" is not enough. Prefer a fix that reduces code over one that moves the complexity elsewhere.

```markdown
Wrong:
- [ ] #2 ⚠️ **Consider**: Scalability
  `is_limit_reached` early-stop khi `total >= limit` nhưng party còn xa ngưỡng thì vẫn scan all pages GSI để accumulate `Count`.

Right:
- [ ] #2 ⚠️ **Consider**: Mỗi lần kiểm tra giới hạn phải đọc toàn bộ danh sách khi phòng còn vắng · [limit.py:243](../../../../../src/limit.py#L243)
  `is_limit_reached` chỉ dừng sớm khi đã đủ `limit`. Phòng mới có 50 trên 1000 người thì mỗi lần gọi vẫn quét hết các trang của GSI, nên chi phí đọc tăng theo số người trong phòng.
  **Sửa:** Dùng một counter cập nhật khi người dùng vào hoặc ra phòng.
```
