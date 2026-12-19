# Review 2 file testcase do hệ thống tự động tạo (Epic 1, Epic 2)

> Ngày review: 26/10/2026 · Bước 1 (chờ người dùng duyệt phương án xử lý trước khi sang Bước 2).
> File gốc: `docs/testcases_from_ai_team/epic-1-test-cases.md` (174 TC, 8 story) và `epic-2-test-cases.md` (117 TC, 4 story).
> Đối chiếu với: SRS Đăng nhập v1.2 / Quản lý TK / Vai trò, ma trận phân quyền, Figma (Đăng nhập, Trang chủ), bộ testcase theo chức năng đã có (`docs/testcases/`, 22 file / 1.543 TC).
> Đã xem Figma node `401:28970` và `398:10672` (xem M10, M17). **Hạn chế:** Design System chưa có link nên không kiểm được các token màu, `aria-live`, tên token.

## 1. Tóm tắt

| | Epic 1 | Epic 2 | Tổng |
|---|---|---|---|
| Tổng số TC | 174 | 117 | **291** |
| **K** - Giữ: nghiệp vụ / giao diện người dùng thấy | 79 | 56 | **135** |
| **B** - Kỹ thuật / bảo mật, chạy được bằng DevTools, HTTP client, CLI, psql (cần cân nhắc) | 75 | 47 | **122** |
| **X** - Không cần ở bộ test thủ công (DB, đọc code, CI, cấu hình) | 20 | 14 | **34** |

Theo story:

| Story | Tổng | K | B | X |
|---|---|---|---|---|
| 1.1 Tạo Super Admin bằng CLI | 15 | 0 | 8 | 7 |
| 1.2 API chỉ cho phiên hợp lệ | 15 | 0 | 13 | 2 |
| 1.3 Đăng nhập Google, nhận phiên | 46 | 17 | 25 | 4 |
| 1.4 Màn Đăng nhập, Trang chủ tối thiểu | 30 | 25 | 3 | 2 |
| 1.5 Phiên liền mạch, hết hạn | 19 | 12 | 7 | 0 |
| 1.6 Sidebar theo quyền, Đăng xuất | 25 | 20 | 4 | 1 |
| 1.7 Khóa / xóa nhân viên (CLI) | 12 | 5 | 7 | 0 |
| 1.8 Bảo mật chung | 12 | 0 | 8 | 4 |
| 2.1 SSE thời gian thực | 25 | 4 | 18 | 3 |
| 2.2 Trạng thái camera, webhook | 31 | 1 | 24 | 6 |
| 2.3 Ba card thống kê | 25 | 19 | 3 | 3 |
| 2.4 Bảng camera | 36 | 32 | 2 | 2 |

Phân loại này chạy theo từng TC (bảng ID ở mục 4); có thể chỉnh từng ID khi bạn duyệt.

## 2. Mâu thuẫn giữa 2 file với SRS / Figma / bộ testcase đã có (cần quyết định)

