# KH_KHOA - Khóa tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **47** testcase · File Excel: `../14_khoa_tk_khach_hang.xlsx` · Sinh từ `_source/14_khoa_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.5; docs/ma_tran_phan_quyen.xlsx quyền #9; pdr/srs_tai_khoan_khach_hang.md mục 5; Figma section 413-51020 (frame Khoá TK)

**Tóm tắt:** Người dùng có quyền khóa 1 hoặc nhiều tài khoản khách hàng đang Hoạt động (từ Danh sách, chọn hàng loạt hoặc màn Chi tiết) sau khi xác nhận popup; tài khoản bị khóa không đăng nhập được App, phiên đang mở bị hủy, khóa TK chính thì toàn bộ TK phụ liên kết bị khóa theo.

**Giả định:**

1. Domain email tổ chức Momora là momora.vn (theo dữ liệu mẫu Figma).
2. Bộ dữ liệu test (TK chính A, B, K; TK phụ P1, P2, Q) là dữ liệu giả như mô tả trong tiền điều kiện.
3. Các kiểm tra trên App Momora cần bản App test; nếu chưa có App thì kiểm tra trạng thái tài khoản/quyền qua API hoặc DB.
4. Chọn hàng loạt chỉ áp dụng cho TK Hoạt động (theo quy tắc TK nhân viên).
5. Khóa thành công hiển thị toast (SRS chưa quy định nội dung).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-06; Q-20

