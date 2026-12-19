# VT_CT - Xem chi tiết vai trò

> Module: **Quản lý vai trò** · Tổng: **40** testcase · File Excel: `../18_xem_chi_tiet_vai_tro.xlsx` · Sinh từ `_source/18_xem_chi_tiet_vai_tro.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_vai_tro.docx mục 2; pdr/srs_vai_tro.md; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md; Figma node 438-34494

**Tóm tắt:** Màn Chi tiết hiển thị Tên, Mô tả và danh sách quyền theo nhóm (checkbox nhóm 3 trạng thái) ở chế độ chỉ xem; có nút Chỉnh sửa và Xóa (ẩn với vai trò mặc định / khi không có quyền).

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Danh sách quyền dùng theo ma trận phân quyền v1: 6 nhóm (Quản lý TK nhân viên, Quản lý TK khách hàng, Quản lý vai trò, Quản lý camera, Gán camera, App Khách hàng), 22 quyền nhân viên + 7 quyền App KH. Figma đang hiển thị danh sách quyền khác (Q-09).
3. Quyền "Xem chi tiết vai trò" mà SRS nhắc tới được gộp trong quyền #11 "Xem danh sách vai trò" của ma trận (ma trận không có quyền riêng).
4. Khi người dùng không có quyền truy cập trực tiếp URL, hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị trang không có quyền); SRS chưa mô tả cụ thể.
5. Màn Chi tiết có breadcrumb như màn Thêm vai trò trên Figma.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-04; Q-09

**Thống kê:** Cao 14 · Trung bình 14 · Thấp 12

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_VT_CT_001 | Điều hướng | Kiểm tra mở màn hình Chi tiết vai trò từ tên vai trò | Cao |
| TC_VT_CT_002 | Điều hướng | Kiểm tra nhấn F5 tại màn hình Chi tiết vai trò | Thấp |
| TC_VT_CT_003 | Điều hướng | Kiểm tra nút Back trình duyệt tại màn hình Chi tiết vai trò | Thấp |
| TC_VT_CT_004 | Điều hướng | Kiểm tra breadcrumb "Quản lý vai trò" tại màn hình Chi tiết vai trò | Thấp |
| TC_VT_CT_005 | Giao diện | Kiểm tra trường Tên vai trò hiển thị đúng giá trị đã lưu | Trung bình |
| TC_VT_CT_006 | Giao diện | Kiểm tra trường Tên vai trò ở chế độ xem là read-only | Trung bình |
| TC_VT_CT_007 | Giao diện | Kiểm tra trường Mô tả vai trò hiển thị đúng giá trị đã lưu | Trung bình |
| TC_VT_CT_008 | Giao diện | Kiểm tra trường Mô tả hiển thị đầy đủ mô tả 255 ký tự | Thấp |
| TC_VT_CT_009 | Giao diện | Kiểm tra trường Mô tả vai trò ở chế độ xem là read-only | Trung bình |
| TC_VT_CT_010 | Giao diện | Kiểm tra trường Mô tả khi vai trò không có mô tả | Thấp |
| TC_VT_CT_011 | Giao diện | Kiểm tra tên nhóm quyền hiển thị chữ in hoa | Thấp |
| TC_VT_CT_012 | Giao diện | Kiểm tra dòng nhóm quyền có nền xám | Thấp |
| TC_VT_CT_013 | Giao diện | Kiểm tra danh sách nhóm và quyền hiển thị đủ theo ma trận phân quyền | Trung bình |
| TC_VT_CT_014 | Giao diện | Kiểm tra checkbox các quyền đã được cấp ở trạng thái tích | Cao |
| TC_VT_CT_015 | Giao diện | Kiểm tra checkbox các quyền chưa được cấp ở trạng thái không tích | Cao |
| TC_VT_CT_016 | Giao diện | Kiểm tra checkbox nhóm ở trạng thái chọn tất cả | Trung bình |
| TC_VT_CT_017 | Giao diện | Kiểm tra checkbox nhóm ở trạng thái không chọn khi nhóm không có quyền nào | Trung bình |
| TC_VT_CT_018 | Giao diện | Kiểm tra checkbox nhóm ở trạng thái chọn một phần | Trung bình |
| TC_VT_CT_019 | Giao diện | Kiểm tra checkbox quyền ở chế độ xem không cho thay đổi | Trung bình |
| TC_VT_CT_020 | Giao diện | Kiểm tra hiển thị nút "Chỉnh sửa" | Thấp |
| TC_VT_CT_021 | Giao diện | Kiểm tra hiển thị nút "Xóa" ở vai trò không mặc định | Thấp |
| TC_VT_CT_022 | Giao diện | Kiểm tra nút "Hủy" disable khi chưa có thay đổi | Thấp |
| TC_VT_CT_023 | Giao diện | Kiểm tra nút "Lưu" disable khi chưa có thay đổi | Thấp |
| TC_VT_CT_024 | Chức năng | Kiểm tra click "Chỉnh sửa" chuyển sang chế độ chỉnh sửa | Cao |
| TC_VT_CT_025 | Chức năng | Kiểm tra số quyền đang tích ở Chi tiết khớp "[N] Quyền" ở danh sách | Trung bình |
| TC_VT_CT_026 | Chức năng | Kiểm tra Chi tiết vai trò Super Admin có toàn bộ quyền nhân viên | Cao |
| TC_VT_CT_027 | Chức năng | Kiểm tra Chi tiết vai trò Khách hàng (chính) có toàn bộ quyền App Khách hàng | Cao |
| TC_VT_CT_028 | Chức năng | Kiểm tra Chi tiết vai trò Khách hàng (người thân) có đúng quyền theo ma trận | Trung bình |
| TC_VT_CT_029 | Chức năng | Kiểm tra Chi tiết vai trò mặc định "Super Admin" không có nút Xóa | Cao |
| TC_VT_CT_030 | Chức năng | Kiểm tra Chi tiết vai trò mặc định "Khách hàng (chính)" không có nút Xóa | Cao |
| TC_VT_CT_031 | Chức năng | Kiểm tra Chi tiết vai trò mặc định "Khách hàng (người thân)" không có nút Xóa | Cao |
| TC_VT_CT_032 | Ngoại lệ | Kiểm tra truy cập URL Chi tiết vai trò với mã vai trò không tồn tại | Trung bình |
| TC_VT_CT_033 | Ngoại lệ | Kiểm tra mở lại Chi tiết vai trò sau khi vai trò bị người khác xóa | Trung bình |
| TC_VT_CT_034 | Ngoại lệ | Kiểm tra mất kết nối mạng khi mở Chi tiết vai trò | Thấp |
| TC_VT_CT_035 | Phân quyền | Kiểm tra vai trò chỉ có quyền Xem danh sách vai trò mở được Chi tiết vai trò | Cao |
| TC_VT_CT_036 | Phân quyền | Kiểm tra nút "Chỉnh sửa" bị ẩn khi không có quyền chỉnh sửa vai trò | Cao |
| TC_VT_CT_037 | Phân quyền | Kiểm tra nút "Xóa" bị ẩn khi không có quyền Xóa vai trò | Cao |
| TC_VT_CT_038 | Phân quyền | Kiểm tra truy cập trực tiếp URL Chi tiết vai trò khi không có quyền | Cao |
| TC_VT_CT_039 | Phân quyền | Kiểm tra truy cập URL Chi tiết vai trò khi chưa đăng nhập | Cao |
| TC_VT_CT_040 | Phân quyền | Kiểm tra vai trò IT vận hành xem Chi tiết vai trò ở chế độ chỉ xem | Trung bình |

## Chi tiết

### TC_VT_CT_001 - Kiểm tra mở màn hình Chi tiết vai trò từ tên vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 2.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết vai trò của "Vai trò Kiểm thử 01" ở chế độ xem

### TC_VT_CT_002 - Kiểm tra nhấn F5 tại màn hình Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Nhấn F5
- **Kết quả mong muốn:**
  1. Vẫn hiển thị Chi tiết của "Vai trò Kiểm thử 01" với dữ liệu đúng

### TC_VT_CT_003 - Kiểm tra nút Back trình duyệt tại màn hình Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Quay lại màn hình Quản lý vai trò

### TC_VT_CT_004 - Kiểm tra breadcrumb "Quản lý vai trò" tại màn hình Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 438-34494
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click mục "Quản lý vai trò" trên breadcrumb
- **Kết quả mong muốn:**
  1. Quay lại màn hình Quản lý vai trò
- **Ghi chú:** Giả định màn Chi tiết có breadcrumb như màn Thêm vai trò trên Figma.

### TC_VT_CT_005 - Kiểm tra trường Tên vai trò hiển thị đúng giá trị đã lưu

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Trường Tên vai trò hiển thị "Vai trò Kiểm thử 01"

### TC_VT_CT_006 - Kiểm tra trường Tên vai trò ở chế độ xem là read-only

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click vào trường Tên vai trò và thử nhập ký tự
- **Kết quả mong muốn:**
  1. Không nhập/sửa được Tên vai trò

### TC_VT_CT_007 - Kiểm tra trường Mô tả vai trò hiển thị đúng giá trị đã lưu

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Trường Mô tả hiển thị đầy đủ "Vai trò dùng cho kiểm thử"

### TC_VT_CT_008 - Kiểm tra trường Mô tả hiển thị đầy đủ mô tả 255 ký tự

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 03" có mô tả 255 ký tự
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 03"
- **Kết quả mong muốn:**
  1. Mô tả hiển thị đủ 255 ký tự (không bị cắt "…"), có thể cuộn nếu vượt khung

### TC_VT_CT_009 - Kiểm tra trường Mô tả vai trò ở chế độ xem là read-only

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click vào trường Mô tả và thử nhập ký tự
- **Kết quả mong muốn:**
  1. Không nhập/sửa được Mô tả

### TC_VT_CT_010 - Kiểm tra trường Mô tả khi vai trò không có mô tả

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 04" không có mô tả
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 04"
- **Kết quả mong muốn:**
  1. Trường Mô tả để trống, không hiển thị "null"/"undefined"

### TC_VT_CT_011 - Kiểm tra tên nhóm quyền hiển thị chữ in hoa

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Quan sát các dòng nhóm quyền
- **Kết quả mong muốn:**
  1. Tên nhóm hiển thị in hoa (vd "QUẢN LÝ TÀI KHOẢN KHÁCH HÀNG")

### TC_VT_CT_012 - Kiểm tra dòng nhóm quyền có nền xám

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Quan sát các dòng nhóm quyền
- **Kết quả mong muốn:**
  1. Dòng nhóm quyền có nền màu xám, phân biệt với dòng quyền

### TC_VT_CT_013 - Kiểm tra danh sách nhóm và quyền hiển thị đủ theo ma trận phân quyền

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #3, #4; Ma trận
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Đối chiếu danh sách nhóm và quyền với ma trận phân quyền
- **Kết quả mong muốn:**
  1. Hiển thị đủ 6 nhóm và 29 quyền theo đúng tên trong ma trận
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị nhóm "Giám sát và camera", "Quản trị hệ thống" khác ma trận.

### TC_VT_CT_014 - Kiểm tra checkbox các quyền đã được cấp ở trạng thái tích

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 2.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Checkbox "Xem danh sách và chi tiết tài khoản khách hàng", "Thêm tài khoản khách hàng", "Xem danh sách và chi tiết camera" ở trạng thái tích

### TC_VT_CT_015 - Kiểm tra checkbox các quyền chưa được cấp ở trạng thái không tích

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 2.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Tất cả checkbox quyền còn lại (ngoài 3 quyền đã cấp) ở trạng thái không tích

### TC_VT_CT_016 - Kiểm tra checkbox nhóm ở trạng thái chọn tất cả

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 11" được cấp đủ 2 quyền của nhóm Gán camera
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 11"
  4. Quan sát checkbox nhóm "GÁN CAMERA"
- **Kết quả mong muốn:**
  1. Checkbox nhóm ở trạng thái đã tích (chọn tất cả)

### TC_VT_CT_017 - Kiểm tra checkbox nhóm ở trạng thái không chọn khi nhóm không có quyền nào

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Quan sát checkbox nhóm "QUẢN LÝ VAI TRÒ"
- **Kết quả mong muốn:**
  1. Checkbox nhóm ở trạng thái không tích

### TC_VT_CT_018 - Kiểm tra checkbox nhóm ở trạng thái chọn một phần

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #3; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Quan sát checkbox nhóm "QUẢN LÝ TÀI KHOẢN KHÁCH HÀNG" (có 2/5 quyền)
- **Kết quả mong muốn:**
  1. Checkbox nhóm hiển thị trạng thái chọn một phần (dấu "–")

### TC_VT_CT_019 - Kiểm tra checkbox quyền ở chế độ xem không cho thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 2.4 #3, #4 (Read-only)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click checkbox quyền "Xóa tài khoản khách hàng" (đang không tích)
  5. Click checkbox nhóm "QUẢN LÝ CAMERA"
- **Kết quả mong muốn:**
  1. Trạng thái các checkbox không thay đổi
  2. Nút Lưu không được enable

### TC_VT_CT_020 - Kiểm tra hiển thị nút "Chỉnh sửa"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.2 bước 2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị nút/icon "Chỉnh sửa"

### TC_VT_CT_021 - Kiểm tra hiển thị nút "Xóa" ở vai trò không mặc định

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.2 bước 2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị nút/icon "Xóa"

### TC_VT_CT_022 - Kiểm tra nút "Hủy" disable khi chưa có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Nút "Hủy" ở trạng thái disable (hoặc không hiển thị ở chế độ xem)

### TC_VT_CT_023 - Kiểm tra nút "Lưu" disable khi chưa có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable (hoặc không hiển thị ở chế độ xem)

### TC_VT_CT_024 - Kiểm tra click "Chỉnh sửa" chuyển sang chế độ chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 2.2 bước 2; 4.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Màn hình chuyển sang chế độ chỉnh sửa
  2. Tên, Mô tả, checkbox quyền cho phép thao tác
  3. Dữ liệu hiện tại được giữ nguyên

### TC_VT_CT_025 - Kiểm tra số quyền đang tích ở Chi tiết khớp "[N] Quyền" ở danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.4 #5; 2.4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Ghi nhận cột Số quyền của "Vai trò Kiểm thử 01"
  4. Click tên "Vai trò Kiểm thử 01" trên bảng
  5. Đếm số checkbox quyền đang tích
- **Kết quả mong muốn:**
  1. Số quyền đang tích = 3 = giá trị "3 Quyền" ở danh sách

### TC_VT_CT_026 - Kiểm tra Chi tiết vai trò Super Admin có toàn bộ quyền nhân viên

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; Ma trận
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Super Admin"
- **Kết quả mong muốn:**
  1. 22 quyền thuộc 5 nhóm quyền nhân viên đều tích
  2. 7 quyền nhóm APP KHÁCH HÀNG không tích

### TC_VT_CT_027 - Kiểm tra Chi tiết vai trò Khách hàng (chính) có toàn bộ quyền App Khách hàng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; Ma trận #23-#29
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Khách hàng (chính)"
- **Kết quả mong muốn:**
  1. 7 quyền nhóm APP KHÁCH HÀNG đều tích
  2. Không có quyền nhân viên nào được tích

### TC_VT_CT_028 - Kiểm tra Chi tiết vai trò Khách hàng (người thân) có đúng quyền theo ma trận

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 1.1; Ma trận #23, #29
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. Chỉ 2 quyền "Xem thông tin cá nhân mẹ-bé" và "Xem camera" được tích

### TC_VT_CT_029 - Kiểm tra Chi tiết vai trò mặc định "Super Admin" không có nút Xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 2.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Super Admin"
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Xóa" (hoặc nút bị disable)

### TC_VT_CT_030 - Kiểm tra Chi tiết vai trò mặc định "Khách hàng (chính)" không có nút Xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 2.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Khách hàng (chính)"
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Xóa" (hoặc nút bị disable)

### TC_VT_CT_031 - Kiểm tra Chi tiết vai trò mặc định "Khách hàng (người thân)" không có nút Xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 2.2; 5.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Xóa" (hoặc nút bị disable)

### TC_VT_CT_032 - Kiểm tra truy cập URL Chi tiết vai trò với mã vai trò không tồn tại

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Mở URL Chi tiết vai trò, thay mã vai trò bằng giá trị không tồn tại (vd 999999)
- **Kết quả mong muốn:**
  1. Hệ thống không hiển thị dữ liệu
  2. Hiển thị thông báo "Vai trò không còn tồn tại." hoặc chuyển về màn Quản lý vai trò
- **Ghi chú:** Giả định dùng cùng câu thông báo với ngoại lệ ở chức năng Chỉnh sửa; SRS chưa mô tả cho màn Chi tiết.

### TC_VT_CT_033 - Kiểm tra mở lại Chi tiết vai trò sau khi vai trò bị người khác xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Có 2 Super Admin sa.test01 và sa.test02
- **Bước kiểm thử:**
  1. Trình duyệt A: sa.test01 mở Chi tiết "Vai trò Kiểm thử 01"
  2. Trình duyệt B: sa.test02 xóa "Vai trò Kiểm thử 01"
  3. Trình duyệt A: nhấn F5
- **Kết quả mong muốn:**
  1. Hiển thị toast "Vai trò không còn tồn tại."
  2. Tải lại về màn Quản lý vai trò, không còn vai trò này
- **Ghi chú:** Giả định áp dụng ngoại lệ của chức năng Chỉnh sửa.

### TC_VT_CT_034 - Kiểm tra mất kết nối mạng khi mở Chi tiết vai trò

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Ngắt kết nối mạng
  4. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."

### TC_VT_CT_035 - Kiểm tra vai trò chỉ có quyền Xem danh sách vai trò mở được Chi tiết vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 2.1; Ma trận #11
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị Chi tiết vai trò ở chế độ chỉ xem

### TC_VT_CT_036 - Kiểm tra nút "Chỉnh sửa" bị ẩn khi không có quyền chỉnh sửa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #13, #14
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Chỉnh sửa"

### TC_VT_CT_037 - Kiểm tra nút "Xóa" bị ẩn khi không có quyền Xóa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #15
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Xóa"

### TC_VT_CT_038 - Kiểm tra truy cập trực tiếp URL Chi tiết vai trò khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11
- **Tiền điều kiện:** NV nv.khongvt@momora.vn không có quyền "Xem danh sách vai trò". Đã biết URL Chi tiết "Vai trò Kiểm thử 01"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.khongvt@momora.vn
  2. Dán URL Chi tiết vai trò vào thanh địa chỉ, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chặn truy cập, không hiển thị dữ liệu vai trò
  2. API trả về lỗi 403

### TC_VT_CT_039 - Kiểm tra truy cập URL Chi tiết vai trò khi chưa đăng nhập

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung
- **Tiền điều kiện:** Chưa đăng nhập. Đã biết URL Chi tiết "Vai trò Kiểm thử 01"
- **Bước kiểm thử:**
  1. Mở trình duyệt ẩn danh
  2. Dán URL Chi tiết vai trò, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập

### TC_VT_CT_040 - Kiểm tra vai trò IT vận hành xem Chi tiết vai trò ở chế độ chỉ xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #11-#15
- **Tiền điều kiện:** NV nv.it01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.it01@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01" trên bảng
- **Kết quả mong muốn:**
  1. Hiển thị Chi tiết vai trò
  2. Không có nút "Chỉnh sửa" và "Xóa"
- **Ghi chú:** Chờ xác nhận Q-01.
