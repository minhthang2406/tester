# VT_DS - Xem danh sách vai trò

> Module: **Quản lý vai trò** · Tổng: **57** testcase · File Excel: `../17_xem_danh_sach_vai_tro.xlsx` · Sinh từ `_source/17_xem_danh_sach_vai_tro.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_vai_tro.docx mục 1; pdr/srs_vai_tro.md; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md; Figma node 438-34494, 416-50152

**Tóm tắt:** Super Admin (và vai trò được cấp quyền Xem danh sách vai trò) xem bảng vai trò gồm tên, mô tả (2 dòng + tooltip), số quyền, avatar tài khoản thuộc vai trò; từ đây mở Thêm, Chi tiết, Chỉnh sửa, Xóa. 3 vai trò mặc định không xóa được.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Danh sách quyền dùng theo ma trận phân quyền v1: 6 nhóm (Quản lý TK nhân viên, Quản lý TK khách hàng, Quản lý vai trò, Quản lý camera, Gán camera, App Khách hàng), 22 quyền nhân viên + 7 quyền App KH. Figma đang hiển thị danh sách quyền khác (Q-09).
3. Quyền "Xem chi tiết vai trò" mà SRS nhắc tới được gộp trong quyền #11 "Xem danh sách vai trò" của ma trận (ma trận không có quyền riêng).
4. Khi người dùng không có quyền truy cập trực tiếp URL, hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị trang không có quyền); SRS chưa mô tả cụ thể.
5. Tài khoản Đã khóa vẫn được tính là thuộc vai trò khi hiển thị avatar.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-09; Q-24; Q-25

**Thống kê:** Cao 17 · Trung bình 18 · Thấp 22

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_VT_DS_001 | Điều hướng | Kiểm tra khả năng điều hướng tới màn hình Quản lý vai trò từ Sidebar | Cao |
| TC_VT_DS_002 | Điều hướng | Kiểm tra truy cập trực tiếp URL màn hình Quản lý vai trò khi đã đăng nhập Super Admin | Trung bình |
| TC_VT_DS_003 | Điều hướng | Kiểm tra click Tên vai trò (hyperlink) mở màn hình Chi tiết vai trò | Cao |
| TC_VT_DS_004 | Điều hướng | Kiểm tra click icon Sửa trên dòng vai trò | Cao |
| TC_VT_DS_005 | Điều hướng | Kiểm tra click nút "Thêm vai trò" mở màn hình Thêm vai trò | Cao |
| TC_VT_DS_006 | Điều hướng | Kiểm tra click icon Xóa trên dòng vai trò không gán tài khoản | Cao |
| TC_VT_DS_007 | Giao diện | Kiểm tra tiêu đề màn hình Quản lý vai trò | Thấp |
| TC_VT_DS_008 | Giao diện | Kiểm tra badge số lượng vai trò cạnh tiêu đề | Thấp |
| TC_VT_DS_009 | Giao diện | Kiểm tra hiển thị nút "Thêm vai trò" | Thấp |
| TC_VT_DS_010 | Giao diện | Kiểm tra cột Vai trò hiển thị tên vai trò dạng hyperlink | Thấp |
| TC_VT_DS_011 | Giao diện | Kiểm tra cột Mô tả với mô tả ngắn (không quá 2 dòng) | Trung bình |
| TC_VT_DS_012 | Giao diện | Kiểm tra cột Mô tả cắt mô tả dài quá 2 dòng | Trung bình |
| TC_VT_DS_013 | Giao diện | Kiểm tra tooltip hiển thị mô tả đầy đủ khi hover mô tả bị cắt | Trung bình |
| TC_VT_DS_014 | Giao diện | Kiểm tra cột Mô tả khi vai trò không có mô tả | Thấp |
| TC_VT_DS_015 | Giao diện | Kiểm tra cột Số quyền hiển thị "[N] Quyền" đúng số quyền đang bật | Trung bình |
| TC_VT_DS_016 | Giao diện | Kiểm tra cột Số quyền của vai trò Super Admin | Trung bình |
| TC_VT_DS_017 | Giao diện | Kiểm tra cột Số quyền của vai trò Khách hàng (chính) | Thấp |
| TC_VT_DS_018 | Giao diện | Kiểm tra cột Số quyền của vai trò Khách hàng (người thân) | Thấp |
| TC_VT_DS_019 | Giao diện | Kiểm tra cột Tài khoản khi vai trò có 4 tài khoản | Trung bình |
| TC_VT_DS_020 | Giao diện | Kiểm tra cột Tài khoản khi vai trò có đúng 5 tài khoản (biên) | Trung bình |
| TC_VT_DS_021 | Giao diện | Kiểm tra cột Tài khoản khi vai trò có 6 tài khoản (vượt biên) | Trung bình |
| TC_VT_DS_022 | Giao diện | Kiểm tra cột Tài khoản khi vai trò chưa gán tài khoản nào | Thấp |
| TC_VT_DS_023 | Giao diện | Kiểm tra tooltip danh sách họ tên khi vai trò có 10 tài khoản | Thấp |
| TC_VT_DS_024 | Giao diện | Kiểm tra tooltip danh sách họ tên tối đa 10 tên khi vai trò có 11 tài khoản | Thấp |
| TC_VT_DS_025 | Giao diện | Kiểm tra avatar tài khoản Đã khóa thuộc vai trò có được tính | Thấp |
| TC_VT_DS_026 | Giao diện | Kiểm tra cột Tác vụ hiển thị icon Sửa và icon Xóa ở vai trò không mặc định | Trung bình |
| TC_VT_DS_027 | Chức năng | Kiểm tra vai trò mặc định "Super Admin" luôn có trong danh sách | Trung bình |
| TC_VT_DS_028 | Chức năng | Kiểm tra vai trò mặc định "Khách hàng (chính)" luôn có trong danh sách | Trung bình |
| TC_VT_DS_029 | Chức năng | Kiểm tra vai trò mặc định "Khách hàng (người thân)" luôn có trong danh sách | Trung bình |
| TC_VT_DS_030 | Chức năng | Kiểm tra vai trò mặc định "Super Admin" không cho phép xóa trên danh sách | Cao |
| TC_VT_DS_031 | Chức năng | Kiểm tra vai trò mặc định "Khách hàng (chính)" không cho phép xóa trên danh sách | Cao |
| TC_VT_DS_032 | Chức năng | Kiểm tra vai trò mặc định "Khách hàng (người thân)" không cho phép xóa trên danh sách | Cao |
| TC_VT_DS_033 | Chức năng | Kiểm tra icon Sửa hiển thị ở vai trò mặc định (cho phép sửa mô tả) | Trung bình |
| TC_VT_DS_034 | Chức năng | Kiểm tra sắp xếp mặc định: vai trò tạo mới nhất ở đầu danh sách | Trung bình |
| TC_VT_DS_035 | Chức năng | Kiểm tra phân trang mặc định 20 bản ghi/trang | Trung bình |
| TC_VT_DS_036 | Chức năng | Kiểm tra chọn hiển thị 10 bản ghi/trang | Thấp |
| TC_VT_DS_037 | Chức năng | Kiểm tra chọn hiển thị 50 bản ghi/trang | Thấp |
| TC_VT_DS_038 | Chức năng | Kiểm tra chọn hiển thị 100 bản ghi/trang | Thấp |
| TC_VT_DS_039 | Chức năng | Kiểm tra chuyển trang bằng nút > và < | Thấp |
| TC_VT_DS_040 | Chức năng | Kiểm tra phân trang khi số vai trò nhỏ hơn số bản ghi/trang | Thấp |
| TC_VT_DS_041 | Chức năng | Kiểm tra danh sách cập nhật vai trò do người khác vừa tạo sau khi tải lại trang | Thấp |
| TC_VT_DS_042 | Ngoại lệ | Kiểm tra mất kết nối mạng khi tải màn hình Quản lý vai trò | Trung bình |
| TC_VT_DS_043 | Phân quyền | Kiểm tra menu Quản lý vai trò hiển thị với vai trò có quyền "Xem danh sách vai trò" | Cao |
| TC_VT_DS_044 | Phân quyền | Kiểm tra menu Quản lý vai trò bị ẩn với vai trò không có quyền "Xem danh sách vai trò" | Cao |
| TC_VT_DS_045 | Phân quyền | Kiểm tra truy cập trực tiếp URL Quản lý vai trò khi không có quyền | Cao |
| TC_VT_DS_046 | Phân quyền | Kiểm tra truy cập URL Quản lý vai trò khi chưa đăng nhập | Cao |
| TC_VT_DS_047 | Phân quyền | Kiểm tra nút "Thêm vai trò" bị ẩn khi không có quyền Thêm vai trò | Cao |
| TC_VT_DS_048 | Phân quyền | Kiểm tra icon Xóa bị ẩn khi không có quyền Xóa vai trò | Cao |
| TC_VT_DS_049 | Phân quyền | Kiểm tra icon Sửa bị ẩn khi không có quyền chỉnh sửa vai trò | Cao |
| TC_VT_DS_050 | Phân quyền | Kiểm tra vai trò IT vận hành xem được danh sách vai trò nhưng không có thao tác | Cao |
| TC_VT_DS_051 | Phân quyền | Kiểm tra vai trò CSKH không thấy menu Quản lý vai trò | Cao |
| TC_VT_DS_052 | Phân quyền | Kiểm tra tài khoản chưa có vai trò không thấy menu Quản lý vai trò | Trung bình |
| TC_VT_DS_053 | Tương thích | Kiểm tra hiển thị màn hình Quản lý vai trò trên màn hình độ phân giải 1440px | Thấp |
| TC_VT_DS_054 | Tương thích | Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Google Chrome (bản mới nhất) | Thấp |
| TC_VT_DS_055 | Tương thích | Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Microsoft Edge (bản mới nhất) | Thấp |
| TC_VT_DS_056 | Tương thích | Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Mozilla Firefox (bản mới nhất) | Thấp |
| TC_VT_DS_057 | Tương thích | Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Safari (bản mới nhất, macOS) | Thấp |

## Chi tiết

### TC_VT_DS_001 - Kiểm tra khả năng điều hướng tới màn hình Quản lý vai trò từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Quản lý vai trò với bảng Danh sách vai trò
  2. Menu Quản lý vai trò trên Sidebar ở trạng thái được chọn

### TC_VT_DS_002 - Kiểm tra truy cập trực tiếp URL màn hình Quản lý vai trò khi đã đăng nhập Super Admin

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Copy URL màn hình Quản lý vai trò
  3. Mở tab mới, dán URL và nhấn Enter
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Quản lý vai trò, dữ liệu giống tab ban đầu

### TC_VT_DS_003 - Kiểm tra click Tên vai trò (hyperlink) mở màn hình Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.2; 1.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết vai trò của "Vai trò Kiểm thử 01"
  2. Tên, mô tả, danh sách quyền hiển thị đúng dữ liệu đã lưu

### TC_VT_DS_004 - Kiểm tra click icon Sửa trên dòng vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.2; 4.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Sửa (bút chì) trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình của "Vai trò Kiểm thử 01" ở chế độ chỉnh sửa (các trường Tên, Mô tả, checkbox quyền cho phép thao tác)
- **Ghi chú:** Chờ xác nhận: SRS 1.2 ghi icon Sửa mở màn Chi tiết vai trò, SRS 4.2 ghi chuyển đến màn Chỉnh sửa vai trò. TC viết theo 4.2.

### TC_VT_DS_005 - Kiểm tra click nút "Thêm vai trò" mở màn hình Thêm vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.2; 3.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình/drawer "Thêm vai trò"
  2. Danh sách quyền hiển thị theo nhóm, tất cả ở trạng thái không chọn
- **Ghi chú:** Chờ xác nhận Q-08: SRS lúc ghi drawer, lúc ghi chuyển sang màn; Figma có cả 2 phương án.

### TC_VT_DS_006 - Kiểm tra click icon Xóa trên dòng vai trò không gán tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.2; 5.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa (thùng rác) trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị popup "Xóa vai trò"
- **Ghi chú:** SRS 5.1 ghi "Xóa vai trò" nằm trong menu tác vụ; Figma hiển thị icon trực tiếp trên dòng.

### TC_VT_DS_007 - Kiểm tra tiêu đề màn hình Quản lý vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #1; Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Tiêu đề màn hình hiển thị "Quản lý vai trò"

### TC_VT_DS_008 - Kiểm tra badge số lượng vai trò cạnh tiêu đề

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 5 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Đếm số dòng vai trò trên bảng (tất cả các trang)
- **Kết quả mong muốn:**
  1. Badge cạnh tiêu đề hiển thị đúng tổng số vai trò (5)
- **Ghi chú:** Chờ xác nhận Q-24: SRS không mô tả badge; Figma hiển thị "04" trong khi bảng có 5 dòng.

### TC_VT_DS_009 - Kiểm tra hiển thị nút "Thêm vai trò"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #2; Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Thêm vai trò" có icon "+" hiển thị ở góc phải phía trên bảng

### TC_VT_DS_010 - Kiểm tra cột Vai trò hiển thị tên vai trò dạng hyperlink

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Vai trò"
- **Kết quả mong muốn:**
  1. Tiêu đề cột "Vai trò"
  2. Tên "Vai trò Kiểm thử 01" hiển thị dạng hyperlink (gạch chân/đổi màu khi hover, con trỏ dạng bàn tay)

### TC_VT_DS_011 - Kiểm tra cột Mô tả với mô tả ngắn (không quá 2 dòng)

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 02" có mô tả 30 ký tự "Mô tả ngắn cho vai trò test 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Mô tả" của "Vai trò Kiểm thử 02"
- **Kết quả mong muốn:**
  1. Tiêu đề cột "Mô tả"
  2. Hiển thị đầy đủ "Mô tả ngắn cho vai trò test 02", không có dấu "…"

### TC_VT_DS_012 - Kiểm tra cột Mô tả cắt mô tả dài quá 2 dòng

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 03" có mô tả 255 ký tự (dài hơn 2 dòng của cột)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Mô tả" của "Vai trò Kiểm thử 03"
- **Kết quả mong muốn:**
  1. Mô tả hiển thị tối đa 2 dòng
  2. Cuối dòng thứ 2 hiển thị "…"

### TC_VT_DS_013 - Kiểm tra tooltip hiển thị mô tả đầy đủ khi hover mô tả bị cắt

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 03" có mô tả 255 ký tự
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Hover chuột vào mô tả của "Vai trò Kiểm thử 03"
- **Kết quả mong muốn:**
  1. Tooltip hiển thị đầy đủ 255 ký tự mô tả, đúng nội dung đã lưu

### TC_VT_DS_014 - Kiểm tra cột Mô tả khi vai trò không có mô tả

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 04" không có mô tả
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Mô tả" của "Vai trò Kiểm thử 04"
- **Kết quả mong muốn:**
  1. Ô Mô tả để trống, không hiển thị "null"/"undefined"
- **Ghi chú:** Giả định hiển thị trống (SRS không quy định; có thể là "-").

### TC_VT_DS_015 - Kiểm tra cột Số quyền hiển thị "[N] Quyền" đúng số quyền đang bật

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Số quyền" của "Vai trò Kiểm thử 01"
  4. Click tên vai trò, đếm số quyền đang được tích
- **Kết quả mong muốn:**
  1. Tiêu đề cột "Số quyền"
  2. Hiển thị "3 Quyền"
  3. Số quyền khớp với số checkbox quyền đang tích ở Chi tiết vai trò

### TC_VT_DS_016 - Kiểm tra cột Số quyền của vai trò Super Admin

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1; Ma trận - Tổng số quyền
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Số quyền" của "Super Admin"
- **Kết quả mong muốn:**
  1. Hiển thị "22 Quyền" (toàn bộ quyền nhân viên theo ma trận)
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền".

### TC_VT_DS_017 - Kiểm tra cột Số quyền của vai trò Khách hàng (chính)

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.1; Ma trận - Tổng số quyền
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Số quyền" của "Khách hàng (chính)"
- **Kết quả mong muốn:**
  1. Hiển thị "7 Quyền" (toàn bộ quyền App Khách hàng theo ma trận)
- **Ghi chú:** Chờ xác nhận Q-09.

### TC_VT_DS_018 - Kiểm tra cột Số quyền của vai trò Khách hàng (người thân)

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.1; Ma trận - Tổng số quyền
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Số quyền" của "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. Hiển thị "2 Quyền" (Xem thông tin cá nhân mẹ-bé, Xem camera theo ma trận)
- **Ghi chú:** Chờ xác nhận Q-09.

### TC_VT_DS_019 - Kiểm tra cột Tài khoản khi vai trò có 4 tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 05" đang gán cho 4 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tài khoản" của "Vai trò Kiểm thử 05"
- **Kết quả mong muốn:**
  1. Tiêu đề cột "Tài khoản"
  2. Hiển thị 4 avatar
  3. Không hiển thị "+N"

### TC_VT_DS_020 - Kiểm tra cột Tài khoản khi vai trò có đúng 5 tài khoản (biên)

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 06" đang gán cho đúng 5 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tài khoản" của "Vai trò Kiểm thử 06"
- **Kết quả mong muốn:**
  1. Hiển thị 5 avatar
  2. Không hiển thị "+N"

### TC_VT_DS_021 - Kiểm tra cột Tài khoản khi vai trò có 6 tài khoản (vượt biên)

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 07" đang gán cho 6 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tài khoản" của "Vai trò Kiểm thử 07"
- **Kết quả mong muốn:**
  1. Hiển thị 5 avatar
  2. Sau avatar thứ 5 hiển thị "+1"

### TC_VT_DS_022 - Kiểm tra cột Tài khoản khi vai trò chưa gán tài khoản nào

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tài khoản" của "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Ô Tài khoản để trống, không hiển thị avatar và không hiển thị "+0"

### TC_VT_DS_023 - Kiểm tra tooltip danh sách họ tên khi vai trò có 10 tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 08" đang gán cho đúng 10 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Hover chuột vào vùng avatar của "Vai trò Kiểm thử 08"
- **Kết quả mong muốn:**
  1. Tooltip hiển thị đủ 10 họ tên tài khoản thuộc vai trò

### TC_VT_DS_024 - Kiểm tra tooltip danh sách họ tên tối đa 10 tên khi vai trò có 11 tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 09" đang gán cho 11 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Hover chuột vào vùng avatar của "Vai trò Kiểm thử 09"
- **Kết quả mong muốn:**
  1. Tooltip hiển thị tối đa 10 họ tên
  2. Không hiển thị họ tên thứ 11
- **Ghi chú:** SRS chỉ ghi "tối đa 10 tên", chưa nói có dòng "và N người khác" hay không.

### TC_VT_DS_025 - Kiểm tra avatar tài khoản Đã khóa thuộc vai trò có được tính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 10" gán cho 2 TK Hoạt động và 1 TK Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tài khoản" của "Vai trò Kiểm thử 10"
  4. Hover vùng avatar
- **Kết quả mong muốn:**
  1. Hiển thị 3 avatar (gồm cả TK Đã khóa)
  2. Tooltip có đủ 3 họ tên
- **Ghi chú:** Giả định TK Đã khóa vẫn thuộc vai trò (SRS 5.1 tính cả TK Đã khóa khi chặn xóa). Cần xác nhận cách hiển thị.

### TC_VT_DS_026 - Kiểm tra cột Tác vụ hiển thị icon Sửa và icon Xóa ở vai trò không mặc định

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột "Tác vụ" của "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Tiêu đề cột "Tác vụ"
  2. Hiển thị icon Sửa (bút chì)
  3. Hiển thị icon Xóa (thùng rác) màu đỏ, cho phép click

### TC_VT_DS_027 - Kiểm tra vai trò mặc định "Super Admin" luôn có trong danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Tìm dòng "Super Admin" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị dòng vai trò "Super Admin"

### TC_VT_DS_028 - Kiểm tra vai trò mặc định "Khách hàng (chính)" luôn có trong danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Tìm dòng "Khách hàng (chính)" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị dòng vai trò "Khách hàng (chính)"

### TC_VT_DS_029 - Kiểm tra vai trò mặc định "Khách hàng (người thân)" luôn có trong danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Tìm dòng "Khách hàng (người thân)" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị dòng vai trò "Khách hàng (người thân)"

### TC_VT_DS_030 - Kiểm tra vai trò mặc định "Super Admin" không cho phép xóa trên danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 1.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của dòng "Super Admin"
  4. Thử click vào vị trí icon Xóa (nếu có)
- **Kết quả mong muốn:**
  1. Icon Xóa bị ẩn hoặc hiển thị mờ (disable)
  2. Click không mở popup "Xóa vai trò"
- **Ghi chú:** SRS 5.1 ghi mục "Xóa vai trò" được ẩn; Figma hiển thị icon mờ (Q-24).

### TC_VT_DS_031 - Kiểm tra vai trò mặc định "Khách hàng (chính)" không cho phép xóa trên danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 1.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của dòng "Khách hàng (chính)"
  4. Thử click vào vị trí icon Xóa (nếu có)
- **Kết quả mong muốn:**
  1. Icon Xóa bị ẩn hoặc hiển thị mờ (disable)
  2. Click không mở popup "Xóa vai trò"
- **Ghi chú:** SRS 5.1 ghi mục "Xóa vai trò" được ẩn; Figma hiển thị icon mờ (Q-24).

### TC_VT_DS_032 - Kiểm tra vai trò mặc định "Khách hàng (người thân)" không cho phép xóa trên danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 1.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của dòng "Khách hàng (người thân)"
  4. Thử click vào vị trí icon Xóa (nếu có)
- **Kết quả mong muốn:**
  1. Icon Xóa bị ẩn hoặc hiển thị mờ (disable)
  2. Click không mở popup "Xóa vai trò"
- **Ghi chú:** SRS 5.1 ghi mục "Xóa vai trò" được ẩn; Figma hiển thị icon mờ (Q-24).

### TC_VT_DS_033 - Kiểm tra icon Sửa hiển thị ở vai trò mặc định (cho phép sửa mô tả)

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của "Super Admin", "Khách hàng (chính)", "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. Icon Sửa hiển thị và click được ở cả 3 vai trò mặc định

### TC_VT_DS_034 - Kiểm tra sắp xếp mặc định: vai trò tạo mới nhất ở đầu danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; srs_chung - Danh sách
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Tạo vai trò mới "Vai trò Kiểm thử Sắp xếp" với 1 quyền
  4. Quay lại màn hình Quản lý vai trò
- **Kết quả mong muốn:**
  1. "Vai trò Kiểm thử Sắp xếp" hiển thị ở dòng đầu tiên
  2. Các vai trò còn lại sắp xếp theo thời gian tạo giảm dần

### TC_VT_DS_035 - Kiểm tra phân trang mặc định 20 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.2; 1.4 #7
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 25 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát số dòng và bộ phân trang
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 20 vai trò
  2. Bộ chọn số bản ghi hiển thị "20/trang"
  3. Có trang 2 chứa 5 vai trò còn lại

### TC_VT_DS_036 - Kiểm tra chọn hiển thị 10 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 25 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Chọn "10/trang" ở bộ phân trang
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 10 vai trò
  2. Tổng có 3 trang

### TC_VT_DS_037 - Kiểm tra chọn hiển thị 50 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 60 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Chọn "50/trang" ở bộ phân trang
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 50 vai trò
  2. Trang 2 hiển thị 10 vai trò

### TC_VT_DS_038 - Kiểm tra chọn hiển thị 100 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 110 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Chọn "100/trang" ở bộ phân trang
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 100 vai trò
  2. Trang 2 hiển thị 10 vai trò

### TC_VT_DS_039 - Kiểm tra chuyển trang bằng nút > và <

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 25 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút > ở bộ phân trang
  4. Click nút <
- **Kết quả mong muốn:**
  1. Sau bước 3: hiển thị trang 2 với 5 vai trò, số trang 2 được đánh dấu
  2. Sau bước 4: quay lại trang 1 với 20 vai trò

### TC_VT_DS_040 - Kiểm tra phân trang khi số vai trò nhỏ hơn số bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2; Figma 416-50152
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Hệ thống có 5 vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát bộ phân trang
- **Kết quả mong muốn:**
  1. Chỉ có trang 1
  2. Nút > và < bị disable

### TC_VT_DS_041 - Kiểm tra danh sách cập nhật vai trò do người khác vừa tạo sau khi tải lại trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Có 2 Super Admin sa.test01 và sa.test02 đăng nhập trên 2 trình duyệt
- **Bước kiểm thử:**
  1. Trình duyệt A: đăng nhập sa.test01, mở màn Quản lý vai trò
  2. Trình duyệt B: đăng nhập sa.test02, tạo vai trò "Vai trò Kiểm thử Đồng thời"
  3. Trình duyệt A: nhấn F5
- **Kết quả mong muốn:**
  1. Trình duyệt A hiển thị "Vai trò Kiểm thử Đồng thời" ở đầu danh sách

### TC_VT_DS_042 - Kiểm tra mất kết nối mạng khi tải màn hình Quản lý vai trò

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Ngắt kết nối mạng (DevTools > Network > Offline)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." ở góc trên bên phải
  2. Toast tự đóng sau 3 giây

### TC_VT_DS_043 - Kiểm tra menu Quản lý vai trò hiển thị với vai trò có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11; srs_chung - Bố cục
- **Tiền điều kiện:** NV nv.xemvt@momora.vn có vai trò "Vai trò Xem VT" chỉ được cấp quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Quan sát Sidebar
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý vai trò"
  2. Mở được màn hình Quản lý vai trò, xem được danh sách

### TC_VT_DS_044 - Kiểm tra menu Quản lý vai trò bị ẩn với vai trò không có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11; srs_chung - Bố cục
- **Tiền điều kiện:** NV nv.khongvt@momora.vn có vai trò không được cấp quyền "Xem danh sách vai trò" (vd chỉ có quyền Xem danh sách TK khách hàng)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.khongvt@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu "Quản lý vai trò"

### TC_VT_DS_045 - Kiểm tra truy cập trực tiếp URL Quản lý vai trò khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11; srs_chung - Bố cục
- **Tiền điều kiện:** NV nv.khongvt@momora.vn không có quyền "Xem danh sách vai trò". Đã biết URL màn Quản lý vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.khongvt@momora.vn
  2. Dán URL màn hình Quản lý vai trò vào thanh địa chỉ, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chặn truy cập, không hiển thị danh sách vai trò
  2. Không lộ dữ liệu vai trò qua API (kiểm tra tab Network trả về lỗi 403)
- **Ghi chú:** Giả định cách chặn: chuyển về Trang chủ hoặc trang báo không có quyền.

### TC_VT_DS_046 - Kiểm tra truy cập URL Quản lý vai trò khi chưa đăng nhập

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung; SRS ĐN 1.1
- **Tiền điều kiện:** Chưa đăng nhập. Đã biết URL màn Quản lý vai trò
- **Bước kiểm thử:**
  1. Mở trình duyệt ẩn danh
  2. Dán URL màn hình Quản lý vai trò, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập

### TC_VT_DS_047 - Kiểm tra nút "Thêm vai trò" bị ẩn khi không có quyền Thêm vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.4 #2; Ma trận #12
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò", không có quyền "Thêm vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm vai trò"

### TC_VT_DS_048 - Kiểm tra icon Xóa bị ẩn khi không có quyền Xóa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #15
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò", không có quyền "Xóa vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của các vai trò
- **Kết quả mong muốn:**
  1. Không hiển thị icon Xóa ở bất kỳ dòng nào

### TC_VT_DS_049 - Kiểm tra icon Sửa bị ẩn khi không có quyền chỉnh sửa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #13, #14
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò", không có quyền "Chỉnh sửa mô tả vai trò" và "Phân quyền cho vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ của các vai trò
- **Kết quả mong muốn:**
  1. Không hiển thị icon Sửa ở bất kỳ dòng nào
  2. Tên vai trò vẫn là hyperlink mở Chi tiết vai trò ở chế độ chỉ xem

### TC_VT_DS_050 - Kiểm tra vai trò IT vận hành xem được danh sách vai trò nhưng không có thao tác

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11-#15
- **Tiền điều kiện:** NV nv.it01@momora.vn có vai trò mặc định IT vận hành (theo ma trận)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.it01@momora.vn
  2. Quan sát Sidebar
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý vai trò"
  2. Không có nút "Thêm vai trò", không có icon Sửa và Xóa
- **Ghi chú:** Chờ xác nhận Q-01: SRS Vai trò ghi tác nhân chỉ Super Admin; ma trận cấp quyền Xem danh sách vai trò cho IT vận hành.

### TC_VT_DS_051 - Kiểm tra vai trò CSKH không thấy menu Quản lý vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11
- **Tiền điều kiện:** NV nv.cskh01@momora.vn có vai trò mặc định CSKH (theo ma trận)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.cskh01@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu "Quản lý vai trò"

### TC_VT_DS_052 - Kiểm tra tài khoản chưa có vai trò không thấy menu Quản lý vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** NV nv.moi01@momora.vn vừa được tự tạo khi đăng nhập Google lần đầu, chưa có vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.moi01@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu "Quản lý vai trò"

### TC_VT_DS_053 - Kiểm tra hiển thị màn hình Quản lý vai trò trên màn hình độ phân giải 1440px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên màn hình độ phân giải 1440px
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng danh sách hiển thị đủ các cột Vai trò, Mô tả, Số quyền, Tài khoản, Tác vụ
  2. Không vỡ bố cục, không có thanh cuộn ngang trang
  3. Tooltip mô tả và tooltip avatar hoạt động

### TC_VT_DS_054 - Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Google Chrome (bản mới nhất)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên trình duyệt Google Chrome (bản mới nhất)
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng danh sách hiển thị đủ các cột Vai trò, Mô tả, Số quyền, Tài khoản, Tác vụ
  2. Không vỡ bố cục, không có thanh cuộn ngang trang
  3. Tooltip mô tả và tooltip avatar hoạt động

### TC_VT_DS_055 - Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Microsoft Edge (bản mới nhất)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên trình duyệt Microsoft Edge (bản mới nhất)
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng danh sách hiển thị đủ các cột Vai trò, Mô tả, Số quyền, Tài khoản, Tác vụ
  2. Không vỡ bố cục, không có thanh cuộn ngang trang
  3. Tooltip mô tả và tooltip avatar hoạt động

### TC_VT_DS_056 - Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Mozilla Firefox (bản mới nhất)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên trình duyệt Mozilla Firefox (bản mới nhất)
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng danh sách hiển thị đủ các cột Vai trò, Mô tả, Số quyền, Tài khoản, Tác vụ
  2. Không vỡ bố cục, không có thanh cuộn ngang trang
  3. Tooltip mô tả và tooltip avatar hoạt động

### TC_VT_DS_057 - Kiểm tra hiển thị màn hình Quản lý vai trò trên trình duyệt Safari (bản mới nhất, macOS)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên trình duyệt Safari (bản mới nhất, macOS)
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng danh sách hiển thị đủ các cột Vai trò, Mô tả, Số quyền, Tài khoản, Tác vụ
  2. Không vỡ bố cục, không có thanh cuộn ngang trang
  3. Tooltip mô tả và tooltip avatar hoạt động
