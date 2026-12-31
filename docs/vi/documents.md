# Các loại tài liệu

[← README](README.vi.md) | [Quy trình](process.md) | [Hướng dẫn sử dụng skill](usage.md)

Dùng trang này để biết dự án cần tạo những tài liệu nào, mỗi loại phục vụ việc gì và nên đặt thông tin vào đâu để tránh viết trùng giữa các file. Mọi đường dẫn dưới đây đều tính từ thư mục `docs/`.

## Mục lục

- [1. Tổng quan](#1-tổng-quan)
  - [1.1. Bảng tra nhanh](#11-bảng-tra-nhanh)
  - [1.2. Quan hệ giữa các tài liệu](#12-quan-hệ-giữa-các-tài-liệu)
  - [1.3. Tài liệu hiện hành và hồ sơ thay đổi](#13-tài-liệu-hiện-hành-và-hồ-sơ-thay-đổi)
  - [1.4. Nội dung nào ghi ở đâu](#14-nội-dung-nào-ghi-ở-đâu)
- [2. Kiến trúc và nền tảng](#2-kiến-trúc-và-nền-tảng): [BRD](#21-brd-business-requirements-document), [SRD](#22-srd-system-requirements-definition), [SAD](#23-sad-software-architecture-document), [TDD](#24-tdd-technical-design-document), [Playbook](#25-playbook), [Data Migration Plan](#26-data-migration-plan)
- [3. Đặc tả và thiết kế chức năng](#3-đặc-tả-và-thiết-kế-chức-năng): [Common Spec](#31-common-spec), [Brief](#32-brief), [SRS](#33-srs-software-requirements-specification), [BD](#34-bd-basic-design), [UI/UX Design](#35-uiux-design), [API contract](#36-api-contract), [DB design](#37-db-design), [Test Plan](#38-test-plan), [Test Case](#39-test-case), [Test Suite](#310-test-suite)
- [4. Thiết kế chi tiết và phát triển](#4-thiết-kế-chi-tiết-và-phát-triển): [Hồ sơ change](#41-hồ-sơ-change), [DD](#42-dd-detail-design), [Report review](#43-report-review)
- [5. Triển khai và vận hành](#5-triển-khai-và-vận-hành): [Deployment](#51-deployment), [Runbook](#52-runbook)
- [6. Quyết định kỹ thuật](#6-quyết-định-kỹ-thuật): [SDD](#61-sdd-solution-design-document), [RFC](#62-rfc-request-for-comments), [ADR](#63-adr-architecture-decision-record)

---

## 1. Tổng quan

### 1.1. Bảng tra nhanh

| Tài liệu | Mức độ | Phạm vi | Trả lời câu hỏi | Skill |
| --- | --- | --- | --- | --- |
| BRD | Tùy chọn (nếu khách hàng gửi) | Toàn hệ thống | Vì sao làm dự án này, phạm vi tới đâu? | Khách hàng cung cấp, plugin chỉ đọc |
| SRD | Bắt buộc | Toàn hệ thống | Hệ thống phải có những chức năng và yêu cầu nào? | `foundation` |
| SAD | Tùy chọn (bắt buộc khi nhiều service) | Toàn hệ thống | Hệ thống chia thành những phần nào, vì sao? | `foundation` |
| TDD | Bắt buộc (cho từng service) | Một service | Code trong service này theo cấu trúc và quy ước nào? | `foundation` |
| Playbook | Tùy chọn | Một service | Chạy, test và dựng tính năng mới trong service này ra sao? | `foundation` |
| Data Migration Plan | Tùy chọn (khi thay hệ thống cũ) | Toàn hệ thống | Chuyển dữ liệu từ hệ thống cũ sang bằng cách nào? | `foundation` |
| Common Spec | Tùy chọn (khi có quy ước dùng chung) | Toàn hệ thống | Những quy ước nào dùng chung giữa nhiều tính năng? | `spec` |
| Brief | Tùy chọn | Một tính năng | Dev đang hiểu yêu cầu tính năng này thế nào? | Dev viết tay, plugin chỉ đọc |
| SRS | Bắt buộc (cho tính năng mới) | Một tính năng | Người dùng và khách hàng mong đợi tính năng chạy ra sao? | `spec` |
| BD | Tùy chọn (bỏ qua nếu đơn giản) | Một tính năng | Giải quyết bài toán bằng phương án tổng quan nào? | `spec` |
| UI/UX Design | Tùy chọn (khi có giao diện) | Toàn hệ thống, màn hình | Giao diện trông thế nào và phản hồi ra sao? | Designer cung cấp, plugin chỉ đọc |
| API contract | Tùy chọn (bắt buộc khi có API) | Một API | Bên gọi và bên cung cấp API trao đổi dữ liệu thế nào? | `spec` |
| DB design | Tùy chọn (bắt buộc khi thêm/sửa bảng) | Một database | Dữ liệu được tổ chức và lưu trữ thế nào? | `spec` |
| Test Plan | Tùy chọn | Toàn hệ thống | Kiểm thử theo chiến lược nào, điều kiện nào thì được release? | `testcase` |
| Test Case | Bắt buộc (cho mỗi tính năng) | Một tính năng | Tính năng này đã chạy đúng như SRS chưa? | `testcase` |
| Test Suite | Tùy chọn | Nhiều tính năng, service | Khi ghép nhiều phần lại, hệ thống có chạy đúng không? | `testcase` |
| Hồ sơ change | Bắt buộc (`scope.md`; `tasks.md` và `qa.md` tùy chọn) | Một đợt thay đổi | Đợt này sửa gì, những tài liệu nào sẽ phải cập nhật? | `develop` |
| DD | Tùy chọn (cần cho tính năng phức tạp) | Một tính năng trong một service | Triển khai chi tiết trong code thế nào? | `develop` |
| Report review | Bắt buộc (khi review một change) | Một đợt thay đổi | Code đã đủ điều kiện để merge chưa? | `review` |
| Deployment, Runbook | Tùy chọn (cần khi có pipeline/vận hành thật) | Toàn hệ thống, service | Release thế nào và xử lý sự cố ra sao? | `foundation` |
| SDD | Tùy chọn | Một bài toán | Có những phương án nào, mỗi phương án đánh đổi gì? | `decision` |
| RFC | Tùy chọn | Một đề xuất | Các team liên quan có đồng ý với đề xuất này không? | `decision` |
| ADR | Tùy chọn (bắt buộc khi chốt quyết định lớn) | Một quyết định | Team đã chốt phương án nào và vì sao? | `decision` |

**Bắt buộc** ở đây áp dụng theo quy trình chuẩn của `aidlc`. Không phải dự án nào cũng phải tạo đủ mọi file ngay từ đầu: dự án nhỏ thường chỉ cần TDD, SRS, `scope.md` và Test Case là đủ chạy; nếu thiếu tài liệu đứng trước, Gemini sẽ báo một lần và hỏi bạn muốn làm nó trước hay tiếp tục luôn.

### 1.2. Quan hệ giữa các tài liệu

```mermaid
flowchart LR
  BRD --> SRD
  SRD --> SAD
  SRD --> SRS
  SRD --> TP["Test Plan"]
  SAD --> TDD
  CS["Common Spec"] --> SRS
  SRS --> BD
  SRS --> TC["Test Case"]
  SAD --> BD
  BD --> API["API contract"]
  BD --> DB["DB design"]
  BD --> DD
  API --> DD
  DB --> DD
  TDD --> DD
  DD --> Code
```

- **Liên kết ngược về nguồn:** tài liệu cấp dưới ghi mã ID của tài liệu cấp trên vào trường `traces` và dẫn chiếu trực tiếp thay vì chép lại nội dung.
- **Tách riêng "làm gì" và "làm thế nào":** BRD, SRD và SRS chỉ mô tả hệ thống cần làm gì. SAD, TDD, BD và DD mới mô tả giải pháp kỹ thuật.
- **Chốt interface trước khi code:** khi API contract và DB design đã được duyệt, các team có thể viết DD và code song song mà không phải chờ nhau.

### 1.3. Tài liệu hiện hành và hồ sơ thay đổi

Thư mục `docs/` chia làm 3 nhóm theo vòng đời. Phần cấu hình riêng cho AI được tách sang `.aidlc/` để khi cần bạn có thể bàn giao thẳng `docs/` cho khách hàng.

| Nhóm | Thư mục | Vòng đời |
| --- | --- | --- |
| Tài liệu hiện hành | `system/`, `interfaces/`, `services/`, `features/`, `testing/`, `operations/` | Luôn phản ánh hệ thống đang chạy; cập nhật trực tiếp khi hệ thống thay đổi |
| Quyết định kỹ thuật | `decisions/` | Lưu giữ lâu dài; khi đổi quyết định thì tạo bản mới thay thế chứ không sửa đè bản cũ |
| Hồ sơ change | `changes/` | Tồn tại trong lúc triển khai, đóng xong thì chuyển vào lưu trữ; có thể bỏ qua khi bàn giao cho khách hàng |

Với tính năng **chưa code**, tài liệu được viết thẳng vào `features/` và `interfaces/`, và dùng trường `status` để phân biệt bản nháp với bản đã duyệt. Với tính năng **đang chạy**, giữ nguyên tài liệu hiện tại, ghi phần thay đổi vào hồ sơ change và chỉ cập nhật tài liệu chính khi đóng change.

### 1.4. Nội dung nào ghi ở đâu

Mỗi thông tin chỉ nên định nghĩa ở một chỗ duy nhất. Dưới đây là những chỗ dễ bị ghi nhầm:

| Nội dung | Nên ghi ở | Tránh ghi ở |
| --- | --- | --- |
| Quy tắc nghiệp vụ chỉ áp dụng cho một tính năng | SRS (`BR-NNN`) | SRD |
| Quy tắc nghiệp vụ dùng chung từ 2 tính năng trở lên | SRD, `domain-model.md` (`GBR-NNN`) | Từng SRS riêng lẻ |
| Câu thông báo dùng chung từ 2 tính năng trở lên | Common Spec (`MSG-NNN`) | Từng SRS riêng lẻ |
| Ngưỡng hiệu năng của toàn hệ thống | SRD, `nfr.md` | SRS, Test Plan |
| Field, kiểu dữ liệu và mã lỗi của API | API contract | BD, DD |
| Cột và index của bảng dữ liệu | DB design | BD, DD |
| Class, hàm, thuật toán xử lý | DD | BD |
| Quy ước code áp dụng cho mọi tính năng | TDD, playbook | DD, perspective |
| Kiến trúc đang chạy hiện tại | SAD | ADR (ADR chỉ lưu lý do chọn) |

---

## 2. Kiến trúc và nền tảng

### 2.1. BRD (Business Requirements Document)

Tài liệu gốc từ khách hàng, nêu bài toán kinh doanh, giá trị kỳ vọng và phạm vi của dự án.

- **Vị trí:** `system/brd/` (HLR và các tài liệu yêu cầu khác của khách hàng cũng đặt ở đây).
- **Ai viết:** khách hàng. Đội phát triển không chỉnh sửa hay thêm nội dung kỹ thuật vào file này; plugin chỉ đọc.
- **Dùng để:** làm căn cứ ban đầu để soạn SRD.
- **Thường gồm:** bối cảnh, mục tiêu kinh doanh, các bên liên quan (stakeholder), phạm vi trong/ngoài dự án, quy trình nghiệp vụ hiện tại và mong muốn, các ràng buộc và tiêu chí thành công.
- **Lưu ý:** nếu sau khi gửi BRD mà khách hàng thay đổi yêu cầu, ghi kết luận mới vào mục Open Questions của tài liệu liên quan. Kết luận chốt sau sẽ được ưu tiên hơn BRD ban đầu.

### 2.2. SRD (System Requirements Definition)

Chuyển yêu cầu từ BRD thành danh sách chuẩn hóa có mã ID, làm gốc chung để SAD, SRS và Test Plan cùng liên kết về một nơi.

- **Vị trí:** `system/srd/` · **Skill:** `foundation`
- **Khi nào viết:** ngay sau khi nhận BRD hoặc HLR, trước khi thiết kế SAD.
- **Ai viết, ai đọc:** BrSE / BA soạn; khách hàng đọc để xác nhận phạm vi; dev và QA đọc để nắm tổng thể.
- **Đầu vào:** BRD, HLR hoặc yêu cầu bạn trao đổi trực tiếp trong chat.

| File | Nội dung |
| --- | --- |
| `README.md` | Mục tiêu, phạm vi và các câu hỏi mở (Open Questions) của cả bộ SRD |
| `glossary.md` | Bảng thuật ngữ thống nhất: tên trong code, tên hiển thị, định nghĩa và các từ tránh dùng |
| `function-list.md` | Danh sách chức năng `SRD-FN-NNN`: actor, độ ưu tiên, nguồn gốc và thư mục tính năng tương ứng |
| `actors-permissions.md` | Danh sách actor `SRD-ACT-NNN` và ma trận phân quyền |
| `domain-model.md` | Các thực thể chính, vòng đời trạng thái và quy tắc nghiệp vụ dùng chung `GBR-NNN` |
| `external-systems.md` | Các hệ thống bên ngoài `SRD-EXT-NNN`: vai trò, hướng trao đổi dữ liệu và đơn vị quản lý |
| `nfr.md` | Yêu cầu phi chức năng `SRD-NFR-NNN` kèm chỉ số và điều kiện đo cụ thể |

- **Không ghi vào SRD:** luồng màn hình chi tiết, validate hay câu thông báo của riêng một tính năng (để ở SRS); lựa chọn công nghệ hay cách chia service (để ở SAD).
- **Lưu ý:** `function-list.md` chỉ cần dừng ở mức chức năng mà người dùng gọi tên được. Yêu cầu phi chức năng phải đo đếm được — ví dụ ghi "95% request phản hồi dưới 1 giây với 200 người dùng đồng thời" thay vì "hệ thống phản hồi nhanh".

### 2.3. SAD (Software Architecture Document)

Mô tả tổng thể kiến trúc hệ thống: chia thành những thành phần nào, mỗi thành phần chịu trách nhiệm gì, giao tiếp với nhau ra sao và lý do chọn cách thiết kế đó.

- **Vị trí:** `system/sad/` · **Skill:** `foundation`
- **Khi nào viết:** sau khi có SRD và trước khi viết TDD cho từng service.
- **Ai viết, ai đọc:** Tech Lead / Architect soạn; dev và đội hạ tầng đọc.
- **Đầu vào:** SRD. Nếu chưa có SRD, tối thiểu cần nêu rõ các chức năng chính, quy mô tải dự kiến, hệ thống bên ngoài và các ràng buộc đã chốt.

| File | Nội dung |
| --- | --- |
| `README.md` | Sơ đồ tổng quan, trách nhiệm từng module và bảng các quyết định kiến trúc chính (lý do, phương án đã loại, link ADR) |
| `infrastructure.md` | Các môi trường, thành phần hạ tầng và giao thức kết nối giữa chúng |
| `data-flows.md` | Luồng dữ liệu chính đi qua nhiều service và cách xử lý khi một bước gặp lỗi |
| `security.md` | Xác thực, phân quyền, bảo mật giao tiếp giữa các service, quản lý secret và dữ liệu nhạy cảm |
| `observability.md` | Quy ước log, trace, metric và cảnh báo |

- **Không ghi vào SAD:** quy ước lập trình bên trong một service (TDD); chi tiết từng API hay bảng DB (`interfaces/`); lệnh deploy hay xử lý sự cố (`operations/`).
- **Lưu ý:** với các quyết định khó đảo ngược (chia service, chọn loại database, cơ chế xác thực), Gemini sẽ đưa ra 2–3 phương án để bạn chọn thay vì tự quyết.

### 2.4. TDD (Technical Design Document)

Khung kỹ thuật và bộ quy ước lập trình riêng cho một service. Trước khi sửa code, Gemini sẽ đọc bộ tài liệu này, nên với dự án đã có sẵn code thì TDD là tài liệu nền quan trọng nhất cần làm trước.

- **Vị trí:** `services/{service}/tdd/` · **Skill:** `foundation`
- **Khi nào viết:** sau SAD và trước khi code tính năng đầu tiên. Backend, web và mobile app đều được coi là các service riêng và mỗi cái có một bộ TDD riêng.
- **Ai viết, ai đọc:** Tech Lead của service soạn; dev mới và AI agent đọc khi code.
- **Đầu vào:** mã nguồn hiện có (hoặc tech stack đã chốt) và SAD.

| File | Nội dung |
| --- | --- |
| `README.md` | Các quyết định kỹ thuật riêng của service và Open Questions |
| `tech-stack.md` | Công nghệ, phiên bản, thư viện dùng cho từng việc và thư viện không dùng |
| `code-structure.md` | Quy tắc tổ chức từng loại thành phần: đặt ở thư mục nào, đặt tên ra sao, được phép import gì |
| `coding-conventions.md` | Các quy ước viết code kèm lý do và ví dụ minh họa |
| `cross-cutting.md` | Cách xử lý các phần dùng chung (xác thực, lỗi, log, config) và vị trí cài đặt trong code |
| `nfr.md` | Chỉ tiêu kỹ thuật riêng của service (suy ra từ NFR của SRD), cách đạt và cách đo |
| `testing.md` | Các cấp độ test tự động, công cụ, vị trí đặt file, phạm vi test và những gì cần mock |

Ngay bên cạnh `tdd/` là file `services/{service}/README.md` gồm phần giới thiệu service và bảng "Khi nào đọc file nào". Gemini sẽ đọc file này trước, sau đó chỉ mở đúng những file cần cho tác vụ hiện tại.

- **Không ghi vào TDD:** thiết kế của một tính năng cụ thể (DD); kiến trúc toàn hệ thống (SAD).
- **Lưu ý:** chỉ ghi quy luật chung, không liệt kê từng file đang có. Cách kiểm tra nhanh: nếu bạn thêm một tính năng mới theo đúng quy ước mà không phải sửa TDD thì tài liệu đang viết đúng mức. (Lưu ý TDD ở đây là Technical Design Document, không phải test-driven development.)

### 2.5. Playbook

Tài liệu thực hành đi kèm TDD: tổng hợp các lệnh hay dùng, code mẫu để làm theo và tiêu chí hoàn thành công việc.

- **Vị trí:** `services/{service}/playbook/` · **Skill:** `foundation`
- **Khi nào viết:** sau TDD, khi service đã có mã nguồn thực tế.
- **Ai đọc:** dev và AI agent trong quá trình code.

| File | Nội dung |
| --- | --- |
| `commands.md` | Lệnh cài đặt, chạy local, chạy test, build (lệnh nào chưa chạy thử phải ghi chú rõ) |
| `patterns.md` | Cách dựng khung một tính năng mới, code mẫu chuẩn, và các pattern cần tránh kèm cách thay thế |
| `exceptions.md` | Những chỗ cố ý làm khác quy ước chung, lý do và điều kiện để gỡ bỏ |
| `dod.md` | Definition of Done: các điều kiện hoàn thành kiểm tra được bằng lệnh hoặc bằng mắt khi mở file |

- **Lưu ý:** những đoạn code lệch quy ước nhưng là nợ kỹ thuật cần dọn về sau thì ghi vào Open Questions, không ghi vào `exceptions.md`.

### 2.6. Data Migration Plan

Kế hoạch chuyển dữ liệu từ hệ thống cũ sang hệ thống mới sao cho không thất thoát và không sai lệch.

- **Vị trí:** `system/data-migration/README.md` · **Skill:** `foundation`
- **Khi nào viết:** sau SAD, chỉ cần tạo khi dự án thay thế một hệ thống cũ đang có dữ liệu.
- **Ai viết, ai đọc:** Architect soạn; khách hàng và đội vận hành đọc để duyệt phương án.
- **Đầu vào bắt buộc:** cấu trúc dữ liệu của hệ thống cũ, domain model trong SRD và thời gian tối đa được phép dừng hệ thống (downtime).
- **Nội dung:** phạm vi và ràng buộc; ánh xạ thực thể từ nguồn sang đích, quy tắc biến đổi và làm sạch dữ liệu; trình tự thực hiện kèm thời lượng ước tính và phương án rollback; cách kiểm chứng sau chuyển đổi và người có quyền chốt đạt hay không.
- **Không ghi vào tài liệu này:** chi tiết ánh xạ từng cột và script chuyển đổi (làm ở giai đoạn triển khai).
- **Lưu ý:** thực thể nào không chuyển vẫn phải ghi rõ lý do. Cần chỉ rõ mốc không thể rollback (point of no return) và phương án rollback trước mốc đó.

---

## 3. Đặc tả và thiết kế chức năng

### 3.1. Common Spec

Tập hợp các quy ước dùng chung cho từ 2 tính năng trở lên, để SRS, BD và API contract dẫn chiếu tới thay vì mỗi nơi tự định nghĩa một kiểu.

- **Vị trí:** `system/common-spec/` · **Skill:** `spec`
- **Khi nào viết:** trước khi soạn SRS đầu tiên, sau đó bổ sung dần mỗi khi phát sinh quy ước dùng chung mới.
- **Ai đọc:** người viết SRS, BD, API; designer; dev; QA.

| File | Nội dung |
| --- | --- |
| `screenflow.md` | Danh sách màn hình `SCR-NNN`, luồng điều hướng, vai trò được truy cập và đường dẫn tới đặc tả tương ứng |
| `messages.md` | Danh sách thông báo hiển thị cho người dùng `MSG-NNN` |
| `error-codes.md` | Mã lỗi dùng chung, HTTP status và thông báo đi kèm |
| `code-master.md` | Danh mục các bộ giá trị dùng chung như trạng thái, phân loại |
| `validation-rules.md` | Quy tắc kiểm tra và định dạng dữ liệu chung `VAL-NNN` (ngày giờ, số, tiền tệ, độ dài chuỗi) |
| `i18n.md` | Ngôn ngữ hỗ trợ, cách xác định ngôn ngữ và cách xử lý khi thiếu bản dịch |

- **Không ghi vào Common Spec:** thông báo hay quy tắc chỉ dùng cho một tính năng (để ở SRS); thuật ngữ nghiệp vụ (để ở `glossary.md` của SRD).

### 3.2. Brief

Ghi chú nhanh của dev về cách hiểu yêu cầu trước khi nhờ Gemini soạn SRS. File này không bắt buộc, nhưng có nó thì bản SRS đầu tiên sẽ sát ý hơn và người review cũng nắm nhanh được các quyết định chính.

- **Vị trí:** `features/{feature}/brief.md`
- **Ai viết, ai đọc:** dev viết tay, plugin chỉ đọc. Gemini dùng làm đầu vào khi soạn SRS; người review đọc để đối chiếu lại với SRS.
- **Khác với HLR:** HLR là tài liệu yêu cầu gốc của khách hàng (đặt ở `system/brd/`). Brief không thay thế HLR mà chỉ dẫn link tới các đoạn liên quan.
- **Nên viết ngắn gọn** (tối đa khoảng 50 dòng), gồm 2 phần:
  - **Bối cảnh:** chỉ viết khi đọc thẳng phần yêu cầu sẽ khó hiểu.
  - **Yêu cầu:** những chỗ dễ hiểu nhầm; chỗ HLR còn mơ hồ và cách bạn đang hiểu; yêu cầu đề xuất thêm; phương án đã chọn khi HLR có nhiều cách hiểu; và các điểm đã thống nhất qua trao đổi với khách hàng.
- **Không ghi vào brief:** luồng xử lý chi tiết, thiết kế giao diện, API hay bảng DB (các phần này thuộc SRS, BD và `interfaces/`).
- **Lưu ý:** một khi SRS đã được duyệt thì SRS là căn cứ chính thức; không dùng brief để đối chiếu nữa.

### 3.3. SRS (Software Requirements Specification)

Mô tả đầy đủ hành vi của một tính năng dưới góc nhìn người dùng cuối. Đây là căn cứ để khách hàng nghiệm thu và là nguồn duy nhất để tester viết test case.

- **Vị trí:** `features/{feature}/srs.md`, ảnh wireframe đặt trong `assets/` · **Skill:** `spec`
- **Khi nào viết:** ở bước đầu của mỗi tính năng, trước khi viết BD.
- **Ai viết, ai đọc:** BrSE / BA chạy skill; khách hàng đọc để xác nhận; dev và tester dùng làm căn cứ triển khai.
- **Đầu vào:** HLR, brief, wireframe/mockup, SRD và Common Spec.
- **Cấu trúc nội dung:**

| Mục | Gồm |
| --- | --- |
| Overview | Yêu cầu của khách hàng, phạm vi và ảnh hưởng, thuật ngữ riêng, điều hướng và phân quyền |
| Business Rules | Quy tắc nghiệp vụ `BR-NNN`: ngưỡng, giới hạn, công thức kèm nguồn gốc |
| Screen Specification | Từng màn hình gồm wireframe `WF-NN`, thành phần UI `UI-NN` và chức năng `FR-NN` (điều kiện kích hoạt, luồng chính, nhánh rẽ và lỗi) |
| Error Messages | Các thông báo lỗi riêng của tính năng `ERR-NNN` |
| Non-functional Requirements | Yêu cầu riêng về hiệu năng, bảo mật, log, tương thích |
| Open Questions | Những điểm chưa được xác nhận |

- **Bản gọn:** nếu bạn yêu cầu "viết SRS gọn" hoặc "theo user story", Gemini sẽ rút gọn chỉ còn business rule và user story kèm acceptance criteria.
- **Không ghi vào SRS:** thiết kế API, bảng DB hay giải pháp kỹ thuật (BD, `interfaces/`); quy định dùng chung toàn hệ thống (SRD, Common Spec).
- **Lưu ý:** mọi yêu cầu trong SRS đều phải có nguồn rõ ràng. Những điểm Gemini tự suy luận sẽ được gom vào mục Open Questions — hãy đọc kỹ mục này trước khi duyệt.

### 3.4. BD (Basic Design)

Thiết kế giải pháp ở mức tổng quan cho một SRS: nêu rõ những vấn đề kỹ thuật cần xử lý, hướng giải quyết và luồng vận hành chính.

- **Vị trí:** `features/{feature}/bd.md` (mỗi SRS tương ứng một BD) · **Skill:** `spec`
- **Khi nào viết:** sau khi SRS được duyệt. Với tính năng đơn giản có thể bỏ qua BD.
- **Ai viết, ai đọc:** dev chạy skill; Tech Lead duyệt; BrSE và khách hàng có thể đọc phần I, II để nắm hướng giải quyết; QA đọc để tham khảo.
- **Đầu vào:** SRS, SAD, tài liệu của các service liên quan, `interfaces/` và Common Spec.
- **Cấu trúc nội dung:**

| Phần | Gồm |
| --- | --- |
| I. Tổng quan | Mục tiêu cần làm và các vấn đề kỹ thuật cần giải quyết |
| II. Giải pháp | Hướng giải quyết tổng quan, các thành phần bị ảnh hưởng, chi tiết từng luồng (transaction, xử lý đồng thời, xử lý lỗi giữa chừng) |
| III. Interface | Danh sách API và bảng DB sử dụng (dẫn link tới `interfaces/`), cùng các thay đổi trên interface đang chạy |
| IV. Rủi ro và câu hỏi mở | Rủi ro tiềm ẩn, phương án đáp ứng NFR và Open Questions |

- **Không ghi vào BD:** tên class, hàm hay câu lệnh SQL cụ thể (thuộc DD); danh sách field API hay cột bảng (thuộc `interfaces/`); kiến trúc toàn hệ thống (thuộc SAD).
- **Phân biệt mức chi tiết giữa BD và DD:** "Hai quản lý có thể bấm duyệt cùng một đơn cùng lúc, hệ thống chỉ chấp nhận lượt đầu tiên" là mức của BD. "Dùng `SELECT ... FOR UPDATE` trong repository" là mức của DD.

### 3.5. UI/UX Design

Design system, mockup và prototype do designer bàn giao.

- **Vị trí:** `interfaces/ui/` — phần dùng chung đặt ở `design-system/`, mỗi ứng dụng hoặc prototype đặt một thư mục riêng (`web-admin/`, `mobile-app/`). Plugin chỉ đọc.
- **Dùng để:** làm đầu vào khi viết SRS (xác định thành phần UI, luồng chuyển màn hình) và khi code giao diện.
- **Nên bao gồm:** wireframe luồng tương tác, mockup từng màn hình, design system (màu sắc, chữ, component), bố cục theo kích thước màn hình và các trạng thái đang tải (loading), trống (empty), lỗi (error).
- **Lưu ý:** nếu có thể, ưu tiên cung cấp file HTML vì Gemini đọc được cấu trúc DOM và tự đánh dấu được từng thành phần UI. Hành vi nghiệp vụ (bấm nút thì hệ thống xử lý gì) vẫn phải mô tả ở SRS.

### 3.6. API contract

Thỏa thuận dữ liệu giữa bên gọi API và bên cung cấp API, giúp các team code và mock song song mà không phải chờ nhau.

- **Vị trí:** `interfaces/contracts/api/{service}/` gồm `index.md` và mỗi API một file riêng đặt tên theo hành động (ví dụ `create-leave-request.md`) · **Skill:** `spec`
- **Khi nào viết:** thường viết cùng lượt với BD, hoặc yêu cầu viết riêng khi cần.
- **Ai đọc:** dev của cả hai bên gọi/cung cấp và tester viết contract test.
- **File `index.md` gồm:** các quy ước chung của service (base path, xác thực, định dạng lỗi, phân trang, định dạng thời gian, version) và danh mục API.
- **Mỗi file API gồm:** request và response (kiểu dữ liệu, bắt buộc hay tùy chọn, có thể null không, ý nghĩa), danh sách mã lỗi kèm điều kiện xảy ra, các hành vi cần lưu ý và ví dụ mẫu.
- **Lưu ý:** không sửa trực tiếp file của API đang chạy trước khi code. Ghi phần thay đổi vào BD hoặc `scope.md`, đến khi đóng change mới cập nhật lại contract. Nếu dự án đã có file OpenAPI sinh tự động từ code thì chỉ cần dẫn link tới đó thay vì chép lại bảng field.

### 3.7. DB design

Thiết kế cấu trúc lưu trữ của một cơ sở dữ liệu.

- **Vị trí:** `interfaces/databases/{database}/` gồm `erd.md` và thư mục `tables/{table_name}.md` · **Skill:** `spec`
- **Khi nào viết:** thường viết cùng lượt với BD, hoặc yêu cầu viết riêng.
- **Ai đọc:** dev viết migration/truy vấn và Tech Lead duyệt thiết kế.
- **File `erd.md` gồm:** sơ đồ quan hệ giữa các bảng, quy ước chung (khóa chính, cột audit, xóa mềm hay xóa cứng, quy tắc đặt tên) và danh sách bảng.
- **Mỗi file bảng gồm:** danh sách cột (kiểu dữ liệu, null, mặc định, ràng buộc, ý nghĩa), index kèm truy vấn mà index đó phục vụ, ước lượng dung lượng và thời gian lưu trữ.
- **Không ghi vào DB design:** thứ tự chạy migration hay cách rollback (để ở DD); file migration thực tế (nằm trong code).

### 3.8. Test Plan

Chiến lược kiểm thử cho toàn bộ dự án và các tiêu chí để quyết định phát hành.

- **Vị trí:** `testing/test-plan.md` (mỗi dự án một file) · **Skill:** `testcase`
- **Khi nào viết:** sau khi có SRD và trước khi viết test case hàng loạt.
- **Ai viết, ai đọc:** QA Lead soạn; tester, dev lead và PM đọc; khách hàng đọc khi nghiệm thu.
- **Đầu vào:** SRD, SAD, file `testing.md` của từng service và `deployment.md`.
- **Nội dung:** phạm vi kiểm thử theo nhóm chức năng và mức rủi ro; các cấp độ kiểm thử (ai làm, khi nào chạy); cách đo NFR; môi trường và dữ liệu test; tiêu chí bắt đầu/kết thúc; quy trình quản lý bug; phân công vai trò và rủi ro.
- **Không ghi vào Test Plan:** lịch chạy test chi tiết theo ngày (quản lý ở công cụ PM); cách viết unit test (nằm ở TDD).
- **Lưu ý:** chỉ liệt kê những cấp độ kiểm thử mà team thực sự sẽ làm. Ghi thừa những thứ không làm sẽ khiến người đọc hiểu nhầm rằng rủi ro đã được kiểm soát.

### 3.9. Test Case

Bộ kịch bản để tester kiểm tra bằng tay xem một tính năng có chạy đúng như SRS hay không.

- **Vị trí:** `features/{feature}/testcases/{name}.md`, khi xuất Excel sẽ tạo file `{name}-{version}.xlsx` · **Skill:** `testcase`
- **Khi nào viết:** ngay sau khi SRS được duyệt, không cần chờ code xong.
- **Ai viết, ai đọc:** tester chạy skill; QA Lead duyệt.
- **Đầu vào:** SRS. Gemini không lấy kết quả mong đợi từ code, vì bản thân code có thể đang sai.
- **Nội dung:** tóm tắt yêu cầu, cách bao phủ kiểm thử, phạm vi không kiểm ở đây, dữ liệu test dùng chung và danh sách test case có độ ưu tiên cùng mã ID yêu cầu tương ứng. Các test case được phân nhóm theo: Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact.
- **Không ghi vào Test Case:** unit test hay test tự động trong code (thuộc `develop`); luồng kiểm thử đi qua nhiều tính năng (thuộc Test Suite).
- **Lưu ý:** những điểm chưa rõ trong SRS sẽ được liệt kê ở Open Questions và tạm chưa có test case. Khi có câu trả lời, chỉ cần nhắn để Gemini bổ sung.

### 3.10. Test Suite

Bộ test case dùng để bắt những lỗi chỉ xuất hiện khi ghép nhiều tính năng hoặc nhiều service lại với nhau.

- **Vị trí:** `testing/suites/{loại}/{name}.md` · **Skill:** `testcase`
- **Khi nào viết:** khi các tính năng và service liên quan đã có đặc tả được duyệt.

| Loại | Mục tiêu kiểm tra | Nguồn đối chiếu |
| --- | --- | --- |
| `integration` | Điểm kết nối giữa 2 service hoặc với hệ thống ngoài (khi bên kia chậm, báo lỗi, trả dữ liệu trùng) | SAD, API contract |
| `contract` | Request, response, mã lỗi và phân quyền có khớp đúng với API contract không | API contract |
| `e2e` | Luồng nghiệp vụ hoàn chỉnh đi qua từ 2 tính năng trở lên | Function list, SRS |
| `performance` | Các ngưỡng hiệu năng (NFR) khi hệ thống chịu tải | `nfr.md`, SRS |

- **Lưu ý:** những gì kiểm được trọn vẹn trong phạm vi một tính năng thì để ở test case của chính tính năng đó.

---

## 4. Thiết kế chi tiết và phát triển

### 4.1. Hồ sơ change

Mỗi đợt triển khai tính năng mới, đổi yêu cầu (CR), sửa bug hoặc refactor đều được quản lý trong một thư mục change riêng.

- **Vị trí:** `changes/active/{change}/`, khi đóng change sẽ chuyển sang `changes/archive/` · **Skill:** `develop`
- **Quy tắc đặt tên:** `{loại}-{số}-{slug}` (ví dụ `cr-018-same-day-leave`). Các loại gồm `feat` (tính năng mới), `cr` (thay đổi hành vi đang chạy), `bug` (sửa lỗi), `chore` (refactor, nâng cấp thư viện).
- **Ai viết, ai đọc:** Gemini soạn theo góc nhìn Tech Lead giao việc; người duyệt đọc trước khi cho phép sửa code; dev hoặc AI agent đọc để thực hiện.

| File | Khi nào tạo | Nội dung |
| --- | --- | --- |
| `scope.md` | Luôn có | Mục tiêu, phạm vi, bảng Thay đổi tài liệu (`D-NN`: hiện tại so với sau khi đổi) và đánh giá ảnh hưởng. Nếu là bug thì có thêm nguyên nhân gốc. Với change nhỏ, thiết kế, các bước làm và cách kiểm tra sẽ gộp luôn vào file này |
| `tasks.md` | Change lớn | Danh sách task theo thứ tự thực hiện, tiêu chí hoàn thành từng task và bước kiểm tra cuối cùng |
| `qa.md` | Change lớn có câu hỏi | Câu hỏi phát sinh, phương án đề xuất, người trả lời và kết luận |
| `reviews/` | Khi đã chạy review | Các bản report do `review` tạo ra |

- **Lưu ý:** bảng Thay đổi tài liệu trong `scope.md` là căn cứ duy nhất để Gemini cập nhật lại SRS, API contract và DB design khi đóng change, nên hãy đọc kỹ bảng này trước khi duyệt. Những chỉnh sửa rất nhỏ (như đổi một câu chữ hoặc một dòng config) không cần tạo hồ sơ change.

### 4.2. DD (Detail Design)

Thiết kế chi tiết cách triển khai một tính năng bên trong một service, đủ rõ để dev hoặc AI agent viết code mà không phải tự ý quyết định những phần có thể ảnh hưởng tới người khác.

- **Vị trí:** `features/{feature}/dd/{service}.md` · **Skill:** `develop`
- **Khi nào viết:** trước khi code một tính năng mới. Có thể bỏ qua nếu phần triển khai chỉ lặp lại đúng pattern đã có sẵn trong playbook.
- **Ai viết, ai đọc:** Gemini soạn theo góc nhìn senior dev; người code đọc để làm theo; Tech Lead đọc để duyệt.
- **Đầu vào:** SRS, BD, API contract, DB design, TDD, playbook của service và mã nguồn hiện tại.
- **Nội dung:** hướng triển khai kèm các phương án đã loại; các file, class, hàm chính cần tạo hoặc sửa; trình tự xử lý từng luồng, transaction và cơ chế khóa; màn hình và quản lý state (với frontend); migration, truy vấn phức tạp và cache; các điểm xử lý lỗi, log, bảo mật khác với TDD; các kịch bản cần viết unit test và integration test.
- **Không ghi vào DD:** nội dung quy tắc nghiệp vụ (đã có ở SRS); chi tiết field/cột (đã có ở `interfaces/`); quy ước code chung (đã có ở TDD); hay chép toàn bộ mã nguồn vào tài liệu.
- **Lưu ý:** với tính năng nhỏ, DD chỉ cần khoảng một trang. Khi làm CR trên tính năng đang chạy, phần thiết kế thay đổi ghi vào `scope.md`; DD chỉ cập nhật lại khi đóng change.

### 4.3. Report review

Bản kết quả kiểm tra code cho một đợt change trước khi merge.

- **Vị trí:** `changes/active/{change}/reviews/{phạm vi}-{YYMMDD-HHmm}.md`. Nếu code không thuộc change nào, kết quả chỉ trả trong chat · **Skill:** `review`
- **Khi nào tạo:** sau khi code xong, trước bước đóng change và merge PR.

| Phần | Người xử lý | Nội dung |
| --- | --- | --- |
| Code Review | Dev | Các vấn đề đã kiểm chứng. Mục ❌ (Critical, Required) bắt buộc sửa trước khi merge; mục ⚠️ (Consider, Có sẵn, Nit, FYI) không chặn merge |
| Domain Review | Dev | Những điểm AI không tự xác nhận được (nghiệp vụ đặc thù chưa ghi rõ, tích hợp thực tế) để dev tự kiểm tra và đánh dấu |
| Architecture Review | Tech Lead hoặc người peer-review | Các câu hỏi và lưu ý dưới góc nhìn toàn hệ thống |

- **Lưu ý:** khi chạy review lại sau khi sửa, Gemini sẽ cập nhật ngay trên report cũ. Report chỉ hỗ trợ người review nhanh hơn chứ không thay thế bước kiểm tra của con người.

---

## 5. Triển khai và vận hành

### 5.1. Deployment

Hướng dẫn quy trình đưa hệ thống lên các môi trường (staging, production...).

- **Vị trí:** `operations/deployment.md` · **Skill:** `foundation`
- **Khi nào viết:** khi dự án đã có pipeline hoặc cấu hình deploy thực tế. Nếu chưa có, Gemini sẽ dừng lại thay vì tự bịa quy trình.
- **Ai đọc:** dev và đội vận hành.
- **Nội dung:** các giai đoạn của pipeline; thứ tự release giữa các service, điều kiện để chuyển bước và cách rollback; danh sách biến môi trường và secret (chỉ ghi tên biến và nơi lưu trữ, tuyệt đối không ghi giá trị thật).

### 5.2. Runbook

Tài liệu tra cứu nhanh cho người trực khi hệ thống gặp sự cố.

- **Vị trí:** `operations/runbook.md` cho toàn hệ thống và `services/{service}/runbook.md` cho từng service · **Skill:** `foundation`
- **Khi nào viết:** trước khi đưa hệ thống lên môi trường thật, khi các thành phần đã chạy được trên môi trường thực tế.
- **Ai đọc:** người trực vận hành và dev được gọi hỗ trợ xử lý sự cố.
- **Runbook toàn hệ thống gồm:** cách khoanh vùng service nghi ngờ dựa theo dấu hiệu lỗi, cách kiểm tra trạng thái hệ thống (health check), cách tra cứu log/trace và quy trình xử lý từng loại sự cố.
- **Runbook của từng service:** bổ sung thêm hướng dẫn release riêng cho service đó.
- **Lưu ý:** Gemini không thể tự chạy lệnh deploy hay rollback để kiểm chứng. Đội vận hành cần tự chạy thử các bước trong runbook trước khi dùng cho tình huống thật.

---

## 6. Quyết định kỹ thuật

Chỉ dùng nhóm tài liệu này cho những quyết định khó đảo ngược, hoặc có ảnh hưởng tới từ 2 tính năng hay 2 service trở lên. Các quyết định nhỏ hơn ghi thẳng trong DD hoặc TDD.

```mermaid
flowchart LR
  SDD["SDD: so sánh phương án"] --> RFC["RFC: lấy ý kiến"]
  RFC --> ADR["ADR: lưu quyết định"]
  SDD --> ADR
```

SDD và RFC không bắt buộc — nếu team đã biết rõ cần chọn phương án nào thì viết thẳng ADR. Danh mục tất cả quyết định đang còn hiệu lực nằm ở `decisions/README.md`.

### 6.1. SDD (Solution Design Document)

Đặt các phương án lên bàn cân cho một bài toán kỹ thuật để người có thẩm quyền ra quyết định.

- **Vị trí:** `decisions/sdd/sdd-{NNNN}-{slug}.md` · **Skill:** `decision`
- **Khi nào viết:** khi chưa biết nên chọn phương án nào và chi phí sửa sai sẽ lớn nếu chọn nhầm.
- **Ai viết, ai đọc:** Architect soạn để người ra quyết định đọc và chọn.
- **Nội dung:** mô tả bài toán; ràng buộc và tiêu chí đánh giá; phân tích từng phương án; bảng so sánh kèm rủi ro lớn nhất của mỗi cách; phương án khuyến nghị và kết luận cuối cùng.
- **Lưu ý:** mọi con số do Gemini tự tính toán đều được gắn nhãn `ước tính` kèm công thức tính.

### 6.2. RFC (Request for Comments)

Trình bày một đề xuất cụ thể để các team bị ảnh hưởng góp ý và phản biện trước khi chốt triển khai.

- **Vị trí:** `decisions/rfc/rfc-{NNNN}-{slug}.md` · **Skill:** `decision`
- **Khi nào viết:** khi đã có đề xuất rõ ràng nhưng cần nhiều bên liên quan cùng đồng thuận.
- **Ai viết, ai đọc:** người đề xuất soạn; các team bị ảnh hưởng đọc và phản hồi.
- **Đầu vào:** nội dung đề xuất, lý do cần đổi ở thời điểm này, các bên bị ảnh hưởng, danh sách người cần phê duyệt và hạn chót phản hồi.
- **Nội dung:** bối cảnh; chi tiết đề xuất; đầu việc mỗi bên cần làm kèm mốc thời gian; rủi ro và phương án quay lại; các phương án thay thế; điều kiện phê duyệt; bảng tổng hợp phản hồi `FB-NN` và kết luận.
- **Lưu ý:** Gemini không tự gửi RFC cho các team. Bạn gửi tài liệu đi, thu thập ý kiến rồi đưa lại để Gemini cập nhật vào bảng phản hồi.

### 6.3. ADR (Architecture Decision Record)

Ghi nhận chính thức quyết định đã chốt kèm lý do, để người đến sau hiểu bối cảnh mà không phải tranh luận lại từ đầu. Đây là nơi duy nhất lưu trạng thái chính thức của một quyết định.

- **Vị trí:** `decisions/adr/adr-{NNNN}-{slug}.md` (mỗi quyết định một file, dài khoảng một trang) · **Skill:** `decision`
- **Khi nào viết:** ngay sau khi quyết định được chốt.
- **Ai đọc:** dev và AI agent về sau — những người đọc code thấy cách làm hiện tại nhưng không rõ lý do phía sau.
- **Đầu vào:** quyết định đã chốt, lý do chọn và các phương án đã loại bỏ.
- **Nội dung:** bối cảnh; quyết định; các phương án đã loại và lý do loại; hệ quả (bao gồm cả phần đánh đổi phải chấp nhận); các tài liệu và phần code cần cập nhật cho đồng bộ.
- **Trạng thái:** `Proposed` (chưa chốt), `Accepted` (đang có hiệu lực), `Superseded` (đã bị thay thế bởi ADR mới), `Deprecated` (ngừng áp dụng hoặc bị bác bỏ).
- **Lưu ý:** ADR đã chuyển sang `Accepted` thì không sửa lại nội dung cũ. Khi đổi quyết định, hãy tạo một ADR mới thay thế.
