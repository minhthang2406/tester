# Momora - Tài liệu chuẩn của dự án (PDR)

> Tài liệu tổng hợp, tra cứu nhanh xuyên suốt dự án. Cập nhật mỗi khi có tài liệu mới.
> Ký hiệu độ tin cậy: **[Nguồn]** có trong tài liệu gốc · **[Phân tích]** suy ra từ tài liệu · **[Giả định]** chưa xác nhận (xem mục 12).

## 0. Nhật ký cập nhật

| Ngày | Nội dung | Nguồn |
|---|---|---|
| 14/10/2026 | Khởi tạo từ tài liệu kickoff và sơ đồ hệ thống | `docs/kickoff.html`, `docs/so_do_project.jpeg` |
| 26/10/2026 | Đợt SRS 1 (Web quản trị): Đăng nhập/Trang chủ, Quản lý tài khoản, Quản lý vai trò, ma trận phân quyền, Figma. Tách thành các file chi tiết (xem "Mục lục các file") và danh sách câu hỏi mở Q-01…Q-25 | `docs/web_momora_*.docx`, `docs/ma_tran_phan_quyen.xlsx`, Figma [WEB] MOMOCAM |
| 26/10/2026 | Review 2 file testcase Epic 1, 2 do hệ thống tự tạo (291 TC): bỏ nhóm X (34) và B (122), chuẩn hóa nhóm K, bổ sung từ bộ chức năng. Xuất `docs/manual_testcases_fianl/` (Epic 1: 127 TC, Epic 2: 148 TC, xlsx + md); thêm Q-59…Q-67 | `docs/testcases_from_ai_team/`, `pdr/review_testcases_ai_team.md` |
| 26/10/2026 | Viết bộ testcase phương án B: 22 file / 1.543 TC (xlsx + md) tại `docs/testcases/` (21 file chức năng + `22_ma_tran_phan_quyen`); bổ sung câu hỏi Q-26…Q-58 | `a_test/huong-dan-viet-test-case.md`, `import_template/mau_kiem_thu.xlsx` |

## Mục lục các file trong `pdr/`

| File | Nội dung | Khi nào tra |
|---|---|---|
| `pdr.md` (file này) | Tổng quan dự án, quy trình, đội hình, rủi ro, danh mục tài liệu | Bối cảnh chung |
| `srs_chung.md` | Thuật ngữ, vai trò, yêu cầu chung (định dạng, phân trang, thông báo, audit, đồng bộ) | Mọi test case Web quản trị |
| `ma_tran_phan_quyen.md` | 22 quyền × 5 vai trò + ràng buộc, chức năng mặc định, so sánh với SRS | Test phân quyền |
| `srs_dang_nhap_trang_chu.md` | Đăng nhập Google SSO, đăng xuất, Trang chủ | Module Đăng nhập |
| `srs_tai_khoan_nhan_vien.md` | Danh sách / Thêm / Sửa / Khóa / Mở khóa / Xóa TK nhân viên | Module TK NV |
| `srs_tai_khoan_khach_hang.md` | Quy tắc TK chính - TK phụ, danh sách, chi tiết, thêm người thân, sửa liên kết, khóa/mở/xóa | Module TK KH |
| `srs_vai_tro.md` | Vai trò mặc định, danh sách, chi tiết, thêm, sửa, xóa, quy tắc chọn quyền | Module Vai trò |
| `figma.md` | Cấu trúc file Figma, node id từng frame, ghi chú khác biệt so với SRS | Test giao diện |
| `cau_hoi_mo.md` | Điểm vênh SRS ↔ ma trận ↔ Figma, trạng thái trả lời | Trước khi viết kết quả mong đợi |
| `review_testcases_ai_team.md` | Review 2 file testcase Epic 1, Epic 2 do hệ thống tự động tạo: phân loại K/B/X, mâu thuẫn M1-M17, nội dung thiếu, đề xuất xử lý, Q-59..Q-67 (chờ duyệt) | Trước khi tạo bộ testcase theo user story |
| `automation_test.md` | Automation test Web quản trị: quyết định, đăng nhập Google SSO, kiến trúc code, dữ liệu nền, tiến độ, việc khi lên server | Khi làm / chạy automation |

