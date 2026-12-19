# Web quản trị Momora - Yêu cầu chung, thuật ngữ, vai trò

> Nguồn: phần "Giới thiệu chung" và "Tổng quan chức năng" lặp lại trong cả 3 SRS (`docs/web_momora_dang_nhap_v1.2.docx`, `docs/web_momora_quan_ly_tk.docx`, `docs/web_momora_quan_ly_vai_tro.docx`). BA soạn: Nguyễn Vũ Thùy Linh. Chưa có người kiểm tra / phê duyệt ký.
> Nhãn: **[Nguồn]** có trong tài liệu · **[Phân tích]** suy ra · **[Giả định]** chưa xác nhận.

## 1. Vị trí của Web quản trị trong hệ thống [Nguồn]

- Web quản trị Momora do Khối CNTT (IT EDC) tự phát triển, phục vụ giám sát camera em bé tại trung tâm chăm sóc mẹ và bé sau sinh Momora.
- **MySpa (core) → Web quản trị:** hồ sơ mẹ-bé (thông tin KH, mã KH, thời hạn gói dịch vụ), thông tin người thân (nếu có từ CRM - MySpa).
- **Web quản trị → App khách hàng:** tài khoản đăng nhập, quyền xem camera (camera được gán, khung giờ, thời hạn).
- Người dùng nghiệp vụ: bộ phận chủ quản tại Momora (CSKH, IT vận hành).

## 2. Thuật ngữ [Nguồn]

| Thuật ngữ | Nghĩa |
|---|---|
| Web quản trị Momora | Website cho nhân viên quản lý tài khoản, vai trò, camera, cấu hình quyền xem camera |
| App Momora | App di động cho khách: xem camera, hồ sơ mẹ-bé, đặt mua sản phẩm/dịch vụ |
| MySpa | Web vận hành core: phòng, KH mẹ-bé, sản phẩm/dịch vụ, kho, báo cáo |
| KH | Khách hàng - mẹ của bé hoặc người thân dùng App |
| **TK chính** | Vai trò *Khách hàng (chính)* - tài khoản của mẹ, gắn 1 Mã gia đình |
| **TK phụ** | Vai trò *Khách hàng (người thân)* - bố, ông bà…; bắt buộc liên kết với TK chính |
| Mã gia đình | Mã nhận từ MySpa, nhóm TK chính, TK phụ và thông tin bé |
| NV | Nhân viên Momora dùng Web quản trị |
| Vai trò | Nhóm quyền gán cho tài khoản |
| Gán camera | Cấp quyền xem 1 hoặc nhiều camera cho TK chính, kèm khung giờ và thời hạn |
| Khung giờ xem | Khoảng giờ trong ngày được xem livestream; ngoài khung giờ camera ở trạng thái tạm ngưng trên App |
| Thời hạn hiệu lực | Từ Ngày bắt đầu đến Ngày kết thúc được quyền xem |
| RTSP | Giao thức lấy luồng hình ảnh từ camera |
| BPCQ | Bộ phận chủ quản chức năng |

## 3. Vai trò

| Vai trò | Ghi chú |
|---|---|
| Super Admin | Mặc định hệ thống. Luôn có toàn bộ quyền nhân viên; không sửa phân quyền, không xóa; được sửa mô tả. [Nguồn - SRS Vai trò 1.1] |
| CSKH | Trước v1.2 gọi là **Lễ tân**. [Nguồn - SRS Đăng nhập v1.2] |
| IT vận hành | Trước v1.2 gọi là **Nhân viên IT**. [Nguồn - SRS Đăng nhập v1.2] |
| Khách hàng (chính) | Mặc định. Luôn có toàn bộ quyền App KH; không xóa; được sửa mô tả. |
| Khách hàng (người thân) | Mặc định. Có một số quyền App KH; không xóa; được sửa mô tả (và danh sách quyền - xem mâu thuẫn Q-04 trong `cau_hoi_mo.md`). |
| Vai trò NV khác | Do Super Admin tạo. |
| (Chưa có vai trò) | Tài khoản NV tự tạo khi đăng nhập Google lần đầu. Vào Trang chủ không có menu. |

