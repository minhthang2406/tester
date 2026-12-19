# SRS - Đăng nhập, Đăng xuất, Trang chủ (Web quản trị)

> Nguồn: `docs/web_momora_dang_nhap_v1.2.docx` (v1.2 - 22/10/2026). Quy tắc chung xem `srs_chung.md`.

## Lịch sử phiên bản SRS [Nguồn]

| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1 | 13/10/2026 | Tạo mới |
| v1.1 | 22/10/2026 | Thông báo cho tài khoản Google ngoài tổ chức; email đúng tổ chức chưa có tài khoản → tự tạo tài khoản NV chưa có vai trò; quy tắc cho tài khoản tự tạo / đã xóa / chưa có vai trò |
| v1.2 | 22/10/2026 | Đổi Lễ tân → CSKH; Nhân viên IT → IT vận hành |

## 1. Đăng nhập

- **Tác nhân:** Super Admin, CSKH, IT vận hành, vai trò NV khác do Super Admin tạo.
- **Đầu vào:** có tài khoản Google nhân viên Momora.
- **Cách đăng nhập:** chỉ **SSO Google** ("Đăng nhập với Google"). Không có ô username/password.

### Luồng và thứ tự kiểm tra [Nguồn]

1. Truy cập URL → màn Đăng nhập.
2. Click "Đăng nhập với Google" → chọn email.
3. Hệ thống kiểm tra **theo thứ tự**:
   1. Tài khoản Google có thuộc **tổ chức Momora** không.
   2. Email đã có tài khoản NV trên Web chưa, và **trạng thái** tài khoản.

| Trường hợp | Kết quả |
|---|---|
| Google **không thuộc tổ chức Momora** | Lỗi inline dưới nút: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora." Không chuyển màn. |
| Đúng tổ chức, **chưa có tài khoản** | **Tự tạo tài khoản NV chưa có vai trò** (Họ tên + email lấy từ Google, trạng thái Hoạt động) → vào Trang chủ **không có menu**, hiện "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." |
| Đúng tổ chức, tài khoản **bị khóa / vô hiệu hóa** | Inline: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." |
| Đúng tổ chức, tài khoản **đã bị xóa** | Inline: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên." **Không tự tạo lại.** |
| Đúng tổ chức, tài khoản **Hoạt động** | Vào Trang chủ, menu và nội dung theo vai trò. |

### Màn Đăng nhập - thành phần [Nguồn]

| # | Thành phần | Mô tả |
|---|---|---|
| 1 | Ảnh minh họa + khẩu hiệu | Nửa trái màn hình, chỉ hiển thị (Figma: "Secure Monitoring, Peace of Mind") |
| 2 | Logo + "Momora" | Trên nút đăng nhập |
| 3 | Text chào mừng | "Chào mừng bạn quay lại!" |
| 4 | Nút "Đăng nhập với Google" | SSO Google |

### Gợi ý kiểm thử [Phân tích]
- Cần 5 loại tài khoản test: ngoài tổ chức, đúng tổ chức chưa có TK, đã khóa, đã xóa, hoạt động (mỗi vai trò 1 TK).
- Tài khoản tự tạo phải xuất hiện trong Danh sách nhân viên (cột Vai trò trống?) → Q-12.
- Đăng nhập lại sau khi Super Admin gán vai trò → menu xuất hiện.
- Tài khoản đang đăng nhập bị khóa → phiên bị hủy ở thao tác kế tiếp (SRS Quản lý TK 1.4).

## 2. Đăng xuất [Nguồn]

- Click icon "Đăng xuất" trên Sidebar (Figma: icon ở footer cạnh avatar + email người dùng) → kết thúc phiên → về màn Đăng nhập.
- [Phân tích] Nên test: nút Back trình duyệt sau đăng xuất, mở URL nội bộ sau đăng xuất, nhiều tab.

## 3. Trang chủ (Dashboard)

- **Tác nhân:** mọi NV. Tự chuyển vào sau khi đăng nhập thành công.
- **Header:** "Xin chào, [Họ và tên người dùng]!"
- **Card thống kê (realtime):**

| Card | Giá trị |
|---|---|
| Tài khoản khách hàng (Figma: "Tài khoản mẹ", có icon (i) và mũi tên →) | Số TK chính (Mẹ) đang **Hoạt động** |
| Camera hoạt động | Số camera online |
| Camera không hoạt động | Số camera offline, **màu đỏ cảnh báo** |

- **Danh sách camera** (+ link "Xem tất cả" → chức năng Danh sách camera):

| # | Cột | Mô tả |
|---|---|---|
| 1 | Tên camera / Mã thiết bị | Hyperlink |
| 2 | Nôi - Phòng | Mã nôi, vị trí nôi (phòng) |
| 3 | Thông tin mẹ | Avatar + Họ tên TK chính **có lượt gán đang hiệu lực**, Mã KH, phòng mẹ |
| 4 | Bé được gán | Tag họ tên bé |
| 5 | Tài khoản người thân | Avatar TK phụ (tối đa 5), tooltip danh sách họ tên |
| 6 | Trạng thái | Active "Hoạt động" (xanh lá) / Offline "Không hoạt động" (đỏ) / Bảo trì "Bảo trì" (cam) |
| 7 | Gán tài khoản (icon) | Mở màn gán camera |
| 8 | Phân trang | SRS: **mặc định 10**, chọn 10/20/50 (Figma: 20/trang) → Q-10 |

- Danh sách camera và tác vụ chỉ hiện chức năng người dùng được phân quyền.
- Figma: camera chưa gán thì các cột mẹ/bé/người thân để trống và icon Gán tài khoản đậm hơn; cột Tác vụ còn có icon "⋮".