Quy ước cập nhật: tài liệu mới → thêm dòng ở mục 0 → cập nhật file module tương ứng → câu hỏi mới ghi vào `cau_hoi_mo.md` (ID tăng dần, không dùng lại ID).

## 1. Tổng quan

- **Tên:** Momora - hệ thống camera nôi cho trung tâm chăm sóc mẹ và bé. [Nguồn]
- **Kickoff:** tháng 10/2026. [Nguồn]
- **Ba nhu cầu chính:** [Nguồn]
  1. **Mẹ muốn nhìn thấy bé:** mẹ và người thân xem bé ngủ trong nôi qua điện thoại, ở bất kỳ phòng nào hoặc ở nhà.
  2. **Trung tâm cần kiểm soát:** ai được xem, xem camera nào, trong khung giờ nào, tới ngày nào. Giờ tắm bé và giờ chăm sóc y tế thì tạm ngưng.
  3. **Thông tin ở một nơi:** chỉ số sức khỏe mẹ và bé, lịch hẹn, gói dịch vụ đã mua lấy từ MySpa và hiển thị trên cùng một ứng dụng.

## 2. Sản phẩm

| Thành phần | Người dùng | Chức năng chính |
|---|---|---|
| **Web quản trị Momora** (camera) | Nhân viên trung tâm | Tài khoản, phân quyền, danh mục camera, gán camera cho khách, khung giờ và thời hạn xem, báo cáo |
| **App khách hàng Momora** | Mẹ và người thân | Đăng nhập (SĐT + OTP hoặc tên đăng nhập + mật khẩu), xem camera trực tiếp, thông tin sức khỏe, lịch hẹn, dịch vụ |

- Quy mô: **30 chức năng** trong Master Plan, chia **4 nhóm nghiệp vụ + 1 nền tảng dùng chung**; **2 hệ thống bên ngoài:** MySpa và kênh thông báo. [Nguồn]
- Ràng buộc nghiệp vụ cốt lõi: **Nôi số N luôn đi với Camera số N, cố định tại vị trí số N.** Bé được gán vào nôi; **quyền xem đi theo nôi bé đang nằm.** [Nguồn]

## 3. Kiến trúc hệ thống (từ sơ đồ)

Bốn khối chính:

| Khối | Vai trò | Chức năng liệt kê trong sơ đồ |
|---|---|---|
| **CRM Zoho** | Nguồn thông tin khách hàng ban đầu | 1. Thông tin khách hàng ban đầu. 2. Cập nhật trạng thái/thông tin khách hàng (VD: check-in → khách hàng hiện hữu) |
| **Web vận hành MYSPA (core)** | Hệ thống lõi vận hành | 1. Quản lý phòng. 2. Quản lý khách hàng Mẹ-Bé. 3. Quản lý sản phẩm/dịch vụ/gói dịch vụ. 4. Quản lý kho. 5. Báo cáo |
| **Web quản trị Momora (camera)** | Quản trị camera | (xem mục 2) |
| **App khách hàng Momora** | Ứng dụng cho khách | 1. Xem camera. 2. Xem thông tin mẹ-bé. 3. Đặt mua sản phẩm, dịch vụ. 4. Lịch sử mua sản phẩm, dịch vụ, lượt còn lại |

### Luồng dữ liệu giữa các khối

| Từ | Đến | Dữ liệu |
|---|---|---|
| CRM Zoho | MySpa | Thông tin KH mẹ-bé, trạng thái KH |
| MySpa | CRM Zoho | Mã khách hàng, trạng thái KH |
| MySpa | Web quản trị Momora | Hồ sơ mẹ-bé (thông tin khách hàng, mã khách hàng, thời hạn gói dịch vụ) |
| Web quản trị Momora | App khách hàng | Tài khoản đăng nhập, phân quyền camera |
| MySpa | App khách hàng | Hồ sơ mẹ-bé, sản phẩm, dịch vụ, lịch sử mua hàng |
| App khách hàng | MySpa | Đặt mua sản phẩm, đặt lịch dịch vụ |

