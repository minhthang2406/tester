# Figma - [WEB] MOMOCAM

> Link: https://www.figma.com/design/fkjhu2kDdVwHvfTMf116IS/-WEB--MOMOCAM?node-id=398-16036
> Quyền: **chỉ xem và comment** (không được sửa). Xem ngày 26/10/2026.
> Ảnh chụp cục bộ: `docs/figma/dang_nhap/` (`man-dang-nhap.png`, `homepage1.png`, `homepage2.png`).
> Mở nhanh một frame: thay `node-id=` trong link bằng node id ở bảng dưới.

## 1. Cấu trúc file

- Pages: **Thumbnail**, **Wireframe**, **Momocam** (bản thiết kế chính).
- Frame màn hình có kích thước **1920×1120** (SRS yêu cầu tối thiểu 1440px).
- Tên frame theo dạng `[Tài khoản]-Nhân viên-…`, `[Tài khoản]-Khách hàng-…`, `[Login]-Default`.

| Section / frame | Node id | Nội dung |
|---|---|---|
| Log in | `367-550` | Chỉ có frame `[Login]-Default` |
| Homepage | (section "Homepage") | 2 frame Trang chủ |
| Quản lý tài khoản (section cha) | `414-45909` | Gồm Tài khoản nhân viên, Tài khoản khách hàng, Quản lý vai trò |
| Tài khoản nhân viên | `413-51019` | ~11 frame: danh sách, search, hover, chọn hàng loạt, thêm, sửa, khóa, mở khóa… |
| ↳ Danh sách nhân viên | `408-35187` | |
| ↳ Thêm tài khoản | `413-49971` | |
| ↳ Khóa / mở khóa tài khoản | `414-41746` | |
| Tài khoản khách hàng | `413-51020` | Danh sách, search, Thêm TK người thân, Chỉnh sửa, Chi tiết TK KH (Khóa TK, Mở khóa, Vị trí nôi, Gỡ cam, Đổi cam) |
| ↳ Danh sách khách hàng (content) | `413-51292` | |
| ↳ Chỉnh sửa TK người thân | `413-51205` | |
| Quản lý vai trò | `438-34494` | Danh sách, Thêm vai trò (2 phương án), Chi tiết, Chi tiết/Edit, Chi tiết/Xóa |
| ↳ Danh sách vai trò (content) | `416-50152` | |
| ↳ Thêm vai trò (dạng trang) | `438-33816` | |
| Quản lý camera, Gán camera, Cấu hình camera, Cấu hình vị trí, Nôi, Stream server | - | Chưa có SRS, chưa xem kỹ |

## 2. Ghi chú theo màn hình

### Đăng nhập
- Nửa trái: ảnh gia đình + "Secure Monitoring, Peace of Mind". Nửa phải: logo MOMORA, "Chào mừng bạn quay lại!", nút "Đăng nhập với Google". Khớp SRS.
- **Không có frame trạng thái lỗi** (3 câu lỗi inline) và **không có frame Trang chủ "chưa được phân quyền"**.

### Trang chủ
- "Xin chào, Admin!"; 3 card: **"Tài khoản mẹ"** (icon (i), mũi tên →), "Camera hoạt động", "Camera không hoạt động" (nền đỏ nhạt).
- Bảng: Tên camera, Nôi - Phòng (icon (i)), Thông tin mẹ, Bé được gán, Tài khoản người thân (avatar + "+5"), Trạng thái (Hoạt động / Bảo trì / Không hoạt động), Tác vụ (icon gán tài khoản, ⋮). Phân trang **20/trang**.
- Sidebar: **không có mục "Trang chủ"**; có Quản lý tài khoản (dạng nhóm mở ra), Quản lý vai trò, Quản lý camera; dưới cùng có **Thông báo**, **Cấu hình**, avatar + email + icon đăng xuất; có nút thu gọn sidebar.

