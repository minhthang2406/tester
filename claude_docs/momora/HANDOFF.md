# HANDOFF - Momora (Web quản trị): testcase thủ công + automation

> Cập nhật: 27/10/2026 (thư mục tài liệu đã chuyển sang `claude_docs/`, xem mục 7). Tóm tắt toàn bộ công việc đã làm trong phiên làm việc dài ngày 26/10/2026, để người (hoặc phiên Claude) tiếp theo làm tiếp mà không cần đọc lại hội thoại.
> **Đọc trước:** `claude_docs/momora/pdr/pdr.md` (mục lục tài liệu dự án) và `pdr/automation_test.md` (quyết định và tiến độ automation). File này là bản tổng hợp, chi tiết nằm ở các file đó.
> Ngôn ngữ làm việc: tiếng Việt. Tên hàm/biến trong code: tiếng Việt không dấu nối `_` (theo `pages/page_rule.md`).

## 1. Bối cảnh

- **Dự án:** Momora - hệ thống camera nôi cho trung tâm chăm sóc mẹ và bé sau sinh. Gồm Web quản trị (nhân viên) và App khách hàng; dữ liệu khách từ MySpa. Đây là dự án thứ 4 trong dropdown "Chọn dự án" của Tester Hub (`frontend/main_screen.java`), bên cạnh SSMv2, SSM Pilot, Mirai.
- **Người dùng (Tester):** cần (1) bộ testcase thủ công bám SRS + Figma, (2) bộ automation Selenium/TestNG tích hợp Tester Hub.
- **Phạm vi Web quản trị đã có SRS:** Đăng nhập/Đăng xuất/Trang chủ (v1.2), Quản lý tài khoản (nhân viên + khách hàng), Quản lý vai trò, ma trận phân quyền v1. **SRS Quản lý camera (`docs/web_momora_quan_ly_camera.docx`) mới được thêm vào, CHƯA đọc.**
- **Môi trường:** chưa có URL UAT/Prod Momora, chưa có xpath (được điền sau khi lên server). Chrome extension (Claude in Chrome) thỉnh thoảng mất kết nối; Figma luôn ở chế độ **chỉ xem** (không sửa).

## 2. Quyết định đã chốt

| # | Quyết định | Ngày |
|---|---|---|
| Testcase theo **phương án B** (theo chức năng/màn hình), mỗi chức năng 1 file; thêm file riêng cho ma trận phân quyền | 26/10 |
| Viết testcase theo `src/main/java/a_test/huong-dan-viet-test-case.md` (7 bước phân tích, **không gộp testcase**), template `src/main/java/import_template/mau_kiem_thu.xlsx`; cột A..J giống mẫu, thêm K..M (Mã TC, Mức ưu tiên, Tham chiếu tài liệu) | 26/10 |
| Vai trò dùng tên theo SRS v1.2: **CSKH** (trước là Lễ tân), **IT vận hành** (trước là Nhân viên IT). Ma trận và Figma còn tên cũ | 26/10 |
| Kết quả mong muốn viết theo SRS; chỗ lệch với Figma/ma trận ghi chú "Chờ xác nhận Q-xx" (xem `pdr/cau_hoi_mo.md`) | 26/10 |
| **D1 - Đăng nhập automation:** profile Chrome/Edge đã đăng nhập sẵn các tài khoản Google test; automation bấm "Đăng nhập với Google" rồi **chọn email**, không nhập mật khẩu (Google chặn automation nhập mật khẩu). Gom vào 1 hàm `dang_nhap_voi_tai_khoan(email)` để sau đổi sang cổng đăng nhập test của Dev chỉ sửa 1 chỗ | 26/10 |
| **D2 - Phạm vi automation đợt này:** giai đoạn 0-2 (khung, pages, checklist ưu tiên Cao), **dừng chờ chạy thử trên server** rồi mới viết tiếp giai đoạn 3 | 26/10 |
| **D3 - Dữ liệu nền:** tài khoản test và dữ liệu có sẵn trên môi trường test (có thể đổi sau, vd automation tự seed) | 26/10 |
| **D4 - Testcase không tự động hóa được:** không tạo `@Test`, không ghi vào file nào | 26/10 |
| Review 2 file testcase do "hệ thống tự động" tạo (Epic 1, Epic 2): **bỏ nhóm X (34) và B (122)**, chuẩn hóa nhóm K sang phong cách của người dùng (không ngôn ngữ kỹ thuật API/HTTP/DB/CLI), tách TC gộp, bổ sung từ bộ chức năng; viết kết quả **theo Epic** khi khác SRS/Figma | 26/10 |
| Thư mục xuất bộ testcase theo user story: `docs/manual_testcases_fianl/` (giữ đúng tên người dùng đặt, có chữ "fianl") | 26/10 |

