# Các loại tài liệu

[← README](README.vi.md) | [Quy trình](process.md) | [Hướng dẫn sử dụng skill](usage.md)

Mỗi mục dưới đây cho biết một loại tài liệu trả lời câu hỏi gì, nằm ở đâu, ai viết, ai đọc, gồm những gì và dễ nhầm với tài liệu nào. Đường dẫn tính từ `docs/`.

## Mục lục

- [1. Tổng quan](#1-tổng-quan)
  - [1.1. Bảng tra nhanh](#11-bảng-tra-nhanh)
  - [1.2. Quan hệ giữa các tài liệu](#12-quan-hệ-giữa-các-tài-liệu)
  - [1.3. Tài liệu sống và hồ sơ thay đổi](#13-tài-liệu-sống-và-hồ-sơ-thay-đổi)
  - [1.4. Nội dung nào ghi ở đâu](#14-nội-dung-nào-ghi-ở-đâu)
- [2. Kiến trúc và nền tảng](#2-kiến-trúc-và-nền-tảng): [BRD](#21-brd-business-requirements-document), [SRD](#22-srd-system-requirements-definition), [SAD](#23-sad-software-architecture-document), [TDD](#24-tdd-technical-design-document), [Playbook](#25-playbook), [Data Migration Plan](#26-data-migration-plan)
- [3. Đặc tả và thiết kế chức năng](#3-đặc-tả-và-thiết-kế-chức-năng): [Common Spec](#31-common-spec), [Brief](#32-brief), [SRS](#33-srs-software-requirements-specification), [BD](#34-bd-basic-design), [UI/UX Design](#35-uiux-design), [API contract](#36-api-contract), [DB design](#37-db-design), [Test Plan](#38-test-plan), [Test Case](#39-test-case), [Test Suite](#310-test-suite)
- [4. Thiết kế chi tiết và phát triển](#4-thiết-kế-chi-tiết-và-phát-triển): [Hồ sơ change](#41-hồ-sơ-change), [DD](#42-dd-detail-design), [Report review](#43-report-review)
- [5. Triển khai và vận hành](#5-triển-khai-và-vận-hành): [Deployment](#51-deployment), [Runbook](#52-runbook)
- [6. Quyết định kỹ thuật](#6-quyết-định-kỹ-thuật): [SDD](#61-sdd-solution-design-document), [RFC](#62-rfc-request-for-comments), [ADR](#63-adr-architecture-decision-record)

---

## 1. Tổng quan

### 1.1. Bảng tra nhanh

| Tài liệu | Phạm vi | Trả lời câu hỏi | Skill |
| --- | --- | --- | --- |
| BRD | Toàn hệ thống | Vì sao làm, làm tới đâu? | Khách hàng cung cấp, plugin chỉ đọc |
| SRD | Toàn hệ thống | Hệ thống phải làm những gì? | `foundation` |
| SAD | Toàn hệ thống | Hệ thống chia thành phần thế nào, vì sao? | `foundation` |
| TDD | Một service | Code trong service này theo khung và quy ước nào? | `foundation` |
| Playbook | Một service | Làm việc hằng ngày với service này thế nào? | `foundation` |
| Data Migration Plan | Toàn hệ thống | Đưa dữ liệu cũ sang bằng cách nào? | `foundation` |
| Common Spec | Toàn hệ thống | Quy ước nào dùng chung cho các tính năng? | `spec` |
| Brief | Một tính năng | Dev hiểu yêu cầu này thế nào? | Dev viết tay, plugin chỉ đọc |
| SRS | Một tính năng | Khách hàng muốn gì? | `spec` |
| BD | Một tính năng | Giải quyết bằng cách nào, ở mức tổng quan? | `spec` |
| UI/UX Design | Toàn hệ thống, màn hình | Giao diện trông và phản hồi ra sao? | Designer cung cấp, plugin chỉ đọc |
| API contract | Một API | Hai bên gọi nhau thế nào? | `spec` |
| DB design | Một database | Dữ liệu lưu thế nào? | `spec` |
| Test Plan | Toàn hệ thống | Kiểm thử thế nào, khi nào được phát hành? | `testcase` |
| Test Case | Một tính năng | Tính năng này đúng đặc tả chưa? | `testcase` |
| Test Suite | Nhiều tính năng, service | Các phần ghép lại có chạy đúng không? | `testcase` |
| Hồ sơ change | Một đợt thay đổi | Đợt này làm gì, tài liệu nào phải đổi? | `develop` |
| DD | Một tính năng trong một service | Code thế nào? | `develop` |
| Report review | Một đợt thay đổi | Code merge được chưa? | `review` |
| Deployment, Runbook | Toàn hệ thống, service | Phát hành và xử lý sự cố thế nào? | `foundation` |
| SDD | Một bài toán | Có những phương án nào, đánh đổi ra sao? | `decision` |
| RFC | Một đề xuất | Các bên có đồng ý không? | `decision` |
| ADR | Một quyết định | Đã chốt gì, vì sao? | `decision` |

Không phải dự án nào cũng cần đủ. Chỉ tạo tài liệu có nội dung thật; dự án nhỏ thường đủ với TDD, SRS và test case.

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

- **Truy vết ngược lên:** tài liệu dưới ghi nguồn ở trường `traces` và dẫn ID của tài liệu trên, không chép lại nội dung.
- **Tách "cái gì" và "như thế nào":** BRD, SRD, SRS mô tả hệ thống phải làm gì. SAD, TDD, BD, DD mô tả hệ thống làm bằng cách nào.
- **Chốt interface trước khi code:** API contract và DB design được duyệt rồi thì các team viết DD và code song song, không phải chờ nhau.

### 1.3. Tài liệu sống và hồ sơ thay đổi

`docs/` chia thành ba nhóm theo vòng đời; phần cấu hình cho AI nằm riêng ở `.aidlc/` để `docs/` bàn giao được cho khách hàng.

| Nhóm | Thư mục | Vòng đời |
| --- | --- | --- |
| Tài liệu sống | `system/`, `interfaces/`, `services/`, `features/`, `testing/`, `operations/` | Mô tả hệ thống hiện tại, sửa tại chỗ khi hệ thống đổi |
| Quyết định | `decisions/` | Giữ mãi; quyết định mới thay quyết định cũ, không sửa đè |
| Hồ sơ thay đổi | `changes/` | Có trong lúc làm, đóng xong thì lưu trữ; có thể bỏ ra khi bàn giao |

Tài liệu của phần **chưa code** được viết thẳng vào `features/`, `interfaces/` và phân biệt bằng `status`. Phần **đã chạy** thì giữ nguyên tài liệu, ghi thay đổi vào hồ sơ change và chỉ cập nhật khi đóng change.

### 1.4. Nội dung nào ghi ở đâu

Mỗi nội dung chỉ định nghĩa ở một nơi. Các chỗ hay nhầm:

| Nội dung | Ghi ở | Không ghi ở |
| --- | --- | --- |
| Rule chỉ đúng cho một tính năng | SRS (`BR-NNN`) | SRD |
| Rule áp dụng từ hai tính năng | SRD, `domain-model.md` (`GBR-NNN`) | Từng SRS |
| Thông báo dùng từ hai tính năng | Common Spec (`MSG-NNN`) | Từng SRS |
| Ngưỡng hiệu năng toàn hệ thống | SRD, `nfr.md` | SRS, test plan |
| Field, kiểu dữ liệu, mã lỗi của API | API contract | BD, DD |
| Cột, index của bảng | DB design | BD, DD |
| Class, hàm, thuật toán | DD | BD |
| Quy ước code dùng cho mọi tính năng | TDD, playbook | DD, perspective |
| Kiến trúc đang áp dụng | SAD | ADR (ADR giữ lý do) |

---

## 2. Kiến trúc và nền tảng

### 2.1. BRD (Business Requirements Document)

Bài toán kinh doanh, giá trị mang lại và phạm vi dự án, do khách hàng cung cấp.

- **Vị trí:** `system/brd/`. HLR và tài liệu yêu cầu khác của khách hàng cũng đặt ở đây.
- **Ai viết:** khách hàng. Đội phát triển không thêm nội dung kỹ thuật vào, plugin chỉ đọc.
- **Dùng để:** làm gốc cho SRD.
- **Thường gồm:** bối cảnh, mục tiêu kinh doanh, stakeholder, phạm vi (trong, ngoài), quy trình nghiệp vụ hiện tại và mong muốn, ràng buộc, tiêu chí thành công.
- **Lưu ý:** khách hàng đổi ý sau khi gửi BRD thì ghi kết luận vào Open Questions của tài liệu liên quan. Kết luận chốt sau thắng BRD.

### 2.2. SRD (System Requirements Definition)

Chuyển BRD thành bộ yêu cầu có ID, để SAD, SRS và Test Plan cùng truy vết về một nơi.

- **Vị trí:** `system/srd/` · **Skill:** `foundation`
- **Khi nào viết:** ngay sau khi có BRD hoặc HLR, trước SAD.
- **Ai viết, ai đọc:** viết với vai trò BA. Khách hàng đọc để xác nhận; dev, QA đọc để biết phạm vi.
- **Input:** BRD, HLR hoặc yêu cầu bạn nêu trong hội thoại.

| File | Nội dung |
| --- | --- |
| `README.md` | Mục tiêu, phạm vi, Open Questions của cả bộ |
| `glossary.md` | Thuật ngữ thống nhất: tên trong code, tên hiển thị, định nghĩa, từ không dùng |
| `function-list.md` | Danh sách chức năng `SRD-FN-NNN`: actor, mức ưu tiên, nguồn, thư mục tính năng tương ứng |
| `actors-permissions.md` | Actor `SRD-ACT-NNN` và ma trận phân quyền |
| `domain-model.md` | Entity chính, trạng thái, rule nghiệp vụ dùng chung `GBR-NNN` |
| `external-systems.md` | Hệ thống ngoài `SRD-EXT-NNN`: vai trò, chiều dữ liệu, đơn vị quản lý |
| `nfr.md` | Yêu cầu phi chức năng `SRD-NFR-NNN` có chỉ số và điều kiện đo |

- **Không thuộc SRD:** luồng màn hình, validate, câu thông báo của một chức năng (SRS); công nghệ, cách chia service (SAD).
- **Lưu ý:** function list dừng ở mức chức năng mà người dùng gọi tên được. Yêu cầu phi chức năng phải đo được: ghi "95% request dưới 1 giây với 200 người dùng đồng thời", không ghi "phản hồi nhanh".

### 2.3. SAD (Software Architecture Document)

Bức tranh kiến trúc: hệ thống gồm những phần nào, mỗi phần chịu trách nhiệm gì, giao tiếp ra sao và vì sao chia như vậy.

- **Vị trí:** `system/sad/` · **Skill:** `foundation`
- **Khi nào viết:** sau SRD, trước TDD của từng service.
- **Ai viết, ai đọc:** viết với vai trò architect. Tech lead, dev, đội hạ tầng đọc.
- **Input:** SRD. Chưa có SRD thì cần tối thiểu chức năng chính, quy mô tải, hệ thống ngoài và ràng buộc đã chốt.

| File | Nội dung |
| --- | --- |
| `README.md` | Sơ đồ tổng quan, module và trách nhiệm, bảng Quyết định chính (lý do, phương án đã loại, ADR) |
| `infrastructure.md` | Môi trường, thành phần hạ tầng, giao thức giữa các thành phần |
| `data-flows.md` | Luồng dữ liệu chính qua nhiều service, xử lý khi một bước lỗi |
| `security.md` | Xác thực, kiểm tra quyền, giao tiếp giữa service, secret, dữ liệu nhạy cảm |
| `observability.md` | Log, trace, metric, cảnh báo |

- **Không thuộc SAD:** quy ước code trong một service (TDD); schema từng API, từng bảng (`interfaces/`); lệnh deploy, xử lý sự cố (`operations/`).
- **Lưu ý:** với quyết định khó đổi về sau (chia service, loại database, cơ chế xác thực), Gemini nêu 2–3 phương án và chờ bạn chọn.

### 2.4. TDD (Technical Design Document)

Khung kỹ thuật và quy ước lập trình của một service. Gemini đọc bộ này trước khi sửa code, nên đây là tài liệu nền đáng làm nhất với dự án đã có code.

- **Vị trí:** `services/{service}/tdd/` · **Skill:** `foundation`
- **Khi nào viết:** sau SAD, trước khi code tính năng đầu tiên. Backend, web, mobile app đều là service và có TDD riêng.
- **Ai viết, ai đọc:** viết với vai trò tech lead của service. Dev mới và AI agent đọc.
- **Input:** code hiện có hoặc stack đã chọn, SAD.

| File | Nội dung |
| --- | --- |
| `README.md` | Quyết định kỹ thuật của service, Open Questions |
| `tech-stack.md` | Công nghệ, version, thư viện dùng cho từng việc và thư viện không dùng |
| `code-structure.md` | Từng loại thành phần: đặt ở đâu, đặt tên thế nào, được import gì |
| `coding-conventions.md` | Quy ước code kèm lý do, ví dụ |
| `cross-cutting.md` | Xác thực, xử lý lỗi, log, config: cách làm và điểm vào trong code |
| `nfr.md` | Chỉ tiêu của service, suy từ NFR của SRD, cách đạt và cách đo |
| `testing.md` | Cấp độ test tự động, công cụ, vị trí, test gì, mock gì |

Cạnh `tdd/` có `services/{service}/README.md`: giới thiệu service và bảng "Khi nào đọc file nào". Gemini đọc file này trước, rồi chỉ mở các file cần cho việc đang làm.

- **Không thuộc TDD:** thiết kế của một tính năng cụ thể (DD); kiến trúc chung (SAD).
- **Lưu ý:** ghi quy luật, không liệt kê hiện trạng. Phép thử: thêm một tính năng theo đúng quy ước thì TDD vẫn đúng mà không phải sửa. TDD ở đây không phải test-driven development.

### 2.5. Playbook

Phần thực hành đi kèm TDD: lệnh để chạy, code mẫu để làm theo, điều kiện để coi là xong.

- **Vị trí:** `services/{service}/playbook/` · **Skill:** `foundation`
- **Khi nào viết:** khi service đã có code thật, sau TDD.
- **Ai đọc:** dev và AI agent, trong lúc code.

| File | Nội dung |
| --- | --- |
| `commands.md` | Lệnh cài đặt, chạy, test, build; lệnh chưa chạy thử thì ghi rõ |
| `patterns.md` | Dựng khung tính năng mới, code mẫu, pattern không dùng và cách thay |
| `exceptions.md` | Chỗ cố ý làm khác quy ước, lý do, khi nào bỏ |
| `dod.md` | Definition of Done: điều kiện kiểm được bằng lệnh hoặc bằng cách xem một file |

- **Lưu ý:** chỗ lệch là nợ kỹ thuật thì ghi vào Open Questions, không ghi vào `exceptions.md`.

### 2.6. Data Migration Plan

Cách đưa dữ liệu từ hệ thống cũ sang hệ thống mới mà không mất, không sai.

- **Vị trí:** `system/data-migration/README.md` · **Skill:** `foundation`
- **Khi nào viết:** sau SAD, chỉ khi có hệ thống cũ cần thay thế.
- **Ai viết, ai đọc:** viết với vai trò architect. Khách hàng và đội vận hành đọc.
- **Input bắt buộc:** cấu trúc dữ liệu cũ, domain model trong SRD, thời gian được phép dừng hệ thống.
- **Nội dung:** phạm vi và ràng buộc; mapping entity nguồn sang đích, biến đổi và làm sạch; các bước chuyển đổi kèm thời lượng, rollback; cách kiểm chứng và người quyết định đạt hay không.
- **Không thuộc tài liệu này:** mapping từng cột và script chuyển đổi, làm khi triển khai.
- **Lưu ý:** entity không chuyển vẫn phải ghi kèm lý do. Phải chỉ ra điểm không thể quay lui và phương án rollback trước điểm đó.

---

## 3. Đặc tả và thiết kế chức năng

### 3.1. Common Spec

Quy ước dùng từ hai tính năng trở lên, để SRS, BD, API dẫn tới thay vì mỗi nơi định nghĩa một kiểu.

- **Vị trí:** `system/common-spec/` · **Skill:** `spec`
- **Khi nào viết:** trước SRS đầu tiên, rồi bổ sung dần khi có nội dung dùng chung mới.
- **Ai đọc:** người viết SRS, BD, API; designer; dev; QA.

| File | Nội dung |
| --- | --- |
| `screenflow.md` | Danh sách màn hình `SCR-NNN`, đường vào, vai trò được vào, đặc tả tương ứng |
| `messages.md` | Thông báo cho người dùng `MSG-NNN` |
| `error-codes.md` | Mã lỗi chung, HTTP status, thông báo đi kèm |
| `code-master.md` | Danh mục giá trị dùng chung: trạng thái, phân loại |
| `validation-rules.md` | Quy tắc validate và format chung `VAL-NNN`: ngày giờ, số, tiền, độ dài |
| `i18n.md` | Ngôn ngữ hỗ trợ, cách chọn ngôn ngữ, xử lý khi thiếu bản dịch |

- **Không thuộc Common Spec:** thông báo, quy tắc chỉ một tính năng dùng (SRS); thuật ngữ nghiệp vụ (glossary của SRD).

### 3.2. Brief

Ý hiểu của dev về yêu cầu, viết trước khi nhờ Gemini soạn SRS. Không bắt buộc, nhưng có brief thì SRS sát ý hơn và người review nắm nhanh các quyết định chính.

- **Vị trí:** `features/{feature}/brief.md`
- **Ai viết, ai đọc:** dev viết tay, plugin chỉ đọc. Gemini đọc khi soạn SRS; người review đọc để đối chiếu với SRS.
- **Khác với HLR:** HLR là yêu cầu của khách hàng, đặt ở `system/brd/`. Brief không thay HLR, chỉ dẫn link tới phần liên quan.
- **Nên viết**, tối đa khoảng 50 dòng, gồm 2 mục:
  - **Bối cảnh:** chỉ khi đọc thẳng phần yêu cầu sẽ khó hiểu.
  - **Yêu cầu:** điểm dễ hiểu sai; điểm HLR còn mơ hồ và cách bạn hiểu; yêu cầu bạn đề xuất thêm; phương án đã chọn khi HLR có nhiều cách làm; điều đã trao đổi với khách hàng.
- **Không thuộc brief:** luồng chi tiết, thiết kế UI, API, bảng. Các phần này thuộc SRS, BD, `interfaces/`.
- **Lưu ý:** SRS đã duyệt thì SRS là nguồn đúng, brief không còn dùng làm căn cứ.

### 3.3. SRS (Software Requirements Specification)

Hành vi của một tính năng nhìn từ người dùng cuối. Đây là chuẩn nghiệm thu và là nguồn duy nhất để viết test case.

- **Vị trí:** `features/{feature}/srs.md`, ảnh wireframe ở `assets/` · **Skill:** `spec`
- **Khi nào viết:** đầu mỗi tính năng, trước BD.
- **Ai viết, ai đọc:** BrSE / BA chạy skill. Khách hàng xác nhận; dev, tester làm theo.
- **Input:** HLR, brief, wireframe hoặc mockup, SRD, common spec.
- **Nội dung:**

| Mục | Gồm |
| --- | --- |
| Overview | Yêu cầu của khách hàng, phạm vi và ảnh hưởng, thuật ngữ riêng, điều hướng, phân quyền |
| Business Rules | `BR-NNN`: ngưỡng, giới hạn, công thức, kèm nguồn |
| Screen Specification | Từng màn hình: wireframe `WF-NN`, thành phần UI `UI-NN`, chức năng `FR-NN` (kích hoạt, luồng chính, nhánh và lỗi) |
| Error Messages | `ERR-NNN`: thông báo lỗi riêng của tính năng |
| Non-functional Requirements | Yêu cầu riêng về hiệu năng, bảo mật, log, tương thích |
| Open Questions | Điểm chưa được xác nhận |

- **Bản gọn:** yêu cầu "viết SRS gọn" hoặc "theo user story" thì SRS chỉ còn business rule và user story kèm acceptance criteria.
- **Không thuộc SRS:** API, bảng, giải pháp kỹ thuật (BD, `interfaces/`); quy định dùng chung (SRD, common spec).
- **Lưu ý:** mọi yêu cầu phải có nguồn. Điều Gemini tự suy ra nằm ở Open Questions, bạn cần đọc phần này trước khi duyệt.

### 3.4. BD (Basic Design)

Giải pháp tổng quan cho một SRS: có vấn đề gì phải giải quyết, giải quyết thế nào, luồng xử lý ra sao.

- **Vị trí:** `features/{feature}/bd.md`, mỗi SRS một BD · **Skill:** `spec`
- **Khi nào viết:** sau khi SRS được duyệt. Tính năng đơn giản có thể bỏ qua BD.
- **Ai viết, ai đọc:** dev chạy skill. Tech lead duyệt; BrSE, khách hàng đọc phần I, II để hiểu giải pháp; QA tham khảo.
- **Input:** SRS, SAD, tài liệu của các service liên quan, `interfaces/`, common spec.
- **Nội dung:**

| Phần | Gồm |
| --- | --- |
| I. Tổng quan | Việc cần làm, vấn đề cần giải quyết |
| II. Giải pháp | Giải pháp tổng quan, thành phần thay đổi, chi tiết từng luồng: transaction, xử lý đồng thời, lỗi giữa chừng |
| III. Interface | API và bảng được dùng (link tới `interfaces/`), thay đổi trên interface đang chạy |
| IV. Rủi ro và điểm mở | Rủi ro, giải pháp cho NFR, Open Questions |

- **Không thuộc BD:** class, hàm, câu SQL (DD); field, cột (`interfaces/`); kiến trúc chung (SAD).
- **Ví dụ về mức chi tiết:** "Hai quản lý có thể duyệt cùng một đơn, hệ thống chỉ nhận lượt đầu" thuộc BD. "Dùng `SELECT ... FOR UPDATE` trong repository" thuộc DD.

### 3.5. UI/UX Design

Design system, mockup và prototype do designer làm.

- **Vị trí:** `interfaces/ui/`: `design-system/` dùng chung, mỗi app hoặc prototype một thư mục (`web-admin/`, `mobile-app/`). Plugin chỉ đọc.
- **Dùng để:** làm input cho SRS (thành phần UI, điều hướng) và cho code giao diện.
- **Nên có:** wireframe luồng tương tác, mockup từng màn hình, design system (màu, chữ, component), bố cục trên từng kích thước màn hình, các trạng thái đang tải, trống, lỗi.
- **Lưu ý:** file HTML cho kết quả tốt nhất, vì Gemini đọc được cấu trúc và đánh dấu được từng thành phần. Hành vi (bấm nút thì xảy ra gì) vẫn phải ghi ở SRS.

### 3.6. API contract

Hợp đồng dữ liệu giữa bên gọi và bên được gọi, để hai bên code và mock song song.

- **Vị trí:** `interfaces/contracts/api/{service}/`: `index.md` và mỗi API một file, tên theo hành động (`create-leave-request.md`) · **Skill:** `spec`
- **Khi nào viết:** cùng lượt với BD; cũng có thể yêu cầu riêng.
- **Ai đọc:** dev của cả hai bên, tester viết contract test.
- **Nội dung `index.md`:** quy ước chung của service (base path, xác thực, format lỗi, phân trang, thời gian, version) và danh sách API.
- **Nội dung mỗi API:** request, response (kiểu, bắt buộc, có thể null, ý nghĩa), mã lỗi và khi nào xảy ra, hành vi cần biết, ví dụ.
- **Lưu ý:** API đã chạy thì không sửa file trước khi code. Thay đổi ghi ở BD hoặc `scope.md`, đóng change mới cập nhật. API có OpenAPI sinh từ code thì dẫn link, không chép lại bảng field.

### 3.7. DB design

Cấu trúc lưu trữ của một database.

- **Vị trí:** `interfaces/databases/{database}/`: `erd.md` và `tables/{table_name}.md` · **Skill:** `spec`
- **Khi nào viết:** cùng lượt với BD; cũng có thể yêu cầu riêng.
- **Ai đọc:** dev viết migration và truy vấn, tech lead duyệt.
- **Nội dung `erd.md`:** sơ đồ quan hệ, quy ước chung (khóa chính, cột audit, xóa mềm hay xóa thật, đặt tên), danh sách bảng.
- **Nội dung mỗi bảng:** cột (kiểu, null, mặc định, ràng buộc, ý nghĩa), index và truy vấn mà index phục vụ, khối lượng và thời gian lưu giữ.
- **Không thuộc DB design:** thứ tự migration, cách rollback (DD); file migration (code).

### 3.8. Test Plan

Cách kiểm thử của cả dự án và điều kiện để phát hành.

- **Vị trí:** `testing/test-plan.md`, mỗi dự án một file · **Skill:** `testcase`
- **Khi nào viết:** sau SRD, trước khi viết test case hàng loạt.
- **Ai viết, ai đọc:** viết với vai trò QA lead. Tester, dev lead, PM đọc; khách hàng đọc khi nghiệm thu.
- **Input:** SRD, SAD, `testing.md` của từng service, `deployment.md`.
- **Nội dung:** phạm vi theo nhóm chức năng và mức rủi ro; cấp độ kiểm thử, ai làm, khi nào chạy; cách đo NFR; môi trường; dữ liệu; tiêu chí bắt đầu và kết thúc; quản lý lỗi; vai trò; rủi ro.
- **Không thuộc Test Plan:** lịch theo ngày (để ở công cụ quản lý dự án); cách viết unit test (TDD).
- **Lưu ý:** chỉ ghi cấp độ kiểm thử mà team thật sự làm. Ghi thừa khiến người đọc tưởng rủi ro đã được kiểm.

### 3.9. Test Case

Kịch bản để tester chạy tay, kiểm một tính năng có đúng SRS không.

- **Vị trí:** `features/{feature}/testcases/{name}.md`, xuất Excel thành `{name}-{version}.xlsx` · **Skill:** `testcase`
- **Khi nào viết:** sau khi SRS được duyệt, không cần chờ code.
- **Ai viết, ai đọc:** tester chạy skill, QA lead xác nhận.
- **Input:** SRS. Gemini không lấy kết quả mong đợi từ code, vì code có thể sai.
- **Nội dung:** tóm tắt yêu cầu, chiến lược bao phủ, phần không kiểm ở đây, dữ liệu dùng chung, danh sách test case có mức ưu tiên và ID yêu cầu tương ứng. Test case chia theo nhóm: Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact.
- **Không thuộc Test Case:** unit test, test tự động (code, qua `develop`); luồng qua nhiều tính năng (Test Suite).
- **Lưu ý:** điểm SRS chưa rõ thì nằm ở Open Questions và chưa có test case. Có câu trả lời thì yêu cầu Gemini cập nhật.

### 3.10. Test Suite

Test case cho lỗi chỉ xuất hiện khi ghép các phần lại.

- **Vị trí:** `testing/suites/{loại}/{name}.md` · **Skill:** `testcase`
- **Khi nào viết:** khi các tính năng, service liên quan đã có đặc tả được duyệt.

| Loại | Kiểm gì | Nguồn |
| --- | --- | --- |
| `integration` | Điểm nối giữa hai service hoặc với hệ thống ngoài: bên kia chậm, lỗi, trả trùng | SAD, API contract |
| `contract` | Request, response, mã lỗi, quyền đúng như contract | API contract |
| `e2e` | Luồng nghiệp vụ qua từ hai tính năng | Function list, SRS |
| `performance` | Ngưỡng NFR dưới tải | `nfr.md`, SRS |

- **Lưu ý:** điều kiểm được trọn trong một tính năng thì để ở test case của tính năng đó.

---

## 4. Thiết kế chi tiết và phát triển

### 4.1. Hồ sơ change

Mỗi lần triển khai tính năng, đổi yêu cầu, sửa bug hoặc refactor là một change có thư mục riêng.

- **Vị trí:** `changes/active/{change}/`, đóng xong chuyển sang `changes/archive/` · **Skill:** `develop`
- **Tên:** `{loại}-{số}-{slug}`, VD `cr-018-same-day-leave`. Loại gồm `feat` (tính năng mới), `cr` (đổi hành vi đã có), `bug`, `chore` (refactor, nâng version).
- **Ai viết, ai đọc:** viết với vai trò tech lead giao việc. Người duyệt đọc trước khi cho code; dev hoặc AI agent làm theo.

| File | Khi nào có | Nội dung |
| --- | --- | --- |
| `scope.md` | Luôn có | Mục tiêu, phạm vi, bảng Thay đổi tài liệu (`D-NN`: hiện tại, sau thay đổi), ảnh hưởng. Bug có thêm nguyên nhân gốc. Change nhỏ gộp luôn thiết kế, các bước và cách kiểm tra |
| `tasks.md` | Change lớn | Task theo thứ tự, điều kiện xong của từng task, kiểm tra cuối |
| `qa.md` | Change lớn có câu hỏi | Câu hỏi, phương án đề xuất, người trả lời, câu trả lời |
| `reviews/` | Đã chạy review | Report của `review` |

- **Lưu ý:** bảng Thay đổi tài liệu là căn cứ duy nhất để cập nhật SRS, API, bảng khi đóng change, nên hãy đọc kỹ bảng này khi duyệt. Thay đổi rất nhỏ (một câu chữ, một config) không cần change.

### 4.2. DD (Detail Design)

Cách code một tính năng trong một service, đủ để dev hoặc AI agent làm mà không phải tự quyết điều ảnh hưởng tới người khác.

- **Vị trí:** `features/{feature}/dd/{service}.md` · **Skill:** `develop`
- **Khi nào viết:** trước khi code một tính năng mới. Bỏ qua khi service chỉ làm theo pattern đã có trong playbook.
- **Ai viết, ai đọc:** viết với vai trò senior dev. Người code đọc; tech lead duyệt.
- **Input:** SRS, BD, API contract, DB design, TDD và playbook của service, code hiện tại.
- **Nội dung:** cách làm và phương án đã loại; file, class, hàm chính; các bước xử lý từng luồng, transaction và cách khóa; màn hình và state (frontend); migration, truy vấn khó, cache; lỗi, log, bảo mật khác với TDD; các trường hợp cần unit test, integration test.
- **Không thuộc DD:** nội dung business rule (SRS); field, cột (`interfaces/`); quy ước code chung (TDD); toàn bộ code.
- **Lưu ý:** DD một trang là đủ cho tính năng nhỏ. CR trên tính năng đã chạy thì thiết kế ghi ở `scope.md`, DD chỉ cập nhật khi đóng change.

### 4.3. Report review

Kết quả review code của một change.

- **Vị trí:** `changes/active/{change}/reviews/{phạm vi}-{YYMMDD-HHmm}.md`. Code không thuộc change nào thì kết quả trả trong chat · **Skill:** `review`
- **Khi nào có:** sau khi code xong, trước khi đóng change và merge.

| Phần | Người dùng | Nội dung |
| --- | --- | --- |
| Code Review | Dev | Vấn đề đã kiểm chứng. ❌ Critical, Required phải sửa trước khi merge; ⚠️ Consider, Có sẵn, Nit, FYI không chặn merge |
| Domain Review | Dev | Điều AI không tự xác nhận được, dev kiểm và tick |
| Architecture Review | Tech lead hoặc người peer-review | Câu hỏi ở góc nhìn hệ thống |

- **Lưu ý:** review lại thì Gemini cập nhật chính report đó. Report hỗ trợ người review, không thay thế.

---

## 5. Triển khai và vận hành

### 5.1. Deployment

Cách đưa hệ thống lên các môi trường.

- **Vị trí:** `operations/deployment.md` · **Skill:** `foundation`
- **Khi nào viết:** khi đã có pipeline hoặc cấu hình deploy thật. Chưa có thì Gemini dừng, vì chưa đủ căn cứ.
- **Ai đọc:** dev, đội vận hành.
- **Nội dung:** các giai đoạn của pipeline; thứ tự release giữa các service, điều kiện sang bước sau, rollback; biến môi trường và secret (chỉ ghi tên và nơi lưu, không ghi giá trị).

### 5.2. Runbook

Hướng dẫn cho người trực khi hệ thống có sự cố.

- **Vị trí:** `operations/runbook.md` cho toàn hệ thống, `services/{service}/runbook.md` cho từng service · **Skill:** `foundation`
- **Khi nào viết:** trước khi phát hành, khi hệ thống đã chạy được trên môi trường thật.
- **Ai đọc:** người trực, đội vận hành, dev được gọi hỗ trợ.
- **Nội dung runbook hệ thống:** khoanh vùng service nghi ngờ theo dấu hiệu, kiểm tra sức khỏe, cách xem log và trace, xử lý từng sự cố.
- **Nội dung runbook service:** thêm cách release riêng service đó.
- **Lưu ý:** Gemini không chạy lệnh deploy, rollback để kiểm chứng. Người vận hành cần chạy thử trước khi dựa vào runbook.

---

## 6. Quyết định kỹ thuật

Dùng khi quyết định khó đổi lại, hoặc ảnh hưởng từ hai tính năng hay hai service. Quyết định nhỏ ghi ngay ở DD hoặc TDD.

```mermaid
flowchart LR
  SDD["SDD: so sánh phương án"] --> RFC["RFC: lấy ý kiến"]
  RFC --> ADR["ADR: lưu quyết định"]
  SDD --> ADR
```

SDD và RFC không bắt buộc. Đã biết chọn gì thì viết thẳng ADR. Bảng tra các quyết định còn hiệu lực nằm ở `decisions/README.md`.

### 6.1. SDD (Solution Design Document)

So sánh các phương án cho một bài toán để người có quyền quyết định chọn.

- **Vị trí:** `decisions/sdd/sdd-{NNNN}-{slug}.md` · **Skill:** `decision`
- **Khi nào viết:** chưa biết chọn phương án nào và việc chọn sai thì tốn kém.
- **Ai viết, ai đọc:** viết với vai trò architect, cho người quyết định đọc.
- **Nội dung:** bài toán; ràng buộc và tiêu chí; từng phương án; bảng so sánh và rủi ro lớn nhất; khuyến nghị; kết luận.
- **Lưu ý:** con số do Gemini tự tính được ghi là `ước tính` kèm cách tính.

### 6.2. RFC (Request for Comments)

Đưa một đề xuất cho các team bị ảnh hưởng phản biện trước khi làm.

- **Vị trí:** `decisions/rfc/rfc-{NNNN}-{slug}.md` · **Skill:** `decision`
- **Khi nào viết:** đã có đề xuất cụ thể và cần nhiều bên đồng ý.
- **Ai viết, ai đọc:** người đề xuất viết, các team bị ảnh hưởng đọc.
- **Input:** đề xuất, lý do cần đổi lúc này, bên bị ảnh hưởng, ai phải đồng ý, hạn phản hồi.
- **Nội dung:** bối cảnh; đề xuất; mỗi bên phải làm gì, trước ngày nào; rủi ro và cách quay lại; phương án khác; điều kiện phê duyệt; bảng phản hồi `FB-NN`; kết luận.
- **Lưu ý:** Gemini không tự gửi RFC. Bạn gửi cho các bên rồi đưa phản hồi lại để Gemini ghi vào.

### 6.3. ADR (Architecture Decision Record)

Lưu quyết định đã chốt và lý do, để người sau không tranh luận lại từ đầu. Đây là nơi duy nhất ghi quyết định.

- **Vị trí:** `decisions/adr/adr-{NNNN}-{slug}.md`, mỗi quyết định một file, khoảng một trang · **Skill:** `decision`
- **Khi nào viết:** ngay khi chốt quyết định.
- **Ai đọc:** dev và AI agent về sau, những người đọc được code nhưng không biết lý do.
- **Input:** quyết định, lý do, phương án đã loại.
- **Nội dung:** bối cảnh; quyết định; phương án đã loại và vì sao; hệ quả, gồm cả phần phải chấp nhận mất; nơi phải khớp trong tài liệu và code.
- **Trạng thái:** `Proposed` (chưa chốt), `Accepted` (đang hiệu lực), `Superseded` (đã có ADR khác thay), `Deprecated` (ngừng áp dụng hoặc bị bác).
- **Lưu ý:** ADR đã `Accepted` không sửa nội dung. Đổi quyết định thì viết ADR mới thay thế.
