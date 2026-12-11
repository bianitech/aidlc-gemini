# Writing Principles — Test case writing principles

Read once before starting step 2 (Generate test cases). Apply throughout the entire test case generation process.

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

## 1. Independent of implementation

Test cases are based on **requirements and expected behavior**, not on how the code is written.

- Correct: "Khi nhập email sai format → hệ thống hiển thị message 'Email không hợp lệ'"
- Wrong: "Hàm `validateEmail()` trả về false khi input không có dấu @"

Code can be wrong — the test case is the yardstick of right/wrong based on the spec.

> Exception: if the user explicitly asks "gen testcase dựa vào code" → implementation may be referenced.

---

## 2. Title

Describe a **specific behavior** — it must answer "What does the system do, and when?".

**Vague words are forbidden** without accompanying detail:
- ❌ "Kiểm tra email hợp lệ" → ✅ "Email chứa ký tự đặc biệt bị từ chối với message lỗi format"
- ❌ "Test login thành công" → ✅ "Đăng nhập với tài khoản active và mật khẩu đúng → redirect về Dashboard"
- ❌ "Validate form đúng" → ✅ "Submit form với tất cả field hợp lệ → record được lưu, hiển thị success toast"

---

## 3. Test Steps

Each step contains only **1 single action**.

- ❌ "Nhập username và click login" → split into 2 separate steps
- ❌ "Điền form và submit" → split into multiple steps

**Steps contain only actions** — no verifying/checking:
- ❌ "Nhập email → kiểm tra field hiển thị" — the "kiểm tra" (check) part belongs in Expected Results
- ✅ "Nhập 'test@' vào field Email"

The order of steps must accurately simulate the user's real actions.

---

## 4. Expected Results

Must be **observable and verifiable** — the tester can see/measure it.

- ❌ "Hệ thống xử lý đúng" → ✅ "Toast message 'Lưu thành công' hiển thị trong 3 giây"
- ❌ "Hiển thị bình thường" → ✅ "Button 'Submit' có background #0066CC, text màu trắng, height 40px"
- ❌ "Data được lưu" → ✅ "Record mới xuất hiện trong danh sách với Name = 'Test', Status = 'Active'"

**Number of Expected Results = number of Test Steps** (each step has 1 corresponding result).

> If a step has no observable result (e.g., a navigation step only for setup) → write "— (setup step)" in the corresponding Expected Results.

---

## 5. Test Data

Data must be **concrete, no placeholders**:

- ❌ `{email}`, `{username}`, `{password}` → ✅ `email: "test@example.com"`, `password: "Abc@12345"`
- ❌ "nhập dữ liệu hợp lệ" → ✅ `name: "Nguyễn Văn A"`, `phone: "0901234567"`

**For data that depends on another creation source** (e.g., an account to log in with, an existing record) → describe the required condition, do not make up values:
- ✅ "Cần: 1 tài khoản role Admin đã tồn tại trong hệ thống"
- ✅ "Cần: sản phẩm ID=123 có trạng thái 'Published' trong DB"

---

## 6. Precondition

Describe the **system state required** before starting the test steps — not the first step.

- ❌ "Mở trình duyệt và vào trang login" → this is a step, not a precondition
- ✅ "User đã đăng nhập với role Manager. Tồn tại ít nhất 1 project có trạng thái Active."

If there is no special precondition → write `None`.

---

## 7. Each test case has exactly 1 purpose

Do not combine multiple verification purposes into 1 test case:

- ❌ "Verify email validation AND password strength AND login redirect"
- ✅ Split into 3 separate cases

**Criterion**: if the case fails, the problem can be located immediately without further debugging.

---

## 8. Language and foreign-language annotations

Use a language **consistently within the same spec**. If the spec is in Vietnamese → test cases are in Vietnamese. If the spec is in English → test cases are in English.

Field, button, and message names must be written **exactly as in the UI/spec** (case-sensitive if needed):
- ❌ "Nhấn nút Lưu" nếu trong UI ghi "Save"
- ✅ "Click button 'Save'"

**When the UI/screen uses a language different from the test case**, the meaning must be annotated right after the foreign-language text (in the form `"original text" — [translated meaning]`):

- ✅ "Click button '保存' — [Lưu]"
- ✅ "Trường '姓名' — [Họ tên] hiển thị thông báo lỗi '必須項目です' — [Trường bắt buộc]"
- ✅ "Chọn menu '設定' — [Cài đặt] → '通知' — [Thông báo]"

Principle: the tester must be able to understand the test case **without knowing the UI's language**. If the test data is foreign-language text to be entered into a field → also annotate its meaning in Test Data.

---

## 9. Presentation order

Within the same coverage area, order test cases by:
1. **Main case** (basic, most common)
2. **Variant case** (alternate of the main case)
3. **By frequency** (validate required before validate format)
4. **By natural usage flow** (step 1 before step 2 in a wizard)
