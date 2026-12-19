# KH_XOA - Xóa tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **40** testcase · File Excel: `../16_xoa_tk_khach_hang.xlsx` · Sinh từ `_source/16_xoa_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.7; docs/ma_tran_phan_quyen.xlsx quyền #10; pdr/srs_tai_khoan_khach_hang.md mục 7

**Tóm tắt:** Người dùng có quyền xóa tài khoản khách hàng đang Đã khóa (từ Danh sách hoặc màn Chi tiết) sau khi xác nhận popup; tài khoản bị xóa vĩnh viễn, xóa TK chính thì toàn bộ TK phụ liên kết bị xóa theo.

**Giả định:**

1. Domain email tổ chức Momora là momora.vn (theo dữ liệu mẫu Figma).
2. Bộ dữ liệu test (TK chính A, B, K; TK phụ P1, P2, Q) là dữ liệu giả như mô tả trong tiền điều kiện.
3. Các kiểm tra trên App Momora cần bản App test; nếu chưa có App thì kiểm tra trạng thái tài khoản/quyền qua API hoặc DB.
4. Xóa từ màn Chi tiết thì quay về Danh sách khách hàng.
5. SĐT của TK đã xóa được dùng lại.
6. Xóa TK chính thu hồi lượt gán camera của TK đó.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-02; Q-06; Q-15

**Thống kê:** Cao 20 · Trung bình 13 · Thấp 7

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_XOA_001 | Điều hướng | Kiểm tra mở popup Xóa tài khoản từ menu Tác vụ của TK chính Đã khóa | Cao |
| TC_KH_XOA_002 | Điều hướng | Kiểm tra mở popup Xóa tài khoản từ icon Xóa trên dòng TK phụ Đã khóa | Cao |
| TC_KH_XOA_003 | Điều hướng | Kiểm tra mở popup Xóa tài khoản từ màn Chi tiết | Cao |
| TC_KH_XOA_004 | Giao diện | Kiểm tra menu Tác vụ của TK chính Đã khóa có mục Xóa tài khoản | Trung bình |
| TC_KH_XOA_005 | Giao diện | Kiểm tra menu Tác vụ của TK chính Hoạt động không có mục Xóa tài khoản | Cao |
| TC_KH_XOA_006 | Giao diện | Kiểm tra dòng TK phụ Hoạt động không có icon Xóa | Cao |
| TC_KH_XOA_007 | Giao diện | Kiểm tra dòng TK phụ Đã khóa có icon Xóa | Thấp |
| TC_KH_XOA_008 | Giao diện | Kiểm tra màn Chi tiết TK chính Hoạt động không có nút Xóa tài khoản | Cao |
| TC_KH_XOA_009 | Giao diện | Kiểm tra tiêu đề popup Xóa tài khoản | Thấp |
| TC_KH_XOA_010 | Giao diện | Kiểm tra nội dung popup khi xóa 1 TK phụ | Trung bình |
| TC_KH_XOA_011 | Giao diện | Kiểm tra nội dung popup khi xóa 1 TK chính | Trung bình |
| TC_KH_XOA_012 | Giao diện | Kiểm tra nút "Xóa tài khoản" trên popup | Thấp |
| TC_KH_XOA_013 | Giao diện | Kiểm tra nút "Hủy" trên popup | Thấp |
| TC_KH_XOA_014 | Chức năng | Kiểm tra click "Hủy" trên popup không xóa tài khoản | Trung bình |
| TC_KH_XOA_015 | Chức năng | Kiểm tra xóa 1 TK phụ thành công | Cao |
| TC_KH_XOA_016 | Chức năng | Kiểm tra xóa TK chính từ menu Tác vụ thành công | Cao |
| TC_KH_XOA_017 | Chức năng | Kiểm tra xóa TK chính từ màn Chi tiết thành công | Cao |
| TC_KH_XOA_018 | Chức năng | Kiểm tra tìm kiếm tài khoản đã xóa | Trung bình |
| TC_KH_XOA_019 | Chức năng | Kiểm tra không có chức năng khôi phục tài khoản đã xóa | Thấp |
| TC_KH_XOA_020 | Luồng nghiệp vụ | Kiểm tra xóa TK chính thì toàn bộ TK phụ liên kết bị xóa theo | Cao |
| TC_KH_XOA_021 | Luồng nghiệp vụ | Kiểm tra trạng thái TK phụ liên kết nhiều TK chính khi xóa 1 TK chính | Cao |
| TC_KH_XOA_022 | Luồng nghiệp vụ | Kiểm tra xóa TK phụ giải phóng chỗ để TK chính thêm TK phụ mới | Trung bình |
| TC_KH_XOA_023 | Luồng nghiệp vụ | Kiểm tra khối Tài khoản liên kết ở Chi tiết TK chính cập nhật sau khi xóa TK phụ | Trung bình |
| TC_KH_XOA_024 | Luồng nghiệp vụ | Kiểm tra dùng lại SĐT của TK phụ đã xóa để thêm TK người thân mới | Trung bình |
| TC_KH_XOA_025 | Luồng nghiệp vụ | Kiểm tra Mã gia đình của TK chính đã xóa nhận được TK chính mới từ MySpa | Trung bình |
| TC_KH_XOA_026 | Luồng nghiệp vụ | Kiểm tra camera đã gán cho TK chính bị thu hồi sau khi xóa TK chính | Cao |
| TC_KH_XOA_027 | Luồng nghiệp vụ | Kiểm tra TK đã xóa không đăng nhập được App Momora | Cao |
| TC_KH_XOA_028 | Ngoại lệ | Kiểm tra truy cập URL màn Chi tiết của tài khoản đã xóa | Trung bình |
| TC_KH_XOA_029 | Ngoại lệ | Kiểm tra nhấn Back trình duyệt sau khi xóa TK chính từ màn Chi tiết | Thấp |
| TC_KH_XOA_030 | Ngoại lệ | Kiểm tra xóa khi tài khoản đã bị người khác xóa trước | Trung bình |
| TC_KH_XOA_031 | Ngoại lệ | Kiểm tra xóa khi tài khoản vừa được người khác mở khóa | Trung bình |
| TC_KH_XOA_032 | Ngoại lệ | Kiểm tra xóa khi mất kết nối mạng | Trung bình |
| TC_KH_XOA_033 | Ngoại lệ | Kiểm tra double click nút xác nhận Xóa tài khoản | Thấp |
| TC_KH_XOA_034 | Phân quyền | Kiểm tra hiển thị thao tác Xóa với vai trò có quyền Xóa | Cao |
| TC_KH_XOA_035 | Phân quyền | Kiểm tra ẩn thao tác Xóa ở Danh sách với vai trò không có quyền Xóa | Cao |
| TC_KH_XOA_036 | Phân quyền | Kiểm tra ẩn nút Xóa ở màn Chi tiết với vai trò không có quyền Xóa | Cao |
| TC_KH_XOA_037 | Phân quyền | Kiểm tra vai trò CSKH mặc định không có thao tác Xóa TK khách hàng | Cao |
| TC_KH_XOA_038 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định xóa được TK khách hàng | Cao |
| TC_KH_XOA_039 | Bảo mật | Kiểm tra gọi trực tiếp API xóa TK khách hàng khi không có quyền | Cao |
| TC_KH_XOA_040 | Bảo mật | Kiểm tra gọi trực tiếp API xóa TK khách hàng đang Hoạt động | Cao |