```
CRM Zoho <--> MySpa (core) --> Web quản trị Momora --> App khách hàng
                  ^  \________________________________________/ |
                  |_______ đặt mua sản phẩm, đặt lịch dịch vụ ____|
```

[Phân tích] MySpa là nguồn dữ liệu khách hàng, sản phẩm, dịch vụ; Momora chỉ quản lý camera, tài khoản và quyền xem.

## 4. Phạm vi theo giai đoạn

| Giai đoạn | Số chức năng | Nội dung |
|---|---|---|
| **1 - MVP** | 17 | Quản lý camera, gán camera và thời hạn xem, xem camera trên App, sức khỏe mẹ và bé, đăng nhập, tài khoản, phân quyền |
| **2** | 4 | Sản phẩm và dịch vụ, lịch hẹn, lịch sử mua hàng, nhật ký truy cập camera |
| **3** | 9 | Phản ánh dịch vụ, báo cáo và thống kê, thông báo qua Zalo OA |

- 17 + 4 + 9 = 30 chức năng. [Phân tích]
- PRD viết dần theo từng đợt SRS; mỗi đợt chi tiết thêm các chức năng đã phân tích xong. [Nguồn]

## 5. Hành trình khách hàng (luồng nghiệp vụ chính)

1. **Nhận phòng:** lễ tân check-in, nhập thông tin; hồ sơ và thời hạn gói đồng bộ từ MySpa.
2. **Tạo tài khoản:** hệ thống tạo tài khoản, gửi thông tin đăng nhập cho khách.
3. **Gán camera:** lễ tân gán nôi của bé, khung giờ xem và thời hạn xem.
4. **Xem trực tiếp:** mẹ đăng nhập App, xem bé trong thời hạn và khung giờ cho phép.
5. **Hết hạn:** hệ thống tự thu hồi quyền xem; gia hạn khi khách cần.

[Phân tích - gợi ý cho kiểm thử] Các điểm cần có test case: đồng bộ MySpa → Momora, đăng nhập SĐT+OTP và tên đăng nhập+mật khẩu, xem ngoài khung giờ/thời hạn, tạm ngưng giờ tắm/chăm sóc y tế, tự thu hồi khi hết hạn, gia hạn, quyền xem đổi theo nôi khi bé chuyển nôi.

## 6. Đội hình

| Vai trò | Số người | Trách nhiệm |
|---|---|---|
| BA | 1 | Kho tri thức, SRS, PRD; đầu mối với Designer và Vận hành |
| Technical Lead | 1 | Spine, epics và stories, điều phối Scrum, đầu mối hạ tầng |
| **Tester** | 1 | Duyệt test case, QA thủ công Web và App, regression |
| Dev | 3 | Fullstack: Backend, Web, Mobile |

Ngoài team: Designer làm việc qua BA; hạ tầng phần cứng qua Technical Lead; Vận hành Momora qua BA.

## 7. Quy trình làm việc

- **Scrum hai luồng:** Discovery chuẩn bị epics và stories cho sprint sau; Delivery build và kiểm thử sprint hiện tại. Discovery đi trước một tuần. Sprint 1 tuần (Thứ Hai đến Thứ Sáu).
- **BMad Method v6.12:** AI và người cùng viết PRD, spine, stories, code, review; AI làm khoảng 80%, người 20%; người duyệt ở mỗi cổng.
- **Kho tri thức LLM Wiki:** tài liệu gốc được AI biên dịch thành wiki.
  - Mỗi tài liệu một chủ sở hữu, một skill được phép ghi.
  - Dữ liệu đi một chiều: raw → wiki → PRD → spine → epics → code.
  - Wiki ghi các nguồn nói gì; PRD ghi hệ thống phải làm gì.
  - Mỗi story một phiên AI; review ở phiên khác.
  - Thay đổi luôn quay về kho tri thức trước.
  - Gắn nhãn: [Nguồn], [Phân tích BA], [Giả định] (giả định thành câu hỏi mở).
