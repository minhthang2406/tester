# SRS - Quản lý tài khoản nhân viên

> Nguồn: `docs/web_momora_quan_ly_tk.docx` (v1 - 13/10/2026), phần 1. Quy tắc chung xem `srs_chung.md`.
> **Tác nhân trong SRS: chỉ Super Admin.** Ma trận phân quyền cấp cả IT vận hành → Q-01.

## Danh sách chức năng
Xem danh sách · Thêm · Chỉnh sửa · Khóa (1 / hàng loạt) · Mở khóa · Xóa

## 1. Xem danh sách nhân viên

- Sidebar: Quản lý tài khoản → Tài khoản nhân viên → màn "Danh sách nhân viên".
- **Không hiển thị tài khoản vai trò Khách hàng.**
- Mới tạo ở đầu; 20/trang (10/20/50/100). Trạng thái: Hoạt động / Đã khóa.

### Header và bộ lọc

| # | Thành phần | Loại | Mặc định | Mô tả |
|---|---|---|---|---|
| 1 | Thêm tài khoản | Button | | Mở drawer Thêm |
| 2 | Tìm kiếm | Search | | Theo **Họ tên / Mã NV / Email** (Figma placeholder: "Tìm kiếm tên hoặc mã nhân viên") |
| 3 | Vai trò hệ thống | Dropdown | Tất cả vai trò | Lọc theo vai trò |
| 4 | Trạng thái | Dropdown | Tất cả trạng thái | Hoạt động / Đã khóa |
| 5 | Xóa lọc | Button | | Reset về mặc định; **enable khi có ≥1 điều kiện đang chọn** |
| 6 | Tìm kiếm | Button | | Bấm mới tìm theo bộ lọc |

### Bảng

| # | Cột | Mô tả |
|---|---|---|
| 1 | Checkbox chọn hàng loạt | **Chỉ chọn được TK Hoạt động.** Thao tác nhanh: **Khóa tài khoản, Xóa** |
| 2 | Họ và tên | (Figma: Mã NV hiển thị dòng dưới tên) |
| 3 | Mã nhân viên | Nếu có |
| 4 | Email | Email đăng nhập |
| 5 | Số điện thoại | |
| 6 | Vai trò hệ thống | |
| 7 | Trạng thái | Hoạt động (xanh) / Đã khóa (đỏ) |
| 8 | Icon Chỉnh sửa | Mở drawer |
| 9 | Icon Khóa/Mở khóa | Theo trạng thái |
| 10 | Icon Xóa | **Chỉ hiển thị khi Đã khóa** (Figma: hiện mờ ở dòng Hoạt động) |
| 11 | Phân trang | 20 |

- [Phân tích] Mâu thuẫn: chọn hàng loạt chỉ cho TK Hoạt động, nhưng thao tác nhanh có "Xóa", mà Xóa chỉ áp dụng TK Đã khóa → Q-13.

## 2. Thêm tài khoản nhân viên

- Drawer "Thêm tài khoản". **Chỉ tạo vai trò nhân viên**, không tạo vai trò khách hàng.
- Thành công: tạo TK **Hoạt động**, toast thành công, hiện **đầu danh sách**.
- Lỗi: hiện inline tại trường, **không đóng drawer**. "Hủy" / icon X: đóng, không lưu.

| # | Trường | Bắt buộc | Mô tả |
|---|---|---|---|
| 2 | Họ và tên | x | Placeholder "Nhập họ và tên nhân viên". (Không ghi độ dài tối đa) |
| 3 | Email đăng nhập | x | Placeholder "Nhập email nhân viên". **Đúng định dạng, không trùng** |
| 4 | Số điện thoại | x | Placeholder "XXXX XXX XXX". Đúng định dạng |
| 5 | Mã nhân viên | | Placeholder "Nhập mã nhân viên" |
| 6 | Vai trò hệ thống | x | Dropdown, **"chọn ít nhất 1"** (Figma drawer Sửa: **multi-select**) |
| 7 | Hủy | | Đóng, không lưu |
| 8 | Lưu | | **Enable khi đủ trường bắt buộc và hợp lệ** |

**Thông báo lỗi**

| Điều kiện | Thông báo |
|---|---|
| Bỏ trống trường bắt buộc khi Lưu | "Vui lòng nhập [Tên field]." |
| Email đã tồn tại | "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác." |
| SĐT sai định dạng | "Số điện thoại không hợp lệ." |

- [Phân tích] Thiếu: thông báo email sai định dạng; độ dài tối đa các trường; Mã NV có cần duy nhất không; email có bắt buộc thuộc domain Momora (vì đăng nhập bằng Google tổ chức) không → Q-16.
- [Phân tích] Nút Lưu disable khi chưa đủ thì lỗi "Vui lòng nhập…" không bao giờ hiện → Q-14.

## 3. Chỉnh sửa tài khoản nhân viên

- Drawer "Chỉnh sửa tài khoản", phụ đề "Áp dụng cho tài khoản [Họ và tên] ([Email đăng nhập])".
- Sửa được: Họ và tên, SĐT, Mã NV, Vai trò. **Email read-only.**
- Vai trò: dropdown chỉ có vai trò nhân viên.
- Kiểm tra như Thêm. Hợp lệ: cập nhật, đóng drawer, danh sách hiện dữ liệu mới. **Lưu enable khi có thay đổi và hợp lệ.**
- Ràng buộc từ ma trận (SRS không có): **không tự đổi vai trò của chính mình; không đổi vai trò Super Admin hoạt động cuối cùng** → Q-03.

## 4. Khóa tài khoản nhân viên

- Icon Khóa **chỉ hiện với TK Hoạt động**. Hoặc chọn nhiều TK Hoạt động → nút "Khóa tài khoản".
- Popup "Khóa tài khoản":
  - 1 TK: "Bạn có chắc chắn muốn khóa tài khoản [Email đăng nhập]? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."
  - Nhiều TK: "Bạn có chắc chắn muốn khóa [số lượng] tài khoản? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."
  - Nút "Khóa tài khoản" / "Hủy".
- Kết quả: Hoạt động → Đã khóa. **Nếu TK đang đăng nhập: phiên bị hủy ngay, về màn Đăng nhập ở lần thao tác kế tiếp.**
- Ràng buộc từ ma trận: **không khóa chính mình; không khóa Super Admin hoạt động cuối cùng** → Q-03.

## 5. Mở khóa tài khoản nhân viên

- Icon Mở khóa **chỉ hiện với TK Đã khóa**.
- Popup "Mở khóa tài khoản": "Bạn có chắc chắn muốn mở khóa tài khoản [Email đăng nhập]?" Nút "Mở khóa tài khoản" / "Hủy" (Figma: "Mở khoá" / "Discard").
- Kết quả: Đã khóa → Hoạt động, đăng nhập lại được.

## 6. Xóa tài khoản nhân viên

- Icon Xóa **chỉ hiện với TK Đã khóa**.
- Popup "Xóa tài khoản". Nội dung trong SRS **chép nhầm câu của popup Khóa** ("Bạn có chắc chắn muốn khóa tài khoản…") → Q-17.
- Kết quả: xóa khỏi hệ thống, danh sách cập nhật.
- Liên quan Đăng nhập: email đã xóa đăng nhập → "Tài khoản không tồn tại…", không tự tạo lại.
