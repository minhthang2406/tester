# KH_CT - Xem chi tiết tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **76** testcase · File Excel: `../11_xem_chi_tiet_tk_khach_hang.xlsx` · Sinh từ `_source/11_xem_chi_tiet_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.2; pdr/srs_tai_khoan_khach_hang.md mục 2; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md quyền #6-10; Figma section 413-51020 (Chi tiết tài khoản KH)

**Tóm tắt:** Màn Chi tiết của TK chính gồm header (ảnh, họ tên, mã gia đình, nút Chỉnh sửa/Khóa/Mở khóa/Xóa theo trạng thái và quyền), khối Thông tin tài khoản, khối Tài khoản liên kết (TK phụ) và khối Thông tin bé đồng bộ từ MySpa (chỉ hiển thị), kèm Camera kết nối và Xem cam.

**Giả định:**

1. Bộ dữ liệu test (giả, không dùng dữ liệu khách thật): KH-A = TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'; KH-B = TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ; KH-C = TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa); KH-D = TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ; KH-E = TK chính 'Vũ Thị Đủ Phụ' (SĐT 0901000005, Mã gia đình FAM-TEST-05, Hoạt động) đã có 5 TK phụ. Mỗi TC nhắc lại dữ liệu cần dùng ở cột Tiền điều kiện.
2. Domain email tổ chức Momora giả định là momora.vn (theo dữ liệu mẫu trên Figma).
3. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
4. Khi TK không có email, trường Email hiển thị "-".
5. Click toggle Trạng thái mở popup xác nhận Khóa/Mở khóa (SRS chưa mô tả hành vi toggle).
6. Ngày kết thúc thời hạn gán camera vẫn được tính là còn hiệu lực.
7. Truy cập Chi tiết của TK không tồn tại/đã xóa hiển thị toast "Tài khoản không còn tồn tại." như chức năng Chỉnh sửa.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-24; Q-25