- **Một tuần Discovery:** Thứ Hai duyệt PRD đợt mới; Thứ Ba-Tư tạo epics, stories, test case; Thứ Năm BA và Tester duyệt; Thứ Hai sau vào Planning. Spine chỉ cập nhật khi quyết định ảnh hưởng từ hai epic trở lên.
- **Vòng đời story:** Dev build bằng bmad-build → review ở phiên khác → một Dev khác duyệt trong 4 giờ → merge và tự deploy DEV → **Tester kiểm thử thủ công trên thiết bị thật**. Story chỉ Done khi không còn bug mở.

### Các cổng duyệt

| Cổng | Tác giả | Người duyệt |
|---|---|---|
| PRD, mỗi đợt | BA | Technical Lead |
| Spine, khi cập nhật | Technical Lead | 1 Dev |
| Epic nghiệp vụ | Technical Lead | BA duyệt story và AC; **Tester duyệt test case** |
| Epic kỹ thuật | Technical Lead | 1 Dev; **Tester duyệt test case** |
| Definition of Done | Dev | 1 Dev duyệt code; **Tester QA** |
| Nghiệm thu epic | Dev phụ trách | BA, Tester, Technical Lead |

Phản hồi cổng duyệt trong 24 giờ làm việc; PR story trong 4 giờ. Quá hạn, n8n nhắc tự động.

### Lịch cố định mỗi tuần

| Ngày | Giờ | Sự kiện |
|---|---|---|
| Thứ Hai | 9:00-10:00 | Sprint Planning |
| Thứ Ba → Sáu | 9:00-9:15 | Daily |
| Thứ Tư | 17:00 | Hạn chót epics và stories sprint sau |
| Thứ Năm | 17:00 | Hạn chót BA duyệt stories, Tester duyệt test case |
| Thứ Sáu | 15:00-16:30 | Review, nghiệm thu epic, Retrospective |

n8n gửi báo cáo tiến độ lúc 17:00 mỗi ngày. Nghiệm thu mỗi Thứ Sáu.

### Năm lớp kiểm tra
Code và test tự động cùng do AI sinh từ một story, nên nếu hiểu sai story thì cả hai sai theo nhau mà CI vẫn xanh. **Tester và BA là hai lớp kiểm tra độc lập, nhìn từ phía người dùng thật.** (Kickoff nêu "năm lớp" nhưng chỉ chi tiết lớp Tester và BA; xem mục 12.)

## 8. Quy ước

- **Tài liệu hai vùng:** phần tóm tắt cho người đọc ở đầu, ngữ cảnh cho AI giữ nguyên bên dưới.
- **Comment trong code:** giải thích "vì sao", tối đa hai dòng; không nhắc story, ngày, người chốt; CI chặn mẫu cấm.
- **Commit tiếng Việt kèm Jira key**, ví dụ `feat(MOMO-123): thêm màn gán camera`. Jira key dự án: `MOMO`.
- **Không đưa dữ liệu khách hàng thật** vào code, test, tài liệu hay ảnh chụp màn hình (áp dụng cho test case và dữ liệu test của QA).

## 9. Công cụ

| Công cụ | Mục đích |
|---|---|
| GitHub | Code, cổng duyệt tự động, CI/CD |
| Jira | Task, trạng thái story, bug |
| n8n | Đồng bộ Jira, báo cáo, nhắc việc |
| Claude Code | Môi trường làm việc của cả team |
| BMad v6.12 | PRD, spine, stories, build, review, retro |
| LLM Wiki | Kho tri thức biên dịch từ tài liệu gốc |
| Figma | Thiết kế, đọc qua MCP |