## Chi tiết

### TC_KH_XOA_001 - Kiểm tra mở popup Xóa tài khoản từ menu Tác vụ của TK chính Đã khóa

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa tài khoản"

### TC_KH_XOA_002 - Kiểm tra mở popup Xóa tài khoản từ icon Xóa trên dòng TK phụ Đã khóa

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #1; SRS QLTK 2.1.4 bảng TK phụ #9
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Xóa tại dòng "Mai Văn Phụ Khóa"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa tài khoản"

### TC_KH_XOA_003 - Kiểm tra mở popup Xóa tài khoản từ màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #1; SRS QLTK 2.2.4 Header #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
  4. Click nút "Xóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa tài khoản"

### TC_KH_XOA_004 - Kiểm tra menu Tác vụ của TK chính Đã khóa có mục Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu có mục "Xóa tài khoản"

### TC_KH_XOA_005 - Kiểm tra menu Tác vụ của TK chính Hoạt động không có mục Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu không có mục "Xóa tài khoản"

### TC_KH_XOA_006 - Kiểm tra dòng TK phụ Hoạt động không có icon Xóa

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đặc biệt; SRS QLTK 2.1.4 bảng TK phụ #9
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
- **Kết quả mong muốn:**
  1. Dòng TK phụ Hoạt động không có icon Xóa

### TC_KH_XOA_007 - Kiểm tra dòng TK phụ Đã khóa có icon Xóa

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #9
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Mai Văn Phụ Khóa" có icon Xóa

### TC_KH_XOA_008 - Kiểm tra màn Chi tiết TK chính Hoạt động không có nút Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Header #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A để mở màn Chi tiết tài khoản
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Xóa tài khoản"

