# NV_XOA - Xóa tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **28** testcase · File Excel: `../09_xoa_tk_nhan_vien.xlsx` · Sinh từ `_source/09_xoa_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.6; pdr/srs_tai_khoan_nhan_vien.md mục 6; docs/web_momora_dang_nhap_v1.2.docx mục 1.1; pdr/ma_tran_phan_quyen.md #5

**Tóm tắt:** Người có quyền Xóa TK nhân viên xóa tài khoản đang ở trạng thái Đã khóa qua popup xác nhận; tài khoản bị xóa khỏi hệ thống, email đó đăng nhập nhận thông báo "Tài khoản không tồn tại..." và không được tự tạo lại.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Có toast thông báo sau khi xóa thành công (SRS không ghi rõ).
6. Nội dung popup Xóa chờ BA sửa (Q-17); kết quả mong muốn chỉ kiểm tra có nội dung xác nhận xóa kèm email.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-12; Q-13; Q-17; Q-24

**Thống kê:** Cao 11 · Trung bình 9 · Thấp 8

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_XOA_001 | Giao diện | Kiểm tra icon Xóa hiển thị trên dòng tài khoản Đã khóa | Trung bình |
| TC_NV_XOA_002 | Giao diện | Kiểm tra icon Xóa không hiển thị trên dòng tài khoản Hoạt động | Cao |
| TC_NV_XOA_003 | Giao diện | Kiểm tra click icon Xóa mở popup xác nhận | Cao |
| TC_NV_XOA_004 | Giao diện | Kiểm tra tiêu đề popup Xóa tài khoản | Thấp |
| TC_NV_XOA_005 | Giao diện | Kiểm tra nội dung xác nhận của popup Xóa tài khoản | Trung bình |
| TC_NV_XOA_006 | Giao diện | Kiểm tra hiển thị nút "Xóa tài khoản" trên popup | Thấp |
| TC_NV_XOA_007 | Giao diện | Kiểm tra hiển thị nút "Hủy" trên popup | Thấp |
| TC_NV_XOA_008 | Chức năng | Kiểm tra xóa tài khoản thành công | Cao |
| TC_NV_XOA_009 | Chức năng | Kiểm tra thông báo sau khi xóa thành công | Thấp |
| TC_NV_XOA_010 | Chức năng | Kiểm tra tìm kiếm tài khoản đã xóa không có kết quả | Trung bình |
| TC_NV_XOA_011 | Chức năng | Kiểm tra click "Hủy" không xóa tài khoản | Cao |
| TC_NV_XOA_012 | Chức năng | Kiểm tra click icon X không xóa tài khoản | Trung bình |
| TC_NV_XOA_013 | Chức năng | Kiểm tra badge tổng số tài khoản giảm sau khi xóa | Thấp |
| TC_NV_XOA_014 | Chức năng | Kiểm tra double click nút "Xóa tài khoản" | Thấp |
| TC_NV_XOA_015 | Chức năng | Kiểm tra nút "Xóa" trên thanh thao tác nhanh khi chọn hàng loạt tài khoản Hoạt động | Trung bình |
| TC_NV_XOA_016 | Luồng nghiệp vụ | Kiểm tra email của tài khoản đã xóa đăng nhập Web bị chặn | Cao |
| TC_NV_XOA_017 | Luồng nghiệp vụ | Kiểm tra hệ thống không tự tạo lại tài khoản cho email đã xóa | Cao |
| TC_NV_XOA_018 | Luồng nghiệp vụ | Kiểm tra xóa được vai trò sau khi xóa tài khoản duy nhất đang dùng vai trò đó | Trung bình |
| TC_NV_XOA_019 | Luồng nghiệp vụ | Kiểm tra số tài khoản của vai trò giảm trên màn Quản lý vai trò | Thấp |
| TC_NV_XOA_020 | Luồng nghiệp vụ | Kiểm tra thêm lại tài khoản với email đã bị xóa | Trung bình |
| TC_NV_XOA_021 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận xóa | Trung bình |
| TC_NV_XOA_022 | Ngoại lệ | Kiểm tra 2 người cùng xóa một tài khoản | Thấp |
| TC_NV_XOA_023 | Ngoại lệ | Kiểm tra xác nhận xóa khi tài khoản vừa được người khác mở khóa | Trung bình |
| TC_NV_XOA_024 | Phân quyền | Kiểm tra vai trò có quyền Xóa xóa được tài khoản | Cao |
| TC_NV_XOA_025 | Phân quyền | Kiểm tra vai trò không có quyền Xóa không thấy icon Xóa | Cao |
| TC_NV_XOA_026 | Phân quyền | Kiểm tra gọi trực tiếp API xóa tài khoản khi không có quyền | Cao |
| TC_NV_XOA_027 | Phân quyền | Kiểm tra gọi trực tiếp API xóa tài khoản đang Hoạt động | Cao |
| TC_NV_XOA_028 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định xóa được tài khoản nhân viên | Cao |