Kiến trúc kỹ thuật và stack sẽ chốt trong **spine v1**.

## 10. Lộ trình ba tuần đầu

| Thời gian | Sprint | Nội dung |
|---|---|---|
| 15-18/10/2026 | Sprint 0 | BA và Tech Lead: dựng repo, công cụ, nạp tài liệu gốc, PRD đợt 1, spine v1, epic Nền tảng |
| 19-23/10/2026 | Sprint 1 | Cả team vào. Epic Nền tảng: khung Backend, Web, App, CI/CD, thử luồng camera |
| Từ 26/10/2026 | Sprint 2+ | Epic chức năng theo PRD từng đợt, mỗi tuần một vòng Discovery và Delivery |

Onboarding: `docs/team/ONBOARDING.md` (~45 phút), sau đó đọc sổ tay vai trò. Tester đọc `ROLE-TESTER.md` và test case epic sắp làm. (Các file này nằm trong repo dự án của team, chưa có ở đây.)

## 11. Rủi ro

| Rủi ro | Mô tả | Liên quan kiểm thử |
|---|---|---|
| Media server | Live streaming là công nghệ team chưa có kinh nghiệm | Độ trễ, ổn định luồng xem |
| Thử nghiệm camera mẫu | Luồng phụ, độ trễ, ổn định Wi-Fi, chạy khi không có Internet | Cần kịch bản test mạng yếu và mất mạng |
| Kiến trúc kỹ thuật | Chốt trong spine v1 trước Sprint 1 | Chưa biết stack, chưa chọn được công cụ tự động hóa |

## 12. Câu hỏi mở và điểm chưa rõ

1. "Năm lớp kiểm tra" chỉ mô tả hai lớp (Tester, BA); ba lớp còn lại chưa rõ.
2. Kênh thông báo ngoài MySpa: Zalo OA (giai đoạn 3); còn kênh nào cho OTP/gửi thông tin đăng nhập (SMS, email)?
3. Chưa có chi tiết 30 chức năng (danh sách đầy đủ, 4 nhóm nghiệp vụ gồm những gì) - chờ Master Plan/SRS. *(26/10: đã có SRS cho Đăng nhập, Trang chủ, Tài khoản, Vai trò; còn thiếu Camera, Gán camera, App.)*
4. Công nghệ App (native/Flutter...) và nền tảng (Android/iOS, thiết bị thật nào) chưa chốt - chờ spine v1.
5. Quy tắc thời hạn/khung giờ xem: cho phép nhiều khung giờ? tạm ngưng giờ tắm/y tế do ai cấu hình, tự động hay thủ công?
6. ~~Một nôi có thể có nhiều người thân cùng xem không? Giới hạn số tài khoản người thân?~~ **Đã có trong SRS (26/10):** 1 TK chính tối đa 5 TK người thân, 1 TK người thân tối đa 3 TK chính; người thân kế thừa camera của TK chính. Xem `srs_tai_khoan_khach_hang.md`.
7. Môi trường test: URL DEV, tài khoản test, dữ liệu mẫu MySpa chưa có. Cần thêm: tài khoản Google ngoài tổ chức, nhiều tài khoản Google tổ chức Momora cho từng vai trò (Web đăng nhập bằng Google SSO).

Câu hỏi mở về SRS Web quản trị (Q-01…Q-25): xem `cau_hoi_mo.md`.
8. Kết quả thử nghiệm camera mẫu và ngưỡng độ trễ chấp nhận chưa có.

## 13. Danh mục tài liệu