**Thống kê:** Cao 20 · Trung bình 17 · Thấp 10

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_KHOA_001 | Điều hướng | Kiểm tra mở popup Khóa tài khoản từ menu Tác vụ của TK chính | Cao |
| TC_KH_KHOA_002 | Điều hướng | Kiểm tra mở popup Khóa tài khoản từ icon Khóa trên dòng TK phụ | Cao |
| TC_KH_KHOA_003 | Điều hướng | Kiểm tra mở popup Khóa tài khoản từ nút "Khóa tài khoản" ở màn Chi tiết | Cao |
| TC_KH_KHOA_004 | Điều hướng | Kiểm tra mở popup Khóa tài khoản từ thao tác chọn hàng loạt | Cao |
| TC_KH_KHOA_005 | Giao diện | Kiểm tra menu Tác vụ của TK chính Hoạt động có mục Khóa tài khoản | Trung bình |
| TC_KH_KHOA_006 | Giao diện | Kiểm tra menu Tác vụ của TK chính Đã khóa không có mục Khóa tài khoản | Trung bình |
| TC_KH_KHOA_007 | Giao diện | Kiểm tra icon Khóa hiển thị trên dòng TK phụ Hoạt động | Thấp |
| TC_KH_KHOA_008 | Giao diện | Kiểm tra dòng TK phụ Đã khóa không hiển thị icon Khóa | Trung bình |
| TC_KH_KHOA_009 | Giao diện | Kiểm tra nút Khóa tài khoản hiển thị ở màn Chi tiết TK chính Hoạt động | Trung bình |
| TC_KH_KHOA_010 | Giao diện | Kiểm tra tiêu đề popup Khóa tài khoản | Thấp |
| TC_KH_KHOA_011 | Giao diện | Kiểm tra nội dung popup khi khóa 1 TK chính | Trung bình |
| TC_KH_KHOA_012 | Giao diện | Kiểm tra nội dung popup khi khóa hàng loạt nhiều TK chính | Trung bình |
| TC_KH_KHOA_013 | Giao diện | Kiểm tra nội dung popup khi khóa 1 TK phụ | Trung bình |
| TC_KH_KHOA_014 | Giao diện | Kiểm tra nội dung popup khi khóa hàng loạt nhiều TK phụ | Trung bình |
| TC_KH_KHOA_015 | Giao diện | Kiểm tra nút "Khóa tài khoản" trên popup | Thấp |
| TC_KH_KHOA_016 | Giao diện | Kiểm tra nút "Hủy" trên popup | Thấp |
| TC_KH_KHOA_017 | Giao diện | Kiểm tra checkbox chọn hàng loạt tại dòng TK Đã khóa | Thấp |
| TC_KH_KHOA_018 | Chức năng | Kiểm tra click "Hủy" trên popup không khóa tài khoản | Trung bình |
| TC_KH_KHOA_019 | Chức năng | Kiểm tra khóa 1 TK phụ thành công | Cao |
| TC_KH_KHOA_020 | Chức năng | Kiểm tra khóa 1 TK chính từ menu Tác vụ thành công | Cao |
| TC_KH_KHOA_021 | Chức năng | Kiểm tra khóa TK chính từ màn Chi tiết thành công | Cao |
| TC_KH_KHOA_022 | Chức năng | Kiểm tra khóa hàng loạt nhiều TK chính thành công | Cao |
| TC_KH_KHOA_023 | Chức năng | Kiểm tra khóa 1 TK phụ không ảnh hưởng TK chính và TK phụ khác | Cao |
| TC_KH_KHOA_024 | Chức năng | Kiểm tra lọc trạng thái Đã khóa hiển thị tài khoản vừa khóa | Trung bình |
| TC_KH_KHOA_025 | Chức năng | Kiểm tra toast khóa thành công tự đóng sau 3 giây | Thấp |
| TC_KH_KHOA_026 | Luồng nghiệp vụ | Kiểm tra khóa TK chính thì toàn bộ TK phụ liên kết bị khóa theo | Cao |
| TC_KH_KHOA_027 | Luồng nghiệp vụ | Kiểm tra khóa TK chính không có TK phụ liên kết | Thấp |
| TC_KH_KHOA_028 | Luồng nghiệp vụ | Kiểm tra trạng thái TK phụ liên kết nhiều TK chính khi khóa 1 TK chính | Cao |
| TC_KH_KHOA_029 | Luồng nghiệp vụ | Kiểm tra TK chính đã khóa không xuất hiện trong gợi ý Liên kết với tài khoản chính | Trung bình |
| TC_KH_KHOA_030 | Luồng nghiệp vụ | Kiểm tra TK phụ đã khóa không xuất hiện trong gợi ý TK người thân khi chỉnh sửa TK chính | Trung bình |
| TC_KH_KHOA_031 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng trên Trang chủ giảm khi khóa TK chính | Trung bình |
| TC_KH_KHOA_032 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng không đổi khi khóa TK phụ | Thấp |
| TC_KH_KHOA_033 | Luồng nghiệp vụ | Kiểm tra TK chính đã khóa không đăng nhập được App Momora | Cao |
| TC_KH_KHOA_034 | Luồng nghiệp vụ | Kiểm tra TK phụ bị khóa theo TK chính không đăng nhập được App Momora | Cao |
| TC_KH_KHOA_035 | Luồng nghiệp vụ | Kiểm tra phiên App đang đăng nhập bị hủy khi tài khoản bị khóa | Cao |
| TC_KH_KHOA_036 | Luồng nghiệp vụ | Kiểm tra TK chính bị khóa không xem được camera đã gán | Trung bình |
| TC_KH_KHOA_037 | Luồng nghiệp vụ | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi khóa | Trung bình |
| TC_KH_KHOA_038 | Ngoại lệ | Kiểm tra khóa khi tài khoản đã bị người khác khóa trước | Thấp |
| TC_KH_KHOA_039 | Ngoại lệ | Kiểm tra khóa tài khoản khi mất kết nối mạng | Trung bình |
| TC_KH_KHOA_040 | Ngoại lệ | Kiểm tra double click nút xác nhận Khóa tài khoản | Thấp |
| TC_KH_KHOA_041 | Phân quyền | Kiểm tra hiển thị thao tác Khóa với vai trò có quyền Khóa / Mở khóa TK KH | Cao |
| TC_KH_KHOA_042 | Phân quyền | Kiểm tra ẩn thao tác Khóa ở Danh sách với vai trò không có quyền | Cao |
| TC_KH_KHOA_043 | Phân quyền | Kiểm tra ẩn nút Khóa tài khoản ở màn Chi tiết với vai trò không có quyền | Cao |
| TC_KH_KHOA_044 | Phân quyền | Kiểm tra ẩn thao tác Khóa hàng loạt với vai trò không có quyền | Trung bình |
| TC_KH_KHOA_045 | Phân quyền | Kiểm tra vai trò CSKH mặc định khóa được TK khách hàng | Cao |
| TC_KH_KHOA_046 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định khóa được TK khách hàng | Cao |
| TC_KH_KHOA_047 | Bảo mật | Kiểm tra gọi trực tiếp API khóa TK khách hàng khi không có quyền | Cao |

## Chi tiết

### TC_KH_KHOA_001 - Kiểm tra mở popup Khóa tài khoản từ menu Tác vụ của TK chính

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Khóa tài khoản" ở giữa màn hình
  2. Nền phía sau bị làm mờ