**Thống kê:** Cao 27 · Trung bình 34 · Thấp 15

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_CT_001 | Điều hướng | Kiểm tra mở màn Chi tiết tài khoản bằng cách click Họ và tên TK chính | Cao |
| TC_KH_CT_002 | Điều hướng | Kiểm tra mở màn Chi tiết tài khoản bằng icon Xem chi tiết | Cao |
| TC_KH_CT_003 | Điều hướng | Kiểm tra dòng TK phụ không có icon Xem chi tiết | Trung bình |
| TC_KH_CT_004 | Điều hướng | Kiểm tra breadcrumb trên màn Chi tiết tài khoản | Thấp |
| TC_KH_CT_005 | Điều hướng | Kiểm tra click breadcrumb Tài khoản khách hàng quay về danh sách | Thấp |
| TC_KH_CT_006 | Điều hướng | Kiểm tra nút Back trình duyệt từ màn Chi tiết | Trung bình |
| TC_KH_CT_007 | Điều hướng | Kiểm tra nhấn F5 trên màn Chi tiết tài khoản | Trung bình |
| TC_KH_CT_008 | Điều hướng | Kiểm tra tab mặc định khi mở màn Chi tiết | Thấp |
| TC_KH_CT_009 | Giao diện | Kiểm tra hiển thị ảnh đại diện ở header khi TK có ảnh | Thấp |
| TC_KH_CT_010 | Giao diện | Kiểm tra hiển thị avatar chữ viết tắt khi TK không có ảnh | Thấp |
| TC_KH_CT_011 | Giao diện | Kiểm tra hiển thị Họ và tên ở header | Trung bình |
| TC_KH_CT_012 | Giao diện | Kiểm tra hiển thị Mã gia đình ở header | Trung bình |
| TC_KH_CT_013 | Giao diện | Kiểm tra hiển thị nút Chỉnh sửa ở header | Trung bình |
| TC_KH_CT_014 | Giao diện | Kiểm tra nút Khóa tài khoản ở header khi TK đang Hoạt động | Cao |
| TC_KH_CT_015 | Giao diện | Kiểm tra nút Mở khóa tài khoản ở header khi TK Đã khóa | Cao |
| TC_KH_CT_016 | Giao diện | Kiểm tra nút Xóa tài khoản hiển thị ở header khi TK Đã khóa | Cao |
| TC_KH_CT_017 | Giao diện | Kiểm tra nút Xóa tài khoản không hiển thị ở header khi TK Hoạt động | Cao |
| TC_KH_CT_018 | Giao diện | Kiểm tra hiển thị nút Chỉnh sửa trong khối Thông tin tài khoản | Thấp |
| TC_KH_CT_019 | Giao diện | Kiểm tra hiển thị Họ và tên trong khối Thông tin tài khoản | Trung bình |
| TC_KH_CT_020 | Giao diện | Kiểm tra hiển thị Số điện thoại trong khối Thông tin tài khoản | Trung bình |
| TC_KH_CT_021 | Giao diện | Kiểm tra icon copy nhanh SĐT | Thấp |
| TC_KH_CT_022 | Giao diện | Kiểm tra hiển thị Email trong khối Thông tin tài khoản | Trung bình |
| TC_KH_CT_023 | Giao diện | Kiểm tra icon copy nhanh Email | Thấp |
| TC_KH_CT_024 | Giao diện | Kiểm tra hiển thị trường Email khi TK không có email | Thấp |
| TC_KH_CT_025 | Giao diện | Kiểm tra hiển thị Vai trò hệ thống của TK chính | Trung bình |
| TC_KH_CT_026 | Giao diện | Kiểm tra toggle Trạng thái khi TK Hoạt động | Trung bình |
| TC_KH_CT_027 | Giao diện | Kiểm tra toggle Trạng thái khi TK Đã khóa | Trung bình |
| TC_KH_CT_028 | Giao diện | Kiểm tra hiển thị Họ và tên TK phụ trong khối Tài khoản liên kết | Cao |
| TC_KH_CT_029 | Giao diện | Kiểm tra hiển thị avatar chữ viết tắt của TK phụ trong khối Tài khoản liên kết | Thấp |
| TC_KH_CT_030 | Giao diện | Kiểm tra hiển thị SĐT TK phụ trong khối Tài khoản liên kết | Trung bình |
| TC_KH_CT_031 | Giao diện | Kiểm tra hiển thị Mối quan hệ với TK chính trong khối Tài khoản liên kết | Trung bình |
| TC_KH_CT_032 | Giao diện | Kiểm tra khối Tài khoản liên kết khi TK chính chưa có TK phụ | Trung bình |
| TC_KH_CT_033 | Giao diện | Kiểm tra khối Tài khoản liên kết hiển thị đủ khi TK chính có 5 TK phụ | Trung bình |
| TC_KH_CT_034 | Giao diện | Kiểm tra hiển thị Họ và tên bé | Trung bình |
| TC_KH_CT_035 | Giao diện | Kiểm tra hiển thị Mã khách hàng của bé | Trung bình |
| TC_KH_CT_036 | Giao diện | Kiểm tra định dạng Ngày sinh của bé | Trung bình |
| TC_KH_CT_037 | Giao diện | Kiểm tra hiển thị Giới tính bé là Nam | Thấp |
| TC_KH_CT_038 | Giao diện | Kiểm tra hiển thị Giới tính bé là Nữ | Thấp |
| TC_KH_CT_039 | Giao diện | Kiểm tra hiển thị Mã nôi của bé | Trung bình |
| TC_KH_CT_040 | Giao diện | Kiểm tra hiển thị Vị trí phòng nôi của bé | Trung bình |
| TC_KH_CT_041 | Giao diện | Kiểm tra hiển thị Camera kết nối đang gán trong thời hạn | Cao |
| TC_KH_CT_042 | Giao diện | Kiểm tra Camera kết nối hiển thị "-" khi bé chưa được gán camera | Trung bình |
| TC_KH_CT_043 | Giao diện | Kiểm tra hiển thị khi bé được gán nhiều camera | Trung bình |
| TC_KH_CT_044 | Giao diện | Kiểm tra hiển thị mỗi bé một khối thông tin khi TK có nhiều bé | Trung bình |
| TC_KH_CT_045 | Giao diện | Kiểm tra dữ liệu bé chỉ hiển thị, không cho chỉnh sửa | Cao |
| TC_KH_CT_046 | Chức năng | Kiểm tra click Xem cam mở popup xem live camera | Cao |
| TC_KH_CT_047 | Chức năng | Kiểm tra đóng popup xem live camera | Thấp |
| TC_KH_CT_048 | Chức năng | Kiểm tra click Chỉnh sửa ở header mở drawer Chỉnh sửa tài khoản chính | Cao |
| TC_KH_CT_049 | Chức năng | Kiểm tra click Khóa tài khoản ở header mở popup xác nhận | Cao |
| TC_KH_CT_050 | Chức năng | Kiểm tra click Mở khóa tài khoản ở header mở popup xác nhận | Cao |
| TC_KH_CT_051 | Chức năng | Kiểm tra click Xóa tài khoản ở header mở popup xác nhận | Cao |
| TC_KH_CT_052 | Chức năng | Kiểm tra click toggle Trạng thái trên màn Chi tiết | Trung bình |
| TC_KH_CT_053 | Chức năng | Kiểm tra chuyển sang tab Camera | Thấp |
| TC_KH_CT_054 | Luồng nghiệp vụ | Kiểm tra màn Chi tiết cập nhật sau khi khóa tài khoản thành công | Cao |
| TC_KH_CT_055 | Luồng nghiệp vụ | Kiểm tra màn Chi tiết cập nhật sau khi chỉnh sửa Họ và tên thành công | Cao |
| TC_KH_CT_056 | Luồng nghiệp vụ | Kiểm tra Camera kết nối vẫn hiển thị vào ngày kết thúc thời hạn (biên) | Trung bình |
| TC_KH_CT_057 | Luồng nghiệp vụ | Kiểm tra Camera kết nối hiển thị "-" khi lượt gán đã hết thời hạn | Cao |
| TC_KH_CT_058 | Luồng nghiệp vụ | Kiểm tra Camera kết nối hiển thị "-" khi lượt gán chưa tới ngày bắt đầu | Trung bình |
| TC_KH_CT_059 | Luồng nghiệp vụ | Kiểm tra thông tin bé cập nhật theo dữ liệu đồng bộ từ MySpa | Trung bình |
| TC_KH_CT_060 | Ngoại lệ | Kiểm tra truy cập URL Chi tiết với mã tài khoản không tồn tại | Trung bình |
| TC_KH_CT_061 | Ngoại lệ | Kiểm tra truy cập URL Chi tiết của tài khoản đã bị xóa | Trung bình |
| TC_KH_CT_062 | Ngoại lệ | Kiểm tra truy cập URL Chi tiết bằng mã tài khoản của TK phụ | Thấp |
| TC_KH_CT_063 | Ngoại lệ | Kiểm tra thao tác Chỉnh sửa trên màn Chi tiết khi TK đã bị người khác xóa | Trung bình |
| TC_KH_CT_064 | Ngoại lệ | Kiểm tra thông báo khi máy chủ lỗi lúc tải màn Chi tiết | Trung bình |
| TC_KH_CT_065 | Phân quyền | Kiểm tra vai trò có quyền Xem mở được màn Chi tiết | Cao |
| TC_KH_CT_066 | Phân quyền | Kiểm tra chặn truy cập URL Chi tiết khi không có quyền Xem | Cao |
| TC_KH_CT_067 | Phân quyền | Kiểm tra nút Chỉnh sửa ở header bị ẩn khi không có quyền Chỉnh sửa | Cao |
| TC_KH_CT_068 | Phân quyền | Kiểm tra nút Chỉnh sửa trong khối Thông tin tài khoản bị ẩn khi không có quyền Chỉnh sửa | Cao |
| TC_KH_CT_069 | Phân quyền | Kiểm tra nút Khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa | Cao |
| TC_KH_CT_070 | Phân quyền | Kiểm tra nút Mở khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa | Cao |
| TC_KH_CT_071 | Phân quyền | Kiểm tra nút Xóa tài khoản bị ẩn khi không có quyền Xóa | Cao |
| TC_KH_CT_072 | Phân quyền | Kiểm tra toggle Trạng thái không thao tác được khi không có quyền Khóa/Mở khóa | Trung bình |
| TC_KH_CT_073 | Phân quyền | Kiểm tra vai trò CSKH mặc định trên màn Chi tiết TK Đã khóa | Cao |
| TC_KH_CT_074 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định trên màn Chi tiết TK Đã khóa | Cao |
| TC_KH_CT_075 | Bảo mật | Kiểm tra truy cập URL Chi tiết khi chưa đăng nhập | Cao |
| TC_KH_CT_076 | Bảo mật | Kiểm tra dữ liệu bé chứa mã HTML/script không bị thực thi | Trung bình |