- **Ma trận phân quyền và Figma vẫn dùng tên cũ** "Lễ tân", "Nhân viên IT". [Nguồn] Khi viết test case, dùng tên mới **CSKH / IT vận hành**.

## 4. Yêu cầu chung [Nguồn]

### Môi trường
- Desktop, độ phân giải tối thiểu **1440px**.
- **Chỉ tài khoản nhân viên** (vai trò khác Khách hàng) đăng nhập được Web quản trị. Tài khoản khách hàng dùng App.

### Bố cục
- **Sidebar:** Trang chủ; Quản lý tài khoản (Tài khoản nhân viên, Tài khoản khách hàng); Quản lý vai trò; Quản lý camera; Đăng xuất.
- Sidebar 2 trạng thái: **mở rộng** (icon + tên) / **thu gọn** (chỉ icon, hover hiện tooltip tên menu).
- **Menu chỉ hiển thị khi vai trò có quyền Xem tương ứng. Nút thao tác (Thêm, Sửa, Xóa…) chỉ hiển thị khi vai trò có quyền thao tác tương ứng.**
- **Ô tìm kiếm:** không phân biệt hoa/thường và dấu tiếng Việt; không có kết quả → "Không tìm thấy kết quả."; kết quả chỉ gồm dữ liệu người dùng có quyền Xem.

### Định dạng dữ liệu
- Ngày `DD/MM/YYYY`. Thời gian `HH:mm - DD/MM/YYYY` (24h). Ô chọn giờ hiển thị `hh:mm`, lưu `HH:mm` (24h). Giờ server, **GMT+7**.
- **Số điện thoại:** 10 chữ số, bắt đầu bằng 0. Tự bỏ khoảng trắng trước khi kiểm tra và lưu.
- **Mọi trường văn bản được trim** đầu/cuối trước khi kiểm tra và lưu.
- **Kiểm tra trùng không phân biệt hoa/thường.**

### Danh sách và phân trang
- Mặc định **20 bản ghi/trang**; lựa chọn **10 / 20 / 50 / 100**.
- Sắp xếp mặc định theo **Thời gian tạo giảm dần** (mới nhất ở đầu).
- Không có dữ liệu thỏa lọc → "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
- [Phân tích] Có 2 câu cho trường hợp rỗng: "Không tìm thấy kết quả." (ô tìm kiếm) và "Không có dữ liệu thỏa mãn điều kiện tìm kiếm." (vùng danh sách khi lọc). Cần hỏi khi nào hiện câu nào → Q-15.

### Thông báo
- Toast thành công/thất bại ở **góc trên bên phải**, **tự đóng sau 3 giây**.
- Lỗi kiểm tra dữ liệu: **inline, chữ đỏ, ngay dưới trường**; **xóa lỗi khi người dùng sửa giá trị trường đó**.
- Lỗi kết nối/máy chủ: toast **"Đã có lỗi xảy ra. Vui lòng thử lại sau."**

### Audit log
- Tài khoản, Vai trò, Camera, Cấu hình gán camera lưu: Người tạo, Thời gian tạo, Người cập nhật, Thời gian cập nhật.
- Lịch sử thay đổi chi tiết phục vụ chức năng **Nhật ký truy cập (GĐ2)**.

### Đồng bộ dữ liệu
- Từ MySpa: Mã KH, Họ tên mẹ, SĐT, danh sách bé (Họ tên, Ngày sinh, Giới tính, Mã bé), thời hạn gói dịch vụ; thông tin người thân.
- **Web quản trị chỉ hiển thị, không sửa dữ liệu bé.**
- Icon/button theo Momora Design System.

## 5. Tài liệu tham khảo được SRS nhắc tới

| Tài liệu | Trạng thái |
|---|---|
| Ma trận phân quyền | Có: `docs/ma_tran_phan_quyen.xlsx` → `ma_tran_phan_quyen.md` |
| Thiết kế giao diện (Figma) | Có link → `figma.md` |
| Momora Design System (Figma) | Chưa có link |
| MASTER PLAN Web/App Momora | Chưa có |