### TC_KH_KHOA_002 - Kiểm tra mở popup Khóa tài khoản từ icon Khóa trên dòng TK phụ

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #1; SRS QLTK 2.1.4 bảng TK phụ #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Khóa tại dòng TK phụ "Nguyễn Văn Bố Test"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Khóa tài khoản"

### TC_KH_KHOA_003 - Kiểm tra mở popup Khóa tài khoản từ nút "Khóa tài khoản" ở màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #1; SRS QLTK 2.2.4 Header #5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A để mở màn Chi tiết tài khoản
  4. Click nút "Khóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Khóa tài khoản"

### TC_KH_KHOA_004 - Kiểm tra mở popup Khóa tài khoản từ thao tác chọn hàng loạt

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại) và TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tick checkbox tại dòng TK chính A và TK chính B
  4. Click nút "Khóa tài khoản" của thao tác hàng loạt
- **Kết quả mong muốn:**
  1. Hiển thị popup "Khóa tài khoản"
- **Ghi chú:** SRS bảng trường của Danh sách khách hàng chưa mô tả checkbox; Figma có checkbox chọn hàng loạt.

### TC_KH_KHOA_005 - Kiểm tra menu Tác vụ của TK chính Hoạt động có mục Khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2; 2.1.4 bảng TK chính #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu hiển thị 2 mục: "Chỉnh sửa", "Khóa tài khoản"

### TC_KH_KHOA_006 - Kiểm tra menu Tác vụ của TK chính Đã khóa không có mục Khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đặc biệt; SRS QLTK 2.1.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
- **Kết quả mong muốn:**
  1. Menu hiển thị 3 mục: "Chỉnh sửa", "Mở khóa tài khoản", "Xóa tài khoản"
  2. Không có mục "Khóa tài khoản"

### TC_KH_KHOA_007 - Kiểm tra icon Khóa hiển thị trên dòng TK phụ Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Nguyễn Văn Bố Test" (Hoạt động) hiển thị icon Khóa

### TC_KH_KHOA_008 - Kiểm tra dòng TK phụ Đã khóa không hiển thị icon Khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q: "Mai Văn Phụ Khóa" - SĐT 0902000009 - Đã khóa - chỉ liên kết TK chính B (B vẫn Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính B
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Mai Văn Phụ Khóa" không có icon Khóa, hiển thị icon Mở khóa

### TC_KH_KHOA_009 - Kiểm tra nút Khóa tài khoản hiển thị ở màn Chi tiết TK chính Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Header #5, #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A để mở màn Chi tiết tài khoản
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Khóa tài khoản"
  2. Header không hiển thị nút "Xóa tài khoản"

### TC_KH_KHOA_010 - Kiểm tra tiêu đề popup Khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5.4 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Khóa tài khoản"

### TC_KH_KHOA_011 - Kiểm tra nội dung popup khi khóa 1 TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn khóa tài khoản Trần Thị Kiểm Thử (0901000001)? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống.Tài khoản liên kết với tài khoản này cũng sẽ bị khóa."
- **Ghi chú:** SRS thiếu khoảng trắng sau "hệ thống." - nên báo BA chỉnh câu chữ.

### TC_KH_KHOA_012 - Kiểm tra nội dung popup khi khóa hàng loạt nhiều TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại) và TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tick checkbox tại TK chính A và TK chính B
  4. Click nút "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn khóa 2 tài khoản? Tài khoản liên kết với các tài khoản này cũng sẽ bị khóa."

### TC_KH_KHOA_013 - Kiểm tra nội dung popup khi khóa 1 TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - chỉ liên kết TK chính A
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Khóa tại dòng "Nguyễn Văn Bố Test"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn khóa tài khoản Nguyễn Văn Bố Test (0902000001)? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."

### TC_KH_KHOA_014 - Kiểm tra nội dung popup khi khóa hàng loạt nhiều TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Tick checkbox tại 2 dòng TK phụ "Nguyễn Văn Bố Test" và "Lê Thị Ngoại Test"
  5. Click nút "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Nội dung popup: "Bạn có chắc chắn muốn khóa 2 tài khoản? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."
- **Ghi chú:** SRS/Figma chưa thể hiện checkbox trên dòng TK phụ; nếu không có thì TC này không áp dụng - cần BA xác nhận.

### TC_KH_KHOA_015 - Kiểm tra nút "Khóa tài khoản" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Khóa tài khoản"