| File | Nội dung | Trạng thái |
|---|---|---|
| `docs/kickoff.html` | Slide kickoff dự án | Đã đọc |
| `docs/so_do_project.jpeg` | Sơ đồ hệ thống và luồng dữ liệu | Đã đọc |
| `docs/web_momora_dang_nhap_v1.2.docx` | SRS Đăng nhập, Đăng xuất, Trang chủ - v1.2 (22/10/2026) | Đã đọc → `srs_dang_nhap_trang_chu.md` |
| `docs/web_momora_quan_ly_tk.docx` | SRS Quản lý TK nhân viên + khách hàng - v1 (13/10/2026) | Đã đọc → `srs_tai_khoan_nhan_vien.md`, `srs_tai_khoan_khach_hang.md` |
| `docs/web_momora_quan_ly_vai_tro.docx` | SRS Quản lý vai trò - v1 (13/10/2026) | Đã đọc → `srs_vai_tro.md` |
| `docs/ma_tran_phan_quyen.xlsx` | Ma trận phân quyền - v1 (12/10/2026) | Đã đọc → `ma_tran_phan_quyen.md` |
| Figma [WEB] MOMOCAM | Thiết kế Web quản trị (chỉ xem) | Đã xem phần Đăng nhập, Trang chủ, Tài khoản, Vai trò → `figma.md` |
| `docs/figma/dang_nhap/*.png` | Ảnh chụp Figma màn Đăng nhập, Trang chủ | Đã xem |
| `docs/testcases/*.xlsx` | Testcase Web quản trị (21 chức năng + ma trận phân quyền, 1.543 TC), theo mẫu `mau_kiem_thu.xlsx` + cột Mã TC, Mức ưu tiên, Tham chiếu | Đã có (26/10) |
| `docs/manual_testcases_fianl/` | Testcase theo user story Epic 1 (127 TC), Epic 2 (148 TC) - xlsx + md, JSON nguồn + build.py trong `_source/` | Đã có (26/10) |
| `docs/testcases/markdown/` | Bản markdown của testcase + `README.md` (mục lục, thống kê) | Đã có (26/10) |
| `docs/testcases/_source/` | JSON nguồn + `build.py` sinh xlsx/md (sửa JSON rồi chạy lại) | Đã có (26/10) |
| `testcases/` (cạnh `docs/`) | Folder trống | - |
| SRS Camera, Gán camera, App; Master Plan; Momora Design System | - | Chờ bổ sung |

## 14. Kiểm thử - hướng tổ chức test case (chốt phương án B ngày 26/10/2026)

- **Khung chính theo chức năng/màn hình** (bám mục lục SRS): Module → chức năng → nhóm Giao diện / Kiểm tra dữ liệu / Luồng / Ngoại lệ.
- **Bộ phân quyền riêng**, dạng data-driven theo `ma_tran_phan_quyen.md`: menu → nút → truy cập trực tiếp bằng URL/API.
- **Bộ luồng E2E** (~10-15 luồng): hiệu ứng lan truyền khóa/xóa TK chính, hủy phiên khi bị khóa, quyền mới có hiệu lực sau khi tải lại, tự tạo tài khoản khi đăng nhập lần đầu, đổi liên kết thì quyền camera đổi theo.
- **Cột metadata cho mỗi test case** để sau này chuyển sang dạng User Story: Mục SRS, Vai trò thực hiện, Mã quyền, Story (để trống), Loại, Độ ưu tiên.
- Kết quả mong đợi ở các điểm có trong `cau_hoi_mo.md` đánh dấu "chờ xác nhận".
- **Đã triển khai (26/10):** theo chức năng, mỗi chức năng 1 file; phân quyền viết trong từng file (nhóm "Phân quyền", góc nhìn màn hình) và file riêng `22_ma_tran_phan_quyen` (góc nhìn vai trò: 66 ô vai trò × quyền #1-22, cấu hình, ràng buộc, nhiều vai trò, hiệu lực đổi quyền, chức năng mặc định); chưa có bộ E2E riêng. Chi tiết: `docs/testcases/markdown/README.md`.
- File xlsx có thêm cột STT ở đầu theo `mau_kiem_thu.xlsx`; chức năng import của Tester Hub (`docTestCasesTuExcel`) đọc cột A..I theo `testcases.xlsx` (không có STT) nên cần bản chuyển đổi nếu muốn import.