### TC_KH_XOA_009 - Kiểm tra tiêu đề popup Xóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.7.4 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Xóa tài khoản"

### TC_KH_XOA_010 - Kiểm tra nội dung popup khi xóa 1 TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.7.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Xóa tại dòng "Mai Văn Phụ Khóa"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn xóa tài khoản Mai Văn Phụ Khóa (0902000009)? Tài khoản đã xóa sẽ không thể khôi phục."

### TC_KH_XOA_011 - Kiểm tra nội dung popup khi xóa 1 TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.7.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn xóa tài khoản Lý Thị Đã Khóa (0901000009)? Tài khoản liên kết với tài khoản này cũng sẽ bị xóa. Tài khoản đã xóa sẽ không thể khôi phục."

### TC_KH_XOA_012 - Kiểm tra nút "Xóa tài khoản" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.7.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Xóa tài khoản"

### TC_KH_XOA_013 - Kiểm tra nút "Hủy" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.7.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Hủy"

### TC_KH_XOA_014 - Kiểm tra click "Hủy" trên popup không xóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.7.2 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
  5. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK chính K và 2 TK phụ vẫn hiển thị trong danh sách

### TC_KH_XOA_015 - Kiểm tra xóa 1 TK phụ thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Click icon Xóa tại dòng "Mai Văn Phụ Khóa"
  5. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, hiển thị toast thông báo xóa thành công
  2. Danh sách cập nhật, không còn dòng "Mai Văn Phụ Khóa" dưới TK chính B
  3. TK chính B không còn icon mở rộng (+) (không còn TK phụ)
- **Ghi chú:** SRS chưa quy định nội dung toast - cần BA xác nhận.

### TC_KH_XOA_016 - Kiểm tra xóa TK chính từ menu Tác vụ thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
  5. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, hiển thị toast thông báo xóa thành công
  2. Danh sách cập nhật, không còn dòng TK chính "Lý Thị Đã Khóa"

### TC_KH_XOA_017 - Kiểm tra xóa TK chính từ màn Chi tiết thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
  4. Click nút "Xóa tài khoản"
  5. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Danh sách khách hàng
  2. Danh sách không còn TK chính "Lý Thị Đã Khóa"
- **Ghi chú:** SRS chưa mô tả màn hình sau khi xóa từ màn Chi tiết - giả định quay về Danh sách khách hàng (câu hỏi mới).

### TC_KH_XOA_018 - Kiểm tra tìm kiếm tài khoản đã xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Danh sách
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã xóa TK chính K
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "0901000009" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
- **Ghi chú:** Chờ xác nhận Q-15 về câu thông báo rỗng.

### TC_KH_XOA_019 - Kiểm tra không có chức năng khôi phục tài khoản đã xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.7.4 #2 (không thể khôi phục)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã xóa TK chính K
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở dropdown Trạng thái
  4. Kiểm tra các giá trị lọc
- **Kết quả mong muốn:**
  1. Dropdown chỉ có: Tất cả, Hoạt động, Đã khóa (không có trạng thái Đã xóa)
  2. Không có thao tác nào khôi phục TK chính K

### TC_KH_XOA_020 - Kiểm tra xóa TK chính thì toàn bộ TK phụ liên kết bị xóa theo

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Xóa TK chính K
  5. Tìm kiếm "0902000091" và "0902000092"
- **Kết quả mong muốn:**
  1. Không tìm thấy TK phụ "Lý Văn Bố Khóa"
  2. Không tìm thấy TK phụ "Lý Thị Bà Khóa"
- **Ghi chú:** Chờ xác nhận Q-02: ma trận ghi chỉ cho xóa TK chính khi không còn người thân liên kết; đang viết theo SRS (xóa theo).

### TC_KH_XOA_021 - Kiểm tra trạng thái TK phụ liên kết nhiều TK chính khi xóa 1 TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. TK chính K Đã khóa, liên kết TK phụ "Trịnh Thị Hai Mẹ" (Đã khóa) - TK phụ này còn liên kết TK chính B (Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Xóa TK chính K
  5. Mở rộng TK chính B
- **Kết quả mong muốn:**
  1. TK phụ "Trịnh Thị Hai Mẹ" bị xóa, không còn hiển thị dưới TK chính B
- **Ghi chú:** Chờ xác nhận Q-06: TK phụ còn liên kết TK chính B - viết theo SRS (xóa theo); BA có thể chốt chỉ gỡ liên kết với K.