| # | Nội dung | Epic ghi | SRS / Figma / bộ đã có ghi | Đề xuất |
|---|---|---|---|---|
| M1 | **Tài khoản tạo trước gắn `sub` trong 7 ngày** | TC-1.3-16, 19, 20: TK tạo trước (CLI) chưa có `sub`, đăng nhập trong 7 ngày thì gắn `sub`; **quá 7 ngày** đăng nhập báo `IDENTITY_EMAIL_CONFLICT` | SRS Đăng nhập 1.1.2: email đúng tổ chức, đã có tài khoản Hoạt động thì vào Trang chủ, không có giới hạn thời gian. SRS Quản lý TK cho Super Admin **thêm tài khoản trên Web** bằng email | **Rủi ro nghiệp vụ lớn nhất:** nhân viên được thêm trên Web mà quá 7 ngày chưa đăng nhập lần đầu sẽ không vào được. Hỏi BA: quy tắc 7 ngày có áp cho TK tạo trên Web không? Câu thông báo cho mã này là gì? |
| M2 | **Email trùng nhưng `sub` khác** | TC-1.3-19, TC-1.4-13: báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." | SRS chỉ có 3 câu lỗi (ngoài tổ chức, bị khóa, đã xóa). Câu chung này chưa có trong SRS | BA bổ sung câu vào SRS (kể cả lỗi chung của TC-1.3-26…30, 1.4-14) |
| M3 | **Quay về URL đang mở dở sau đăng nhập (`returnTo`)** | TC-1.3-07, 1.4-04, 1.4-17, 1.4-23, 1.5-15 | SRS 1.1.1: đăng nhập thành công chuyển vào Trang chủ | Cập nhật SRS. TC viết theo Epic, ghi chú "Chờ xác nhận" |
| M4 | **Phiên: hết hạn tuyệt đối 24 giờ; thời hạn nghỉ (mặc định không giới hạn)** | TC-1.3-32, 1.5-04, 05, 06…10 | SRS không nêu thời hạn phiên | Bổ sung SRS. Nhóm TC thời hạn nghỉ (1.5-07…10) chỉ chạy khi đặt cấu hình 5 phút, mặc định không áp dụng |
| M5 | **Sidebar** | Menu: Quản lý tài khoản (Nhân viên, Khách hàng), Quản lý vai trò, Quản lý camera; không có mục "Trang chủ" (logo là lối về Trang chủ); rộng 296px / thu gọn 73px; **nhớ trạng thái thu gọn trong `localStorage`** (TC-1.6-09, 10) | SRS có mục "Trang chủ" và chỉ nói 2 trạng thái; Figma không có "Trang chủ" nhưng có thêm "Thông báo", "Cấu hình" (Q-11) | Epic không có "Thông báo", "Cấu hình" của Figma. Ghi chú vào Q-11, bổ sung SRS việc nhớ trạng thái |
| M6 | **Mục menu chưa có màn đích → trang "Chức năng đang phát triển"** | TC-1.6-07, 2.3-17 | Tạm thời | Đánh dấu "tạm thời, bỏ khi có màn thật" hoặc không đưa vào bộ cuối |
| M7 | **Truy cập URL không có quyền → chuyển về Trang chủ, không báo gì** | TC-1.6-20, 21 | SRS chưa mô tả (Q-29) | **Trả lời Q-29.** BA chốt vào SRS |
| M8 | **Khóa tài khoản đang đăng nhập** | Epic 1 (TC-1.7-04, 12): về Đăng nhập ở lần thao tác kế tiếp. Epic 2 (TC-2.1-09, 10, 13): **về Đăng nhập ngay** qua SSE | SRS QLTK 1.4.2: lần thao tác kế tiếp | Epic 2 là bản cuối. Cập nhật SRS; TC của bộ chức năng (file 07, 14) ghi chú theo |
| M9 | **Trang chủ - card** | Số luôn 2 chữ số ("00", "05"); camera Bảo trì **không** tính vào 2 card camera; ẩn từng card theo quyền; không quyền camera thì ẩn cả khu Danh sách camera; tooltip (i) "Tài khoản đang hoạt động", mũi tên "Xem tất cả" chỉ ở card Tài khoản KH | SRS không nêu 2 chữ số, không nêu Bảo trì thuộc card nào, không nêu tooltip. Figma card đầu tên "Tài khoản mẹ" (Epic dùng "Tài khoản khách hàng" theo SRS) | **Trả lời Q-26, Q-27, Q-28, Q-32** (bộ chức năng đang chờ). Q-11 (tên card) vẫn cần BA |
| M10 | **Card "Camera không hoạt động" màu** | `bg-accent-strong` (TC-2.3-15), so Figma 398:10672 | SRS: "màu đỏ để cảnh báo". **Figma 398:10672 (đã xem):** card này nền màu da cam nhạt/đào đậm hơn 2 card kem, **không phải đỏ**; icon biển cấm màu đỏ nâu. Figma card số "10", "20", "02" (2 chữ số, khớp Epic). Card thứ nhất tên "Tài khoản mẹ" kèm icon (i) và mũi tên → | Chữ "màu đỏ" của SRS lệch Figma. Hỏi BA/design; TC viết theo Figma + Epic (nền nhấn mạnh hơn, không phải đỏ) |
| M17 | **Trạng thái rỗng của bảng camera Trang chủ** | TC-2.4-26, 2.4-27: "chép nguyên chữ và hình từ Figma 401:28970" | **Figma 401:28970 (đã xem) là frame `[Camera]-Danh sách camera/Empty`**, tức màn **Quản lý camera** khi tìm không ra: ô tìm "cam34", đủ 8 cột tiêu đề, hình vòng tròn + icon tìm kiếm, chữ "Không tìm thấy camera nào". Đây không phải trạng thái rỗng của Trang chủ, và là trạng thái "không có kết quả tìm" chứ không phải "chưa có camera nào" | Trang chủ **chưa có thiết kế riêng** cho trạng thái rỗng; Epic trỏ nhầm node. Hỏi Design/BA: chữ và hình trạng thái rỗng Trang chủ là gì (SRS chung chỉ có "Không có dữ liệu thỏa mãn điều kiện tìm kiếm.") |
| M11 | **Bảng camera Trang chủ chỉ 2 cột** (Tên camera, Trạng thái); Tên camera là chữ thường | TC-2.4-05…07 | SRS / Figma: 8 cột, Tên camera là hyperlink, có icon Gán tài khoản | Giai đoạn đầu (Epic ghi rõ chờ SRS D1.1-01, D1.2-05). Bộ chức năng file 03 đã viết 8 cột -> phải đánh dấu giai đoạn |
| M12 | **Sắp xếp bảng camera**: Không hoạt động trước, rồi tên A→Z (collation tiếng Việt, không phân biệt hoa thường), trùng theo mã thiết bị | TC-2.4-09…17 | SRS chung: mặc định theo Thời gian tạo giảm dần; SRS Trang chủ không nêu sắp xếp | Quy tắc sắp xếp này **chưa có trong SRS**, mâu thuẫn quy tắc chung. Hỏi BA |
| M13 | **Phân trang bảng camera**: mặc định 10, lựa chọn 10/20/50; hiện "trang hiện tại / tổng số trang"; nút < > có tên "Trang trước/Trang sau" | TC-2.4-19…24 | SRS Trang chủ: 10 (10/20/50); SRS chung: 20 (10/20/50/100); Figma: 20/trang, nút số trang 1, 2 | Epic theo SRS Trang chủ (Q-10 vẫn mở). Figma dùng nút số trang, Epic dùng "x / y": hỏi design |
| M14 | **Trạng thái camera hai trục** (kết nối × chế độ), webhook Ant Media | Story 2.2 | SRS chỉ có 3 giá trị Active / Offline / Bảo trì; Bảo trì do nhân viên chọn, Offline do hệ thống xác định | Phù hợp ý SRS; chi tiết webhook không có trong SRS (kỹ thuật tích hợp) |
| M15 | **Màn Thêm camera `_staff/cameras/new` bị dùng làm tiền đề** (TC-2.2-03, 27, 28; 2.4-28) trong khi phạm vi nói chức năng danh mục camera chưa có SRS | | Chưa có SRS Camera | Mâu thuẫn nội bộ. Hỏi Dev: màn này có sẵn chưa? Nếu chưa, 4 TC này hoãn |
| M16 | **Môi trường test**: nhà cung cấp OIDC giả lập (tên miền `momora.test`), tài khoản `G-...` có `hd`, `email_verified`, `sub` tuỳ chỉnh | Epic 1 mục 3 | Bộ automation Momora đang dùng Google thật (profile Chrome) | Các TC giả mạo ID token / `hd` / `sub` (1.3-09…13, 26…30) chỉ làm được trên OIDC giả lập, không làm được bằng Google thật |

