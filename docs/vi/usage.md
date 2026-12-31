# Hướng dẫn sử dụng skill

[← README](README.vi.md) | [Các loại tài liệu](documents.md) | [Quy trình](process.md)

## Mục lục

- [1. Nguyên tắc chung](#1-nguyên-tắc-chung)
- [2. Tài liệu nền: foundation](#2-tài-liệu-nền-foundation)
- [3. Đặc tả tính năng: spec](#3-đặc-tả-tính-năng-spec)
- [4. Test case và test plan: testcase](#4-test-case-và-test-plan-testcase)
- [5. Phát triển: develop](#5-phát-triển-develop)
- [6. Review code: review](#6-review-code-review)
- [7. Quyết định kỹ thuật: decision](#7-quyết-định-kỹ-thuật-decision)
- [8. Cải tiến quy trình: retro](#8-cải-tiến-quy-trình-retro)

## 1. Nguyên tắc chung

- Gemini luôn dừng lại sau mỗi tài liệu và trước khi sửa code để chờ bạn duyệt. Chỉ khi bạn xác nhận rõ ràng là duyệt thì tài liệu mới chuyển sang `approved`; việc bạn không phản hồi hoặc chuyển sang chủ đề khác sẽ không được tính là duyệt.
- Trước khi duyệt bất kỳ tài liệu nào, hãy kiểm tra mục **Open Questions** — đó là những điểm Gemini chưa đủ thông tin và đang phải tạm giả định.
- Nếu bạn làm bước sau khi thiếu tài liệu đứng trước (ví dụ viết SAD khi chưa có SRD), Gemini sẽ nhắc một lần và hỏi bạn muốn tạo tài liệu trước hay tiếp tục luôn.
- Khi muốn chỉnh sửa nội dung tài liệu, bạn chỉ cần nhắn yêu cầu cho Gemini thay vì phải sửa tay. Nếu bạn có tự sửa trực tiếp trong file, hãy báo để Gemini đọc lại.
- Trong các ví dụ bên dưới, `leave-approval` là tên thư mục tính năng còn `api` là tên service. Nếu bạn không nêu rõ tên, Gemini sẽ tự tìm trong dự án và báo lại tên đã chọn.

## 2. Tài liệu nền: `foundation`

Người chạy: BrSE / BA (với SRD), Tech Lead (với các tài liệu còn lại). Thường làm một lần khi khởi tạo dự án và cập nhật khi kiến trúc hoặc quy ước thay đổi.

```text
Dùng skill foundation: khởi tạo docs cho dự án này
Dùng skill foundation: viết SRD từ HLR trong docs/system/brd/
Dùng skill foundation: viết TDD cho service api
Dùng skill foundation: thêm quy ước: service api không gọi repository từ controller
```

- Khi chạy lệnh "khởi tạo docs", Gemini sẽ đề xuất danh sách tài liệu phù hợp để bạn chọn trước, rồi mới soạn từng phần.
- Thứ tự nên làm: SRD → SAD → TDD của từng service → playbook → deployment và runbook.
- Với dự án đã có sẵn code, tối thiểu nên viết TDD cho từng service, vì Gemini dựa vào đây để tuân thủ quy ước code.
- SRD cần có xác nhận của khách hàng trước khi chuyển trạng thái sang `approved`.

## 3. Đặc tả tính năng: `spec`

Người chạy: BrSE / BA (với SRS, common spec), Dev (với BD, API, DB). Skill này chỉ dùng cho tính năng **chưa code**; nếu tính năng đã chạy rồi và cần đổi yêu cầu, hãy dùng `develop`.

```text
Dùng skill spec: viết SRS cho chức năng duyệt đơn, wireframe ở docs/interfaces/ui/
Dùng skill spec: duyệt SRS, viết BD cho leave-approval
Dùng skill spec: sửa SRS leave-approval: lý do từ chối tối đa 500 ký tự
Dùng skill spec: thiết kế API tạo đơn nghỉ phép cho service api
Dùng skill spec: xuất word SRS leave-approval
```

- Nếu muốn bản SRS sát ý ngay từ đầu, bạn có thể viết trước file `features/{feature}/brief.md` ghi ngắn gọn những điểm chính của yêu cầu (xem cách viết ngắn gọn ở [Các loại tài liệu — Brief](documents.md#32-brief)).
- Chỉ nên viết BD sau khi SRS đã được duyệt. API contract và DB design sẽ được tạo cùng lượt với BD để tiện duyệt đồng bộ.
- Chỉ xuất file Word (DOCX) sau khi tài liệu đã duyệt, tránh trường hợp bản Word và bản Markdown bị lệch nhau.

## 4. Test case và test plan: `testcase`

Người chạy: Tester, QA Lead.

```text
Dùng skill testcase: viết test case cho leave-approval
Dùng skill testcase: cập nhật test case leave-approval: OQ-02 đã có câu trả lời
Dùng skill testcase: viết test e2e cho luồng xin nghỉ tới trừ phép
Dùng skill testcase: viết test plan cho dự án
Dùng skill testcase: xuất excel test case leave-approval
```

- Test case được viết dựa trên SRS chứ không dựa trên code, nên tester có thể viết ngay sau khi SRS được duyệt mà không cần chờ code xong.
- Script kiểm tra sẽ rà xem mọi yêu cầu trong SRS đã có test case tương ứng hay chưa (hoặc đã ghi lý do bỏ qua hay chưa).
- Sau khi dev sửa bug, bạn có thể nhắn: "bổ sung test case cho bug vừa sửa".
- Để xuất Excel theo đúng biểu mẫu của dự án, đặt file mẫu tại `.aidlc/templates/testcase.xlsx`.
- Lưu ý: skill này dành cho test case chạy tay; việc viết unit test hay test tự động trong code thuộc về `develop`.

## 5. Phát triển: `develop`

Người chạy: Dev. Người duyệt Detail Design (DD): Tech Lead.

**Triển khai tính năng mới:**

```text
Dùng skill develop: triển khai leave-approval
```

Gemini sẽ soạn `scope.md` và DD rồi dừng chờ duyệt → sau khi duyệt sẽ soạn `tasks.md` và chờ duyệt tiếp → rồi mới viết code và chạy test.

**Đổi yêu cầu (CR), sửa bug hoặc refactor:**

```text
fix bug: duyệt đơn hai lần thì trừ phép hai lần
CR: cho phép xin nghỉ trong ngày
```

Tùy theo độ lớn và mức rủi ro thực tế của thay đổi, Gemini sẽ chọn mức quy trình tương ứng:

| Mức độ | Áp dụng khi | Thời điểm Gemini dừng chờ duyệt |
| --- | --- | --- |
| Sửa thẳng | Đổi câu chữ hoặc một dòng config; tối đa 2 file, khoảng 20 dòng, không ảnh hưởng API, DB hay luồng nghiệp vụ | Không dừng, không tạo hồ sơ change |
| Bug đã rõ nguyên nhân | SRS đã quy định rõ hành vi đúng, biết chắc lỗi ở đâu, không chạm API, DB hay phân quyền | Trước khi đóng change |
| Change nhỏ | Các bug khác, CR nhỏ, refactor nhỏ | Sau khi có `scope.md`, và trước khi đóng change |
| Change lớn | Tính năng mới; sửa API đang có bên gọi, đổi kiến trúc hoặc phân quyền; sửa code ở từ 2 service trở lên | Sau `scope.md` và DD; sau `tasks.md`; và trước khi đóng change |

**Đóng change:**

```text
Dùng skill develop: đóng change
```

Gemini sẽ đối chiếu code thực tế với `scope.md`, cập nhật lại SRS, BD, API contract và DB design cho khớp, rồi chuyển hồ sơ change vào `changes/archive/`. Luôn chạy bước này **trước khi merge**, nếu không ở các lần làm việc sau Gemini sẽ đọc phải tài liệu cũ.

## 6. Review code: `review`

Người chạy: Dev. Nên mở một **phiên chat mới** để chạy review, vì phiên vừa viết code thường dễ bỏ sót lỗi của chính mình.

```text
Dùng skill review: review change cr-018
Dùng skill review: review branch này
Dùng skill develop: sửa theo report review
Dùng skill review: review lại
```

- Nếu code thuộc một change đang mở, Gemini sẽ lưu report review (gồm 3 phần) vào thư mục `reviews/` của change đó. Nếu code không thuộc change nào, kết quả review chỉ trả lời trực tiếp trong chat và không tạo file.
- Sau khi có report: sửa hết các mục ❌, tự kiểm tra và đánh dấu phần Domain Review, sau đó mới đóng change và merge.
- Nếu muốn mọi lần review đều tự động phân tích phạm vi ảnh hưởng, đặt `review_impact_analysis: true` trong `.aidlc/config.yml`.

## 7. Quyết định kỹ thuật: `decision`

Người chạy: Tech Lead, hoặc người đề xuất phương án.

```text
Dùng skill decision: so sánh các phương án gửi email, viết tài liệu để chốt
Dùng skill decision: viết RFC bỏ API v1, cần team mobile và web đồng ý
Dùng skill decision: ghi phản hồi RFC-0002: team mobile cần thêm 2 tuần
Dùng skill decision: viết ADR: dùng RabbitMQ để gửi sự kiện giữa các service
Dùng skill decision: duyệt ADR-0001
```

- Cách chọn loại tài liệu: chưa biết chọn giải pháp nào → viết SDD; đã có đề xuất nhưng cần nhiều team đồng thuận → viết RFC; đã chốt phương án và cần lưu lý do → viết ADR.
- Khi bạn chọn một phương án từ SDD hoặc chốt RFC, Gemini sẽ tự soạn bản ADR tương ứng và chờ bạn duyệt.
- Sau khi ADR được duyệt, Gemini sẽ liệt kê các tài liệu và phần code cần sửa theo quyết định mới, kèm tên skill nên dùng.
- Nếu chỉ cần hỏi nhanh kiểu "nên dùng A hay B", Gemini sẽ trả lời ngay trong chat chứ không tạo file tài liệu.

## 8. Cải tiến quy trình: `retro`

Mỗi khi bạn sửa lại hoặc góp ý cho output của một skill, Gemini sẽ tự ghi nhận vào `.aidlc/retro/`. Định kỳ, bạn chạy các lệnh sau để rà soát:

```text
Dùng skill retro
Dùng skill retro: góp ý: skill testcase nên hỗ trợ Gherkin
Dùng skill retro: dọn perspective
```

- Những lưu ý mang tính đặc thù của dự án sẽ được tổng hợp vào `.aidlc/perspectives/`, để các lần sau Gemini đọc trước khi soạn đúng loại tài liệu đó.
- Những điểm thiếu sót thuộc về bản thân skill sẽ được ghi vào `.aidlc/retro/feedback.md` (đã lược bỏ dữ liệu nhạy cảm của dự án) để bạn gửi lại cho người bảo trì plugin.
