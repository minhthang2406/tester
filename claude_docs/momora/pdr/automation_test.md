# Momora - Automation test Web quản trị (nhật ký và quy ước)

> File theo dõi liền mạch mọi trao đổi, quyết định, tiến độ về automation test Momora. Cập nhật mỗi khi có quyết định hoặc thay đổi.
> Liên quan: testcase thủ công `docs/testcases/` (22 file, 1.543 TC), tài liệu dự án `pdr/pdr.md`, câu hỏi mở `pdr/cau_hoi_mo.md`.

## 0. Nhật ký

| Ngày | Nội dung |
|---|---|
| 26/10/2026 | Khảo sát codebase, lập kế hoạch automation (mục 3-6). Trao đổi về đăng nhập Google SSO (mục 2). |
| 26/10/2026 | Chốt 4 quyết định (mục 1). Bắt đầu giai đoạn 0. |
| 26/10/2026 | Xong giai đoạn 1-2: 488 @Test (01:11, 02:5, 03:28, 04:26, 05:17, 06:15, 07:9, 08:7, 09:7, 10:44, 11:26, 12:28, 13:36, 14:16, 15:11, 16:17, 17:17, 18:14, 19:20, 20:26, 21:15, 22:93). Rà trùng email dữ liệu nền, đổi nv.pq06 (09) -> nv.xoanv, nv.pq11 (03) -> nv.xemvt. **Dừng chờ chạy thử trên server (D2).** |
| 26/10/2026 | Xong giai đoạn 0 (compile OK). Bắt đầu giai đoạn 1-2, chia 4 nhánh theo module: Đăng nhập & Trang chủ; TK nhân viên; TK khách hàng; Vai trò. File 22 Ma trận phân quyền làm sau cùng (dùng page của mọi module). |

## 1. Quyết định đã chốt (26/10/2026)

| # | Vấn đề | Quyết định | Ghi chú |
|---|---|---|---|
| D1 | Cách đăng nhập (Google SSO) | **Profile Chrome đăng nhập sẵn các tài khoản Google test**; automation bấm "Đăng nhập với Google" rồi **chọn email trên màn chọn tài khoản**, không nhập mật khẩu | Toàn bộ đăng nhập gom vào 1 hàm, sau này đổi sang cổng đăng nhập test (cách 2) chỉ sửa 1 chỗ |
| D2 | Phạm vi đợt này | Làm **giai đoạn 0-2** (khung + pages + checklist ưu tiên Cao), **dừng lại chạy thử trên server**, sau đó viết tiếp giai đoạn 3 | |
| D3 | Dữ liệu nền | **Trước mắt các tài khoản test và dữ liệu nền có sẵn trên môi trường test** (không tạo qua automation) | **Có thể thay đổi về sau** (vd automation tự seed). Danh sách dữ liệu cần có ở mục 5 |
| D4 | Testcase không tự động được | **Không ghi vào file, không tạo `@Test`** | Chỉ viết automation cho TC tự động được |

## 2. Trao đổi về đăng nhập Google SSO

**Câu hỏi (người dùng):** có thể auto bằng cách bấm nút đăng nhập Google rồi nhập username/password Google không? Google có chặn không?

**Trả lời tóm tắt:**
- Viết được nhưng **không ổn định**, không dùng làm cách đăng nhập chính:
  - Google nhận diện trình duyệt do automation điều khiển (`navigator.webdriver`), hay chặn bằng màn "Couldn't sign you in – This browser or app may not be secure".
  - Profile trắng mỗi lần chạy = thiết bị mới -> "Verify it's you", OTP, captcha.
  - Workspace bắt buộc 2FA -> mỗi lần đăng nhập cần mã.
  - Đăng nhập liên tục nhiều lần có thể bị khóa tạm tài khoản.
  - Các thủ thuật giấu dấu hiệu automation là né cơ chế chống bot, vi phạm điều khoản Google, không khuyến nghị.
- Các cách ổn định hơn:
  1. **Profile Chrome đăng nhập sẵn** (đã chọn - D1).
  2. **Cổng đăng nhập test trên UAT** do Dev làm (endpoint / IdP giả lập, chỉ bật trên UAT) - ổn định nhất, nên làm về lâu dài, nhất là khi chạy định kỳ trên server.
  3. Gắn cookie/token phiên Momora lấy từ một lần đăng nhập tay.
  4. Nhập username/password Google: chỉ dùng khi kiểm thử chính màn đăng nhập, chạy tay có người theo dõi.