### TC_KH_XOA_022 - Kiểm tra xóa TK phụ giải phóng chỗ để TK chính thêm TK phụ mới

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 (tối đa 5)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính có 5 TK phụ, trong đó 1 TK phụ Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Xóa TK phụ Đã khóa của TK chính trên
  4. Mở drawer Chỉnh sửa TK chính
- **Kết quả mong muốn:**
  1. Khối liên kết còn 4 TK phụ
  2. Ô tìm kiếm TK người thân ở trạng thái enable

### TC_KH_XOA_023 - Kiểm tra khối Tài khoản liên kết ở Chi tiết TK chính cập nhật sau khi xóa TK phụ

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
  4. Xóa TK phụ "Mai Văn Phụ Khóa"
  5. Click Họ và tên TK chính B
- **Kết quả mong muốn:**
  1. Khối Tài khoản liên kết hiển thị "Chưa có tài khoản liên kết."

### TC_KH_XOA_024 - Kiểm tra dùng lại SĐT của TK phụ đã xóa để thêm TK người thân mới

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã xóa TK phụ "Mai Văn Phụ Khóa" (0902000009); tồn tại TK chính A Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Mai Văn Mới", SĐT "0902000009", liên kết TK chính A, chọn Mối quan hệ "Bố"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm tài khoản thành công."
  2. Không hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác."
- **Ghi chú:** SRS chưa nói SĐT của TK đã xóa có được dùng lại không - giả định được dùng lại (câu hỏi mới).

### TC_KH_XOA_025 - Kiểm tra Mã gia đình của TK chính đã xóa nhận được TK chính mới từ MySpa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 (mỗi Mã gia đình 1 TK chính, không tính TK đã xóa)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã xóa TK chính K (FAM-TEST-09); MySpa có hồ sơ mẹ mới cho cùng Mã gia đình FAM-TEST-09
- **Bước kiểm thử:**
  1. Thực hiện đồng bộ dữ liệu từ MySpa
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Tìm kiếm "FAM-TEST-09"
- **Kết quả mong muốn:**
  1. Hiển thị 1 TK chính mới thuộc Mã gia đình FAM-TEST-09, trạng thái Hoạt động
- **Ghi chú:** Cần môi trường có đồng bộ MySpa.

### TC_KH_XOA_026 - Kiểm tra camera đã gán cho TK chính bị thu hồi sau khi xóa TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS Đăng nhập 2.4 #3 (TK chính có lượt gán đang hiệu lực)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. TK chính K Đã khóa và đang được gán camera "Cam 05 - Baby Room" (còn hiệu lực)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Xóa TK chính K
  5. Mở Trang chủ, tìm dòng camera "Cam 05 - Baby Room"
- **Kết quả mong muốn:**
  1. Cột Thông tin mẹ của "Cam 05 - Baby Room" không còn hiển thị "Lý Thị Đã Khóa"
  2. Cột Tài khoản người thân không còn avatar TK phụ của K
- **Ghi chú:** Giả định xóa TK chính thu hồi lượt gán camera - cần BA xác nhận.

### TC_KH_XOA_027 - Kiểm tra TK đã xóa không đăng nhập được App Momora

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã xóa TK chính K; có App Momora
- **Bước kiểm thử:**
  1. Mở App Momora
  2. Đăng nhập bằng TK 0901000009
- **Kết quả mong muốn:**
  1. App không cho đăng nhập
- **Ghi chú:** Cần App Momora.

### TC_KH_XOA_028 - Kiểm tra truy cập URL màn Chi tiết của tài khoản đã xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Ngoại lệ (áp dụng tương tự)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); đã ghi lại URL màn Chi tiết TK chính K
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Xóa TK chính K
  3. Dán URL Chi tiết TK chính K đã lưu vào thanh địa chỉ và nhấn Enter
- **Kết quả mong muốn:**
  1. Không hiển thị thông tin TK chính K
  2. Hiển thị toast "Tài khoản không còn tồn tại." và chuyển về Danh sách khách hàng
- **Ghi chú:** SRS chưa mô tả - giả định dùng thông báo của chức năng Chỉnh sửa.

### TC_KH_XOA_029 - Kiểm tra nhấn Back trình duyệt sau khi xóa TK chính từ màn Chi tiết

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K để mở màn Chi tiết tài khoản
  4. Xóa TK chính K từ header
  5. Nhấn nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Không hiển thị lại thông tin TK chính K đã xóa

### TC_KH_XOA_030 - Kiểm tra xóa khi tài khoản đã bị người khác xóa trước

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Ngoại lệ (áp dụng tương tự)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở popup Xóa TK chính K
  4. Trình duyệt 2: xóa TK chính K
  5. Trình duyệt 1: click nút "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Tài khoản không còn tồn tại."
  2. Danh sách tải lại, không còn TK chính K
