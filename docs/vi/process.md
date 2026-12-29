# Quy trình AI-DLC

[← README](README.vi.md) | [Các loại tài liệu](documents.md) | [Hướng dẫn sử dụng skill](usage.md)

## Mục lục

- [1. Quan điểm sử dụng AI](#1-quan-điểm-sử-dụng-ai)
- [2. Vai trò](#2-vai-trò)
- [3. Bốn phase](#3-bốn-phase)
- [4. Kiểm soát chất lượng code: 3 gate](#4-kiểm-soát-chất-lượng-code-3-gate)
- [5. Q&A](#5-qa)
- [6. Truy vết và quản lý thay đổi](#6-truy-vết-và-quản-lý-thay-đổi)

## 1. Quan điểm sử dụng AI

- Việc gì AI làm được thì giao cho AI: phân tích, soạn tài liệu, code, viết test, review sơ bộ.
- Con người điều phối, theo mô hình HITL (Human-in-the-loop):
  - **Trước khi AI làm:** định hướng bằng skill, prompt, tài liệu đã duyệt. VD: trước khi code phải có Detail Design hoặc `scope.md`.
  - **Sau khi AI làm:** mọi output phải qua người duyệt.

```mermaid
flowchart LR
  N0["Người định hướng"] --> N1["AI thực thi"] --> N2["Người duyệt (gate)"] --> N3["Output được duyệt"]
  N2 -- "Chưa đạt" --> N1
```

## 2. Vai trò

Bảng dưới giả định dự án có đủ vai trò. Dự án nhỏ thì một người kiêm nhiều vai trò và làm phần việc của từng vai trò đó.

| Vai trò | Trách nhiệm |
| --- | --- |
| **Khách hàng** | Cung cấp BRD; xác nhận SRD, SRS, UI; trả lời câu hỏi nghiệp vụ; nghiệm thu |
| **PM** | Phạm vi, kế hoạch, phân công; chốt phạm vi khi yêu cầu thay đổi; quyết định release |
| **BrSE / BA** | Cầu nối với khách hàng; viết SRD, SRS; làm rõ câu hỏi nghiệp vụ |
| **Tech Lead** | Viết SAD, TDD, playbook; chốt quyết định kỹ thuật (ADR); duyệt BD, API, DB, DD; peer-review PR |
| **Dev** | Viết BD, API, DB, DD; code, tự review, tự test, sửa bug; đóng change |
| **Designer** | Design system, wireframe, mockup trong `docs/interfaces/ui/` |
| **QA Lead** | Viết test plan; xác nhận test case; báo cáo kiểm thử |
| **Tester** | Viết test case, chạy test, kiểm tra evidence, exploratory test, báo bug |

Peer-review không phải vai trò riêng: người review là thành viên cùng chuyên môn và không phải tác giả.

## 3. Bốn phase

Mỗi phase kết thúc bằng output đã được người duyệt. Từng loại tài liệu mô tả ở [Các loại tài liệu](documents.md).

| Phase | Output | Thực hiện | Skill |
| --- | --- | --- | --- |
| **1. Kiến trúc và nền tảng** | BRD, SRD, SAD, TDD; Data Migration Plan nếu có hệ thống cũ | Khách hàng (BRD), BrSE / BA (SRD), Tech Lead | `foundation` |
| **2. Đặc tả và thiết kế** | Common Spec, SRS, BD, UI, API, DB, Test Plan, Test Case | BrSE / BA, Dev, Designer, Tester | `spec`, `testcase` |
| **3. Phát triển** | DD, code, test tự động, report review; change đã đóng, PR merged | Dev | `develop`, `review` |
| **4. Kiểm thử và phát hành** | Kết quả test, bug đã sửa, Deployment, Runbook, release | Tester, Dev, Tech Lead, PM | `develop`, `testcase`, `foundation` |

SDD, RFC, ADR (`decision`) dùng ở bất kỳ phase nào khi có quyết định cần chốt.

**Phase 2: đặc tả**

```mermaid
flowchart LR
  N0["SRD, SAD đã duyệt"] --> N1["AI: soạn SRS"] --> N2["Tự review, peer-review"] --> N3["Duyệt SRS"]
  N3 --> N4["AI: soạn BD, API, DB"] --> N5["Tech Lead duyệt"]
  N3 --> N6["AI: soạn test case"] --> N7["QA Lead xác nhận"]
```

**Phase 3: phát triển**

```mermaid
flowchart LR
  N0["Đặc tả đã duyệt"] --> N1["AI: scope, DD"] --> N2["Tech Lead duyệt"] --> N3["AI: tasks"] --> N4["Dev duyệt"]
  N4 --> N5["AI: code, test"] --> N6["Review: 3 gate"] --> N7["Đóng change"] --> N8["Merge"]
```

**Phase 4: kiểm thử và phát hành.** Chạy test → tester kiểm tra evidence → QA Lead xác nhận → dev sửa bug bằng `develop` → báo cáo kiểm thử → PM release → khách hàng nghiệm thu. Không dựa hoàn toàn vào test tự động: tester vẫn chạy tay các case quan trọng và exploratory test.

## 4. Kiểm soát chất lượng code: 3 gate

Code do AI viết phải qua 3 gate trước khi merge, mỗi gate bắt một loại lỗi khác nhau.

| Gate | Người thực hiện | Tập trung vào |
| --- | --- | --- |
| 1. AI review | `review` trong phiên mới | Lỗi logic, bảo mật, hiệu năng; code khớp SRS, API contract, DB design |
| 2. Dev tự review | Dev | Phần Domain Review của report: tích hợp thật, nghiệp vụ ngầm, ảnh hưởng tới team khác |
| 3. Peer-review | Tech Lead hoặc dev khác | Phần Architecture Review của report: rủi ro ở mức hệ thống |

`review` không tự sửa code. Sửa theo report bằng `develop`, rồi review lại.

## 5. Q&A

Giải quyết ở mức thấp nhất: tự tra tài liệu → hỏi thành viên khác → hỏi Tech Lead hoặc QA Lead. Câu hỏi nghiệp vụ thì hỏi BrSE / BA, BrSE / BA hỏi khách hàng khi cần.

Câu hỏi và câu trả lời được lưu cạnh nội dung liên quan để Gemini dùng lại:

- Câu hỏi về một tài liệu: mục **Open Questions** (`OQ-NN`) của tài liệu đó.
- Câu hỏi phát sinh trong một change lớn: `changes/active/{change}/qa.md`.

Có câu trả lời thì báo Gemini, VD: `OQ-03 của SRS leave-approval: khách hàng chốt là 30 ngày`.

## 6. Truy vết và quản lý thay đổi

Mọi tài liệu có frontmatter:

```yaml
---
id: SRS-LEAVE-APPROVAL
type: srs
version: 1.0.0
status: approved
traces: [SRD-FN-012]
author: tuyennv
created-at: 2026-01-01
reviewer:
reviewed-at:
---
```

- **`traces`** ghi nguồn của tài liệu, tạo thành chuỗi BRD → SRD → SRS → BD → DD → code. Script kiểm tra nguồn có tồn tại không.
- **`status`** cho biết tài liệu dùng được chưa:

| `status` | Ý nghĩa |
| --- | --- |
| `draft` | Đang soạn hoặc vừa sửa, chưa dùng làm input cho bước sau |
| `approved` | Người duyệt đã xác nhận |
| `implemented` | Đã code xong; chỉ dùng cho `features/`, `interfaces/`, `changes/` |

Tài liệu trong `decisions/` dùng `Proposed`, `Accepted`, `Superseded`, `Deprecated`.

- Mọi thay đổi tài liệu được ghi một dòng trong `docs/CHANGELOG.md`.

**Khi yêu cầu thay đổi:**

| Tình huống | Làm gì |
| --- | --- |
| Tính năng chưa code | Sửa SRS bằng `spec`, rồi cập nhật BD, test case theo |
| Tính năng đã chạy | Mở CR bằng `develop`. SRS, API, DB chỉ đổi khi đóng change, vì tài liệu phải khớp code đang chạy |
| Code khác tài liệu | Gemini dừng, nêu bằng chứng hai phía và hỏi bên nào đúng |
| Đổi một quyết định kỹ thuật | Viết ADR mới thay thế bằng `decision` |

PM chốt phạm vi sau khi Tech Lead đánh giá ảnh hưởng. Đóng change trước khi merge để tài liệu và code vào branch chính cùng lúc.