- Lưu ý: dùng tài khoản Google riêng cho test (không dùng tài khoản cá nhân); nhờ quản trị Workspace để chính sách 2FA/thiết bị tin cậy không bắt xác minh lại thường xuyên.
- **Rủi ro còn lại của D1:** phiên Google trong profile hết hạn theo chính sách Workspace (phải đăng nhập tay lại); Google vẫn có thể yêu cầu xác minh ở màn chọn tài khoản; khi chạy test phải đóng mọi cửa sổ Chrome đang dùng profile đó; chỉ dùng được Chrome/Edge (Firefox/Safari không dùng profile này).

## 3. Hiện trạng codebase liên quan

- `frontend/main_screen.java`: dropdown dự án đã có "Momora"; danh sách testcase Momora đang rỗng; `MOMORA_UAT_URL`, `MOMORA_PROD_URL` = "" (TODO).
- Luồng chạy: chọn testcase -> `runnerFileForCase()` -> file `src/test/runner/<package>.xml` -> TestNG chạy package checklist; listener Allure, `RunRecorder` (báo cáo trong app), `ConsoleFailureListener`.
- Mẫu tham khảo: Mirai (`pages/mirai_portal_*`, `mirai_checklist_*`), class cha dùng chung `pages/mirai_portal_trang_con.java`; quy tắc viết page `pages/page_rule.md`.
- `basic/base_setup.java` (khởi tạo driver, `test_url`, `browser_test`), `basic/wait_util.java` (`present`, `settle`, `xoa_noi_dung`).
- Build: Maven (wrapper tại `~/.m2/wrapper/dists/apache-maven-3.9.9-bin/.../bin/mvn`), Selenium 4.28, TestNG 7.10, Allure.

## 4. Kiến trúc

### 4.1 Đăng nhập (D1)
- `base_setup`: thêm cấu hình profile cho Momora (đường dẫn thư mục profile, tên profile) và hàm khởi tạo Chrome/Edge bằng profile. Không thêm thủ thuật né phát hiện automation.
- `pages/momora_trang_dang_nhap.dang_nhap_voi_tai_khoan(email)`: mở trang -> bấm "Đăng nhập với Google" -> chọn đúng email ở màn chọn tài khoản -> chờ vào Trang chủ. **Là điểm duy nhất phải sửa nếu đổi cách đăng nhập.**
- Đổi vai trò trong test: đăng xuất Momora rồi gọi lại hàm trên với email khác (đăng xuất Momora không đăng xuất Google nên profile vẫn giữ các tài khoản).