- **Ghi chú:** Giả định - SRS Xóa chưa mô tả.

### TC_KH_XOA_031 - Kiểm tra xóa khi tài khoản vừa được người khác mở khóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đặc biệt (chỉ xóa TK Đã khóa)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội); có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở popup Xóa TK chính K
  4. Trình duyệt 2: mở khóa TK chính K
  5. Trình duyệt 1: click nút "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Hệ thống không xóa TK chính K (vì không còn ở trạng thái Đã khóa) và hiển thị thông báo lỗi
  2. TK chính K vẫn tồn tại, trạng thái Hoạt động
- **Ghi chú:** SRS chưa có nội dung thông báo - cần BA xác nhận.

### TC_KH_XOA_032 - Kiểm tra xóa khi mất kết nối mạng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
  5. Ngắt kết nối mạng
  6. Click nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Bật lại mạng và tải lại: TK chính K vẫn tồn tại

### TC_KH_XOA_033 - Kiểm tra double click nút xác nhận Xóa tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Xóa tài khoản"
  5. Double click nhanh nút "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Chỉ 1 thao tác xóa được thực hiện, không hiển thị lỗi

### TC_KH_XOA_034 - Kiểm tra hiển thị thao tác Xóa với vai trò có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10
- **Tiền điều kiện:** Người thực hiện có vai trò được cấp quyền "Xóa TK KH". Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính K
  4. Click icon mở rộng (+) tại TK chính K
- **Kết quả mong muốn:**
  1. Menu Tác vụ có "Xóa tài khoản"
  2. Dòng TK phụ Đã khóa có icon Xóa

### TC_KH_XOA_035 - Kiểm tra ẩn thao tác Xóa ở Danh sách với vai trò không có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10
- **Tiền điều kiện:** Người thực hiện có vai trò có quyền Xem, Chỉnh sửa, Khóa/Mở khóa TK KH nhưng không có quyền "Xóa TK KH". Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính K
  4. Click icon mở rộng (+) tại TK chính K
- **Kết quả mong muốn:**
  1. Menu Tác vụ chỉ có "Chỉnh sửa", "Mở khóa tài khoản"
  2. Dòng TK phụ Đã khóa không có icon Xóa

### TC_KH_XOA_036 - Kiểm tra ẩn nút Xóa ở màn Chi tiết với vai trò không có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Xóa TK KH". Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính K
- **Kết quả mong muốn:**
  1. Header không có nút "Xóa tài khoản"

### TC_KH_XOA_037 - Kiểm tra vai trò CSKH mặc định không có thao tác Xóa TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 (CSKH không có quyền Xóa)
- **Tiền điều kiện:** Người thực hiện có vai trò CSKH mặc định. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google của CSKH (cskh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính K
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có "Xóa tài khoản"

### TC_KH_XOA_038 - Kiểm tra vai trò IT vận hành mặc định xóa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10
- **Tiền điều kiện:** Người thực hiện có vai trò IT vận hành mặc định. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google của IT vận hành (itvh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Xóa TK chính K qua menu Tác vụ
- **Kết quả mong muốn:**
  1. Menu Tác vụ có "Xóa tài khoản"
  2. TK chính K bị xóa khỏi danh sách
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.7.1 chỉ ghi tác nhân Super Admin.

### TC_KH_XOA_039 - Kiểm tra gọi trực tiếp API xóa TK khách hàng khi không có quyền

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Xóa TK KH"; có công cụ gọi API. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản không có quyền Xóa, lấy token phiên
  2. Gửi request xóa TK chính K tới API
- **Kết quả mong muốn:**
  1. API trả lỗi không có quyền (HTTP 403)
  2. TK chính K vẫn tồn tại
- **Ghi chú:** Cần endpoint API từ Dev.

### TC_KH_XOA_040 - Kiểm tra gọi trực tiếp API xóa TK khách hàng đang Hoạt động

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.7.1 Điều kiện đặc biệt; Ma trận #10
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại) (Hoạt động); có công cụ gọi API
- **Bước kiểm thử:**
  1. Đăng nhập Super Admin, lấy token phiên
  2. Gửi request xóa TK chính A tới API
- **Kết quả mong muốn:**
  1. API từ chối xóa (TK chưa ở trạng thái Đã khóa)
  2. TK chính A và 2 TK phụ vẫn tồn tại
- **Ghi chú:** Cần endpoint API từ Dev.
