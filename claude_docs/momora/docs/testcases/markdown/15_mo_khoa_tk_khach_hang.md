# KH_MOKHOA - Mở khóa tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **32** testcase · File Excel: `../15_mo_khoa_tk_khach_hang.xlsx` · Sinh từ `_source/15_mo_khoa_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.6; docs/ma_tran_phan_quyen.xlsx quyền #9; pdr/srs_tai_khoan_khach_hang.md mục 6

**Tóm tắt:** Người dùng có quyền mở khóa tài khoản khách hàng đang Đã khóa (từ Danh sách hoặc màn Chi tiết) sau khi xác nhận popup; tài khoản đăng nhập lại được App, mở khóa TK chính thì toàn bộ TK phụ liên kết được mở khóa theo.

**Giả định:**

1. Domain email tổ chức Momora là momora.vn (theo dữ liệu mẫu Figma).
2. Bộ dữ liệu test (TK chính A, B, K; TK phụ P1, P2, Q) là dữ liệu giả như mô tả trong tiền điều kiện.
3. Các kiểm tra trên App Momora cần bản App test; nếu chưa có App thì kiểm tra trạng thái tài khoản/quyền qua API hoặc DB.
4. Cấu hình gán camera được giữ nguyên trong thời gian tài khoản bị khóa.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-06; Q-24

**Thống kê:** Cao 13 · Trung bình 13 · Thấp 6

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_MOKHOA_001 | Điều hướng | Kiểm tra mở popup Mở khóa tài khoản từ menu Tác vụ của TK chính Đã khóa | Cao |
| TC_KH_MOKHOA_002 | Điều hướng | Kiểm tra mở popup Mở khóa tài khoản từ icon Mở khóa trên dòng TK phụ | Cao |
| TC_KH_MOKHOA_003 | Điều hướng | Kiểm tra mở popup Mở khóa tài khoản từ màn Chi tiết | Cao |
| TC_KH_MOKHOA_004 | Giao diện | Kiểm tra menu Tác vụ của TK chính Đã khóa có mục Mở khóa tài khoản | Trung bình |
| TC_KH_MOKHOA_005 | Giao diện | Kiểm tra menu Tác vụ của TK chính Hoạt động không có mục Mở khóa tài khoản | Trung bình |
| TC_KH_MOKHOA_006 | Giao diện | Kiểm tra dòng TK phụ Hoạt động không có icon Mở khóa | Thấp |
| TC_KH_MOKHOA_007 | Giao diện | Kiểm tra nút Mở khóa tài khoản hiển thị ở màn Chi tiết TK chính Đã khóa | Trung bình |
| TC_KH_MOKHOA_008 | Giao diện | Kiểm tra tiêu đề popup Mở khóa tài khoản | Thấp |
| TC_KH_MOKHOA_009 | Giao diện | Kiểm tra nội dung popup khi mở khóa 1 TK phụ | Trung bình |
| TC_KH_MOKHOA_010 | Giao diện | Kiểm tra nội dung popup khi mở khóa 1 TK chính | Trung bình |
| TC_KH_MOKHOA_011 | Giao diện | Kiểm tra nút "Mở khóa tài khoản" trên popup | Thấp |
| TC_KH_MOKHOA_012 | Giao diện | Kiểm tra nút "Hủy" trên popup | Thấp |
| TC_KH_MOKHOA_013 | Chức năng | Kiểm tra click "Hủy" trên popup không mở khóa tài khoản | Trung bình |
| TC_KH_MOKHOA_014 | Chức năng | Kiểm tra mở khóa 1 TK phụ thành công | Cao |
| TC_KH_MOKHOA_015 | Chức năng | Kiểm tra mở khóa TK chính từ màn Chi tiết thành công | Cao |
| TC_KH_MOKHOA_016 | Luồng nghiệp vụ | Kiểm tra mở khóa TK chính thì toàn bộ TK phụ liên kết được mở khóa theo | Cao |
| TC_KH_MOKHOA_017 | Luồng nghiệp vụ | Kiểm tra mở khóa TK chính khi có TK phụ đã bị khóa riêng trước đó | Trung bình |
| TC_KH_MOKHOA_018 | Luồng nghiệp vụ | Kiểm tra mở khóa riêng 1 TK phụ khi TK chính vẫn đang khóa | Trung bình |
| TC_KH_MOKHOA_019 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng trên Trang chủ tăng khi mở khóa TK chính | Trung bình |
| TC_KH_MOKHOA_020 | Luồng nghiệp vụ | Kiểm tra TK chính sau khi mở khóa xuất hiện lại trong gợi ý Liên kết với tài khoản chính | Trung bình |
| TC_KH_MOKHOA_021 | Luồng nghiệp vụ | Kiểm tra TK chính và TK phụ đăng nhập lại được App sau khi mở khóa | Cao |
| TC_KH_MOKHOA_022 | Luồng nghiệp vụ | Kiểm tra quyền xem camera được khôi phục sau khi mở khóa | Trung bình |
| TC_KH_MOKHOA_023 | Luồng nghiệp vụ | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi mở khóa | Trung bình |
| TC_KH_MOKHOA_024 | Ngoại lệ | Kiểm tra mở khóa khi tài khoản đã được người khác mở khóa trước | Thấp |
| TC_KH_MOKHOA_025 | Ngoại lệ | Kiểm tra mở khóa khi mất kết nối mạng | Trung bình |
| TC_KH_MOKHOA_026 | Ngoại lệ | Kiểm tra double click nút xác nhận Mở khóa tài khoản | Thấp |
| TC_KH_MOKHOA_027 | Phân quyền | Kiểm tra hiển thị thao tác Mở khóa với vai trò có quyền | Cao |
| TC_KH_MOKHOA_028 | Phân quyền | Kiểm tra ẩn thao tác Mở khóa ở Danh sách với vai trò không có quyền | Cao |
| TC_KH_MOKHOA_029 | Phân quyền | Kiểm tra ẩn nút Mở khóa ở màn Chi tiết với vai trò không có quyền | Cao |
| TC_KH_MOKHOA_030 | Phân quyền | Kiểm tra vai trò CSKH mặc định mở khóa được TK khách hàng | Cao |
| TC_KH_MOKHOA_031 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định mở khóa được TK khách hàng | Cao |
| TC_KH_MOKHOA_032 | Bảo mật | Kiểm tra gọi trực tiếp API mở khóa TK khách hàng khi không có quyền | Cao |