## 3. Sản phẩm đã tạo

Gốc: `/Users/MAC/Documents/ssm automation test/ssm/claude_docs/momora/`

### 3.1. Tài liệu dự án (`pdr/`) - nguồn tra cứu chính
| File | Nội dung |
|---|---|
| `pdr.md` | Tổng quan dự án, nhật ký cập nhật, mục lục các file, danh mục tài liệu, hướng tổ chức testcase |
| `srs_chung.md`, `srs_dang_nhap_trang_chu.md`, `srs_tai_khoan_nhan_vien.md`, `srs_tai_khoan_khach_hang.md`, `srs_vai_tro.md`, `ma_tran_phan_quyen.md`, `figma.md` | Tóm tắt SRS, ma trận (29 quyền × 5 vai trò), Figma (kèm node id) |
| `cau_hoi_mo.md` | Điểm vênh SRS ↔ ma trận ↔ Figma và câu hỏi cho BA/Dev: **Q-01…Q-67, tất cả đang "Mở"** |
| `review_testcases_ai_team.md` | Review 2 file Epic: phân loại K/B/X, mâu thuẫn M1-M17, nội dung thiếu G1-G10, phương án xử lý |
| `automation_test.md` | Quyết định, đăng nhập Google, kiến trúc, **dữ liệu nền cần seed (mục 5)**, tiến độ, checklist khi lên server (mục 7) |

Bộ nhớ Claude của dự án (`~/.claude/projects/.../memory/momora-knowledge-base.md`) trỏ tới các file trên.

### 3.2. Testcase thủ công
| Vị trí | Nội dung |
|---|---|
| `docs/testcases/` (xlsx), `docs/testcases/markdown/` (md + README mục lục) | **22 file, 1.543 TC** theo chức năng: 01 Đăng nhập, 02 Đăng xuất, 03 Trang chủ, 04-09 TK nhân viên (xem DS/thêm/sửa/khóa/mở khóa/xóa), 10-16 TK khách hàng (gồm 12 Thêm TK người thân), 17-21 Vai trò, 22 Ma trận phân quyền (142 TC). Tên file dạng `<hành động>_<đối tượng>` |
| `docs/testcases/_source/` | **JSON nguồn + `build.py`** sinh xlsx/md. Sửa JSON rồi chạy lại: `python3 build.py [tiền tố file, vd 05 06]`. Cần `openpyxl` |
| `docs/manual_testcases_fianl/` | **2 file theo user story: `epic_1_dang_nhap_web` (127 TC), `epic_2_trang_chu` (148 TC)**, mỗi file có xlsx + md (bảng danh sách có cột Các bước thực hiện, Kết quả mong muốn). `_source/` có JSON + `build.py` riêng. Mã TC `TC_EP1_NNN`, `TC_EP2_NNN`; mã gốc Epic trong cột Tham chiếu |
| `docs/testcases_from_ai_team/` | 2 file gốc Epic (đầu vào của review, không sửa) |

### 3.3. Code automation (Selenium + TestNG + Allure)
**Chỉnh sửa file có sẵn (tối thiểu):**
- `src/main/java/basic/base_setup.java`: thêm `momora_profile_dir` (`-Dmomora.profile.dir`), `momora_profile_name` (`-Dmomora.profile.name`) và hàm `select_browser_momora()` (mở Chrome/Edge bằng profile; báo lỗi nếu chưa có URL Momora).
- `src/main/java/frontend/main_screen.java`: 3 chỗ - nạp danh sách testcase Momora vào dropdown (`MOMORA_TEST_CASES`, 22 mục), ánh xạ sang runner trong `runnerFileForCase()`, giữ `MOMORA_UAT_URL`/`MOMORA_PROD_URL` = "" (TODO). File này đang có thay đổi chưa commit khác của người dùng, đừng ghi đè.