### TC_KH_KHOA_016 - Kiểm tra nút "Hủy" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup có nút "Hủy"

### TC_KH_KHOA_017 - Kiểm tra checkbox chọn hàng loạt tại dòng TK Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 #1 (áp dụng tương tự TK nhân viên)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - Đã khóa - liên kết 2 TK phụ Đã khóa: "Lý Văn Bố Khóa" (0902000091, Bố) và "Lý Thị Bà Khóa" (0902000092, Bà nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Quan sát và thử tick checkbox tại dòng TK chính K
- **Kết quả mong muốn:**
  1. Checkbox tại dòng TK Đã khóa ở trạng thái disable, không tick được
- **Ghi chú:** Giả định áp dụng quy tắc "chỉ chọn hàng loạt TK Hoạt động" của TK nhân viên; SRS TK khách hàng chưa mô tả.

### TC_KH_KHOA_018 - Kiểm tra click "Hủy" trên popup không khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.2 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK chính A vẫn ở trạng thái Hoạt động (chấm xanh lá)
  3. 2 TK phụ của A vẫn Hoạt động

### TC_KH_KHOA_019 - Kiểm tra khóa 1 TK phụ thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - chỉ liên kết TK chính A
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Khóa tại dòng "Nguyễn Văn Bố Test"
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, hiển thị toast thông báo khóa thành công ở góc trên bên phải
  2. Dòng "Nguyễn Văn Bố Test" hiển thị trạng thái "Đã khóa" (chấm đỏ)
  3. Dòng TK phụ hiển thị icon Mở khóa và icon Xóa thay cho icon Khóa
- **Ghi chú:** SRS chưa quy định nội dung toast khi khóa thành công - cần BA xác nhận (câu hỏi mới).

### TC_KH_KHOA_020 - Kiểm tra khóa 1 TK chính từ menu Tác vụ thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, hiển thị toast thông báo khóa thành công
  2. TK chính B hiển thị trạng thái "Đã khóa" (chấm đỏ)
  3. Menu Tác vụ của B chuyển thành: Chỉnh sửa, Mở khóa tài khoản, Xóa tài khoản
- **Ghi chú:** SRS chưa quy định nội dung toast khi khóa thành công - cần BA xác nhận (câu hỏi mới).

### TC_KH_KHOA_021 - Kiểm tra khóa TK chính từ màn Chi tiết thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #2; SRS QLTK 2.2.4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính B để mở màn Chi tiết tài khoản
  4. Click nút "Khóa tài khoản"
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Người dùng vẫn ở màn Chi tiết
  2. Trạng thái (toggle) ở khối Thông tin tài khoản hiển thị "Đã khóa"
  3. Header hiển thị nút "Mở khóa tài khoản" và nút "Xóa tài khoản"

### TC_KH_KHOA_022 - Kiểm tra khóa hàng loạt nhiều TK chính thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #1-2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại) và TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tick checkbox tại TK chính A và TK chính B
  4. Click nút "Khóa tài khoản"
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK chính A và B đều chuyển sang "Đã khóa"
  2. Checkbox đã chọn được bỏ chọn sau khi thao tác xong

### TC_KH_KHOA_023 - Kiểm tra khóa 1 TK phụ không ảnh hưởng TK chính và TK phụ khác

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Khóa TK phụ "Nguyễn Văn Bố Test"
- **Kết quả mong muốn:**
  1. TK chính A vẫn "Hoạt động"
  2. TK phụ "Lê Thị Ngoại Test" vẫn "Hoạt động"

### TC_KH_KHOA_024 - Kiểm tra lọc trạng thái Đã khóa hiển thị tài khoản vừa khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm, lọc
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã khóa TK chính B
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Trạng thái = "Đã khóa"
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách có TK chính B "Phạm Thị Mẹ Hai"

### TC_KH_KHOA_025 - Kiểm tra toast khóa thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Click nút "Khóa tài khoản" trên popup
  6. Quan sát toast trong 5 giây
- **Kết quả mong muốn:**
  1. Toast hiển thị ở góc trên bên phải
  2. Toast tự đóng sau khoảng 3 giây
- **Ghi chú:** SRS chưa quy định nội dung toast khi khóa thành công - cần BA xác nhận (câu hỏi mới).