## Chi tiết

### TC_NV_XOA_001 - Kiểm tra icon Xóa hiển thị trên dòng tài khoản Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.6.1 Điều kiện đặc biệt; Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.khoa01 hiển thị icon Xóa (thùng rác, màu đỏ)

### TC_NV_XOA_002 - Kiểm tra icon Xóa không hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.6.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.hoatdong01 không hiển thị icon Xóa
- **Ghi chú:** Chờ xác nhận Q-24: Figma hiển thị icon Xóa mờ (disable) thay vì ẩn

### TC_NV_XOA_003 - Kiểm tra click icon Xóa mở popup xác nhận

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.6.2 bước 1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Xóa tài khoản", nền phía sau bị làm mờ

### TC_NV_XOA_004 - Kiểm tra tiêu đề popup Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.6.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Xóa tài khoản"

### TC_NV_XOA_005 - Kiểm tra nội dung xác nhận của popup Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.6.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Popup hiển thị nội dung xác nhận xóa tài khoản kèm email "nv.khoa01@momora.vn"
- **Ghi chú:** Chờ xác nhận Q-17: SRS ghi nội dung popup Xóa giống hệt popup Khóa ("Bạn có chắc chắn muốn khóa tài khoản [Email đăng nhập]? ...") - nghi chép nhầm

### TC_NV_XOA_006 - Kiểm tra hiển thị nút "Xóa tài khoản" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.6.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Xóa tài khoản"

### TC_NV_XOA_007 - Kiểm tra hiển thị nút "Hủy" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.6.4 #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy"

### TC_NV_XOA_008 - Kiểm tra xóa tài khoản thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.6.1 Điều kiện đầu ra; SRS QLTK 1.6.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 không còn hiển thị trong Danh sách nhân viên

### TC_NV_XOA_009 - Kiểm tra thông báo sau khi xóa thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo xóa thành công ở góc trên bên phải, tự đóng sau 3 giây
- **Ghi chú:** SRS không mô tả toast sau khi xóa; giả định có toast thành công theo quy tắc chung

### TC_NV_XOA_010 - Kiểm tra tìm kiếm tài khoản đã xóa không có kết quả

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.6.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
  5. Nhập "nv.khoa01@momora.vn" vào ô Tìm kiếm
  6. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hiển thị "Không tìm thấy kết quả."

### TC_NV_XOA_011 - Kiểm tra click "Hủy" không xóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.6.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 vẫn hiển thị trong danh sách với trạng thái "Đã khóa"

### TC_NV_XOA_012 - Kiểm tra click icon X không xóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.6.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click icon X trên popup (nếu có)
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 vẫn còn trong danh sách

### TC_NV_XOA_013 - Kiểm tra badge tổng số tài khoản giảm sau khi xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Ghi nhận giá trị badge số lượng
  4. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  5. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Giá trị badge giảm 1

### TC_NV_XOA_014 - Kiểm tra double click nút "Xóa tài khoản"

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Double click nhanh nút "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Tài khoản bị xóa 1 lần, không hiển thị lỗi cho lần click thứ 2

### TC_NV_XOA_015 - Kiểm tra nút "Xóa" trên thanh thao tác nhanh khi chọn hàng loạt tài khoản Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; 1.6.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 2 TK Hoạt động nv.bulk07, nv.bulk08
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 2 dòng nv.bulk07, nv.bulk08
  4. Click nút "Xóa" trên thanh thao tác nhanh
- **Kết quả mong muốn:**
  1. Hệ thống không xóa tài khoản Hoạt động (chỉ xóa được TK Đã khóa)
  2. Hiển thị thông báo hoặc nút "Xóa" bị disable
- **Ghi chú:** Chờ xác nhận Q-13: thao tác nhanh có "Xóa" nhưng chỉ chọn được TK Hoạt động

### TC_NV_XOA_016 - Kiểm tra email của tài khoản đã xóa đăng nhập Web bị chặn

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2, 1.1.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
  5. Mở trình duyệt khác, click "Đăng nhập với Google" và chọn tài khoản nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Không chuyển màn hình
  2. Hiển thị lỗi inline dưới nút đăng nhập: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."

### TC_NV_XOA_017 - Kiểm tra hệ thống không tự tạo lại tài khoản cho email đã xóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 Quy tắc bổ sung
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
  5. nv.khoa01@momora.vn thử đăng nhập Google ở trình duyệt khác
  6. sa.test01 tải lại Danh sách nhân viên và tìm "nv.khoa01"