**File mới:**
- `basic/momora_du_lieu_test.java`: email tài khoản theo vai trò (ghi đè được bằng `-Dmomora.tk.*`), tên vai trò, câu thông báo chung, `hau_to_thoi_gian()`, `chuoi_do_dai()`.
- 12 page `pages/momora_*.java` (~5.600 dòng): `momora_trang_con` (class cha: toast, lỗi inline, popup, drawer, bảng, phân trang, tooltip, `kiem_tra_locator` báo "Chưa khai báo xpath cho: ..."), `momora_sidebar`, `momora_trang_dang_nhap` (có `dang_nhap_voi_tai_khoan`, `chon_tai_khoan_google`), `momora_trang_chu`, `momora_trang_danh_sach_nhan_vien`, `momora_drawer_tai_khoan_nhan_vien`, `momora_trang_danh_sach_khach_hang`, `momora_trang_chi_tiet_khach_hang`, `momora_drawer_tai_khoan_nguoi_than`, `momora_drawer_chinh_sua_khach_hang`, `momora_trang_quan_ly_vai_tro`, `momora_trang_chi_tiet_vai_tro` (có hằng `QUYEN[1..29]`). **193 locator `By.xpath("")` đang trống** theo page_rule.
- 22 package `src/main/java/momora_checklist_<tên file testcase>/` + 22 runner `src/test/runner/momora_checklist_*.xml`. **488 `@Test`** (chỉ TC ưu tiên Cao tự động được): 01:11, 02:5, 03:28, 04:26, 05:17, 06:15, 07:9, 08:7, 09:7, 10:44, 11:26, 12:28, 13:36, 14:16, 15:11, 16:17, 17:17, 18:14, 19:20, 20:26, 21:15, 22:93. `@Description` ghi mã TC thủ công (vd `TC_NV_THEM_012: ...`).

**Trạng thái build:** `mvn -q -o compile` sạch toàn project (lần cuối 26/10). Lệnh: `/Users/MAC/.m2/wrapper/dists/apache-maven-3.9.9-bin/33b4b2b4/apache-maven-3.9.9/bin/mvn -q -o compile`. **Chưa chạy test thật lần nào.** Git: **chưa commit** (136 mục thay đổi/chưa theo dõi, gồm toàn bộ file Momora ở trên).

## 4. Kiến trúc automation (tóm tắt)

- 1 mục dropdown ↔ 1 package checklist ↔ 1 file testcase ↔ 1 runner xml. Checklist: `@BeforeTest` mở trình duyệt (`select_browser_momora`) + đăng nhập; `@BeforeMethod` về màn gốc; `@AfterMethod` log ✅/❌/⏭.
- Tất cả page kế thừa `momora_trang_con`. Locator động dùng mẫu `%s` + `tu_mau(...)`.
- **Bảo vệ dữ liệu:** thao tác sửa/khóa/xóa dùng bản ghi tạo ngay trong lần chạy (hậu tố thời gian, dọn ở `@AfterTest`); test buộc đổi dữ liệu nền thì trả lại trong `finally`.
- Đã rà trùng email dữ liệu nền (đổi `nv.pq06`→`nv.xoanv` ở file 09, `nv.pq11`→`nv.xemvt` ở file 03). Danh sách đầy đủ tài khoản/vai trò/khách hàng cần seed: `pdr/automation_test.md` mục 5.
- **TC Cao tự động được nhưng cố ý bỏ** (phá dữ liệu không khôi phục hoặc cần hệ thống chỉ còn 1 Super Admin): NV_SUA_050, 054; NV_KHOA_030; NV_XOA_016, 017; PQ_089, 091, 129.
- **Bộ dữ liệu bị xóa vĩnh viễn khi chạy, phải seed lại mỗi lần:** TK chính "Lý Thị Xóa …", "Phạm Thị Mẹ Xóa" (file 16), "Lê Thị Ngoại Test" (file 13 - KH_SUA_097), "Trần Thị Mẹ Gỡ PQ"/"Nguyễn Văn Bố Gỡ PQ", "Lý Thị Xóa PQ"/"Lý Văn Phụ Xóa PQ" (file 22).