### TC_KH_KHOA_026 - Kiểm tra khóa TK chính thì toàn bộ TK phụ liên kết bị khóa theo

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đầu ra; Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Click nút "Khóa tài khoản" trên popup
  6. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. TK chính A ở trạng thái "Đã khóa"
  2. TK phụ "Nguyễn Văn Bố Test" ở trạng thái "Đã khóa"
  3. TK phụ "Lê Thị Ngoại Test" ở trạng thái "Đã khóa"

### TC_KH_KHOA_027 - Kiểm tra khóa TK chính không có TK phụ liên kết

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ (chưa có TK phụ)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Đọc nội dung popup
  6. Click nút "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Popup vẫn hiển thị nội dung của trường hợp 1 TK chính
  2. TK chính B chuyển "Đã khóa", không phát sinh lỗi

### TC_KH_KHOA_028 - Kiểm tra trạng thái TK phụ liên kết nhiều TK chính khi khóa 1 TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - liên kết 2 TK chính A (Bà nội) và B (Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính A
  5. Mở rộng TK chính A và TK chính B
- **Kết quả mong muốn:**
  1. TK phụ "Trịnh Thị Hai Mẹ" chuyển "Đã khóa" (hiển thị Đã khóa dưới cả A và B)
- **Ghi chú:** Chờ xác nhận Q-06: TK phụ còn liên kết TK chính B đang Hoạt động - viết theo SRS (khóa theo).

### TC_KH_KHOA_029 - Kiểm tra TK chính đã khóa không xuất hiện trong gợi ý Liên kết với tài khoản chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6 (chỉ TK chính Đang hoạt động)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã khóa TK chính B; tồn tại TK chính khác để mở drawer Thêm TK người thân
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "0901000002" vào trường Liên kết với tài khoản chính
- **Kết quả mong muốn:**
  1. Không hiển thị TK "Phạm Thị Mẹ Hai" trong gợi ý

### TC_KH_KHOA_030 - Kiểm tra TK phụ đã khóa không xuất hiện trong gợi ý TK người thân khi chỉnh sửa TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Đã khóa TK phụ "Nguyễn Văn Bố Test"; tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "0902000001" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Không hiển thị "Nguyễn Văn Bố Test" trong gợi ý

### TC_KH_KHOA_031 - Kiểm tra card Tài khoản khách hàng trên Trang chủ giảm khi khóa TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Đăng nhập 2.2 (card đếm TK chính Hoạt động)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; ghi lại số liệu card "Tài khoản khách hàng" trên Trang chủ = N
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính B
  5. Mở Trang chủ
- **Kết quả mong muốn:**
  1. Card "Tài khoản khách hàng" hiển thị N - 1

### TC_KH_KHOA_032 - Kiểm tra card Tài khoản khách hàng không đổi khi khóa TK phụ

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Đăng nhập 2.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - chỉ liên kết TK chính A; ghi lại số liệu card "Tài khoản khách hàng" = N
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Khóa TK phụ "Nguyễn Văn Bố Test"
  5. Mở Trang chủ
- **Kết quả mong muốn:**
  1. Card "Tài khoản khách hàng" vẫn hiển thị N

### TC_KH_KHOA_033 - Kiểm tra TK chính đã khóa không đăng nhập được App Momora

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.1 Mô tả; Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính B
  5. Mở App Momora, đăng nhập bằng TK 0901000002
- **Kết quả mong muốn:**
  1. App không cho đăng nhập, hiển thị thông báo tài khoản bị khóa
- **Ghi chú:** Cần App Momora; nội dung thông báo phía App chưa có SRS.

### TC_KH_KHOA_034 - Kiểm tra TK phụ bị khóa theo TK chính không đăng nhập được App Momora

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính A
  5. Mở App Momora, đăng nhập bằng TK phụ 0902000001
- **Kết quả mong muốn:**
  1. App không cho đăng nhập TK phụ
- **Ghi chú:** Cần App Momora.

### TC_KH_KHOA_035 - Kiểm tra phiên App đang đăng nhập bị hủy khi tài khoản bị khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.5.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. TK chính B đang đăng nhập App Momora trên thiết bị test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính B
  5. Trên App, thực hiện 1 thao tác bất kỳ (vd mở màn hình camera)
- **Kết quả mong muốn:**
  1. Phiên đăng nhập bị hủy, App chuyển về màn hình Đăng nhập ở lần thao tác kế tiếp
- **Ghi chú:** Cần App Momora.

### TC_KH_KHOA_036 - Kiểm tra TK chính bị khóa không xem được camera đã gán

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.5.1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính A
  5. Kiểm tra quyền xem "Cam 01 - Baby Room" của TK A qua App/API