## Chi tiết

### TC_KH_MOKHOA_001 - Kiểm tra mở popup Mở khóa tài khoản từ menu Tác vụ của TK chính Đã khóa

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.2 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Mở khóa tài khoản"

### TC_KH_MOKHOA_002 - Kiểm tra mở popup Mở khóa tài khoản từ icon Mở khóa trên dòng TK phụ

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.2 #1; SRS QLTK 2.1.4 bảng TK phụ #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Mở khóa tại dòng "Mai Văn Phụ Khóa"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Mở khóa tài khoản"

### TC_KH_MOKHOA_003 - Kiểm tra mở popup Mở khóa tài khoản từ màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.2 #1; SRS QLTK 2.2.4 Header #5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
  4. Click nút "Mở khóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Mở khóa tài khoản"

### TC_KH_MOKHOA_004 - Kiểm tra menu Tác vụ của TK chính Đã khóa có mục Mở khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu có mục "Mở khóa tài khoản"

### TC_KH_MOKHOA_005 - Kiểm tra menu Tác vụ của TK chính Hoạt động không có mục Mở khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu không có mục "Mở khóa tài khoản"

### TC_KH_MOKHOA_006 - Kiểm tra dòng TK phụ Hoạt động không có icon Mở khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.6.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
- **Kết quả mong muốn:**
  1. Dòng TK phụ Hoạt động chỉ có icon Khóa, không có icon Mở khóa

### TC_KH_MOKHOA_007 - Kiểm tra nút Mở khóa tài khoản hiển thị ở màn Chi tiết TK chính Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Header #5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Mở khóa tài khoản"
  2. Header không hiển thị nút "Khóa tài khoản"

### TC_KH_MOKHOA_008 - Kiểm tra tiêu đề popup Mở khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.6.4 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Mở khóa tài khoản"

### TC_KH_MOKHOA_009 - Kiểm tra nội dung popup khi mở khóa 1 TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Mở khóa tại dòng "Mai Văn Phụ Khóa"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn mở khóa tài khoản Mai Văn Phụ Khóa (0902000009)?"

### TC_KH_MOKHOA_010 - Kiểm tra nội dung popup khi mở khóa 1 TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn mở khóa tài khoản Lý Thị Đã Khóa (0901000009)? Tài khoản liên kết với tài khoản này cũng sẽ được mở khóa."

