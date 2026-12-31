# Quy trình AI-DLC

[← README](README.vi.md) | [Các loại tài liệu](documents.md) | [Hướng dẫn sử dụng skill](usage.md)

## Mục lục

- [1. Cách phối hợp giữa người và AI](#1-cách-phối-hợp-giữa-người-và-ai)
- [2. Vai trò trong dự án](#2-vai-trò-trong-dự-án)
- [3. Bốn phase của quy trình](#3-bốn-phase-của-quy-trình)
- [4. Kiểm soát chất lượng code qua 3 gate](#4-kiểm-soát-chất-lượng-code-qua-3-gate)
- [5. Cách xử lý Q&A](#5-cách-xử-lý-qa)
- [6. Liên kết nguồn và quản lý thay đổi](#6-liên-kết-nguồn-và-quản-lý-thay-đổi)

## 1. Cách phối hợp giữa người và AI

Nguyên tắc xuyên suốt của quy trình là giao phần thực thi cho AI (phân tích, soạn tài liệu, viết code, viết test, review bước đầu), còn con người giữ vai trò định hướng và kiểm duyệt (Human-in-the-loop):

- **Trước khi AI làm:** người định hướng thông qua skill, prompt và các tài liệu đã duyệt. Ví dụ, trước khi code phải có Detail Design hoặc `scope.md`.
- **Sau khi AI làm:** mọi kết quả AI tạo ra đều phải có người kiểm tra và xác nhận trước khi dùng cho bước tiếp theo.

```mermaid
flowchart LR
  N0["Người định hướng"] --> N1["AI thực thi"] --> N2["Người duyệt (gate)"] --> N3["Output được duyệt"]
  N2 -- "Chưa đạt" --> N1
```

## 2. Vai trò trong dự án

Với dự án nhỏ, một người có thể kiêm nhiều vai trò và phụ trách các đầu việc tương ứng.

| Vai trò | Trách nhiệm chính |
| --- | --- |
| **Khách hàng** | Cung cấp BRD; xác nhận SRD, SRS, UI; giải đáp câu hỏi nghiệp vụ; nghiệm thu |
| **PM** | Quản lý phạm vi, kế hoạch, phân công; chốt phạm vi khi có thay đổi yêu cầu; quyết định release |
| **BrSE / BA** | Làm cầu nối với khách hàng; soạn SRD, SRS; làm rõ các câu hỏi nghiệp vụ |
| **Tech Lead** | Soạn SAD, TDD, playbook; chốt quyết định kỹ thuật (ADR); duyệt BD, API, DB, DD; peer-review PR |
| **Dev** | Soạn BD, API, DB, DD; viết code, tự review, tự test, sửa bug; đóng change trước khi merge |
| **Designer** | Thiết kế design system, wireframe, mockup và đặt trong `docs/interfaces/ui/` |
| **QA Lead** | Soạn test plan; xác nhận test case; tổng hợp báo cáo kiểm thử |
| **Tester** | Soạn test case, chạy test, kiểm tra evidence, exploratory test và báo bug |

Peer-review không phải một vai trò tách biệt: người review chỉ cần có cùng chuyên môn và không phải người trực tiếp viết phần đó.

## 3. Bốn phase của quy trình

Mỗi phase chỉ kết thúc khi các tài liệu hoặc sản phẩm đầu ra đã được người phụ trách duyệt. Nếu chưa rõ mục đích từng tài liệu hoặc không biết nên ghi nội dung nào vào đâu, tra cứu ở [Các loại tài liệu](documents.md).

> **Lưu ý về mức độ bắt buộc:** Cột "Bắt buộc" là chuẩn cho dự án nhiều service. Nếu bỏ qua một tài liệu đứng trước (ví dụ chưa có SRD đã viết SRS), plugin vẫn cho phép làm tiếp sau khi nhắc bạn một lần.

| Phase | Đầu ra bắt buộc | Đầu ra tùy chọn (tạo khi cần) | Người thực hiện | Skill |
| --- | --- | --- | --- | --- |
| **1. Kiến trúc và nền tảng** | SRD, TDD (cho từng service) | BRD (nếu khách hàng gửi), SAD (bắt buộc khi có nhiều service), Playbook, Data Migration Plan (khi thay hệ thống cũ) | Khách hàng (BRD), BrSE / BA (SRD), Tech Lead | `foundation` |
| **2. Đặc tả và thiết kế** | SRS, Test Case | Common Spec, Brief, UI/UX Design, BD (bỏ qua nếu tính năng đơn giản), API contract (khi có API), DB design (khi sửa/thêm bảng), Test Plan | BrSE / BA, Dev, Designer, Tester | `spec`, `testcase` |
| **3. Phát triển** | Hồ sơ change (`scope.md`), code, test tự động, Report review; change đã đóng và PR đã merge | DD (chỉ cần cho tính năng mới phức tạp), `tasks.md` và `qa.md` (chỉ cần cho change lớn) | Dev | `develop`, `review` |
| **4. Kiểm thử và phát hành** | Kết quả test, bug đã sửa, bản release | Test Suite (integration, contract, E2E, performance), Deployment, Runbook | Tester, Dev, Tech Lead, PM | `develop`, `testcase`, `foundation` |

Các tài liệu quyết định kỹ thuật (`decision`) đều là **tùy chọn** và dùng ở bất kỳ phase nào khi cần: SDD và RFC chỉ dùng khi cần phân tích hoặc lấy ý kiến nhiều team; ADR chỉ cần viết khi chốt quyết định khó đảo ngược hoặc ảnh hưởng nhiều service.

**Luồng làm việc ở Phase 2 (Đặc tả và thiết kế):**

```mermaid
flowchart LR
  N0["SRD, SAD đã duyệt"] --> N1["AI: soạn SRS"] --> N2["Tự review, peer-review"] --> N3["Duyệt SRS"]
  N3 --> N4["AI: soạn BD, API, DB (tùy chọn)"] --> N5["Tech Lead duyệt"]
  N3 --> N6["AI: soạn Test Case"] --> N7["QA Lead xác nhận"]
```

**Luồng làm việc ở Phase 3 (Phát triển):**

```mermaid
flowchart LR
  N0["Đặc tả đã duyệt"] --> N1["AI: scope.md + DD (tùy chọn)"] --> N2["Tech Lead duyệt"] --> N3["AI: tasks.md (change lớn)"] --> N4["Dev duyệt"]
  N4 --> N5["AI: code, test"] --> N6["Review: 3 gate"] --> N7["Đóng change"] --> N8["Merge"]
```

*(Với sửa lỗi cực nhỏ như đổi câu chữ hoặc một dòng config, bước mở change ở Phase 3 được bỏ qua — xem bảng mức độ thay đổi ở [Hướng dẫn sử dụng skill, mục 5](usage.md).)*

**Phase 4 (Kiểm thử và phát hành):** Tester chạy test và kiểm tra evidence → QA Lead xác nhận kết quả → Dev sửa bug bằng `develop` → tổng hợp báo cáo kiểm thử → PM quyết định release → khách hàng nghiệm thu. Team không nên chỉ dựa vào test tự động; tester vẫn cần chạy tay các kịch bản quan trọng và thực hiện exploratory test.

## 4. Kiểm soát chất lượng code qua 3 gate

Trước khi merge, code do AI viết cần đi qua 3 vòng kiểm tra. Mỗi vòng tập trung phát hiện một nhóm lỗi khác nhau:

| Gate | Người thực hiện | Mục tiêu kiểm tra |
| --- | --- | --- |
| 1. AI review | `review` (mở ở phiên mới) | Bắt lỗi logic, bảo mật, hiệu năng; đối chiếu code với SRS, API contract và DB design |
| 2. Dev tự review | Dev | Rà phần Domain Review trong report: kiểm tra tích hợp thực tế, các quy tắc nghiệp vụ đặc thù chưa ghi rõ và ảnh hưởng tới team khác |
| 3. Peer-review | Tech Lead hoặc dev khác | Rà phần Architecture Review trong report: đánh giá rủi ro ở mức toàn hệ thống |

`review` chỉ chỉ ra vấn đề chứ không tự sửa code. Khi cần sửa theo report, chạy `develop`, sau đó chạy `review` lại để kiểm tra.

## 5. Cách xử lý Q&A

Ưu tiên tự tìm câu trả lời ở cấp thấp nhất trước khi đẩy lên cao hơn: tra tài liệu trước, chưa rõ thì hỏi đồng đội, sau đó mới hỏi Tech Lead hoặc QA Lead. Với câu hỏi nghiệp vụ, hỏi BrSE / BA để họ giải đáp hoặc làm việc lại với khách hàng.

Mọi câu hỏi và câu trả lời đều được lưu ngay cạnh tài liệu liên quan để cả team và Gemini dùng lại về sau:

- Câu hỏi xoay quanh một tài liệu cụ thể: ghi vào mục **Open Questions** (`OQ-NN`) của chính tài liệu đó.
- Câu hỏi phát sinh trong một đợt thay đổi lớn: ghi vào `changes/active/{change}/qa.md`.

Khi đã có câu trả lời, chỉ cần báo lại cho Gemini để cập nhật tài liệu, ví dụ: `OQ-03 của SRS leave-approval: khách hàng chốt là 30 ngày`.

## 6. Liên kết nguồn và quản lý thay đổi

Mỗi tài liệu đều có phần frontmatter ở đầu file để ghi trạng thái và nguồn gốc:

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

- **`traces`** liên kết ngược về tài liệu cấp trên, tạo thành chuỗi nối tiếp BRD → SRD → SRS → BD → DD → code. Script kiểm tra sẽ báo lỗi nếu một mã ID trong `traces` không tồn tại.
- **`status`** cho biết tài liệu đã sẵn sàng để bước sau dùng làm đầu vào hay chưa:

| `status` | Ý nghĩa |
| --- | --- |
| `draft` | Đang soạn hoặc vừa chỉnh sửa, chưa dùng làm đầu vào cho bước sau |
| `approved` | Người phụ trách đã kiểm tra và duyệt |
| `implemented` | Đã code xong (chỉ dùng cho các file trong `features/`, `interfaces/`, `changes/`) |

Riêng các tài liệu quyết định kỹ thuật trong `decisions/` dùng bộ trạng thái riêng: `Proposed`, `Accepted`, `Superseded`, `Deprecated`.

- Mọi đợt cập nhật tài liệu đều được ghi nhận một dòng trong `docs/CHANGELOG.md`.

**Cách xử lý khi có thay đổi:**

| Tình huống | Cách xử lý |
| --- | --- |
| Tính năng chưa code | Sửa trực tiếp SRS bằng `spec`, sau đó cập nhật lại BD và test case theo |
| Tính năng đã chạy | Mở một CR mới bằng `develop`. Giữ nguyên SRS, API, DB hiện tại; chỉ cập nhật lại chúng khi đóng change để tài liệu luôn khớp với code đang chạy |
| Code và tài liệu mâu thuẫn nhau | Gemini sẽ dừng lại, chỉ ra bằng chứng ở cả hai phía và hỏi bạn bên nào đang đúng |
| Thay đổi một quyết định kỹ thuật cũ | Dùng `decision` để viết ADR mới thay thế ADR cũ |

Khi yêu cầu thay đổi, Tech Lead đánh giá phạm vi ảnh hưởng để PM chốt phạm vi thực hiện. Luôn đóng change trước khi merge PR để tài liệu và code được đưa vào branch chính cùng một lúc.
