# Writing Principles — Test case writing principles

Read once before starting step 2 (Generate test cases). Only records this skill's own conventions; standard QA practice for writing steps/expected results/test data is not repeated here. Independence from code: `SKILL.md` § Independent from Code. TC order: `SKILL.md` § Category.

---

## 0. The reader is the Tester

Test cases are written for **testers to execute**, not for developers or AI to read. Write as if guiding someone who knows nothing about the code but knows how to use the application.

- **Written from the viewpoint of:** a QA designer, acting as an end user.
- **The tester uses it to:** follow each step and compare the result pass/fail.
- **Secondary readers:** devs, the customer doing acceptance.

**Write concisely, naturally, directly in terms of actions and results:**
- ❌ "Invoke the authentication endpoint with invalid credentials" → ✅ "Nhập sai mật khẩu và nhấn Đăng nhập"
- ❌ "Verify the DOM element renders with the correct CSS property" → ✅ "Button 'Lưu' hiển thị màu xanh và có thể click được"
- ❌ "Perform equivalence class validation on the input field" → ✅ "Nhập giá trị ngoài phạm vi cho phép"

**Avoid technical terms when it can be expressed in everyday language:**

| Instead of | Use |
|---------|------|
| "API trả về HTTP 403" | "Hệ thống hiển thị thông báo 'Bạn không có quyền truy cập'" (if there is a UI) |
| "Record được persist vào database" | "Dữ liệu được lưu, hiển thị lại trong danh sách" |
| "Trigger the onSubmit event handler" | "Click nút 'Gửi'" |
| "Null pointer exception" | "Hệ thống hiển thị lỗi" (if the tester does not need to know the error type) |

> Exception: keep technical terms when the tester needs to know them (e.g., testing an API directly, performance testing with specific figures).

---

## 1. Field conventions

- **Expected Results:** the count equals the number of Test Steps. A step with no observable result (setup only) → write `— (setup step)`.
- **Test Data that depends on existing data** (an account to log in with, an existing record) → describe the required condition, do not make up values: ✅ "Cần: 1 tài khoản role Admin đã tồn tại trong hệ thống".
- **Precondition:** none → write `None`.

---

## 2. Language and foreign-language annotations

Use a language **consistently within the same spec**. If the spec is in Vietnamese → test cases are in Vietnamese. If the spec is in English → test cases are in English.

Field, button, and message names must be written **exactly as in the UI/spec** (case-sensitive if needed):
- ❌ "Nhấn nút Lưu" nếu trong UI ghi "Save"
- ✅ "Click button 'Save'"

**When the UI/screen uses a language different from the test case**, the meaning must be annotated right after the foreign-language text (in the form `"original text" — [translated meaning]`):

- ✅ "Click button '保存' — [Lưu]"
- ✅ "Trường '姓名' — [Họ tên] hiển thị thông báo lỗi '必須項目です' — [Trường bắt buộc]"
- ✅ "Chọn menu '設定' — [Cài đặt] → '通知' — [Thông báo]"

Principle: the tester must be able to understand the test case **without knowing the UI's language**. If the test data is foreign-language text to be entered into a field → also annotate its meaning in Test Data.