- **Kết quả mong muốn:**
  1. Không có tài khoản nv.khoa01 nào được tạo lại
  2. Hiển thị "Không tìm thấy kết quả."

### TC_NV_XOA_018 - Kiểm tra xóa được vai trò sau khi xóa tài khoản duy nhất đang dùng vai trò đó

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 5.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH). Vai trò "Vai trò Test Xóa NV" chỉ được gán cho nv.khoa01
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
  5. Click menu Quản lý vai trò
  6. Click Xóa vai trò "Vai trò Test Xóa NV"
  7. Click "Xóa vai trò" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận xóa vai trò (không còn báo đang gán cho tài khoản)
  2. Xóa vai trò thành công

### TC_NV_XOA_019 - Kiểm tra số tài khoản của vai trò giảm trên màn Quản lý vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Vai trò 1.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
  5. Click menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Cột Tài khoản của vai trò CSKH giảm 1, không còn avatar của nv.khoa01

### TC_NV_XOA_020 - Kiểm tra thêm lại tài khoản với email đã bị xóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2; SRS ĐN 1.1.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. TK nv.daxoa02@momora.vn đã bị xóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click "Thêm tài khoản"
  4. Nhập Họ và tên, Email = "nv.daxoa02@momora.vn", SĐT, Vai trò hợp lệ
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống xử lý theo quy tắc được BA xác nhận (theo SRS QLTK: email không còn tồn tại nên tạo được)
- **Ghi chú:** Câu hỏi mới: email đã xóa không được tự tạo lại khi đăng nhập, nhưng Super Admin có được tạo lại thủ công không

### TC_NV_XOA_021 - Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Ngắt kết nối mạng
  5. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. TK nv.khoa01 vẫn còn trong danh sách

### TC_NV_XOA_022 - Kiểm tra 2 người cùng xóa một tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.6.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH). sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. sa.test01 và sa.test02@momora.vn cùng mở popup Xóa TK nv.khoa01
  2. sa.test02@momora.vn click "Xóa tài khoản"
  3. sa.test01 click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Lần xóa của sa.test01 không gây lỗi hệ thống
  2. Hiển thị thông báo tài khoản không còn tồn tại (hoặc tải lại danh sách)
  3. TK chỉ bị xóa 1 lần
- **Ghi chú:** Câu hỏi mới: SRS TK nhân viên chưa có thông báo cho trường hợp này

### TC_NV_XOA_023 - Kiểm tra xác nhận xóa khi tài khoản vừa được người khác mở khóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.6.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH). sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. sa.test02@momora.vn mở khóa TK nv.khoa01
  5. sa.test01 click "Xóa tài khoản" trên popup đang mở
- **Kết quả mong muốn:**
  1. Hệ thống không xóa tài khoản đang Hoạt động
  2. Hiển thị thông báo lỗi và tải lại danh sách; TK nv.khoa01 ở trạng thái Hoạt động
- **Ghi chú:** Kiểm tra ràng buộc "chỉ xóa TK Đã khóa" ở phía máy chủ

### TC_NV_XOA_024 - Kiểm tra vai trò có quyền Xóa xóa được tài khoản

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #5
- **Tiền điều kiện:** TK nv.pq06@momora.vn gán vai trò có quyền Xem và Xóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq06@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK nv.khoa01 bị xóa khỏi danh sách

### TC_NV_XOA_025 - Kiểm tra vai trò không có quyền Xóa không thấy icon Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #5
- **Tiền điều kiện:** TK nv.pq01@momora.vn có quyền Xem nhưng không có quyền Xóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Xóa trên dòng TK Đã khóa

### TC_NV_XOA_026 - Kiểm tra gọi trực tiếp API xóa tài khoản khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #5
- **Tiền điều kiện:** TK nv.pq01@momora.vn không có quyền Xóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Gửi trực tiếp request API xóa TK nv.khoa01@momora.vn (token của nv.pq01)
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403)
  2. Tài khoản không bị xóa
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_XOA_027 - Kiểm tra gọi trực tiếp API xóa tài khoản đang Hoạt động

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.6.1 Điều kiện đặc biệt; Ma trận #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Gửi trực tiếp request API xóa TK nv.hoatdong01@momora.vn (token của Super Admin)
- **Kết quả mong muốn:**
  1. API trả về lỗi, tài khoản Hoạt động không bị xóa
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_XOA_028 - Kiểm tra vai trò IT vận hành mặc định xóa được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #5
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK bị xóa khỏi danh sách
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK 1.6 chỉ ghi tác nhân Super Admin
