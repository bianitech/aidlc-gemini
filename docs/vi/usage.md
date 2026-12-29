# Hướng dẫn sử dụng skill

[← README](README.vi.md) | [Các loại tài liệu](documents.md) | [Quy trình](process.md)

## Mục lục

- [1. Nguyên tắc chung](#1-nguyên-tắc-chung)
- [2. Tài liệu nền: foundation](#2-tài-liệu-nền-foundation)
- [3. Đặc tả tính năng: spec](#3-đặc-tả-tính-năng-spec)
- [4. Test case, test plan: testcase](#4-test-case-test-plan-testcase)
- [5. Phát triển: develop](#5-phát-triển-develop)
- [6. Review: review](#6-review-review)
- [7. Quyết định kỹ thuật: decision](#7-quyết-định-kỹ-thuật-decision)
- [8. Cải tiến: retro](#8-cải-tiến-retro)

## 1. Nguyên tắc chung

- Gemini dừng sau mỗi tài liệu và trước khi code để bạn duyệt. Chỉ khi bạn nói rõ là duyệt thì tài liệu mới chuyển `approved`; im lặng hoặc chuyển chủ đề không tính là duyệt.
- Trước khi duyệt, đọc **Open Questions**: đây là những điểm Gemini chưa có căn cứ.
- Thiếu tài liệu đứng trước (VD: chưa có SRD mà viết SAD) thì Gemini báo một lần và hỏi bạn muốn làm nó trước hay làm tiếp.
- Muốn sửa thì nói điều cần sửa, không cần sửa tay file. Có sửa tay thì báo Gemini đọc lại.
- Tên trong ví dụ (`leave-approval`, `api`) là tên thư mục tính năng, service. Không nêu tên thì Gemini tự tìm và báo tên đã chọn.

## 2. Tài liệu nền: `foundation`

Người chạy: BrSE / BA (SRD), Tech Lead (phần còn lại). Làm một lần cho dự án, cập nhật khi dự án thay đổi.

```text
Dùng skill foundation: khởi tạo docs cho dự án này
Dùng skill foundation: viết SRD từ HLR trong docs/system/brd/
Dùng skill foundation: viết TDD cho service api
Dùng skill foundation: thêm quy ước: service api không gọi repository từ controller
```

- "Khởi tạo docs": Gemini đề xuất danh sách tài liệu, bạn chọn, rồi Gemini soạn từng cái.
- Thứ tự nên làm: SRD → SAD → TDD từng service → playbook → deployment, runbook.
- Dự án đã có code thì nên có ít nhất TDD của từng service, vì đó là nơi Gemini đọc quy ước code.
- SRD cần khách hàng xác nhận trước khi `approved`.

## 3. Đặc tả tính năng: `spec`

Người chạy: BrSE / BA (SRS, common spec), Dev (BD, API, DB). Dùng cho tính năng **chưa code**; tính năng đã chạy thì dùng `develop`.

```text
Dùng skill spec: viết SRS cho chức năng duyệt đơn, wireframe ở docs/interfaces/ui/
Dùng skill spec: duyệt SRS, viết BD cho leave-approval
Dùng skill spec: sửa SRS leave-approval: lý do từ chối tối đa 500 ký tự
Dùng skill spec: thiết kế API tạo đơn nghỉ phép cho service api
Dùng skill spec: xuất word SRS leave-approval
```

- Muốn SRS sát ý hơn thì viết `features/{feature}/brief.md` trước, ghi những gì bạn biết về tính năng.
- BD chỉ viết sau khi SRS được duyệt. API contract và DB design sinh cùng lượt với BD, duyệt cùng nhau.
- Chỉ xuất DOCX sau khi tài liệu đã duyệt, nếu không hai bản sẽ lệch nhau.

## 4. Test case, test plan: `testcase`

Người chạy: Tester, QA Lead.

```text
Dùng skill testcase: viết test case cho leave-approval
Dùng skill testcase: cập nhật test case leave-approval: OQ-02 đã có câu trả lời
Dùng skill testcase: viết test e2e cho luồng xin nghỉ tới trừ phép
Dùng skill testcase: viết test plan cho dự án
Dùng skill testcase: xuất excel test case leave-approval
```

- Test case viết từ SRS, không từ code, nên viết được trước khi code xong.
- Script kiểm tra mọi yêu cầu trong SRS đã có test case, hoặc có lý do không kiểm.
- Sau khi sửa bug: "bổ sung test case cho bug vừa sửa".
- Muốn xuất Excel theo mẫu của dự án thì đặt mẫu ở `.aidlc/templates/testcase.xlsx`.
- Test tự động trong code thuộc `develop`.

## 5. Phát triển: `develop`

Người chạy: Dev. Người duyệt DD: Tech Lead.

**Tính năng mới**

```text
Dùng skill develop: triển khai leave-approval
```

Gemini soạn `scope.md` và DD, chờ duyệt → soạn `tasks.md`, chờ duyệt → code và chạy test.

**Đổi yêu cầu, sửa bug, refactor**

```text
fix bug: duyệt đơn hai lần thì trừ phép hai lần
CR: cho phép xin nghỉ trong ngày
```

Gemini chọn cách làm theo kích thước thật của thay đổi:

| Loại | Khi nào | Gemini dừng chờ duyệt |
| --- | --- | --- |
| Sửa thẳng | Đổi câu chữ, một config; tối đa 2 file, khoảng 20 dòng, không chạm API, DB, luồng nghiệp vụ | Không, và không tạo hồ sơ |
| Bug rõ | SRS đã quy định hành vi đúng, đã chắc nguyên nhân, không chạm API, DB, phân quyền | Trước khi đóng change |
| Change nhỏ | Bug khác, CR nhỏ, refactor nhỏ | Sau `scope.md`; trước khi đóng change |
| Change lớn | Tính năng mới; đổi API đang có bên gọi, kiến trúc, phân quyền; code ở từ hai service | Sau scope và DD; sau `tasks.md`; trước khi đóng change |

**Đóng change**

```text
Dùng skill develop: đóng change
```

Gemini đối chiếu code với `scope.md`, cập nhật SRS, BD, API, bảng, rồi chuyển hồ sơ sang `changes/archive/`. Làm bước này **trước khi merge**. Bỏ qua thì lần sau Gemini sẽ đọc phải thông tin cũ.

## 6. Review: `review`

Người chạy: Dev. Nên chạy ở **phiên mới**, vì phiên vừa viết code khó thấy lỗi của chính nó.

```text
Dùng skill review: review change cr-018
Dùng skill review: review branch này
Dùng skill develop: sửa theo report review
Dùng skill review: review lại
```

- Code thuộc một change: tạo report 3 phần trong `reviews/` của change đó. Không thuộc change nào: trả lời trong chat, không tạo file.
- Sửa hết mục ❌, tick phần Domain Review, rồi đóng change và merge.
- Muốn mọi lần review đều phân tích phạm vi ảnh hưởng thì đặt `review_impact_analysis: true` trong `.aidlc/config.yml`.

## 7. Quyết định kỹ thuật: `decision`

Người chạy: Tech Lead, hoặc người đề xuất.

```text
Dùng skill decision: so sánh các phương án gửi email, viết tài liệu để chốt
Dùng skill decision: viết RFC bỏ API v1, cần team mobile và web đồng ý
Dùng skill decision: ghi phản hồi RFC-0002: team mobile cần thêm 2 tuần
Dùng skill decision: viết ADR: dùng RabbitMQ để gửi sự kiện giữa các service
Dùng skill decision: duyệt ADR-0001
```

- Chưa biết chọn gì: SDD. Đã có đề xuất, cần nhiều bên đồng ý: RFC. Đã chốt: ADR.
- Chọn một phương án của SDD hoặc chốt RFC thì Gemini viết ADR và chờ bạn duyệt.
- Sau khi duyệt ADR, Gemini nêu những tài liệu và code cần sửa theo, kèm skill tương ứng.
- Chỉ hỏi nhanh "nên dùng A hay B" thì Gemini trả lời trong chat, không tạo file.

## 8. Cải tiến: `retro`

Khi bạn sửa hoặc chê output của một skill, Gemini tự ghi log vào `.aidlc/retro/`. Định kỳ chạy:

```text
Dùng skill retro
Dùng skill retro: góp ý: skill testcase nên hỗ trợ Gherkin
Dùng skill retro: dọn perspective
```

- Bài học riêng của dự án được đưa vào `.aidlc/perspectives/`, và Gemini đọc trước khi soạn loại tài liệu đó.
- Thiếu sót của chính skill được ghi vào `.aidlc/retro/feedback.md`, đã ẩn dữ liệu dự án, để gửi cho người phụ trách plugin.
