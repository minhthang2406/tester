# VT_XOA - Xóa vai trò

> Module: **Quản lý vai trò** · Tổng: **35** testcase · File Excel: `../21_xoa_vai_tro.xlsx` · Sinh từ `_source/21_xoa_vai_tro.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_vai_tro.docx mục 5; pdr/srs_vai_tro.md; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md; Figma node 438-34494 (Chi tiết vai trò/Xoá vai trò)

**Tóm tắt:** Super Admin xóa vai trò không còn gán cho tài khoản nào (kể cả TK Đã khóa); vai trò đang gán thì báo toast chặn kèm số tài khoản. Không xóa 3 vai trò mặc định. Xóa không khôi phục được.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Danh sách quyền dùng theo ma trận phân quyền v1: 6 nhóm (Quản lý TK nhân viên, Quản lý TK khách hàng, Quản lý vai trò, Quản lý camera, Gán camera, App Khách hàng), 22 quyền nhân viên + 7 quyền App KH. Figma đang hiển thị danh sách quyền khác (Q-09).
3. Quyền "Xem chi tiết vai trò" mà SRS nhắc tới được gộp trong quyền #11 "Xem danh sách vai trò" của ma trận (ma trận không có quyền riêng).
4. Khi người dùng không có quyền truy cập trực tiếp URL, hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị trang không có quyền); SRS chưa mô tả cụ thể.
5. Tài khoản đã bị xóa không được tính vào số tài khoản đang gán vai trò.
6. Sau khi xóa từ màn Chi tiết, hệ thống quay về màn Quản lý vai trò.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-12; Q-24

**Thống kê:** Cao 17 · Trung bình 9 · Thấp 9

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_VT_XOA_001 | Điều hướng | Kiểm tra mở popup Xóa vai trò từ danh sách | Cao |
| TC_VT_XOA_002 | Điều hướng | Kiểm tra mở popup Xóa vai trò từ màn Chi tiết vai trò | Cao |
| TC_VT_XOA_003 | Giao diện | Kiểm tra icon cảnh báo trên popup Xóa vai trò | Thấp |
| TC_VT_XOA_004 | Giao diện | Kiểm tra tiêu đề popup Xóa vai trò | Thấp |
| TC_VT_XOA_005 | Giao diện | Kiểm tra nội dung xác nhận trên popup Xóa vai trò | Trung bình |
| TC_VT_XOA_006 | Giao diện | Kiểm tra nút "Hủy" trên popup Xóa vai trò | Thấp |
| TC_VT_XOA_007 | Giao diện | Kiểm tra nút "Xóa vai trò" màu đỏ trên popup | Thấp |
| TC_VT_XOA_008 | Giao diện | Kiểm tra icon X đóng popup Xóa vai trò | Thấp |
| TC_VT_XOA_009 | Chức năng | Kiểm tra xóa vai trò không gán tài khoản thành công | Cao |
| TC_VT_XOA_010 | Chức năng | Kiểm tra toast xóa thành công tự đóng sau 3 giây | Thấp |
| TC_VT_XOA_011 | Chức năng | Kiểm tra click "Hủy" trên popup không xóa vai trò | Trung bình |
| TC_VT_XOA_012 | Chức năng | Kiểm tra click icon X trên popup không xóa vai trò | Trung bình |
| TC_VT_XOA_013 | Chức năng | Kiểm tra xóa vai trò từ màn Chi tiết vai trò | Cao |
| TC_VT_XOA_014 | Chức năng | Kiểm tra badge số lượng giảm sau khi xóa | Thấp |
| TC_VT_XOA_015 | Chức năng | Kiểm tra double click nút "Xóa vai trò" | Thấp |
| TC_VT_XOA_016 | Chức năng | Kiểm tra không cho xóa vai trò đang gán cho 1 tài khoản Hoạt động | Cao |
| TC_VT_XOA_017 | Chức năng | Kiểm tra không cho xóa vai trò đang gán cho nhiều tài khoản | Cao |
| TC_VT_XOA_018 | Chức năng | Kiểm tra không cho xóa vai trò chỉ gán cho tài khoản Đã khóa | Cao |
| TC_VT_XOA_019 | Chức năng | Kiểm tra số [N] tính cả tài khoản Hoạt động và Đã khóa | Trung bình |
| TC_VT_XOA_020 | Chức năng | Kiểm tra xóa được vai trò sau khi chuyển hết tài khoản sang vai trò khác | Cao |
| TC_VT_XOA_021 | Chức năng | Kiểm tra xóa vai trò chỉ còn gán cho tài khoản đã bị xóa | Trung bình |
| TC_VT_XOA_022 | Chức năng | Kiểm tra không có chức năng xóa vai trò mặc định "Super Admin" | Cao |
| TC_VT_XOA_023 | Chức năng | Kiểm tra không có chức năng xóa vai trò mặc định "Khách hàng (chính)" | Cao |
| TC_VT_XOA_024 | Chức năng | Kiểm tra không có chức năng xóa vai trò mặc định "Khách hàng (người thân)" | Cao |
| TC_VT_XOA_025 | Luồng nghiệp vụ | Kiểm tra vai trò đã xóa không còn trong dropdown Vai trò hệ thống của drawer Thêm tài khoản nhân viên | Cao |
| TC_VT_XOA_026 | Luồng nghiệp vụ | Kiểm tra vai trò đã xóa không còn trong bộ lọc Vai trò hệ thống ở Danh sách nhân viên | Trung bình |
| TC_VT_XOA_027 | Luồng nghiệp vụ | Kiểm tra tạo lại vai trò cùng tên sau khi xóa | Trung bình |
| TC_VT_XOA_028 | Ngoại lệ | Kiểm tra xác nhận xóa khi vai trò vừa được người khác gán tài khoản | Trung bình |
| TC_VT_XOA_029 | Ngoại lệ | Kiểm tra xóa vai trò đã bị người khác xóa trước đó | Thấp |
| TC_VT_XOA_030 | Ngoại lệ | Kiểm tra mất kết nối mạng khi xác nhận xóa | Trung bình |
| TC_VT_XOA_031 | Phân quyền | Kiểm tra vai trò có quyền Xóa vai trò thực hiện xóa được | Cao |
| TC_VT_XOA_032 | Phân quyền | Kiểm tra icon Xóa bị ẩn khi không có quyền Xóa vai trò | Cao |
| TC_VT_XOA_033 | Phân quyền | Kiểm tra IT vận hành không xóa được vai trò | Cao |
| TC_VT_XOA_034 | Phân quyền | Kiểm tra gọi trực tiếp API xóa vai trò khi không có quyền | Cao |
| TC_VT_XOA_035 | Phân quyền | Kiểm tra gọi trực tiếp API xóa vai trò mặc định | Cao |

## Chi tiết

### TC_VT_XOA_001 - Kiểm tra mở popup Xóa vai trò từ danh sách

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.2 bước 1-2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa vai trò"
- **Ghi chú:** SRS 5.1 ghi chọn "Xóa vai trò" trong menu tác vụ; SRS 1.2 và Figma dùng icon Xóa trực tiếp.

### TC_VT_XOA_002 - Kiểm tra mở popup Xóa vai trò từ màn Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01"
  4. Click "Xóa"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa vai trò"

### TC_VT_XOA_003 - Kiểm tra icon cảnh báo trên popup Xóa vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.4 #1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Popup hiển thị icon thùng rác màu đỏ

### TC_VT_XOA_004 - Kiểm tra tiêu đề popup Xóa vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Tiêu đề popup "Xóa vai trò"

### TC_VT_XOA_005 - Kiểm tra nội dung xác nhận trên popup Xóa vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.2 bước 2; 5.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Nội dung hiển thị: "Bạn có chắc chắn muốn xóa vai trò Vai trò Kiểm thử 01? Vai trò đã xóa sẽ không thể khôi phục."

### TC_VT_XOA_006 - Kiểm tra nút "Hủy" trên popup Xóa vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy"

### TC_VT_XOA_007 - Kiểm tra nút "Xóa vai trò" màu đỏ trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Xóa vai trò" màu đỏ

### TC_VT_XOA_008 - Kiểm tra icon X đóng popup Xóa vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị icon X ở góc trên phải popup

### TC_VT_XOA_009 - Kiểm tra xóa vai trò không gán tài khoản thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. Hiển thị toast "Xóa vai trò thành công." ở góc trên bên phải
  3. Màn Quản lý vai trò tải lại, không còn "Vai trò Kiểm thử 01"

### TC_VT_XOA_010 - Kiểm tra toast xóa thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
  5. Quan sát toast trong 5 giây
- **Kết quả mong muốn:**
  1. Toast tự đóng sau khoảng 3 giây

### TC_VT_XOA_011 - Kiểm tra click "Hủy" trên popup không xóa vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. "Vai trò Kiểm thử 01" vẫn còn trong danh sách

### TC_VT_XOA_012 - Kiểm tra click icon X trên popup không xóa vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click icon X
- **Kết quả mong muốn:**
  1. Popup đóng
  2. "Vai trò Kiểm thử 01" vẫn còn trong danh sách

### TC_VT_XOA_013 - Kiểm tra xóa vai trò từ màn Chi tiết vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01"
  4. Click "Xóa"
  5. Click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Xóa vai trò thành công."
  2. Chuyển về màn Quản lý vai trò, không còn "Vai trò Kiểm thử 01"
- **Ghi chú:** Giả định sau khi xóa từ Chi tiết thì quay về danh sách (SRS ghi "tải lại màn hình").

### TC_VT_XOA_014 - Kiểm tra badge số lượng giảm sau khi xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 6 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Ghi nhận badge số lượng
  4. Xóa 1 vai trò không gán tài khoản
- **Kết quả mong muốn:**
  1. Badge số lượng giảm 1 (còn 5)
- **Ghi chú:** Q-24.

### TC_VT_XOA_015 - Kiểm tra double click nút "Xóa vai trò"

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 5.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click nhanh 2 lần nút "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Vai trò bị xóa 1 lần
  2. Chỉ hiển thị 1 toast "Xóa vai trò thành công.", không có toast lỗi

### TC_VT_XOA_016 - Kiểm tra không cho xóa vai trò đang gán cho 1 tài khoản Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1; 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 16" gán cho 1 NV Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 16"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Không thể xóa vai trò Vai trò Kiểm thử 16 vì đang được gán cho 1 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Không hiển thị popup "Xóa vai trò"
  3. Vai trò vẫn còn trong danh sách

### TC_VT_XOA_017 - Kiểm tra không cho xóa vai trò đang gán cho nhiều tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1; 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 16" gán cho 3 NV Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 16"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Không thể xóa vai trò Vai trò Kiểm thử 16 vì đang được gán cho 3 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Không hiển thị popup "Xóa vai trò"
  3. Vai trò vẫn còn trong danh sách

### TC_VT_XOA_018 - Kiểm tra không cho xóa vai trò chỉ gán cho tài khoản Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1; 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 16" chỉ gán cho 1 NV trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 16"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Không thể xóa vai trò Vai trò Kiểm thử 16 vì đang được gán cho 1 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Không hiển thị popup "Xóa vai trò"
  3. Vai trò vẫn còn trong danh sách
- **Ghi chú:** SRS 5.1: tính cả tài khoản Đã khóa.

### TC_VT_XOA_019 - Kiểm tra số [N] tính cả tài khoản Hoạt động và Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.1; 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 16" gán cho 2 NV Hoạt động và 1 NV Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 16"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Không thể xóa vai trò Vai trò Kiểm thử 16 vì đang được gán cho 3 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Không hiển thị popup "Xóa vai trò"
  3. Vai trò vẫn còn trong danh sách

### TC_VT_XOA_020 - Kiểm tra xóa được vai trò sau khi chuyển hết tài khoản sang vai trò khác

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 16" gán cho 1 NV nv.test05@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Vào Tài khoản nhân viên, đổi vai trò của nv.test05 sang vai trò khác, Lưu
  3. Click menu Quản lý vai trò trên Sidebar
  4. Click icon Xóa trên dòng "Vai trò Kiểm thử 16"
  5. Click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa vai trò" ở bước 4
  2. Hiển thị toast "Xóa vai trò thành công."

### TC_VT_XOA_021 - Kiểm tra xóa vai trò chỉ còn gán cho tài khoản đã bị xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 17" chỉ gán cho 1 NV đã bị xóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 17"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa vai trò" (tài khoản đã xóa không tính vào [N])
- **Ghi chú:** Giả định: SRS chỉ nói tính cả TK Đã khóa, chưa nói TK đã bị xóa. Cần BA xác nhận.

### TC_VT_XOA_022 - Kiểm tra không có chức năng xóa vai trò mặc định "Super Admin"

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ dòng "Super Admin"
  4. Click tên "Super Admin", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Danh sách: icon/mục Xóa bị ẩn hoặc disable
  2. Chi tiết: không có nút "Xóa"

### TC_VT_XOA_023 - Kiểm tra không có chức năng xóa vai trò mặc định "Khách hàng (chính)"

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ dòng "Khách hàng (chính)"
  4. Click tên "Khách hàng (chính)", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Danh sách: icon/mục Xóa bị ẩn hoặc disable
  2. Chi tiết: không có nút "Xóa"

### TC_VT_XOA_024 - Kiểm tra không có chức năng xóa vai trò mặc định "Khách hàng (người thân)"

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ dòng "Khách hàng (người thân)"
  4. Click tên "Khách hàng (người thân)", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Danh sách: icon/mục Xóa bị ẩn hoặc disable
  2. Chi tiết: không có nút "Xóa"

### TC_VT_XOA_025 - Kiểm tra vai trò đã xóa không còn trong dropdown Vai trò hệ thống của drawer Thêm tài khoản nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
  5. Vào Tài khoản nhân viên, click "Thêm tài khoản", mở dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown không còn "Vai trò Kiểm thử 01"

### TC_VT_XOA_026 - Kiểm tra vai trò đã xóa không còn trong bộ lọc Vai trò hệ thống ở Danh sách nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
  5. Vào Tài khoản nhân viên, mở bộ lọc Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Bộ lọc không còn "Vai trò Kiểm thử 01"

### TC_VT_XOA_027 - Kiểm tra tạo lại vai trò cùng tên sau khi xóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.1; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
  5. Click nút "Thêm vai trò"
  6. Nhập Tên vai trò "Vai trò Kiểm thử 01", tích 1 quyền
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công." (không báo "Tên vai trò đã tồn tại.")

### TC_VT_XOA_028 - Kiểm tra xác nhận xóa khi vai trò vừa được người khác gán tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Có Super Admin thứ 2 sa.test02
- **Bước kiểm thử:**
  1. Trình duyệt A: sa.test01 click icon Xóa "Vai trò Kiểm thử 01", popup hiển thị
  2. Trình duyệt B: sa.test02 gán "Vai trò Kiểm thử 01" cho 1 NV
  3. Trình duyệt A: click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hệ thống không xóa, hiển thị toast "Không thể xóa vai trò Vai trò Kiểm thử 01 vì đang được gán cho 1 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Vai trò vẫn còn
- **Ghi chú:** Kiểm tra ràng buộc được kiểm tra lại phía server khi xác nhận.

### TC_VT_XOA_029 - Kiểm tra xóa vai trò đã bị người khác xóa trước đó

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Có Super Admin thứ 2 sa.test02
- **Bước kiểm thử:**
  1. Trình duyệt A: sa.test01 click icon Xóa "Vai trò Kiểm thử 01", popup hiển thị
  2. Trình duyệt B: sa.test02 xóa vai trò này
  3. Trình duyệt A: click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Vai trò không còn tồn tại."
  2. Danh sách tải lại, không còn vai trò
- **Ghi chú:** Giả định dùng câu thông báo của ngoại lệ Chỉnh sửa; SRS mục 5 chưa mô tả.

### TC_VT_XOA_030 - Kiểm tra mất kết nối mạng khi xác nhận xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Ngắt kết nối mạng
  5. Click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Vai trò không bị xóa (kiểm tra lại sau khi có mạng)

### TC_VT_XOA_031 - Kiểm tra vai trò có quyền Xóa vai trò thực hiện xóa được

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15
- **Tiền điều kiện:** NV nv.xoavt@momora.vn có vai trò được cấp "Xem danh sách vai trò" và "Xóa vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xoavt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa trên dòng "Vai trò Kiểm thử 01"
  4. Click "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Xóa vai trò thành công."

### TC_VT_XOA_032 - Kiểm tra icon Xóa bị ẩn khi không có quyền Xóa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Danh sách không có icon Xóa
  2. Chi tiết vai trò không có nút "Xóa"

### TC_VT_XOA_033 - Kiểm tra IT vận hành không xóa được vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15
- **Tiền điều kiện:** NV nv.it01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.it01@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Xóa ở bất kỳ vai trò nào
- **Ghi chú:** Chờ xác nhận Q-01.

### TC_VT_XOA_034 - Kiểm tra gọi trực tiếp API xóa vai trò khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Gửi request API xóa "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. API trả về lỗi 403
  2. Vai trò không bị xóa

### TC_VT_XOA_035 - Kiểm tra gọi trực tiếp API xóa vai trò mặc định

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Gửi request API xóa vai trò Super Admin
  3. Gửi request API xóa vai trò Khách hàng (chính)
- **Kết quả mong muốn:**
  1. Cả 2 request đều bị từ chối
  2. Vai trò mặc định vẫn còn
- **Ghi chú:** Kiểm tra bảo vệ phía server.