## Chi tiết

### TC_KH_CT_001 - Kiểm tra mở màn Chi tiết tài khoản bằng cách click Họ và tên TK chính

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1; SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết tài khoản khách hàng
  2. Header hiển thị Họ và tên "Trần Thị Mẹ Test"

### TC_KH_CT_002 - Kiểm tra mở màn Chi tiết tài khoản bằng icon Xem chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết tài khoản khách hàng của "Trần Thị Mẹ Test"

### TC_KH_CT_003 - Kiểm tra dòng TK phụ không có icon Xem chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 (Chi tiết chỉ áp dụng TK chính)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Nguyễn Văn Bố Test" không hiển thị icon Xem chi tiết

### TC_KH_CT_004 - Kiểm tra breadcrumb trên màn Chi tiết tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Hiển thị breadcrumb "Quản lý tài khoản > Tài khoản khách hàng > Chi tiết tài khoản"
- **Ghi chú:** SRS không mô tả breadcrumb, theo Figma (Q-24)

### TC_KH_CT_005 - Kiểm tra click breadcrumb Tài khoản khách hàng quay về danh sách

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click "Tài khoản khách hàng" trên breadcrumb
- **Kết quả mong muốn:**
  1. Quay về màn hình "Danh sách khách hàng"
- **Ghi chú:** Theo Figma (Q-24)