- **Kết quả mong muốn:**
  1. TK A không xem được "Cam 01 - Baby Room"
- **Ghi chú:** Cần App/API. Cấu hình gán camera có giữ lại sau khi mở khóa hay không chưa được mô tả.

### TC_KH_KHOA_037 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Audit Log
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Khóa TK chính B (ghi lại thời điểm)
  5. Kiểm tra bản ghi TK B qua DB/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm khóa theo giờ server GMT+7
- **Ghi chú:** Kiểm tra qua DB/API.

### TC_KH_KHOA_038 - Kiểm tra khóa khi tài khoản đã bị người khác khóa trước

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; có Super Admin thứ 2 (sa.test02@momora.vn) trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở popup Khóa tài khoản của TK chính B
  4. Trình duyệt 2: khóa TK chính B thành công
  5. Trình duyệt 1: click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Không phát sinh lỗi hệ thống
  2. Danh sách tải lại, TK chính B ở trạng thái "Đã khóa"
- **Ghi chú:** SRS không mô tả xử lý đồng thời - giả định thao tác lặp không gây lỗi.

### TC_KH_KHOA_039 - Kiểm tra khóa tài khoản khi mất kết nối mạng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Ngắt kết nối mạng (DevTools > Network > Offline)
  6. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Bật lại mạng và tải lại: TK chính B vẫn "Hoạt động"

### TC_KH_KHOA_040 - Kiểm tra double click nút xác nhận Khóa tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Khóa tài khoản"
  5. Double click nhanh nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Chỉ 1 thao tác khóa được thực hiện, hiển thị 1 toast
  2. Không phát sinh thông báo lỗi

### TC_KH_KHOA_041 - Kiểm tra hiển thị thao tác Khóa với vai trò có quyền Khóa / Mở khóa TK KH

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9; srs_chung - Bố cục
- **Tiền điều kiện:** Người thực hiện có vai trò được cấp quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính A
  4. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Khóa tài khoản"
  2. Dòng TK phụ Hoạt động có icon Khóa

### TC_KH_KHOA_042 - Kiểm tra ẩn thao tác Khóa ở Danh sách với vai trò không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò có quyền Xem và Chỉnh sửa TK KH nhưng không có quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính A
  4. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. Menu Tác vụ chỉ có "Chỉnh sửa", không có "Khóa tài khoản"
  2. Dòng TK phụ không có icon Khóa

### TC_KH_KHOA_043 - Kiểm tra ẩn nút Khóa tài khoản ở màn Chi tiết với vai trò không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A
- **Kết quả mong muốn:**
  1. Header màn Chi tiết không có nút "Khóa tài khoản"

### TC_KH_KHOA_044 - Kiểm tra ẩn thao tác Khóa hàng loạt với vai trò không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - liên kết 2 TK phụ Hoạt động: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại) và TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tick checkbox tại TK chính A và B (nếu có checkbox)
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Khóa tài khoản" của thao tác hàng loạt

### TC_KH_KHOA_045 - Kiểm tra vai trò CSKH mặc định khóa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò CSKH mặc định. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của CSKH (cskh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Khóa TK chính B qua menu Tác vụ
- **Kết quả mong muốn:**
  1. Menu Tác vụ có "Khóa tài khoản"
  2. TK chính B chuyển "Đã khóa"
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.5.1 chỉ ghi tác nhân Super Admin; ma trận cấp quyền cho CSKH.

### TC_KH_KHOA_046 - Kiểm tra vai trò IT vận hành mặc định khóa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò IT vận hành mặc định. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của IT vận hành (itvh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Khóa TK chính B qua menu Tác vụ
- **Kết quả mong muốn:**
  1. Menu Tác vụ có "Khóa tài khoản"
  2. TK chính B chuyển "Đã khóa"
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.5.1 chỉ ghi tác nhân Super Admin.

### TC_KH_KHOA_047 - Kiểm tra gọi trực tiếp API khóa TK khách hàng khi không có quyền

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Khóa / Mở khóa TK KH"; có công cụ gọi API. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản không có quyền, lấy token phiên
  2. Gửi request khóa TK chính B tới API khóa tài khoản
- **Kết quả mong muốn:**
  1. API trả lỗi không có quyền (HTTP 403)
  2. TK chính B vẫn "Hoạt động"
- **Ghi chú:** Cần endpoint API từ Dev.