## 5. Việc cần làm tiếp (theo thứ tự đề xuất)

**A. Làm ngay / sớm**
1. **Đọc `docs/web_momora_quan_ly_camera.docx` (SRS Quản lý camera, mới thêm) và Figma các màn camera** (Danh sách camera, Chi tiết, Thêm camera, Gán camera, Sơ đồ). Ghi vào `pdr/` (`srs_camera.md`), cập nhật `cau_hoi_mo.md`, rồi viết testcase module Camera/Gán camera và cập nhật các TC đang ghi "chờ SRS Camera" (file 03 phần cột camera, file 22 quyền #16-#22, PQ_077/117).
2. **Gửi BA/Dev danh sách câu hỏi mở** (`cau_hoi_mo.md`, 67 câu; ưu tiên Q-59 quy tắc "7 ngày" gắn tài khoản Google, Q-01 phân quyền lệch SRS/ma trận, Q-02 xóa TK chính, Q-40 toast thành công, Q-63 màu card, Q-67 trạng thái rỗng Trang chủ). Khi có câu trả lời: sửa JSON testcase, chạy lại `build.py`, đổi cột Trạng thái.
3. **Quyết định thư mục:** người dùng đã tạo thư mục rỗng `docs/manual_testcases_final/` (đúng chính tả) trong khi kết quả đang ở `manual_testcases_fianl/`. Hỏi người dùng muốn chuyển/đổi tên không (cần cập nhật `pdr.md`, `build.py` OUT, README). Có file khóa `.~epic_1_dang_nhap_web.xlsx` (file đang mở trong Excel/LibreOffice) - đóng file trước khi sinh lại xlsx.

**B. Khi có môi trường server (giai đoạn 4 - checklist ở `automation_test.md` mục 7)**
4. Điền `MOMORA_UAT_URL`/`MOMORA_PROD_URL` (`main_screen.java`).
5. Tạo profile Chrome, đăng nhập tay các tài khoản Google test (hướng dẫn ở `automation_test.md` mục 4.1), chạy với `-Dmomora.profile.dir=...`.
6. Seed dữ liệu nền (mục 5 `automation_test.md`) hoặc chỉnh `momora_du_lieu_test.java` cho khớp.
7. Điền xpath 193 locator + các `duong_dan_man_hinh`; chạy từng mục dropdown, sửa API page khi cần. Nếu Google vẫn bắt xác minh ở màn chọn tài khoản → chuyển sang cổng đăng nhập test do Dev làm (phương án 2).

**C. Giai đoạn 3 automation (sau khi chạy thử xong)**
8. Viết `@Test` cho testcase Trung bình/Thấp (~890 TC) của 22 file; viết automation cho 2 file Epic nếu cần (hiện chưa có).
9. Tương thích trình duyệt: chạy lại bộ test với trình duyệt khác qua dropdown, không viết TC riêng.

**D. Cập nhật tài liệu/testcase sau khi BA chốt**
10. Cập nhật bộ 22 file chức năng theo thiết kế Epic đã xác nhận (phiên 24 giờ, `returnTo`, sắp xếp bảng camera, Q-26/27/28/29/32 đã có câu trả lời từ Epic nhưng chưa sửa JSON) - **chưa làm**, đang chờ BA chốt M1-M17.
11. Tùy chọn: thêm vào `build.py` bản xuất đúng định dạng import của Tester Hub (`docTestCasesTuExcel` đọc cột A..I theo `import_template/testcases.xlsx`, **không có cột STT**) - file xlsx hiện tại có STT nên import thẳng sẽ lệch cột.
12. Tùy chọn: bỏ phần "Chi tiết" trùng lặp trong 2 file md Epic nếu người dùng thấy dư (hiện giữ).

## 6. Lưu ý quan trọng

- **Không dùng dữ liệu khách thật** trong code, testcase, tài liệu (quy ước dự án). Mọi dữ liệu là giả (`@momora.vn`, "… Test").
- **JSON là nguồn sự thật** của testcase; file xlsx/md sinh tự động, không sửa tay.
- Script phụ trợ nằm trong thư mục tạm của phiên (`/private/tmp/claude-501/.../scratchpad`: `venv` openpyxl, `classify.py` phân loại Epic, `gen_*.py` sinh JSON file 22 và các module) - **có thể mất**; không cần thiết vì JSON và `build.py` đã nằm trong repo. Nếu `build.py` báo thiếu `openpyxl`: `python3 -m venv venv && venv/bin/pip install openpyxl`.
- Phân loại testcase Epic (K/B/X) và lý do nằm trong `review_testcases_ai_team.md` mục 4 (danh sách mã TC đầy đủ).
- Hai bộ testcase (22 file chức năng và 2 file Epic) cố ý **cùng tồn tại**: bộ chức năng để hồi quy theo màn hình, bộ Epic để nghiệm thu từng story.
- Bộ Epic dùng cách mô tả "nhờ Dev thực hiện" cho thao tác chưa có màn (khóa tài khoản, giả lập camera mất kết nối, thêm camera).
- Các testcase giả mạo tài khoản Google / email chưa xác minh chỉ làm được khi môi trường có Google giả lập (Q-66).
- Giới hạn API của phiên Claude từng làm 4 nhánh viết song song bị dừng giữa chừng; đã resume thành công. Khi giao nhiều nhánh song song, kiểm lại kết quả từng nhánh sau khi xong.

## 7. Cấu trúc thư mục tài liệu (đã chuyển ngày 27/10/2026)

Toàn bộ thư mục `src/main/java/projects` đã được chuyển sang **`claude_docs`** ở thư mục gốc dự án (`/Users/MAC/Documents/ssm automation test/ssm/claude_docs/`). Lý do: tách tài liệu khỏi mã nguồn Java (trước đó docx, xlsx, md nằm trong `src/main/java`, bị Maven xếp chung với source).

```
ssm/
├── HANDOFF.md                      (file này)
├── claude_docs/
│   └── momora/
│       ├── pdr/                    tài liệu dự án: pdr.md, srs_*.md, cau_hoi_mo.md, automation_test.md, review_testcases_ai_team.md...
│       ├── docs/                   tài liệu gốc (docx, xlsx, kickoff, figma png), testcases/, manual_testcases_fianl/, testcases_from_ai_team/
│       ├── prd/                    (trống)
│       └── testcases/              (trống)
└── src/main/java/                  code Java: basic/, pages/momora_*, momora_checklist_*/, frontend/main_screen.java ...
```

Đã làm khi chuyển:
- Dùng `mv` (không dùng `git mv`): git hiện báo 3 file đã theo dõi bị xóa ở vị trí cũ (`kickoff.html`, `so_do_project.jpeg`, `pdr/pdr.md`) và `claude_docs/` là thư mục mới chưa theo dõi. Khi commit cần `git add claude_docs` và `git add -u src/main/java/projects` để git nhận là di chuyển (có đổi tên `projects/momora` thành `momora`).
- Cập nhật mọi tham chiếu `src/main/java/projects/momora`, `projects/momora` (và bản trung gian `claude_docs/projects/momora`) thành `claude_docs/momora` trong: HANDOFF.md, các file `pdr/*.md`, các file md testcase (22 file + 2 file Epic + README), 2 `build.py`, comment trong code Java (`main_screen.java`, `base_setup.java`, `momora_du_lieu_test.java`, các checklist/page Momora), bộ nhớ Claude (`momora-knowledge-base.md`, `MEMORY.md`). Đã kiểm: không còn đường dẫn cũ, không bị thay hai lần.
- Kiểm tra sau khi chuyển: `mvn -q -o compile` sạch; `build.py` của cả hai bộ testcase chạy lại bình thường (22 file/1.543 TC và 2 file/275 TC) vì dùng đường dẫn tương đối theo vị trí file.
- **Các đường dẫn ở các mục 1-6 phía trên** (viết dạng `pdr/...`, `docs/...`) đều tính từ `claude_docs/momora/`.
- **Bản sao cũ cần bỏ qua:** `target/` và `packaging/build/input/...` có thể còn bản sao thư mục `projects` cũ (file build sinh ra, không phải nguồn). Không sửa tay; sẽ tự mới khi build lại.
- Mọi việc "làm tiếp" ở mục 5 không đổi. Riêng mục 5.A.3: thư mục rỗng `manual_testcases_final/` cũng đã nằm trong `claude_docs/momora/docs/`.