### TC_KH_CT_006 - Kiểm tra nút Back trình duyệt từ màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Quay về màn hình "Danh sách khách hàng"

### TC_KH_CT_007 - Kiểm tra nhấn F5 trên màn Chi tiết tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại vẫn hiển thị Chi tiết của đúng TK "Trần Thị Mẹ Test"
  2. Dữ liệu hiển thị không thay đổi

### TC_KH_CT_008 - Kiểm tra tab mặc định khi mở màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Hiển thị 2 tab "Thông tin" và "Camera"
  2. Tab "Thông tin" được chọn mặc định
- **Ghi chú:** Chờ xác nhận Q-24: SRS không mô tả tab Camera; Figma có tab "Thông tin" / "Camera"

### TC_KH_CT_009 - Kiểm tra hiển thị ảnh đại diện ở header khi TK có ảnh

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Header #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có ảnh đại diện
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị ảnh đại diện của TK

### TC_KH_CT_010 - Kiểm tra hiển thị avatar chữ viết tắt khi TK không có ảnh

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Header #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ, không có ảnh đại diện
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Phạm Thị Không Phụ" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị avatar dạng chữ viết tắt lấy từ Họ và tên "Phạm Thị Không Phụ"
  2. Không hiển thị khung ảnh trống/ảnh lỗi
- **Ghi chú:** SRS chưa quy định cách lấy chữ viết tắt (chữ đầu của tên hay họ + tên)

### TC_KH_CT_011 - Kiểm tra hiển thị Họ và tên ở header

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Header #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị Họ và tên "Trần Thị Mẹ Test"

### TC_KH_CT_012 - Kiểm tra hiển thị Mã gia đình ở header

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Header #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Dưới Họ và tên ở header hiển thị Mã gia đình "FAM-TEST-01"

### TC_KH_CT_013 - Kiểm tra hiển thị nút Chỉnh sửa ở header

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Header #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Chỉnh sửa"

### TC_KH_CT_014 - Kiểm tra nút Khóa tài khoản ở header khi TK đang Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Header #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Khóa tài khoản"
  2. Không hiển thị nút "Mở khóa tài khoản"

### TC_KH_CT_015 - Kiểm tra nút Mở khóa tài khoản ở header khi TK Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Header #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Mở khóa tài khoản"
  2. Không hiển thị nút "Khóa tài khoản"

### TC_KH_CT_016 - Kiểm tra nút Xóa tài khoản hiển thị ở header khi TK Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header hiển thị nút "Xóa tài khoản"

### TC_KH_CT_017 - Kiểm tra nút Xóa tài khoản không hiển thị ở header khi TK Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Header #6; SRS QLTK 2.2.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Xóa tài khoản"

### TC_KH_CT_018 - Kiểm tra hiển thị nút Chỉnh sửa trong khối Thông tin tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Khối "Thông tin tài khoản" hiển thị nút "Chỉnh sửa"
- **Ghi chú:** SRS có 2 nút Chỉnh sửa (header và khối); Figma chỉ thấy nút ở header - cần BA xác nhận

### TC_KH_CT_019 - Kiểm tra hiển thị Họ và tên trong khối Thông tin tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Họ và tên hiển thị "Trần Thị Mẹ Test"

### TC_KH_CT_020 - Kiểm tra hiển thị Số điện thoại trong khối Thông tin tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #3; srs_chung - Định dạng SĐT
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Số điện thoại hiển thị "0901000001"
- **Ghi chú:** Chờ xác nhận Q-24: Figma hiển thị SĐT dạng "+84 123 456 789"

### TC_KH_CT_021 - Kiểm tra icon copy nhanh SĐT

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click icon copy cạnh Số điện thoại
  5. Dán (Ctrl/Cmd+V) vào ô tìm kiếm bất kỳ
- **Kết quả mong muốn:**
  1. Giá trị dán ra là "0901000001"

### TC_KH_CT_022 - Kiểm tra hiển thị Email trong khối Thông tin tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có email "me.test@gmail.com"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Email hiển thị "me.test@gmail.com"