### TC_KH_MOKHOA_011 - Kiểm tra nút "Mở khóa tài khoản" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.6.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Mở khóa tài khoản"
- **Ghi chú:** Figma popup mở khóa (TK nhân viên) dùng nhãn "Mở khoá" / "Discard" - chờ xác nhận Q-24.

### TC_KH_MOKHOA_012 - Kiểm tra nút "Hủy" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.6.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Hủy"

### TC_KH_MOKHOA_013 - Kiểm tra click "Hủy" trên popup không mở khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6.2 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
  5. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK chính K vẫn "Đã khóa"

### TC_KH_MOKHOA_014 - Kiểm tra mở khóa 1 TK phụ thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Mở khóa tại dòng "Mai Văn Phụ Khóa"
  5. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, hiển thị toast thông báo thành công
  2. Dòng "Mai Văn Phụ Khóa" hiển thị "Hoạt động" (chấm xanh lá)
  3. Dòng hiển thị icon Khóa, không còn icon Xóa
- **Ghi chú:** SRS chưa quy định nội dung toast - cần BA xác nhận.

### TC_KH_MOKHOA_015 - Kiểm tra mở khóa TK chính từ màn Chi tiết thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.2 #2; SRS QLTK 2.2.4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
  4. Click nút "Mở khóa tài khoản"
  5. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Người dùng vẫn ở màn Chi tiết
  2. Trạng thái (toggle) hiển thị "Hoạt động"
  3. Header hiển thị nút "Khóa tài khoản", không còn nút "Xóa tài khoản"

### TC_KH_MOKHOA_016 - Kiểm tra mở khóa TK chính thì toàn bộ TK phụ liên kết được mở khóa theo

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
  5. Click nút "Mở khóa tài khoản" trên popup
  6. Click icon mở rộng (+) tại TK chính K
- **Kết quả mong muốn:**
  1. TK chính K "Hoạt động"
  2. TK phụ "Lý Văn Bố Khóa" "Hoạt động"
  3. TK phụ "Lý Thị Bà Khóa" "Hoạt động"

### TC_KH_MOKHOA_017 - Kiểm tra mở khóa TK chính khi có TK phụ đã bị khóa riêng trước đó

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); TK phụ "Nguyễn Văn Bố Test" bị khóa riêng trước, sau đó TK chính A bị khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính A
  5. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. TK chính A "Hoạt động"
  2. TK phụ "Nguyễn Văn Bố Test" "Hoạt động" (mở theo TK chính)
  3. TK phụ "Lê Thị Ngoại Test" "Hoạt động"
- **Ghi chú:** Chờ xác nhận Q-06: TK phụ bị khóa riêng có nên giữ trạng thái khóa không - viết theo SRS (mở theo).

### TC_KH_MOKHOA_018 - Kiểm tra mở khóa riêng 1 TK phụ khi TK chính vẫn đang khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính K
  4. Click icon Mở khóa tại dòng "Lý Văn Bố Khóa"
  5. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK phụ "Lý Văn Bố Khóa" chuyển "Hoạt động"
  2. TK chính K vẫn "Đã khóa"
- **Ghi chú:** SRS không chặn trường hợp này; TK phụ hoạt động khi TK chính bị khóa có hợp lý không - cần BA xác nhận (câu hỏi mới).

### TC_KH_MOKHOA_019 - Kiểm tra card Tài khoản khách hàng trên Trang chủ tăng khi mở khóa TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Đăng nhập 2.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); ghi lại số liệu card "Tài khoản khách hàng" trên Trang chủ = N
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính K
  5. Mở Trang chủ
- **Kết quả mong muốn:**
  1. Card "Tài khoản khách hàng" hiển thị N + 1

### TC_KH_MOKHOA_020 - Kiểm tra TK chính sau khi mở khóa xuất hiện lại trong gợi ý Liên kết với tài khoản chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính K
  5. Click nút "Thêm tài khoản người thân"
  6. Nhập "0901000009" vào trường Liên kết với tài khoản chính
- **Kết quả mong muốn:**
  1. Gợi ý hiển thị "Lý Thị Đã Khóa" - 0901000009

### TC_KH_MOKHOA_021 - Kiểm tra TK chính và TK phụ đăng nhập lại được App sau khi mở khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.6.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính K
  5. Đăng nhập App Momora bằng TK 0901000009
  6. Đăng nhập App Momora bằng TK phụ 0902000091
