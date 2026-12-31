# aidlc — Quy trình phát triển phần mềm cùng AI cho Gemini (Antigravity)

[English](../../README.md) | Tiếng Việt

## Mục lục

- [Giới thiệu](#giới-thiệu)
  - [Plugin này giải quyết vấn đề gì](#plugin-này-giải-quyết-vấn-đề-gì)
  - [Chọn aidlc hay aidlc-lite](#chọn-aidlc-hay-aidlc-lite)
  - [Các skill](#các-skill)
  - [Đọc thêm tài liệu nào](#đọc-thêm-tài-liệu-nào)
- [1. Cài đặt](#1-cài-đặt)
  - [1.1. Yêu cầu](#11-yêu-cầu)
  - [1.2. Cài plugin](#12-cài-plugin)
  - [1.3. Kiểm tra và cập nhật](#13-kiểm-tra-và-cập-nhật)
  - [1.4. Rule đi kèm plugin](#14-rule-đi-kèm-plugin)
- [2. Bắt đầu nhanh](#2-bắt-đầu-nhanh)
- [3. Cấu trúc tài liệu](#3-cấu-trúc-tài-liệu)
- [4. Điều chỉnh theo dự án](#4-điều-chỉnh-theo-dự-án)
- [5. Hành vi tự động (hook)](#5-hành-vi-tự-động-hook)
- [6. FAQ](#6-faq)

## Giới thiệu

`aidlc` là một quy trình triển khai cụ thể của **agentic coding** cho Gemini (Antigravity): thay vì để AI tự code theo prompt rời rạc, team làm việc qua một vòng đời có tài liệu rõ ràng — từ tài liệu nền, đặc tả tính năng, test case, cho tới code và review.

### Plugin này giải quyết vấn đề gì

Một hệ thống thực tế thường có nhiều service do nhiều team cùng làm — chẳng hạn một hệ thống bán hàng gồm backend API, trang quản trị, web bán hàng và app mobile. Một tính năng như đặt hàng sẽ liên quan tới nhiều service cùng lúc. Nếu không có cách quản lý thống nhất, mỗi team rất dễ hiểu yêu cầu theo một kiểu, còn tài liệu thì phân tán và nhanh chóng bị lệch so với code đang chạy.

`aidlc` giải quyết chuyện này bằng 4 nguyên tắc:

- **Một nguồn yêu cầu chung cho mọi team:** mỗi tính năng có một thư mục riêng chứa SRS, BD và test case dùng chung. Phần thiết kế chi tiết (Detail Design) mới tách theo từng service, nhưng vẫn gắn ngược về đúng SRS đó.
- **Mỗi service có quy ước kỹ thuật riêng:** TDD và playbook đặt theo từng service. Trước khi sửa code, Gemini phải đọc tài liệu của service tương ứng để code đúng với cấu trúc và quy ước đang có.
- **Tài liệu luôn khớp với hệ thống đang chạy:** mọi thay đổi mới được gom vào một hồ sơ change riêng. Khi code và review xong mới cập nhật ngược lại vào tài liệu chính.
- **Tự động kiểm tra độ khớp giữa các tài liệu:** các mục yêu cầu đều có mã ID để liên kết với nhau. Script đi kèm sẽ báo nếu có liên kết bị hỏng hoặc có yêu cầu chưa có test case.

Với dự án đơn, team nhỏ hoặc làm một mình, bạn chỉ cần bỏ qua các tài liệu tùy chọn (như SAD, BD, DD, Playbook, Test Plan...) và dùng các tài liệu cốt lõi; khi đó thư mục `docs/services/` chỉ có một thư mục con.

### Chọn `aidlc` hay `aidlc-lite`

Cả `aidlc` và `aidlc-lite` đều là quy trình triển khai cụ thể của **agentic coding**, cùng theo nguyên tắc: Gemini soạn tài liệu, dừng chờ bạn duyệt, rồi mới viết code.

- **`aidlc` (plugin này)** là phiên bản hiện tại, dùng được cho cả hệ thống nhiều service/nhiều team lẫn dự án đơn. Với dự án lớn hoặc cần bàn giao tài liệu cho khách hàng, bạn dùng đủ quy trình (SRS, BD, DD theo service, kiến trúc, quyết định kỹ thuật). Với dự án đơn, team nhỏ hoặc làm một mình, chỉ cần không tạo các tài liệu tùy chọn là vẫn gọn nhẹ — mà sau này dự án phình to vẫn mở rộng tiếp được trên cùng cấu trúc.
- **[`aidlc-lite`](https://github.com/bianitech/aidlc-lite-gemini)** là phiên bản cũ (legacy) của `aidlc`, hướng tới dự án đơn, team nhỏ hoặc làm một mình, với ưu điểm là **triển khai và sử dụng đơn giản hơn `aidlc`**. Bạn chỉ cần mô tả dự án trong vài file steering (nghiệp vụ, công nghệ, cấu trúc code), mỗi tính năng gồm 3 file (`requirements.md`, `design.md`, `tasks.md`), bug hoặc thay đổi nhỏ dùng một file riêng.

| Tiêu chí | `aidlc` (hiện tại) | `aidlc-lite` (legacy) |
| --- | --- | --- |
| Phù hợp với | Mọi cỡ dự án: đầy đủ cho hệ thống nhiều service/team, hoặc bỏ qua tài liệu tùy chọn cho dự án đơn, team nhỏ, làm một mình | Dự án đơn, team nhỏ hoặc làm một mình muốn cách triển khai và sử dụng đơn giản nhất |
| Tài liệu nền | SRD, TDD cho từng service (SAD, playbook tùy chọn) | Steering: `product.md`, `tech.md`, `structure.md` |
| Tài liệu tính năng | SRS bắt buộc; BD, API contract, DB design, Detail Design theo service tùy chọn | `requirements.md`, `design.md`, `tasks.md` |
| Đổi yêu cầu, sửa bug | Mở hồ sơ change riêng; khi đóng change mới cập nhật lại SRS, API, DB | Một file `cr_*.md` hoặc `fixbug_*.md` trong thư mục tính năng |
| Kiểm thử | Test case (bắt buộc); test suite liên tính năng, test plan (tùy chọn) | Test case |
| Quyết định kỹ thuật | SDD, RFC, ADR (tùy chọn) | Không có |
| Xuất file | Word (SRS, BD), Excel (test case) | Excel (test case) |
| Số skill | 7 | 4 |
| Đánh đổi | Cấu trúc nhiều mục hơn, cần hiểu quy trình change và trạng thái tài liệu | Là bản legacy; triển khai và sử dụng đơn giản hơn nhưng không có SRS / BD, không tách tài liệu theo từng service |

Cách chọn nhanh:

- **Bắt đầu dự án mới:** chọn `aidlc`. Nếu là dự án đơn, team nhỏ hoặc làm một mình, chỉ cần bỏ qua các tài liệu tùy chọn.
- **Dự án đơn muốn triển khai và sử dụng thật đơn giản, hoặc đã quen cấu trúc cũ:** có thể chọn [`aidlc-lite`](https://github.com/bianitech/aidlc-lite-gemini).

Mỗi dự án chỉ nên bật **một** trong hai plugin. Nếu bật cả hai, hook sẽ chạy trùng và các skill bị chồng chéo. Hai plugin cũng dùng cấu trúc `docs/` khác nhau và không tự chuyển đổi qua lại. `aidlc-lite` nằm ở repo riêng: [aidlc-lite-gemini](https://github.com/bianitech/aidlc-lite-gemini).

> Dự án đang dùng cấu trúc của bản `aidlc` 0.x (`docs/specs`, `docs/steerings`): plugin không tự chuyển đổi sang cấu trúc mới. Bạn có thể dùng skill `foundation` để đọc steering cũ làm đầu vào khi tạo tài liệu nền mới; còn các file spec cũ sẽ cần viết lại khi đụng tới.

### Các skill

| Skill | Dùng khi |
| --- | --- |
| `foundation` | Tạo và cập nhật tài liệu nền: SRD, SAD, TDD, playbook, data migration, deployment, runbook |
| `spec` | Viết SRS, BD, API contract, thiết kế DB cho tính năng mới; xuất SRS / BD sang Word |
| `develop` | Triển khai tính năng, xử lý CR, sửa bug, refactor; viết Detail Design; đóng change |
| `testcase` | Viết test case, test plan cho tester; xuất Excel |
| `review` | Review code và đối chiếu với SRS, API contract, thiết kế DB |
| `decision` | So sánh phương án (SDD), lấy ý kiến các team (RFC), lưu quyết định kỹ thuật (ADR) |
| `retro` | Tổng hợp những lần bạn sửa output của AI để rút kinh nghiệm cho dự án |

Bạn không bắt buộc phải nêu đúng tên skill. Cứ nói tự nhiên như "viết SRS cho màn hình đăng nhập" hay "review code vừa sửa", Gemini sẽ tự chọn skill phù hợp. Chỉ cần nêu thẳng tên skill khi thấy Gemini chọn nhầm, ví dụ "dùng skill `spec` của plugin `aidlc`".

### Đọc thêm tài liệu nào

| Tài liệu | Đọc để làm gì |
| --- | --- |
| [Quy trình AI-DLC](process.md) | Hiểu cách phân công giữa các vai trò trong team, cách duyệt output của AI và cách xử lý khi yêu cầu thay đổi giữa chừng |
| [Các loại tài liệu](documents.md) | Quyết định dự án cần tạo những tài liệu nào, và biết chính xác thông tin nào nên đặt vào file nào để tránh viết trùng |
| [Hướng dẫn sử dụng skill](usage.md) | Nắm cách gọi từng skill trong công việc hằng ngày, xem câu lệnh mẫu và các lưu ý để tránh làm sai bước |

---

## 1. Cài đặt

Thực hiện lần lượt: kiểm tra yêu cầu (1.1) → cài plugin (1.2) → kiểm tra (1.3).

### 1.1. Yêu cầu

- Google Antigravity (Gemini).
- Node.js để chạy các hook của plugin trong `hooks/aidlc-hooks.js`.
- Python 3 để chạy script kiểm tra tài liệu. Chỉ cần cài thêm thư viện Python khi bạn dùng các tính năng tương ứng:
  - Xuất SRS / BD sang Word (DOCX): `pip install python-docx`
  - Xuất test case sang Excel: `pip install openpyxl`
  - Đánh dấu thành phần trên wireframe HTML: `pip install beautifulsoup4`

### 1.2. Cài plugin

Repo này chính là thư mục gốc của một Antigravity plugin (`plugin.json`, `hooks.json`, `rules/`, `skills/`, `hooks/`, `shared/`). Chọn **một** scope:

#### Cách 1: Scope user (khuyến nghị — dùng cho mọi dự án trên máy)

macOS / Linux:

```bash
git clone https://github.com/bianitech/aidlc-gemini.git ~/.gemini/config/plugins/aidlc
```

Windows (PowerShell):

```powershell
git clone https://github.com/bianitech/aidlc-gemini.git "$env:USERPROFILE\.gemini\config\plugins\aidlc"
```

#### Cách 2: Scope workspace (dùng chung cho cả team trong một repo)

Chạy tại thư mục gốc của dự án:

```bash
git clone https://github.com/bianitech/aidlc-gemini.git .agents/plugins/aidlc
```

> Antigravity tự động phát hiện plugin trong `~/.gemini/config/plugins/` (global) và `.agents/plugins/` (workspace). Plugin có hiệu lực ngay ở lượt tiếp theo hoặc session mới.

### 1.3. Kiểm tra và cập nhật

Cài thành công khi:

- Trang **Customizations / Plugins** hiển thị **AI-DLC** (`aidlc`) đang bật với đủ 7 skill (`foundation`, `spec`, `develop`, `testcase`, `review`, `decision`, `retro`), rules và hooks.
- Có thể chạy thử unit test của hook:

```bash
node --test ~/.gemini/config/plugins/aidlc/hooks/aidlc-hooks.test.js
```

Khi plugin có bản mới:

```bash
git -C ~/.gemini/config/plugins/aidlc pull
```

(Hoặc `git -C .agents/plugins/aidlc pull` nếu cài ở scope workspace.)

### 1.4. Rule đi kèm plugin

Khác với bản Claude Code, plugin này đóng gói sẵn cả rule cốt lõi của AIDLC lẫn các rule khuyến nghị trong thư mục `rules/`:

| Rule | Nội dung |
| --- | --- |
| [AGENTS.md](../../rules/AGENTS.md) | Chọn đúng skill AIDLC và coi tài liệu dự án là quy tắc bắt buộc |
| [communication.md](../../rules/communication.md) | Trả lời và viết tài liệu cùng ngôn ngữ với người dùng; tên file, identifier dùng tiếng Anh; trả lời ngắn gọn |
| [coding-principles.md](../../rules/coding-principles.md) | Nguyên tắc code: theo cấu trúc dự án, KISS, DRY, SRP, YAGNI, convention |
| [context-optimization.md](../../rules/context-optimization.md) | Không gọi lại skill đã nạp trong hội thoại |
| [git-safety.md](../../rules/git-safety.md) | Không tự ý thay đổi trạng thái git local/remote khi chưa có yêu cầu và xác nhận rõ từ người dùng |
| [karpathy-coding-guideline.md](../../rules/karpathy-coding-guideline.md) | Đọc và tuân theo skill `karpathy-guidelines` trước khi viết, sửa, refactor, review hoặc thiết kế code |

Mọi rule trong `rules/` đều tự động áp dụng khi plugin đang bật. Không cần rule tùy chọn nào thì xoá file tương ứng trong `rules/` (giữ lại `AGENTS.md`).

---

## 2. Bắt đầu nhanh

**Bước 1. Đặt tài liệu yêu cầu của khách hàng** (HLR, BRD), nếu có, vào thư mục `docs/system/brd/`.

**Bước 2. Tạo tài liệu nền** (chỉ cần làm một lần khi bắt đầu dự án):

```text
Dùng skill foundation: khởi tạo docs cho dự án này
```

Gemini sẽ đề xuất danh sách tài liệu nền, soạn từng phần và dừng chờ bạn duyệt. Với dự án đã có sẵn code, tối thiểu nên tạo TDD cho từng service. Nếu chưa kịp tạo tài liệu nền, bạn vẫn có thể làm tính năng ngay — khi đó Gemini sẽ đọc và làm theo quy ước đang có trong code.

**Bước 3. Triển khai một tính năng theo quy trình:**

```text
Dùng skill spec: viết SRS cho chức năng duyệt đơn, wireframe ở docs/interfaces/ui/
Dùng skill spec: viết BD cho leave-approval
Dùng skill testcase: viết test case cho leave-approval
Dùng skill develop: triển khai leave-approval
Dùng skill review: review change này
Dùng skill develop: đóng change
```

Gemini sẽ tự dừng để bạn duyệt sau mỗi tài liệu và trước khi bắt đầu sửa code. Nên mở một phiên mới khi chạy review, và nhớ đóng change trước khi merge PR.

**Khi cần sửa bug hoặc đổi yêu cầu**, cứ nói thẳng với Gemini:

```text
fix bug: duyệt đơn hai lần thì trừ phép hai lần
```

Để biết cách gọi từng skill cho đúng tình huống và tránh làm sót bước, xem [Hướng dẫn sử dụng skill](usage.md).

---

## 3. Cấu trúc tài liệu

Tên trong ngoặc ở sơ đồ bên dưới cho biết skill nào tạo ra tài liệu đó. Nhãn `[chỉ đọc]` là tài liệu do người đưa vào, plugin chỉ đọc chứ không tự sửa.

```text
project-root/
├── docs/
│   ├── README.md                       # trang tổng quan: danh sách service, mục lục tài liệu (foundation)
│   ├── CHANGELOG.md                    # nhật ký thay đổi tài liệu
│   ├── system/                         # tài liệu chung của toàn hệ thống
│   │   ├── brd/                        # [chỉ đọc] HLR, BRD của khách hàng
│   │   ├── srd/                        # yêu cầu hệ thống: chức năng, phân quyền, NFR   (foundation)
│   │   ├── sad/                        # kiến trúc tổng thể                             (foundation)
│   │   ├── data-migration/             # kế hoạch chuyển dữ liệu từ hệ thống cũ         (foundation)
│   │   └── common-spec/                # quy ước dùng chung: màn hình, thông báo, lỗi   (spec)
│   ├── interfaces/                     # điểm giao tiếp giữa các thành phần
│   │   ├── ui/                         # [chỉ đọc] mockup, prototype
│   │   ├── contracts/api/{service}/    # index.md, mỗi API một file                     (spec)
│   │   └── databases/{database}/       # erd.md, tables/                                (spec)
│   ├── services/{service}/             # một đơn vị triển khai: backend, web, mobile
│   │   ├── README.md                   # hướng dẫn khi nào cần đọc file nào             (foundation)
│   │   ├── tdd/                        # stack, cấu trúc code, coding convention        (foundation)
│   │   ├── playbook/                   # lệnh chạy, code mẫu, Definition of Done        (foundation)
│   │   └── runbook.md                  # hướng dẫn vận hành riêng service               (foundation)
│   ├── features/{feature}/             # một tính năng, dùng chung cho mọi team
│   │   ├── brief.md                    # [chỉ đọc] ghi chú nhanh của dev, tùy chọn
│   │   ├── srs.md                      # đặc tả hành vi nhìn từ người dùng              (spec)
│   │   ├── bd.md                       # thiết kế giải pháp tổng quan                   (spec)
│   │   ├── assets/                     # ảnh wireframe dùng trong SRS                   (spec)
│   │   ├── dd/{service}.md             # thiết kế chi tiết theo từng service            (develop)
│   │   └── testcases/                  # test case và file Excel xuất ra                (testcase)
│   ├── testing/                        # test-plan.md, suites/                          (testcase)
│   ├── operations/                     # deployment.md, runbook.md                      (foundation)
│   ├── decisions/                      # README.md, sdd/, rfc/, adr/                    (decision)
│   └── changes/
│       ├── active/{change}/            # scope.md, tasks.md, qa.md                      (develop)
│       │   └── reviews/                # report review                                  (review)
│       └── archive/                    # hồ sơ change đã đóng
└── .aidlc/                             # cấu hình và tùy chỉnh riêng cho AI, xem mục 4
    ├── config.yml
    ├── perspectives/{type}.md
    ├── templates/
    └── retro/                          # retro log, feedback                            (retro)
```

- **Không cần tạo đủ toàn bộ cây thư mục trên.** Theo quy trình chuẩn, các tài liệu **bắt buộc** gồm: `docs/README.md`, `srd/` (hoặc tối thiểu `tdd/` cho từng service nếu dự án đã có code), `srs.md`, `testcases/`, `changes/active/{change}/scope.md` và report review trước khi merge. Các phần còn lại (`brd/`, `sad/`, `playbook/`, `common-spec/`, `brief.md`, `bd.md`, `dd/`, `testing/`, `operations/`, `decisions/`...) đều là **tùy chọn** — chỉ tạo khi dự án hoặc tính năng thực sự cần.
- Nếu chưa biết loại thông tin nào nên đặt vào file nào hoặc muốn xem chi tiết điều kiện tạo từng loại tài liệu, tra cứu ở [Các loại tài liệu](documents.md).
- Trạng thái tài liệu đi theo vòng đời `draft` → `approved` → `implemented`. Để hiểu khi nào được dùng tài liệu làm đầu vào và cách cập nhật khi yêu cầu đổi, đọc [Quy trình AI-DLC, mục 6](process.md#6-liên-kết-nguồn-và-quản-lý-thay-đổi).
- Nếu cần chỉnh tay frontmatter hoặc tự đặt mã ID sao cho hợp lệ với script kiểm tra, xem [docs-conventions.md](../../shared/docs-conventions.md).

---

## 4. Điều chỉnh theo dự án

Mọi file trong thư mục `.aidlc/` đều không bắt buộc. Nếu không tạo, plugin sẽ chạy theo cấu hình mặc định.

**Cấu hình chung** đặt tại `.aidlc/config.yml`, chỉ cần khai báo những key muốn đổi:

| Key | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `docs_dir` | `docs` | Đường dẫn thư mục gốc chứa tài liệu |
| `review_impact_analysis` | `false` | Đặt `true` nếu muốn mọi lần review đều phân tích phạm vi ảnh hưởng |

**Perspective** là nơi ghi lại những yêu cầu riêng hoặc điểm hay phải chú ý của team cho từng loại tài liệu. File đặt tại `.aidlc/perspectives/{type}.md`, với `{type}` là loại tài liệu trong frontmatter (`srs`, `bd`, `testcase`...) hoặc `review`. Ví dụ `.aidlc/perspectives/review.md`:

```markdown
- Ưu tiên kiểm tra phân quyền ở mọi API thay đổi dữ liệu.
- Log không được chứa số điện thoại, email người dùng.
```

Lưu ý: perspective không dùng để ghi yêu cầu nghiệp vụ (đặt ở SRS/SRD), và cũng không dùng để ghi quy ước code (đặt ở TDD và playbook của từng service).

**Template riêng:** nếu muốn đổi mẫu tài liệu hoặc mẫu Excel xuất ra, đặt file của bạn vào `.aidlc/templates/` theo đúng đường dẫn tương đối giống trong thư mục `templates/` của skill — ví dụ `.aidlc/templates/features/_feature/srs.md` hoặc `.aidlc/templates/testcase.xlsx`.

**Retro:** mỗi khi bạn chỉnh sửa hoặc góp ý vào kết quả của một skill, Gemini sẽ tự ghi lại vào `.aidlc/retro/`. Các log này không tự động sửa perspective; khi rảnh bạn yêu cầu "chạy aidlc retro" để xem lại và quyết định điểm nào đáng đưa vào perspective.

---

## 5. Hành vi tự động (hook)

Plugin cài sẵn một số hook để nhắc quy trình mà bạn không phải tự nhớ:

| Thời điểm | Plugin làm gì |
| --- | --- |
| Khi bắt đầu phiên | Nếu dự án đã có `docs/README.md` do plugin tạo thì nạp sẵn mục lục tài liệu đó (quy tắc chọn skill luôn bật qua `rules/AGENTS.md`) |
| Trước khi Gemini sửa code mà chưa đọc tài liệu trong `docs/services/` | Chặn một lần trong phiên để nhắc Gemini đọc TDD/playbook của service trước |
| Cuối lượt có sửa code | Đề xuất chạy review và viết test case nếu thay đổi đủ lớn (chỉ nhắc một lần mỗi phiên) |
| Cuối lượt có sửa code nhưng cả phiên vẫn chưa đọc `docs/services/` | Ghi retro log, sau đó đọc tài liệu service và rà lại phần vừa sửa |
| Cuối lượt mà Gemini vừa sửa lại một file do chính skill tạo/sửa ở lượt trước | Nếu đó là lần bạn yêu cầu sửa output của skill, ghi retro log để rút kinh nghiệm |

Hai hook liên quan tới `docs/services/` chỉ hoạt động khi thư mục này đã có tài liệu. Các hook chạy ở cuối lượt có thể tốn thêm vài giây xử lý. Nếu muốn tắt toàn bộ hook, hãy tắt plugin **AI-DLC** trên trang Customizations.

---

## 6. FAQ

**Gemini gọi nhầm skill?** Nêu rõ tên skill, ví dụ "dùng skill `spec` của plugin `aidlc`".

**Không thấy plugin?** Kiểm tra thư mục nằm ở `~/.gemini/config/plugins/aidlc` (hoặc `.agents/plugins/aidlc`), có file `plugin.json` và đang bật trên trang Customizations.

**Có bắt buộc phải tạo đủ mọi loại tài liệu không?** Không. Nếu bạn làm bước sau mà thiếu tài liệu đứng trước, Gemini chỉ báo một lần rồi hỏi bạn muốn tạo tài liệu trước hay làm tiếp luôn.

**Muốn Gemini chỉ viết bản nháp, chưa đụng vào code?** Gemini luôn dừng lại chờ bạn duyệt sau mỗi tài liệu và trước khi code. Bạn chỉ cần không xác nhận bước tiếp theo là được.

**Tài liệu của plugin mâu thuẫn với rule của dự án?** Rule riêng của dự án (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`) luôn được ưu tiên; những phần không mâu thuẫn trong tài liệu vẫn áp dụng bình thường.

**Muốn tự chạy script kiểm tra tài liệu bằng tay?** Chạy lệnh: `python <thư mục plugin>/shared/scripts/aidlc_docs.py check docs`