### TC_KH_CT_023 - Kiểm tra icon copy nhanh Email

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có email "me.test@gmail.com"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click icon copy cạnh Email
  5. Dán (Ctrl/Cmd+V) vào ô tìm kiếm bất kỳ
- **Kết quả mong muốn:**
  1. Giá trị dán ra là "me.test@gmail.com"

### TC_KH_CT_024 - Kiểm tra hiển thị trường Email khi TK không có email

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ, không có email
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Phạm Thị Không Phụ" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Email hiển thị "-"
  2. Không hiển thị icon copy Email
- **Ghi chú:** Giả định hiển thị "-" như quy ước trường Camera kết nối; SRS chưa mô tả

### TC_KH_CT_025 - Kiểm tra hiển thị Vai trò hệ thống của TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Vai trò hệ thống hiển thị "Khách hàng (Chính)"

### TC_KH_CT_026 - Kiểm tra toggle Trạng thái khi TK Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Toggle Trạng thái ở trạng thái bật, nhãn "Hoạt động"

### TC_KH_CT_027 - Kiểm tra toggle Trạng thái khi TK Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test" trên danh sách
- **Kết quả mong muốn:**
  1. Toggle Trạng thái ở trạng thái tắt, nhãn "Đã khóa"

### TC_KH_CT_028 - Kiểm tra hiển thị Họ và tên TK phụ trong khối Tài khoản liên kết

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Khối "Tài khoản liên kết" có 2 dòng: "Nguyễn Văn Bố Test" và "Lê Thị Bà Test"

### TC_KH_CT_029 - Kiểm tra hiển thị avatar chữ viết tắt của TK phụ trong khối Tài khoản liên kết

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Mỗi dòng TK phụ hiển thị avatar dạng chữ viết tắt

### TC_KH_CT_030 - Kiểm tra hiển thị SĐT TK phụ trong khối Tài khoản liên kết

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" hiển thị "0902000001"
  2. Dòng "Lê Thị Bà Test" hiển thị "0902000002"

### TC_KH_CT_031 - Kiểm tra hiển thị Mối quan hệ với TK chính trong khối Tài khoản liên kết

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" hiển thị "Bố"
  2. Dòng "Lê Thị Bà Test" hiển thị "Bà ngoại"

### TC_KH_CT_032 - Kiểm tra khối Tài khoản liên kết khi TK chính chưa có TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Phạm Thị Không Phụ" trên danh sách
- **Kết quả mong muốn:**
  1. Khối "Tài khoản liên kết" hiển thị "Chưa có tài khoản liên kết."

### TC_KH_CT_033 - Kiểm tra khối Tài khoản liên kết hiển thị đủ khi TK chính có 5 TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối TK liên kết #1; SRS QLTK 2.3.1 (tối đa 5)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Vũ Thị Đủ Phụ' (SĐT 0901000005, Mã gia đình FAM-TEST-05, Hoạt động) đã có 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Vũ Thị Đủ Phụ"
- **Kết quả mong muốn:**
  1. Khối "Tài khoản liên kết" hiển thị đủ 5 dòng TK phụ

### TC_KH_CT_034 - Kiểm tra hiển thị Họ và tên bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Khối Thông tin bé hiển thị Họ và tên "Nguyễn Bé Một"

### TC_KH_CT_035 - Kiểm tra hiển thị Mã khách hàng của bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Mã khách hàng hiển thị "BE-TEST-01"

### TC_KH_CT_036 - Kiểm tra định dạng Ngày sinh của bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #3; srs_chung - Định dạng ngày
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Ngày sinh hiển thị "05/10/2026" (định dạng DD/MM/YYYY)

### TC_KH_CT_037 - Kiểm tra hiển thị Giới tính bé là Nam

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Giới tính hiển thị "Nam"

### TC_KH_CT_038 - Kiểm tra hiển thị Giới tính bé là Nữ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Hai' giới tính Nữ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Khối của bé "Nguyễn Bé Hai" hiển thị Giới tính "Nữ"

### TC_KH_CT_039 - Kiểm tra hiển thị Mã nôi của bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Mã nôi hiển thị "N-TEST-01"

### TC_KH_CT_040 - Kiểm tra hiển thị Vị trí phòng nôi của bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Vị trí hiển thị "Phòng A"

### TC_KH_CT_041 - Kiểm tra hiển thị Camera kết nối đang gán trong thời hạn

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối hiển thị "CAM-TEST-01"
  2. Cạnh tên camera có liên kết "Xem cam"

### TC_KH_CT_042 - Kiểm tra Camera kết nối hiển thị "-" khi bé chưa được gán camera

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Hai' chưa được gán camera
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối của bé "Nguyễn Bé Hai" hiển thị "-"
  2. Không hiển thị liên kết "Xem cam"