### Tài khoản nhân viên
- Tiêu đề "Danh sách nhân viên" có **badge số lượng** (vd 123).
- Search placeholder "Tìm kiếm tên hoặc mã nhân viên"; dropdown "Vai trò: Tất cả", "Trạng thái: Tất cả"; nút "Xoá lọc", "Tìm kiếm".
- **Frame danh sách không có nút "Thêm tài khoản".**
- Cột: checkbox, Họ và tên nhân viên (mã NV ở dòng dưới), Email, Số điện thoại, Vai trò (tag), Trạng thái, Tác vụ (sửa, khóa, xóa).
- Icon xóa **hiện mờ** ở dòng Hoạt động; dòng Đã khóa thì icon mở khóa màu cam, xóa màu đỏ.
- Vai trò trong dữ liệu mẫu: Super admin, **Lễ tân**, **Nhân viên IT**, CSKH (tên cũ lẫn tên mới).
- Drawer Thêm: "Thêm tài khoản", phụ đề "Điền các trường bắt buộc"; Họ và tên*, Email đăng nhập*, Số điện thoại* (XXXX XXX XXX), Mã nhân viên, Vai trò hệ thống* ("Chọn vai trò hệ thống của nhân viên"); Huỷ / Lưu.
- Drawer Sửa: Email disable; **Vai trò multi-select dạng tag** (vd "Super admin ×", "Nhân viên IT ×"); email mẫu có đuôi @momora.vn.
- Popup Mở khóa: icon khóa, "Mở khoá tài khoản", "Bạn có chắc chắn muốn mở khoá tài khoản [email đăng nhập]?", nút **"Discard"** / "Mở khoá".

### Tài khoản khách hàng
- "Danh sách khách hàng" + badge (vd 234); nút **"+ Thêm tài khoản người thân"**.
- Search "Tìm kiếm tên, số điện thoại hoặc mã gia đình"; Vai trò: Tất cả; Trạng thái: Tất cả; Xoá lọc; Tìm kiếm.
- Cột: checkbox, (+) mở rộng, Tài khoản chính (avatar, tên, ID + phòng), Mã gia đình, Số điện thoại, Họ và tên bé (tag, "+2"), Trạng thái, Tác vụ (👁 xem, ⋮).
- Drawer "Chỉnh sửa tài khoản người thân": phụ đề "Áp dụng cho tài khoản … (ID: …)"; khối **Thông tin tài khoản** (Vai trò disable, Họ và tên, SĐT disable, Email) và khối **Liên kết tài khoản chính** (ô tìm kiếm disable khi đủ 3, dòng gợi ý "Liên kết tối đa đến 3 tài khoản chính", bảng Tên TK chính / Mã gia đình / Mối quan hệ (dropdown) / icon xóa).
- Chi tiết TK chính: breadcrumb "Quản lý tài khoản > Tài khoản khách hàng > Chi tiết tài khoản"; header tên + mã gia đình; nút "Chỉnh sửa", "Khoá tài khoản"; **tab "Thông tin" / "Camera"**; khối Thông tin tài khoản (SĐT dạng **+84…** có icon copy), khối "Thông tin bé 01" (Mã nôi + link "Vị trí nôi", Vị trí, Camera kết nối nhiều dòng + "Xem cam").

### Quản lý vai trò
- "Quản lý vai trò" + badge **"04"** trong khi bảng có **5 dòng**.
- Cột: Vai trò (link), Mô tả (1 dòng "…"), Số quyền ("128 quyền", "45 quyền"…), Tài khoản (avatar + "+5"), Tác vụ (sửa, xóa). Xóa mờ ở Super Admin, KH (chính), KH (người thân); đỏ ở Lễ tân, Nhân viên IT.
- **Thêm vai trò dạng trang:** breadcrumb, nút ← quay lại, Huỷ / Lưu ở góc phải; khối "Thông tin" (Tên vai trò*, Mô tả); khối "Danh sách quyền".
- Có thêm phương án **drawer**, kèm ghi chú của designer: "…quyền nhiều thì nên dùng màn này" (chưa chốt phương án).
- **Danh sách quyền trên Figma khác ma trận:** nhóm "Giám sát và camera" (Xem camera trực tiếp, Xem lịch sử phát lại (Playback), Điều khiển xoay (PTZ), Chụp ảnh & Quay video màn hình) và "Quản trị hệ thống" (Chỉnh sửa thông tin tài khoản, Quản lý luồng Stream, Xuất báo cáo hệ thống, Cấu hình Zalo OA). Nhiều khả năng là dữ liệu mẫu → Q-09.