- **Kết quả mong muốn:**
  1. TK chính K đăng nhập App thành công
  2. TK phụ "Lý Văn Bố Khóa" đăng nhập App thành công
- **Ghi chú:** Cần App Momora.

### TC_KH_MOKHOA_022 - Kiểm tra quyền xem camera được khôi phục sau khi mở khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); TK chính K được gán camera "Cam 05 - Baby Room" còn hiệu lực trước khi bị khóa; có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính K
  5. Đăng nhập App bằng TK 0901000009, mở danh sách camera
- **Kết quả mong muốn:**
  1. Hiển thị "Cam 05 - Baby Room" theo khung giờ và thời hạn đã gán
- **Ghi chú:** Giả định cấu hình gán camera được giữ khi khóa/mở khóa - cần BA xác nhận.

### TC_KH_MOKHOA_023 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi mở khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Audit Log
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Mở khóa TK chính K (ghi lại thời điểm)
  5. Kiểm tra bản ghi qua DB/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm mở khóa theo giờ server GMT+7
- **Ghi chú:** Kiểm tra qua DB/API.

### TC_KH_MOKHOA_024 - Kiểm tra mở khóa khi tài khoản đã được người khác mở khóa trước

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở popup Mở khóa TK chính K
  4. Trình duyệt 2: mở khóa TK chính K
  5. Trình duyệt 1: click nút "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Không phát sinh lỗi hệ thống
  2. TK chính K ở trạng thái "Hoạt động" sau khi tải lại
- **Ghi chú:** Giả định thao tác lặp không gây lỗi.

### TC_KH_MOKHOA_025 - Kiểm tra mở khóa khi mất kết nối mạng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
  5. Ngắt kết nối mạng
  6. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Sau khi bật lại mạng và tải lại: TK chính K vẫn "Đã khóa"

### TC_KH_MOKHOA_026 - Kiểm tra double click nút xác nhận Mở khóa tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Mở khóa tài khoản"
  5. Double click nhanh nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Chỉ 1 thao tác được thực hiện, 1 toast hiển thị, không có lỗi

### TC_KH_MOKHOA_027 - Kiểm tra hiển thị thao tác Mở khóa với vai trò có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò được cấp quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính K
  4. Click icon mở rộng (+) tại TK chính K
- **Kết quả mong muốn:**
  1. Menu Tác vụ có "Mở khóa tài khoản"
  2. Dòng TK phụ Đã khóa có icon Mở khóa

### TC_KH_MOKHOA_028 - Kiểm tra ẩn thao tác Mở khóa ở Danh sách với vai trò không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH" (có quyền Xem, Chỉnh sửa). Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính K
  4. Click icon mở rộng (+) tại TK chính K
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có "Mở khóa tài khoản"
  2. Dòng TK phụ không có icon Mở khóa

### TC_KH_MOKHOA_029 - Kiểm tra ẩn nút Mở khóa ở màn Chi tiết với vai trò không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K
- **Kết quả mong muốn:**
  1. Header không có nút "Mở khóa tài khoản"

### TC_KH_MOKHOA_030 - Kiểm tra vai trò CSKH mặc định mở khóa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò CSKH mặc định. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google của CSKH (cskh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở khóa TK chính K qua menu Tác vụ
- **Kết quả mong muốn:**
  1. TK chính K chuyển "Hoạt động"
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.6.1 chỉ ghi tác nhân Super Admin.

### TC_KH_MOKHOA_031 - Kiểm tra vai trò IT vận hành mặc định mở khóa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò IT vận hành mặc định. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google của IT vận hành (itvh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở khóa TK chính K qua menu Tác vụ
- **Kết quả mong muốn:**
  1. TK chính K chuyển "Hoạt động"
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.6.1 chỉ ghi tác nhân Super Admin.

### TC_KH_MOKHOA_032 - Kiểm tra gọi trực tiếp API mở khóa TK khách hàng khi không có quyền

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH"; có công cụ gọi API. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản không có quyền, lấy token phiên
  2. Gửi request mở khóa TK chính K tới API
- **Kết quả mong muốn:**
  1. API trả lỗi không có quyền (HTTP 403)
  2. TK chính K vẫn "Đã khóa"
- **Ghi chú:** Cần endpoint API từ Dev.