### TC_KH_CT_043 - Kiểm tra hiển thị khi bé được gán nhiều camera

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7; Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' được gán 2 camera 'CAM-TEST-01' và 'CAM-TEST-02' trong thời hạn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối hiển thị 2 dòng "CAM-TEST-01" và "CAM-TEST-02"
  2. Mỗi dòng có liên kết "Xem cam" riêng
- **Ghi chú:** Theo Figma (CAM01-BabyRoom [1], [2])

### TC_KH_CT_044 - Kiểm tra hiển thị mỗi bé một khối thông tin khi TK có nhiều bé

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Hiển thị 2 khối thông tin bé riêng biệt ("Thông tin bé 01" cho "Nguyễn Bé Một", "Thông tin bé 02" cho "Nguyễn Bé Hai")
- **Ghi chú:** Tiêu đề khối theo Figma "Thông tin bé 01"

### TC_KH_CT_045 - Kiểm tra dữ liệu bé chỉ hiển thị, không cho chỉnh sửa

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt; srs_chung - Đồng bộ dữ liệu
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click vào lần lượt từng trường trong khối Thông tin bé
- **Kết quả mong muốn:**
  1. Các trường không phải ô nhập liệu, không chỉnh sửa được
  2. Khối Thông tin bé không có nút Chỉnh sửa/Lưu

### TC_KH_CT_046 - Kiểm tra click Xem cam mở popup xem live camera

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.2.4 Khối Thông tin bé #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click "Xem cam" cạnh "CAM-TEST-01"
- **Kết quả mong muốn:**
  1. Hiển thị popup xem trực tiếp camera "CAM-TEST-01"
  2. Luồng hình ảnh live được phát
- **Ghi chú:** Cần camera test online. Ma trận #17: xem trực tiếp tự dừng sau 10 phút xem liên tục

### TC_KH_CT_047 - Kiểm tra đóng popup xem live camera

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.2.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click "Xem cam" cạnh "CAM-TEST-01"
  5. Click icon đóng (X) của popup
- **Kết quả mong muốn:**
  1. Popup đóng lại
  2. Màn Chi tiết tài khoản vẫn giữ nguyên
- **Ghi chú:** Giả định popup có icon X

### TC_KH_CT_048 - Kiểm tra click Chỉnh sửa ở header mở drawer Chỉnh sửa tài khoản chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click nút "Chỉnh sửa" ở header
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản"
  2. Dữ liệu hiện tại của "Trần Thị Mẹ Test" được điền sẵn
  3. Khối TK phụ liên kết hiển thị 2 TK phụ hiện có

### TC_KH_CT_049 - Kiểm tra click Khóa tài khoản ở header mở popup xác nhận

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.5.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click nút "Khóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Khóa tài khoản" với nội dung "Bạn có chắc chắn muốn khóa tài khoản Trần Thị Mẹ Test (0901000001)? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống.Tài khoản liên kết với tài khoản này cũng sẽ bị khóa."

### TC_KH_CT_050 - Kiểm tra click Mở khóa tài khoản ở header mở popup xác nhận

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.6.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test" trên danh sách
  4. Click nút "Mở khóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Mở khóa tài khoản" với nội dung "Bạn có chắc chắn muốn mở khóa tài khoản Hoàng Thị Khóa Test (0901000003)? Tài khoản liên kết với tài khoản này cũng sẽ được mở khóa."

### TC_KH_CT_051 - Kiểm tra click Xóa tài khoản ở header mở popup xác nhận

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.7.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test" trên danh sách
  4. Click nút "Xóa tài khoản" ở header
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa tài khoản" với nội dung "Bạn có chắc chắn muốn xóa tài khoản Hoàng Thị Khóa Test (0901000003)? Tài khoản liên kết với tài khoản này cũng sẽ bị xóa. Tài khoản đã xóa sẽ không thể khôi phục."

### TC_KH_CT_052 - Kiểm tra click toggle Trạng thái trên màn Chi tiết

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click toggle Trạng thái
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Khóa tài khoản" (không đổi trạng thái ngay khi chưa xác nhận)
- **Ghi chú:** SRS chỉ ghi toggle theo trạng thái, không mô tả hành vi khi click - cần BA xác nhận toggle chỉ hiển thị hay thao tác được

### TC_KH_CT_053 - Kiểm tra chuyển sang tab Camera

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma (Chi tiết tài khoản KH, section 413-51020)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Đang có tab Camera theo Figma
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click tab "Camera"
- **Kết quả mong muốn:**
  1. Hiển thị nội dung tab Camera của TK "Trần Thị Mẹ Test"