**Hướng dẫn tạo profile (làm tay một lần):**
1. Tạo thư mục riêng cho automation, vd `~/momora-automation-profile` (không dùng thư mục Chrome hằng ngày).
2. Mở Chrome bằng thư mục đó: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --user-data-dir="$HOME/momora-automation-profile"` (Windows: `chrome.exe --user-data-dir="C:\momora-automation-profile"`).
3. Đăng nhập lần lượt tất cả tài khoản Google test (mục 5) vào Google trong cửa sổ đó (Thêm tài khoản khác), rồi đóng Chrome.
4. Khai báo đường dẫn thư mục khi chạy: thuộc tính JVM `-Dmomora.profile.dir=...` hoặc sửa giá trị mặc định trong `base_setup` (xem mục 7).
5. Khi phiên Google hết hạn: lặp lại bước 2-3.

### 4.2 Pages (`src/main/java/pages/`, tiền tố `momora_`)

| Class | Phạm vi |
|---|---|
| `momora_trang_con` | Class cha: toast, lỗi inline, popup xác nhận, bảng, phân trang, tìm kiếm/lọc, danh sách rỗng, URL, F5, Back; hàm `loc()` báo rõ "Chưa khai báo xpath cho: ..." khi xpath còn trống |
| `momora_sidebar` | Menu theo quyền, thu gọn/mở rộng, tooltip, thông tin người dùng, Đăng xuất |
| `momora_trang_dang_nhap` | Màn Đăng nhập + hàm đăng nhập chung |
| `momora_trang_chu` | Lời chào, 3 card, Danh sách camera |
| `momora_trang_danh_sach_nhan_vien` | Danh sách nhân viên |
| `momora_drawer_tai_khoan_nhan_vien` | Drawer Thêm/Sửa nhân viên |
| `momora_trang_danh_sach_khach_hang` | Danh sách khách hàng |
| `momora_trang_chi_tiet_khach_hang` | Chi tiết TK khách hàng |
| `momora_drawer_tai_khoan_nguoi_than` | Drawer Thêm TK người thân |
| `momora_drawer_chinh_sua_khach_hang` | Drawer Sửa TK chính / TK phụ |
| `momora_trang_quan_ly_vai_tro` | Danh sách vai trò |
| `momora_trang_chi_tiet_vai_tro` | Chi tiết / Thêm / Sửa vai trò |

Quy ước (theo `pages/page_rule.md`): xpath để trống `""`; comment trên mỗi locator và mỗi hàm; tên hàm tiếng Việt không dấu nối `_`; button có hàm click, textfield có hàm nhập, dropdown có hàm kiểm tra hiển thị + click; text trong ngoặc kép được đối chiếu trong hàm kiểm tra hiển thị. Locator động dùng mẫu `%s` và comment ghi rõ tham số.

### 4.3 Dữ liệu test: `basic/momora_du_lieu_test.java`
Email tài khoản nhân viên theo vai trò (ghi đè được bằng `-Dmomora.tk.super_admin=...` v.v.), tên vai trò, câu thông báo chung, hàm `hau_to_thoi_gian()`, `chuoi_do_dai()`. Dữ liệu riêng từng chức năng (khách hàng, vai trò test...) khai báo field trong class checklist tương ứng. Dữ liệu tạo trong test có hậu tố thời gian, dọn lại khi nghiệp vụ cho phép.

### 4.4 Checklist: 22 package `momora_checklist_<tên file testcase>`
- 1 package = 1 class cùng tên = 1 file testcase = 1 runner `src/test/runner/<package>.xml` = 1 mục dropdown.
- `@BeforeTest` mở trình duyệt + đăng nhập; `@BeforeMethod` về màn gốc; `@AfterMethod` log ✅/❌/⏭.
- 1 `@Test` = 1 testcase thủ công tự động được; `@Description("TC_NV_THEM_012: ...")` (mã TC thủ công) để truy vết; `priority` theo thứ tự trong file testcase.

### 4.5 Dropdown `main_screen` (dự án Momora)

| Mục dropdown | Runner / package |
|---|---|
| TC - 01 - Đăng nhập | momora_checklist_dang_nhap |
| TC - 02 - Đăng xuất | momora_checklist_dang_xuat |
| TC - 03 - Trang chủ | momora_checklist_trang_chu |
| TC - 04 - Xem danh sách TK nhân viên | momora_checklist_xem_danh_sach_tk_nhan_vien |
| TC - 05 - Thêm TK nhân viên | momora_checklist_them_tk_nhan_vien |
| TC - 06 - Chỉnh sửa TK nhân viên | momora_checklist_chinh_sua_tk_nhan_vien |
| TC - 07 - Khóa TK nhân viên | momora_checklist_khoa_tk_nhan_vien |
| TC - 08 - Mở khóa TK nhân viên | momora_checklist_mo_khoa_tk_nhan_vien |
| TC - 09 - Xóa TK nhân viên | momora_checklist_xoa_tk_nhan_vien |
| TC - 10 - Xem danh sách TK khách hàng | momora_checklist_xem_danh_sach_tk_khach_hang |
| TC - 11 - Xem chi tiết TK khách hàng | momora_checklist_xem_chi_tiet_tk_khach_hang |
| TC - 12 - Thêm TK người thân | momora_checklist_them_tk_nguoi_than |
| TC - 13 - Chỉnh sửa TK khách hàng | momora_checklist_chinh_sua_tk_khach_hang |
| TC - 14 - Khóa TK khách hàng | momora_checklist_khoa_tk_khach_hang |
| TC - 15 - Mở khóa TK khách hàng | momora_checklist_mo_khoa_tk_khach_hang |
| TC - 16 - Xóa TK khách hàng | momora_checklist_xoa_tk_khach_hang |
| TC - 17 - Xem danh sách vai trò | momora_checklist_xem_danh_sach_vai_tro |
| TC - 18 - Xem chi tiết vai trò | momora_checklist_xem_chi_tiet_vai_tro |
| TC - 19 - Thêm vai trò | momora_checklist_them_vai_tro |
| TC - 20 - Chỉnh sửa vai trò | momora_checklist_chinh_sua_vai_tro |
| TC - 21 - Xóa vai trò | momora_checklist_xoa_vai_tro |
| TC - 22 - Ma trận phân quyền | momora_checklist_ma_tran_phan_quyen |

## 5. Dữ liệu nền cần có sẵn trên môi trường test (D3 - có thể thay đổi)

Mọi tài khoản nhân viên dưới đây là tài khoản Google thuộc tổ chức Momora, **đã đăng nhập sẵn trong profile** (mục 4.1) và đã có tài khoản trên Web đúng vai trò / trạng thái. Giá trị khai báo trong `basic/momora_du_lieu_test.java` (dùng chung) và field đầu mỗi class checklist (riêng từng chức năng) - đổi dữ liệu thì sửa ở đó. Mỗi email chỉ mang một ý nghĩa (đã rà trùng 26/10).

**Tài khoản nhân viên dùng chung**

| Email | Vai trò / trạng thái |
|---|---|
| sa.test01, sa.test02 | Super Admin, Hoạt động |
| it.test01 | IT vận hành (cấu hình khởi tạo theo ma trận) |
| cskh.test01 | CSKH (cấu hình khởi tạo theo ma trận) |
| nv.hoatdong01 | CSKH, "Trần Thị Kiểm Thử", mã NV0101, Hoạt động |
| nv.khoa01, nv.khoa02 | Đã khóa |
| nv.moi02 | Tự tạo, chưa có vai trò |
| nv.daxoa01 | Đã bị xóa trên Web (vẫn là tài khoản Google tổ chức) |
| kh.chinh01 | Email tổ chức đang dùng cho TK Khách hàng (chính) |

**Tài khoản theo quyền (vai trò tùy chỉnh)**

| Email | Quyền | Dùng ở |
|---|---|---|
| nv.pq01 | Chỉ #1 (Xem TK NV) | 03, 04-09 |
| nv.pq02 | Không có #1 | 04 |
| nv.pq03 | #1 + #2 Thêm | 05 |
| nv.pq04 | #1 + #3 Sửa | 06 |
| nv.pq05 | #1 + #4 Khóa/Mở khóa | 07, 08 |
| nv.xoanv | #1 + #5 Xóa | 09 |
| nv.pq06 | "Vai trò Chỉ Xem KH" - chỉ #6 | 03, 22 |
| nv.pq10 | 2 vai trò: CSKH + "Vai trò Chỉ Xem NV" (chỉ #1) | 22 |
| nv.pq11 | "Vai trò Kiểm thử 03" - #6, #7 | 22 |
| nv.pq12 | CSKH (bị đổi vai trò trong test rồi trả lại) | 22 |
| nv.pq16 | Chỉ #16 (Xem camera), không #22 | 03 |
| it.doivt01 | IT vận hành (bị đổi vai trò trong test rồi trả lại) | 06 |
| kh.xem / kh.khong / kh.them / kh.sua / kh.khoa / kh.xoa / kh.khongxoa | Chỉ #6 / không nhóm KH / #6+#7 / #6+#8 / #6+#9 / #6+#10 / #6+#8+#9 không #10 | 10-16 |
| nv.xemvt / nv.khongvt / nv.xoavt | Chỉ #11 / không #11 / #11+#15 | 03, 17-21 |
| nv.qtphu | Vai trò "Quản trị phụ" - #11, #13, #14 | 20 |
| sa.vaitro | "Vai trò Quản trị phụ" - #11-#15 | 22 |
| nv.test02 | Gán "Vai trò Kiểm thử Mới" (chỉ #6) | 19 |
| nv.test03, nv.test04 | Gán "Vai trò Kiểm thử 15" (chỉ #16) | 20 |

**Vai trò test:** "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", #6, #7, #16, chưa gán TK); "Vai trò Kiểm thử 02" (gán 1 TK); "Vai trò Kiểm thử 16" (1 TK Hoạt động), "16B" (3 TK), "16C" (chỉ 1 TK Đã khóa).

**Khách hàng (đồng bộ MySpa, không tạo được trên Web):** khai báo chi tiết ở đầu các checklist 03, 10-16, 22. Testcase file 10-12 và 13-16 dùng 2 bộ tên khác nhau (vd "Trần Thị Mẹ Test" / "Trần Thị Kiểm Thử") nên cần seed cả hai.

**Dữ liệu bị phá hủy, phải seed lại trước mỗi lần chạy:** TK chính "Lý Thị Xóa …", "Phạm Thị Mẹ Xóa" (16); "Lê Thị Ngoại Test" (13 - KH_SUA_097); "Trần Thị Mẹ Gỡ PQ" / "Nguyễn Văn Bố Gỡ PQ", "Lý Thị Xóa PQ" / "Lý Văn Phụ Xóa PQ" (22).

**Dữ liệu tạo trong lúc chạy** (hậu tố thời gian, tự dọn ở `@AfterTest`): nhân viên `nv.<tên><hậu tố>@momora.vn`, TK người thân SĐT dải 097xxxxxxx, vai trò "Vai trò Auto … <hậu tố>".

## 6. Phạm vi và tiến độ

Phân loại 1.543 TC thủ công (ước lượng theo từ khóa, xác nhận lại khi viết):

| Loại | ~Số TC | Xử lý |
|---|---|---|
| Tự động được trên Web | ~1.290 | Viết automation |
| Camera thật / 10 phút / Offline | ~52 | Không tự động (D4) |
| Tài khoản Google đặc biệt (ngoài tổ chức, tự tạo lần đầu) | ~49 | Không tự động (D4) |
| API trực tiếp / DB | ~49 | Không tự động (D4) |
| Tương thích trình duyệt / độ phân giải | ~30 | Không viết riêng; chạy lại bộ test với trình duyệt khác qua dropdown |
| 2 trình duyệt đồng thời | ~28 | Không tự động đợt này |
| App Momora | ~27 | Ngoài phạm vi Web |
| Mất mạng / lỗi máy chủ, đồng bộ MySpa | ~20 | Không tự động (D4) |

| Giai đoạn | Nội dung | Trạng thái |
|---|---|---|
| 0. Khung | `momora_trang_con`, `momora_sidebar`, `momora_trang_dang_nhap`, `momora_du_lieu_test`, profile trong `base_setup` (`select_browser_momora`, `-Dmomora.profile.dir`, `-Dmomora.profile.name`), 22 runner, 22 checklist khung, gắn `main_screen` (`MOMORA_TEST_CASES`) | Xong 26/10 |
| 1. Pages | 9 class page còn lại (12 page `momora_*`, ~5.600 dòng, 193 locator `By.xpath("")` + các mẫu `%s`) | Xong 26/10 |
| 2. Checklist ưu tiên Cao | **488 `@Test`** / 22 checklist, compile sạch; chưa chạy thật | Xong 26/10 |
| — | **Dừng: chạy thử trên server** (điền URL, xpath, tạo profile) | |
| 3. Checklist Trung bình / Thấp | ~890 TC còn lại | Đợt sau |

## 7. Việc cần làm khi lên server (checklist)
- [ ] Điền `MOMORA_UAT_URL` / `MOMORA_PROD_URL` trong `frontend/main_screen.java`.
- [ ] Tạo profile Chrome và đăng nhập sẵn các tài khoản Google test (mục 4.1); khai báo đường dẫn profile.
- [ ] Chuẩn bị dữ liệu nền (mục 5) hoặc chỉnh `momora_du_lieu_test.java` cho khớp dữ liệu thật.
- [ ] Điền xpath cho các page `momora_*` (chạy thử, các locator trống sẽ báo "Chưa khai báo xpath cho: ...").
- [ ] Chạy thử từng mục dropdown, sửa API page nếu cần.

## 8. Vấn đề mở về automation
- A4: TC Cao tự động được nhưng phải bỏ vì phá dữ liệu không khôi phục được hoặc cần hệ thống chỉ còn 1 Super Admin (NV_SUA_050, 054; NV_KHOA_030; NV_XOA_016, 017; PQ_089, 091, 129) - cân nhắc khi có môi trường riêng / seed tự động.
- A5: Đường dẫn màn hình (`duong_dan_man_hinh` trong page danh sách NV / KH) và các URL dùng cho test truy cập trực tiếp cần điền khi lên server.
- A6: Toast thành công Thêm/Sửa NV đang mượn câu của màn khách hàng; toast Khóa/Mở khóa/Xóa chỉ kiểm có hiển thị (Q-40).
- A1: Nếu Google vẫn yêu cầu xác minh ở màn chọn tài khoản dù đã dùng profile -> cần chuyển sang cổng đăng nhập test (cách 2) với Dev.
- A2: Dữ liệu nền (D3) do ai chuẩn bị, có reset định kỳ không (các test khóa/xóa làm thay đổi dữ liệu).
- A3: Nhiều kết quả mong muốn còn chờ BA (xem `cau_hoi_mo.md`); assertion viết theo testcase hiện tại, sửa khi có câu trả lời.