## 3. Nội dung còn thiếu cần bổ sung (so với SRS, Figma, ma trận)

| # | Thiếu | Căn cứ |
|---|---|---|
| G1 | Tài khoản vai trò **Khách hàng** (email tổ chức) đăng nhập Web: SRS chỉ cho nhân viên vào Web | SRS chung - Môi trường; Q-30 |
| G2 | Đăng nhập: đóng cửa sổ Google không chọn tài khoản; popup bị chặn; "Sử dụng tài khoản khác" | Luồng Google SSO |
| G3 | Đăng xuất khi Sidebar **thu gọn**; đăng xuất ở từng vai trò (CSKH, IT vận hành) | SRS ĐN 1.2 |
| G4 | Sidebar: highlight menu đang chọn; mở/đóng nhóm "Quản lý tài khoản"; menu theo quyền riêng của khách hàng (#6) và vai trò (#11) - Epic mới có nhân viên (#1) và camera (#16) | SRS chung - Bố cục; ma trận |
| G5 | Lời chào khi **họ tên trống** (TK-TRUOC-MOI có họ tên trống nhưng chưa có TC kiểm lời chào), họ tên rất dài, ký tự đặc biệt | SRS ĐN 2.4 |
| G6 | **Trạng thái lỗi** của card và bảng khi API lỗi / mất mạng lúc tải Trang chủ (toast "Đã có lỗi xảy ra. Vui lòng thử lại sau.") | SRS chung - Thông báo |
| G7 | Số card lớn (≥ 100, ≥ 1.000) có hiển thị đúng; tên camera rất dài (cắt chữ), ký tự đặc biệt / HTML trong tên camera (XSS tại bảng) | SRS chung; hướng dẫn viết TC mục 2 bước 5 |
| G8 | Trình duyệt Edge (Epic 1 chỉ Chrome; Epic 2 thêm Firefox, Safari) | Yêu cầu tương thích |
| G9 | Vai trò mặc định CSKH / IT vận hành thấy Trang chủ thế nào (Epic chỉ có vai trò thử 1 quyền) | Ma trận |
| G10 | Tài khoản Hoạt động bị **mở khóa / thêm vai trò** khi đang ở màn Đăng nhập, đăng nhập lại ngay (đã có hướng 1.7-07) nhưng thiếu hướng từ Web | SRS QLTK 1.5 |

## 4. Nhóm TC theo mức cần thiết

### 4.1. X - Đề nghị bỏ khỏi bộ test thủ công (34 TC)
Là kiểm cấu trúc DB, migration, đọc mã nguồn, xem CI, xem cấu hình hạ tầng; thuộc Definition of Done / review code của Dev, không phải kiểm thử người dùng.

**1.1**: 01, 02, 03, 04, 13, 14, 15; **1.2**: 01, 06; **1.3**: 36, 37, 45, 46; **1.4**: 21, 30; **1.6**: 23; **1.8**: 03, 06, 07, 10; **2.1**: 01, 23, 25; **2.2**: 01, 02, 04, 06, 07, 18; **2.3**: 05, 24, 25; **2.4**: 18, 27

Chi tiết nhóm:
- **DB / migration / ràng buộc dữ liệu** (8 TC): 1.1: 01, 02, 03, 04; 1.2: 01; 2.2: 01, 02, 04
- **Đọc code / mã nguồn** (9 TC): 1.1: 13; 1.4: 21, 30; 2.1: 01; 2.2: 06, 18; 2.3: 05; 2.4: 18, 27
- **CI / lint / nhánh thử của Dev** (8 TC): 1.2: 06; 1.3: 45; 1.6: 23; 1.8: 06, 07, 10; 2.2: 07; 2.3: 24
- **Tài liệu / cấu hình / OpenAPI / dữ liệu seed** (9 TC): 1.1: 14, 15; 1.3: 36, 37, 46; 1.8: 03; 2.1: 23, 25; 2.3: 25

### 4.2. B - Kỹ thuật / bảo mật, tester chạy được bằng công cụ (122 TC)
Cần người có DevTools / `curl` / `psql` / quyền chạy lệnh trong container. Đề nghị **giữ** nhưng tách thành nhóm riêng ("Kỹ thuật & bảo mật"), mức ưu tiên Trung bình/Thấp, chạy mỗi lần phát hành thay vì mỗi vòng hồi quy.

**1.1**: 05, 06, 07, 08, 09, 10, 11, 12; **1.2**: 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15; **1.3**: 01, 02, 03, 04, 05, 06, 09, 11, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 38, 39, 40, 41, 42, 43, 44; **1.4**: 03, 19, 20; **1.5**: 01, 02, 03, 05, 17, 18, 19; **1.6**: 01, 02, 19, 22; **1.7**: 01, 02, 06, 09, 10, 11, 12; **1.8**: 01, 02, 04, 05, 08, 09, 11, 12; **2.1**: 02, 03, 04, 05, 06, 07, 08, 09, 10, 14, 15, 16, 17, 19, 20, 21, 22, 24; **2.2**: 03, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31; **2.3**: 02, 04, 09; **2.4**: 03, 04

Chi tiết nhóm:
- **CLI vận hành (tạo Super Admin, khóa, mở khóa, xóa)** (14 TC): 1.1: 05, 06, 07, 08, 09, 10, 11; 1.7: 01, 02, 06, 09, 10, 11, 12
- **API / token / phiên / refresh / quyền theo request** (32 TC): 1.1: 12; 1.2: 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15; 1.3: 38, 39, 40, 41, 42, 43, 44; 1.4: 03, 19, 20; 1.5: 01, 02, 03, 05; 1.6: 01, 02, 19, 22
- **OAuth / OIDC / cookie / chuyển hướng (`returnTo`)** (18 TC): 1.3: 01, 02, 03, 04, 05, 06, 09, 11, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35
- **Giới hạn tần suất, header bảo mật, không lộ thông tin, log** (11 TC): 1.5: 17, 18, 19; 1.8: 01, 02, 04, 05, 08, 09, 11, 12
- **SSE / webhook / thứ tự sự kiện** (42 TC): 2.1: 02, 03, 04, 05, 06, 07, 08, 09, 10, 14, 15, 16, 17, 19, 20, 21, 22, 24; 2.2: 03, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31
- **Số liệu API** (5 TC): 2.3: 02, 04, 09; 2.4: 03, 04

Ghi chú: SRS không có CLI; Epic 1 chỉ có CLI là lối duy nhất khóa/xóa nhân viên cho tới khi có màn Quản lý tài khoản. Hiệu ứng nghiệp vụ (phiên bị hủy, đăng nhập bị chặn) đã có trong nhóm K và trong bộ chức năng (file 07, 09).

### 4.3. K - Giữ (135 TC)
Là phần người dùng thấy: màn Đăng nhập, thông báo lỗi, Trang chủ, Sidebar, Đăng xuất, card, bảng camera, cập nhật thời gian thực (2.1-11, 12, 13, 18). Một nửa số này trùng ý với testcase đã có trong bộ chức năng (file 01, 02, 03); phần còn lại là nội dung mới của Epic (returnTo, đồng bộ tên/email theo `sub`, quản lý phiên, sắp xếp / phân trang / cập nhật bảng camera, Sidebar nhớ trạng thái).

## 5. Vấn đề về cách viết của 2 file

1. **Gộp nhiều kiểm tra vào một TC**, trái hướng dẫn viết TC (mục 1, điểm 5: không gộp). Ví dụ TC-1.4-01 (toàn bộ phần tử màn Đăng nhập), TC-1.6-03, TC-1.6-12, TC-2.4-19, TC-2.3-11. Ít nhất 14 TC nhóm K gộp rõ, còn nhiều TC có 3-4 kết quả trong cùng một ô. Bước 2 sẽ tách.
2. **Không có cột Mục đích / Mô tả**; mỗi TC chỉ có bước và kết quả. Mẫu template cần "Mục đích kiểm thử" và "Mô tả" -> Bước 2 phải tự viết thêm cho từng TC.
3. **Có TC đọc code / xem CI** ghi trong cột "Bước thực hiện" (xem mục 4.1).
4. **TC trùng lặp:** 1.4-08 ≈ 1.3-03; 1.4-14 ≈ 1.3-27; 1.4-25 ≈ 1.3-17; 1.7-05 ≈ 1.3-21 ≈ 1.4-10; 1.7-08 ≈ 1.3-22 ≈ 1.4-11; 1.6-22 ≈ 1.2-11; 1.6-02 ≈ 1.1-12; 1.2-10 ≈ 1.7-03; 1.5-19 ≈ 1.8-09 (cùng kiểm `X-Forwarded-For` với endpoint giới hạn tần suất); 1.5-18 gần với 1.5-19.
5. **TC tốn nhiều thời gian chạy, ít giá trị:** 1.5-06 và 2.1-17 (chờ 30 phút nhưng chỉ kiểm phiên không hết hạn - mặc định đã là không giới hạn), 1.5-08 (15 phút), 1.5-07/09/10 (chỉ áp dụng khi đặt thời hạn nghỉ 5 phút, không phải cấu hình mặc định).
6. **TC phụ thuộc nhau** (1.4-14 dùng cách gây lỗi của 1.3-27; 2.2-17 dùng kết quả 2.2-16; 1.5-15 tiếp 1.5-14): trái nguyên tắc TC tự đủ ở file hướng dẫn.
7. **TC phụ thuộc tính năng chưa có:** M15 (màn Thêm camera), 2.2-29 / 2.4-33 / 2.4-34 (xóa camera "có phát sự kiện", chờ Dev cung cấp cách), 2.3-22 (thêm TK khách có phát sự kiện), 1.2-03 (token vùng khách).
8. **Dữ liệu test**: Epic 1 dùng tên miền `momora.test`, Epic 2 dùng `<MIEN_TEST>` và bộ camera 25 camera riêng; hai bộ dữ liệu khác nhau và khác bộ dữ liệu của testcase chức năng (`@momora.vn`).

## 6. Đề xuất phương án xử lý cho Bước 2 (chờ bạn duyệt)

| # | Hạng mục | Đề xuất | Lựa chọn khác |
|---|---|---|---|
| 1 | Nhóm X (34 TC) | Bỏ hẳn, ghi danh sách TC bị bỏ ở đầu file md để truy vết | Giữ lại thành nhóm "Dành cho Dev / review" |
| 2 | Nhóm B (122 TC) | Giữ trong cùng file, nhóm riêng "Kỹ thuật & bảo mật" ở cuối file, ưu tiên Trung bình/Thấp; loại bỏ thêm TC trùng (mục 5.4) và TC chờ lâu (5.5) | Chỉ giữ ~50 TC bảo mật quan trọng (open redirect, token, phiên, webhook auth, header) |
| 3 | Nhóm K (135 TC) | Giữ, **tách TC gộp** theo hướng dẫn, đánh dấu TC "tạm thời" (M6, M11) | |
| 4 | Mâu thuẫn M1…M17 | **Viết kết quả theo Epic** (thiết kế hệ thống sắp triển khai), ghi chú "Chờ xác nhận" kèm điều SRS đang ghi; gửi BA bản liệt kê M1…M17 để cập nhật SRS. Riêng M1 (7 ngày) cần BA trả lời sớm | Viết theo SRS |
| 5 | Nội dung thiếu G1…G10 | Viết thêm khoảng 25-30 TC mới, gắn nhóm "Bổ sung theo SRS" | Chỉ ghi vào danh sách, không viết |
| 6 | Mã TC | Đổi theo quy ước `TC_EP1_NNN`, `TC_EP2_NNN` (giống bộ chức năng), ghi mã gốc (vd TC-1.3-07) và AC vào cột "Tham chiếu tài liệu" | Giữ nguyên mã gốc của Epic |
| 7 | Quan hệ với bộ chức năng (22 file) | Giữ cả hai: bộ chức năng để hồi quy theo màn hình, bộ Epic/User Story để nghiệm thu từng story | Bỏ phần trùng khỏi bộ chức năng |
| 8 | Thư mục xuất | `docs/manual_testcases_fianl/` (giữ đúng tên thư mục bạn đặt, "fianl") | Sửa thành `final` |

## 7. Câu hỏi mới cần BA / Dev (chưa ghi vào `cau_hoi_mo.md`, chờ bạn duyệt)

- Q-59 (M1): quy tắc 7 ngày gắn `sub` có áp dụng cho tài khoản Super Admin thêm trên Web không? Quá 7 ngày xử lý thế nào? (cần sớm)
- Q-60 (M2): câu lỗi chung và mã `IDENTITY_EMAIL_CONFLICT`, hủy đăng nhập không báo gì - cập nhật SRS Đăng nhập.
- Q-61 (M3, M4, M5): `returnTo`, phiên 24 giờ / thời hạn nghỉ, nhớ trạng thái thu gọn Sidebar - cập nhật SRS.
- Q-62 (M12): thứ tự bảng camera Trang chủ (Không hoạt động trước, rồi tên A→Z) có khớp ý BA, có thay quy tắc "Thời gian tạo giảm dần" của SRS chung?
- Q-63 (M10): màu card "Camera không hoạt động": SRS ghi đỏ, Figma là màu da cam/đào - chốt màu nào?
- Q-64 (M13): hiển thị phân trang: nút số trang (Figma) hay "trang x / y" (Epic)?
- Q-65 (M15): màn Thêm camera `_staff/cameras/new` đã có để test chưa?
- Q-66 (M16): OIDC giả lập có ở môi trường kiểm thử không, hay chỉ ở môi trường Dev?
- Q-67 (M17): trạng thái rỗng của bảng camera Trang chủ: chữ và hình minh họa (Epic dẫn nhầm node Figma `401:28970` là màn Quản lý camera).