- **Ghi chú:** Chờ xác nhận Q-24: tab Camera chưa có trong SRS; nội dung thuộc chức năng Gán camera

### TC_KH_CT_054 - Kiểm tra màn Chi tiết cập nhật sau khi khóa tài khoản thành công

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.2; SRS QLTK 2.5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click "Khóa tài khoản" ở header
  5. Click "Khóa tài khoản" trên popup xác nhận
- **Kết quả mong muốn:**
  1. Toggle Trạng thái chuyển sang "Đã khóa"
  2. Header hiển thị nút "Mở khóa tài khoản" và "Xóa tài khoản"
  3. Hai TK phụ trong khối Tài khoản liên kết chuyển trạng thái Đã khóa (kiểm tra ở Danh sách)

### TC_KH_CT_055 - Kiểm tra màn Chi tiết cập nhật sau khi chỉnh sửa Họ và tên thành công

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Click "Chỉnh sửa" ở header
  5. Sửa Họ và tên thành "Trần Thị Mẹ Sửa"
  6. Click "Lưu"
- **Kết quả mong muốn:**
  1. Toast "Cập nhật tài khoản thành công."
  2. Header và khối Thông tin tài khoản hiển thị "Trần Thị Mẹ Sửa"

### TC_KH_CT_056 - Kiểm tra Camera kết nối vẫn hiển thị vào ngày kết thúc thời hạn (biên)

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7 (trong thời hạn hiệu lực)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực; thời hạn gán camera kết thúc hôm nay
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối hiển thị "CAM-TEST-01"
- **Ghi chú:** Giả định ngày kết thúc được tính là còn hiệu lực

### TC_KH_CT_057 - Kiểm tra Camera kết nối hiển thị "-" khi lượt gán đã hết thời hạn

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' có lượt gán camera 'CAM-TEST-01' kết thúc hôm qua
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối hiển thị "-"

### TC_KH_CT_058 - Kiểm tra Camera kết nối hiển thị "-" khi lượt gán chưa tới ngày bắt đầu

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin bé #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' có lượt gán camera 'CAM-TEST-01' bắt đầu từ ngày mai
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Camera kết nối hiển thị "-"

### TC_KH_CT_059 - Kiểm tra thông tin bé cập nhật theo dữ liệu đồng bộ từ MySpa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Đồng bộ dữ liệu
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động); bé 'Nguyễn Bé Một' (Mã KH BE-TEST-01, sinh 05/10/2026, Nam, Mã nôi N-TEST-01, Phòng A) đang được gán camera 'CAM-TEST-01' trong thời hạn hiệu lực. Môi trường có MySpa test
- **Bước kiểm thử:**
  1. Trên MySpa đổi Ngày sinh bé "Nguyễn Bé Một" thành 06/10/2026
  2. Chờ đồng bộ
  3. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  4. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  5. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
- **Kết quả mong muốn:**
  1. Trường Ngày sinh hiển thị "06/10/2026"
- **Ghi chú:** Cần môi trường MySpa test

### TC_KH_CT_060 - Kiểm tra truy cập URL Chi tiết với mã tài khoản không tồn tại

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Ngoại lệ (áp dụng tương tự)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Nhập URL màn Chi tiết tài khoản khách hàng với mã tài khoản không tồn tại (vd 999999999)
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu chi tiết
  2. Hiển thị toast "Tài khoản không còn tồn tại." và chuyển về Danh sách khách hàng
- **Ghi chú:** SRS chưa mô tả cho màn Chi tiết - giả định dùng thông báo của chức năng Chỉnh sửa

### TC_KH_CT_061 - Kiểm tra truy cập URL Chi tiết của tài khoản đã bị xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Ngoại lệ (áp dụng tương tự)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Đinh Thị Đã Xóa' đã bị xóa, biết URL Chi tiết cũ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Nhập URL màn Chi tiết của TK "Đinh Thị Đã Xóa"
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu của TK đã xóa
  2. Hiển thị toast "Tài khoản không còn tồn tại." và chuyển về Danh sách khách hàng
- **Ghi chú:** Giả định như TC trên

### TC_KH_CT_062 - Kiểm tra truy cập URL Chi tiết bằng mã tài khoản của TK phụ

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai', biết mã tài khoản của TK phụ "Nguyễn Văn Bố Test"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Nhập URL màn Chi tiết tài khoản khách hàng với mã tài khoản của "Nguyễn Văn Bố Test"
- **Kết quả mong muốn:**
  1. Không hiển thị màn Chi tiết cho TK phụ (Chi tiết chỉ áp dụng TK chính)
- **Ghi chú:** Hành vi cụ thể cần BA xác nhận

### TC_KH_CT_063 - Kiểm tra thao tác Chỉnh sửa trên màn Chi tiết khi TK đã bị người khác xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Ngoại lệ
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Người dùng thứ 2 sa2.test@momora.vn (Super Admin) ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" trên danh sách
  4. Ở trình duyệt 2: khóa rồi xóa TK "Trần Thị Mẹ Test"
  5. Ở trình duyệt 1: click "Chỉnh sửa", sửa Họ và tên, click "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Tài khoản không còn tồn tại."
  2. Hệ thống tải lại danh sách, không còn TK "Trần Thị Mẹ Test"

### TC_KH_CT_064 - Kiểm tra thông báo khi máy chủ lỗi lúc tải màn Chi tiết

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Giả lập API chi tiết tài khoản trả lỗi 500
  4. Click Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." ở góc trên bên phải, tự đóng sau 3 giây

### TC_KH_CT_065 - Kiểm tra vai trò có quyền Xem mở được màn Chi tiết

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1; Ma trận #6
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị màn Chi tiết tài khoản của "Trần Thị Mẹ Test" với đầy đủ khối thông tin

### TC_KH_CT_066 - Kiểm tra chặn truy cập URL Chi tiết khi không có quyền Xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6; srs_chung - Bố cục
- **Tiền điều kiện:** Người dùng kh.khong@momora.vn không có quyền Xem TK khách hàng. Biết URL Chi tiết của KH-A
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.khong@momora.vn
  2. Nhập trực tiếp URL Chi tiết của TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu chi tiết khách hàng
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc thông báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn/thông báo khi không có quyền

### TC_KH_CT_067 - Kiểm tra nút Chỉnh sửa ở header bị ẩn khi không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt; Ma trận #8
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Chỉnh sửa"

### TC_KH_CT_068 - Kiểm tra nút Chỉnh sửa trong khối Thông tin tài khoản bị ẩn khi không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin TK #1
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Khối "Thông tin tài khoản" không hiển thị nút "Chỉnh sửa"

### TC_KH_CT_069 - Kiểm tra nút Khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt; Ma trận #9
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Khóa tài khoản"

### TC_KH_CT_070 - Kiểm tra nút Mở khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Mở khóa tài khoản"

### TC_KH_CT_071 - Kiểm tra nút Xóa tài khoản bị ẩn khi không có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt; Ma trận #10
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Header không hiển thị nút "Xóa tài khoản"

### TC_KH_CT_072 - Kiểm tra toggle Trạng thái không thao tác được khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người dùng có vai trò 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test"
  4. Click toggle Trạng thái
- **Kết quả mong muốn:**
  1. Toggle không đổi trạng thái
  2. Không hiển thị popup Khóa tài khoản
- **Ghi chú:** Phụ thuộc câu trả lời về hành vi toggle

### TC_KH_CT_073 - Kiểm tra vai trò CSKH mặc định trên màn Chi tiết TK Đã khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8-10
- **Tiền điều kiện:** Người dùng có vai trò mặc định CSKH (cskh.test@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Chỉnh sửa" và "Mở khóa tài khoản"
  2. Không hiển thị nút "Xóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.6.1 chỉ cho Super Admin Mở khóa; ma trận cấp CSKH

### TC_KH_CT_074 - Kiểm tra vai trò IT vận hành mặc định trên màn Chi tiết TK Đã khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8-10
- **Tiền điều kiện:** Người dùng có vai trò mặc định IT vận hành (it.test@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Chỉnh sửa", "Mở khóa tài khoản", "Xóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: SRS không cấp IT vận hành các thao tác này

### TC_KH_CT_075 - Kiểm tra truy cập URL Chi tiết khi chưa đăng nhập

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS Đăng nhập 1.1
- **Tiền điều kiện:** Người dùng chưa đăng nhập. Biết URL Chi tiết của KH-A
- **Bước kiểm thử:**
  1. Mở trình duyệt ở chế độ ẩn danh
  2. Nhập URL Chi tiết của TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu khách hàng

### TC_KH_CT_076 - Kiểm tra dữ liệu bé chứa mã HTML/script không bị thực thi

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** huong-dan mục 2 bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hồ sơ đồng bộ từ MySpa có tên bé chứa thẻ "<img src=x onerror=alert(1)>"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở Chi tiết TK chính của hồ sơ trên
- **Kết quả mong muốn:**
  1. Tên bé hiển thị dạng văn bản nguyên văn
  2. Không có hộp thoại alert bật lên
- **Ghi chú:** Cần chuẩn bị dữ liệu qua MySpa test hoặc DB
