# VT_THEM - Thêm vai trò

> Module: **Quản lý vai trò** · Tổng: **82** testcase · File Excel: `../19_them_vai_tro.xlsx` · Sinh từ `_source/19_them_vai_tro.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_vai_tro.docx mục 3; pdr/srs_vai_tro.md; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md; Figma node 438-33816

**Tóm tắt:** Super Admin tạo vai trò mới với Tên (bắt buộc, max 50, không trùng không phân biệt hoa thường), Mô tả (max 255) và ít nhất 1 quyền; chọn quyền thao tác tự chọn quyền Xem, bỏ quyền Xem bỏ cả nhóm; không được kết hợp quyền nhân viên và quyền App KH. Vai trò mới xuất hiện đầu danh sách và trong dropdown vai trò của tài khoản nhân viên.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Danh sách quyền dùng theo ma trận phân quyền v1: 6 nhóm (Quản lý TK nhân viên, Quản lý TK khách hàng, Quản lý vai trò, Quản lý camera, Gán camera, App Khách hàng), 22 quyền nhân viên + 7 quyền App KH. Figma đang hiển thị danh sách quyền khác (Q-09).
3. Quyền "Xem chi tiết vai trò" mà SRS nhắc tới được gộp trong quyền #11 "Xem danh sách vai trò" của ma trận (ma trận không có quyền riêng).
4. Khi người dùng không có quyền truy cập trực tiếp URL, hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị trang không có quyền); SRS chưa mô tả cụ thể.
5. Lỗi vượt độ dài hiển thị khi Lưu (ô nhập không chặn ký tự); nếu ô chặn thì ghi nhận lại.
6. Kiểm tra trùng tên không phân biệt hoa thường nhưng có phân biệt dấu tiếng Việt.
7. Bộ đếm ký tự Mô tả có dạng "<số ký tự>/255".

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-08; Q-09; Q-14; Q-21; Q-01

**Thống kê:** Cao 20 · Trung bình 36 · Thấp 26

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_VT_THEM_001 | Điều hướng | Kiểm tra mở màn hình Thêm vai trò từ nút "Thêm vai trò" | Cao |
| TC_VT_THEM_002 | Điều hướng | Kiểm tra click "Hủy" quay về màn Quản lý vai trò và không lưu dữ liệu | Trung bình |
| TC_VT_THEM_003 | Điều hướng | Kiểm tra click icon X (drawer) / nút ← quay lại (màn riêng) không lưu dữ liệu | Trung bình |
| TC_VT_THEM_004 | Điều hướng | Kiểm tra breadcrumb "Quản lý vai trò" trên màn Thêm vai trò | Thấp |
| TC_VT_THEM_005 | Điều hướng | Kiểm tra nút Back trình duyệt khi đang nhập dữ liệu Thêm vai trò | Thấp |
| TC_VT_THEM_006 | Giao diện | Kiểm tra tiêu đề màn hình "Thêm vai trò" | Thấp |
| TC_VT_THEM_007 | Giao diện | Kiểm tra nhãn trường "Tên vai trò" có dấu * bắt buộc | Thấp |
| TC_VT_THEM_008 | Giao diện | Kiểm tra placeholder trường Tên vai trò | Thấp |
| TC_VT_THEM_009 | Giao diện | Kiểm tra nhãn trường "Mô tả vai trò" không có dấu bắt buộc | Thấp |
| TC_VT_THEM_010 | Giao diện | Kiểm tra placeholder trường Mô tả vai trò | Thấp |
| TC_VT_THEM_011 | Giao diện | Kiểm tra bộ đếm ký tự trường Mô tả ở trạng thái mặc định | Thấp |
| TC_VT_THEM_012 | Giao diện | Kiểm tra khu vực "Danh sách quyền" hiển thị theo nhóm | Thấp |
| TC_VT_THEM_013 | Giao diện | Kiểm tra dòng nhóm quyền hiển thị chữ in hoa trên nền xám | Thấp |
| TC_VT_THEM_014 | Giao diện | Kiểm tra danh sách nhóm và quyền đủ theo ma trận phân quyền | Trung bình |
| TC_VT_THEM_015 | Giao diện | Kiểm tra trạng thái mặc định tất cả checkbox quyền không được chọn | Trung bình |
| TC_VT_THEM_016 | Giao diện | Kiểm tra hiển thị nút "Hủy" | Thấp |
| TC_VT_THEM_017 | Giao diện | Kiểm tra hiển thị nút "Lưu" | Thấp |
| TC_VT_THEM_018 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra để trống Tên vai trò | Trung bình |
| TC_VT_THEM_019 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò chỉ gồm khoảng trắng | Trung bình |
| TC_VT_THEM_020 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò 1 ký tự (biên dưới hợp lệ) | Trung bình |
| TC_VT_THEM_021 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò 49 ký tự | Trung bình |
| TC_VT_THEM_022 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò 50 ký tự (biên trên) | Trung bình |
| TC_VT_THEM_023 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò 51 ký tự (vượt biên) | Trung bình |
| TC_VT_THEM_024 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò có khoảng trắng đầu và cuối | Trung bình |
| TC_VT_THEM_025 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng hoàn toàn với vai trò đã có | Trung bình |
| TC_VT_THEM_026 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng vai trò đã có nhưng khác chữ hoa/thường | Trung bình |
| TC_VT_THEM_027 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng vai trò đã có sau khi bỏ khoảng trắng đầu/cuối | Trung bình |
| TC_VT_THEM_028 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Super Admin" | Trung bình |
| TC_VT_THEM_029 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Khách hàng (chính)" | Trung bình |
| TC_VT_THEM_030 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Khách hàng (người thân)" | Trung bình |
| TC_VT_THEM_031 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò chỉ khác dấu tiếng Việt so với vai trò đã có | Thấp |
| TC_VT_THEM_032 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò chứa chữ số và ký tự đặc biệt | Thấp |
| TC_VT_THEM_033 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò chứa emoji | Thấp |
| TC_VT_THEM_034 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra lỗi inline của Tên vai trò tự xóa khi người dùng nhập lại | Trung bình |
| TC_VT_THEM_035 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra để trống Mô tả vai trò (không bắt buộc) | Trung bình |
| TC_VT_THEM_036 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra Mô tả vai trò 254 ký tự | Trung bình |
| TC_VT_THEM_037 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra Mô tả vai trò 255 ký tự (biên trên) | Trung bình |
| TC_VT_THEM_038 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra Mô tả vai trò 256 ký tự (vượt biên) | Trung bình |
| TC_VT_THEM_039 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra Mô tả vai trò có khoảng trắng đầu và cuối | Thấp |
| TC_VT_THEM_040 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra Mô tả vai trò có nhiều dòng (xuống dòng bằng Enter) | Thấp |
| TC_VT_THEM_041 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra bộ đếm ký tự cập nhật khi nhập Mô tả | Thấp |
| TC_VT_THEM_042 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra lưu khi chưa chọn quyền nào | Trung bình |
| TC_VT_THEM_043 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra lỗi "Vui lòng chọn ít nhất 1 quyền." tự xóa khi chọn 1 quyền | Thấp |
| TC_VT_THEM_044 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra tích checkbox nhóm chọn toàn bộ quyền trong nhóm | Cao |
| TC_VT_THEM_045 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra bỏ tích checkbox nhóm bỏ toàn bộ quyền trong nhóm | Cao |
| TC_VT_THEM_046 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra checkbox nhóm hiển thị trạng thái chọn một phần | Trung bình |
| TC_VT_THEM_047 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra click checkbox nhóm đang ở trạng thái chọn một phần | Thấp |
| TC_VT_THEM_048 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra tích tất cả quyền lẻ trong nhóm làm checkbox nhóm chuyển sang đã tích | Thấp |
| TC_VT_THEM_049 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra chọn quyền thao tác tự động chọn quyền Xem danh sách của nhóm (nhóm TK nhân viên) | Cao |
| TC_VT_THEM_050 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra chọn quyền thao tác tự động chọn quyền Xem danh sách của nhóm (nhóm Quản lý vai trò) | Trung bình |
| TC_VT_THEM_051 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra chọn quyền thao tác tự động chọn quyền Xem của nhóm Gán camera | Trung bình |
| TC_VT_THEM_052 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra bỏ quyền Xem danh sách bỏ toàn bộ quyền của nhóm | Cao |
| TC_VT_THEM_053 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra bỏ một quyền thao tác không ảnh hưởng quyền Xem danh sách | Trung bình |
| TC_VT_THEM_054 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra không cho chọn quyền App Khách hàng khi đã chọn quyền nhân viên | Cao |
| TC_VT_THEM_055 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra không cho chọn quyền nhân viên khi đã chọn quyền App Khách hàng | Cao |
| TC_VT_THEM_056 | Chức năng | Kiểm tra thêm vai trò thành công với đầy đủ dữ liệu hợp lệ | Cao |
| TC_VT_THEM_057 | Chức năng | Kiểm tra toast thành công tự đóng sau 3 giây | Thấp |
| TC_VT_THEM_058 | Chức năng | Kiểm tra thêm vai trò với dữ liệu hợp lệ tối thiểu (chỉ Tên và 1 quyền) | Cao |
| TC_VT_THEM_059 | Chức năng | Kiểm tra thêm vai trò với toàn bộ 22 quyền nhân viên | Trung bình |
| TC_VT_THEM_060 | Chức năng | Kiểm tra thêm vai trò chỉ gồm quyền App Khách hàng | Trung bình |
| TC_VT_THEM_061 | Chức năng | Kiểm tra dữ liệu vai trò mới được lưu đúng ở màn Chi tiết | Cao |
| TC_VT_THEM_062 | Chức năng | Kiểm tra cột Tài khoản của vai trò vừa tạo | Thấp |
| TC_VT_THEM_063 | Chức năng | Kiểm tra lưu thông tin audit khi thêm vai trò | Trung bình |
| TC_VT_THEM_064 | Chức năng | Kiểm tra double click nút "Lưu" chỉ tạo 1 vai trò | Trung bình |
| TC_VT_THEM_065 | Chức năng | Kiểm tra nhấn F5 sau khi thêm thành công không tạo trùng | Thấp |
| TC_VT_THEM_066 | Chức năng | Kiểm tra mở lại màn Thêm vai trò sau khi Hủy không giữ dữ liệu cũ | Thấp |
| TC_VT_THEM_067 | Luồng nghiệp vụ | Kiểm tra vai trò mới xuất hiện trong dropdown Vai trò hệ thống của drawer Thêm tài khoản nhân viên | Cao |
| TC_VT_THEM_068 | Luồng nghiệp vụ | Kiểm tra vai trò mới xuất hiện trong dropdown Vai trò hệ thống của drawer Chỉnh sửa tài khoản nhân viên | Cao |
| TC_VT_THEM_069 | Luồng nghiệp vụ | Kiểm tra vai trò mới xuất hiện trong bộ lọc Vai trò hệ thống của Danh sách nhân viên | Thấp |
| TC_VT_THEM_070 | Luồng nghiệp vụ | Kiểm tra NV được gán vai trò mới thấy đúng menu theo quyền | Cao |
| TC_VT_THEM_071 | Luồng nghiệp vụ | Kiểm tra NV được gán vai trò mới không thấy nút thao tác không được cấp | Cao |
| TC_VT_THEM_072 | Luồng nghiệp vụ | Kiểm tra vai trò chỉ gồm quyền App KH không xuất hiện trong dropdown vai trò nhân viên | Trung bình |
| TC_VT_THEM_073 | Ngoại lệ | Kiểm tra mất kết nối mạng khi click Lưu | Trung bình |
| TC_VT_THEM_074 | Ngoại lệ | Kiểm tra 2 Super Admin cùng thêm vai trò trùng tên | Trung bình |
| TC_VT_THEM_075 | Ngoại lệ | Kiểm tra lưu vai trò khi tài khoản thao tác vừa bị khóa | Trung bình |
| TC_VT_THEM_076 | Phân quyền | Kiểm tra Super Admin thấy nút "Thêm vai trò" | Cao |
| TC_VT_THEM_077 | Phân quyền | Kiểm tra IT vận hành không thấy nút "Thêm vai trò" | Cao |
| TC_VT_THEM_078 | Phân quyền | Kiểm tra truy cập trực tiếp URL Thêm vai trò khi không có quyền Thêm | Cao |
| TC_VT_THEM_079 | Phân quyền | Kiểm tra truy cập URL Thêm vai trò khi chưa đăng nhập | Cao |
| TC_VT_THEM_080 | Bảo mật | Kiểm tra nhập mã script (XSS) vào Tên vai trò | Cao |
| TC_VT_THEM_081 | Bảo mật | Kiểm tra nhập mã HTML/script (XSS) vào Mô tả vai trò | Cao |
| TC_VT_THEM_082 | Bảo mật | Kiểm tra nhập chuỗi SQL injection vào Tên vai trò | Trung bình |

## Chi tiết

### TC_VT_THEM_001 - Kiểm tra mở màn hình Thêm vai trò từ nút "Thêm vai trò"

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.2 bước 1; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Thêm vai trò"
- **Ghi chú:** Chờ xác nhận Q-08: SRS ghi lúc drawer, lúc màn riêng, lúc popup; Figma có cả 2 phương án (màn riêng và drawer).

### TC_VT_THEM_002 - Kiểm tra click "Hủy" quay về màn Quản lý vai trò và không lưu dữ liệu

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Hủy"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Quay về màn hình Quản lý vai trò
  2. Không có vai trò "Vai trò Kiểm thử Hủy" trong danh sách

### TC_VT_THEM_003 - Kiểm tra click icon X (drawer) / nút ← quay lại (màn riêng) không lưu dữ liệu

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #4; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử X"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click icon X (hoặc nút ← cạnh tiêu đề)
- **Kết quả mong muốn:**
  1. Quay về màn hình Quản lý vai trò
  2. Không có vai trò "Vai trò Kiểm thử X" trong danh sách

### TC_VT_THEM_004 - Kiểm tra breadcrumb "Quản lý vai trò" trên màn Thêm vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Click mục "Quản lý vai trò" trên breadcrumb
- **Kết quả mong muốn:**
  1. Quay về màn hình Quản lý vai trò

### TC_VT_THEM_005 - Kiểm tra nút Back trình duyệt khi đang nhập dữ liệu Thêm vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Back"
  5. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Rời màn Thêm vai trò, quay về màn Quản lý vai trò
  2. Không tạo vai trò "Vai trò Kiểm thử Back"
- **Ghi chú:** SRS chỉ mô tả popup cảnh báo thoát cho chức năng Chỉnh sửa; nếu Thêm cũng có popup thì cần bổ sung SRS.

### TC_VT_THEM_006 - Kiểm tra tiêu đề màn hình "Thêm vai trò"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.3; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Tiêu đề hiển thị "Thêm vai trò"

### TC_VT_THEM_007 - Kiểm tra nhãn trường "Tên vai trò" có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #1; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Nhãn "Tên vai trò" có dấu * màu đỏ

### TC_VT_THEM_008 - Kiểm tra placeholder trường Tên vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Ô Tên vai trò trống, hiển thị placeholder "Nhập tên vai trò"

### TC_VT_THEM_009 - Kiểm tra nhãn trường "Mô tả vai trò" không có dấu bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Nhãn "Mô tả vai trò" không có dấu *
- **Ghi chú:** Figma ghi nhãn là "Mô tả".

### TC_VT_THEM_010 - Kiểm tra placeholder trường Mô tả vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Ô Mô tả trống, hiển thị placeholder "Nhập mô tả ở đây"
- **Ghi chú:** Figma ghi "Nhập mô tả tại đây...".

### TC_VT_THEM_011 - Kiểm tra bộ đếm ký tự trường Mô tả ở trạng thái mặc định

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Bộ đếm ký tự hiển thị "0/255"
- **Ghi chú:** Giả định định dạng bộ đếm là "<số ký tự>/255".

### TC_VT_THEM_012 - Kiểm tra khu vực "Danh sách quyền" hiển thị theo nhóm

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 1; 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Danh sách quyền hiển thị theo từng nhóm, mỗi nhóm có dòng tiêu đề nhóm kèm checkbox nhóm và các dòng quyền bên dưới

### TC_VT_THEM_013 - Kiểm tra dòng nhóm quyền hiển thị chữ in hoa trên nền xám

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 2.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Tên nhóm hiển thị chữ in hoa
  2. Dòng nhóm có nền xám

### TC_VT_THEM_014 - Kiểm tra danh sách nhóm và quyền đủ theo ma trận phân quyền

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #3; Ma trận
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Đối chiếu danh sách nhóm và quyền với ma trận
- **Kết quả mong muốn:**
  1. Hiển thị đủ 6 nhóm, 29 quyền, tên quyền đúng ma trận
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị nhóm "Giám sát và camera" (PTZ, Playback...) và "Quản trị hệ thống" (Zalo OA...).

### TC_VT_THEM_015 - Kiểm tra trạng thái mặc định tất cả checkbox quyền không được chọn

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 1; 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Tất cả checkbox nhóm và checkbox quyền ở trạng thái không tích

### TC_VT_THEM_016 - Kiểm tra hiển thị nút "Hủy"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy"

### TC_VT_THEM_017 - Kiểm tra hiển thị nút "Lưu"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #5; Figma 438-33816
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Lưu" (màu nâu chủ đạo)

### TC_VT_THEM_018 - Kiểm tra để trống Tên vai trò

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Để trống Tên vai trò
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline chữ đỏ dưới ô Tên vai trò: "Tên vai trò không được để trống."
  2. Không tạo vai trò
- **Ghi chú:** Chờ xác nhận Q-14 nếu nút Lưu bị disable khi chưa nhập Tên.

### TC_VT_THEM_019 - Kiểm tra Tên vai trò chỉ gồm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "     (5 dấu cách)"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò không được để trống."
  2. Không tạo vai trò
- **Ghi chú:** Theo quy tắc chung: trim trước khi kiểm tra.

### TC_VT_THEM_020 - Kiểm tra Tên vai trò 1 ký tự (biên dưới hợp lệ)

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Q"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Vai trò "Q" hiển thị đầu danh sách

### TC_VT_THEM_021 - Kiểm tra Tên vai trò 49 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò Kiểm thử độ dài bốn mươi chín ký tự abcde"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Tên lưu đủ 49 ký tự
- **Ghi chú:** Chuỗi test có đúng 49 ký tự (đếm lại trước khi chạy).

### TC_VT_THEM_022 - Kiểm tra Tên vai trò 50 ký tự (biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò Kiểm thử độ dài năm mươi ký tự abcdefghijk"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Tên lưu đủ 50 ký tự, không bị cắt
- **Ghi chú:** Chuỗi test có đúng 50 ký tự (đếm lại trước khi chạy).

### TC_VT_THEM_023 - Kiểm tra Tên vai trò 51 ký tự (vượt biên)

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò Kiểm thử độ dài năm mươi mốt ký tự abcdefgh"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò không được vượt quá 50 ký tự."
  2. Không tạo vai trò
- **Ghi chú:** Chuỗi test có đúng 51 ký tự. Nếu ô nhập chặn không cho gõ ký tự thứ 51 thì ghi nhận hành vi và xác nhận với BA.

### TC_VT_THEM_024 - Kiểm tra Tên vai trò có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "   Vai trò Kiểm thử Trim   "
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Tên được lưu là "Vai trò Kiểm thử Trim" (đã bỏ khoảng trắng đầu/cuối)

### TC_VT_THEM_025 - Kiểm tra Tên vai trò trùng hoàn toàn với vai trò đã có

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò Kiểm thử 01"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò

### TC_VT_THEM_026 - Kiểm tra Tên vai trò trùng vai trò đã có nhưng khác chữ hoa/thường

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "VAI TRÒ KIỂM THỬ 01"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò
- **Ghi chú:** Kiểm tra trùng không phân biệt hoa thường.

### TC_VT_THEM_027 - Kiểm tra Tên vai trò trùng vai trò đã có sau khi bỏ khoảng trắng đầu/cuối

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "  Vai trò Kiểm thử 01  "
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò

### TC_VT_THEM_028 - Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Super Admin"

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "super admin"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò
- **Ghi chú:** Ma trận #12: không trùng tên vai trò hệ thống.

### TC_VT_THEM_029 - Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Khách hàng (chính)"

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Khách hàng (chính)"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò

### TC_VT_THEM_030 - Kiểm tra Tên vai trò trùng tên vai trò hệ thống "Khách hàng (người thân)"

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Khách hàng (người thân)"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không tạo vai trò

### TC_VT_THEM_031 - Kiểm tra Tên vai trò chỉ khác dấu tiếng Việt so với vai trò đã có

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai tro Kiem thu 01"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công." (không coi là trùng)
- **Ghi chú:** Giả định kiểm tra trùng chỉ không phân biệt hoa thường, có phân biệt dấu (SRS chung chỉ nói hoa thường).

### TC_VT_THEM_032 - Kiểm tra Tên vai trò chứa chữ số và ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò #01 - IT/CSKH (test) & @"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Tên hiển thị đúng nguyên văn ở danh sách
- **Ghi chú:** SRS không giới hạn bộ ký tự cho Tên vai trò; giả định cho phép.

### TC_VT_THEM_033 - Kiểm tra Tên vai trò chứa emoji

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #1; srs_chung
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Vai trò Kiểm thử 😀"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống xử lý nhất quán: lưu thành công và hiển thị đúng emoji, hoặc báo lỗi rõ ràng; không lỗi máy chủ
- **Ghi chú:** SRS chưa quy định; ghi nhận kết quả để xác nhận với BA.

### TC_VT_THEM_034 - Kiểm tra lỗi inline của Tên vai trò tự xóa khi người dùng nhập lại

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Để trống Tên vai trò
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
  7. Nhập Tên vai trò "Vai trò Kiểm thử 12"
- **Kết quả mong muốn:**
  1. Sau bước 6: hiển thị lỗi "Tên vai trò không được để trống."
  2. Sau bước 7: lỗi dưới ô Tên vai trò biến mất

### TC_VT_THEM_035 - Kiểm tra để trống Mô tả vai trò (không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Để trống Mô tả
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Cột Mô tả của vai trò mới để trống

### TC_VT_THEM_036 - Kiểm tra Mô tả vai trò 254 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Nhập Mô tả: "<chuỗi 254 ký tự>"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Mô tả lưu đủ 254 ký tự
- **Ghi chú:** Sinh chuỗi đúng 254 ký tự.

### TC_VT_THEM_037 - Kiểm tra Mô tả vai trò 255 ký tự (biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Nhập Mô tả: "<chuỗi 255 ký tự>"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Mô tả lưu đủ 255 ký tự, không bị cắt
- **Ghi chú:** Sinh chuỗi đúng 255 ký tự.

### TC_VT_THEM_038 - Kiểm tra Mô tả vai trò 256 ký tự (vượt biên)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Nhập Mô tả: "<chuỗi 256 ký tự>"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Mô tả vai trò không được vượt quá 255 ký tự."
  2. Không tạo vai trò
- **Ghi chú:** Nếu ô nhập chặn ký tự thứ 256 thì ghi nhận hành vi và xác nhận với BA.

### TC_VT_THEM_039 - Kiểm tra Mô tả vai trò có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Nhập Mô tả: "   Mô tả có khoảng trắng   "
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Mô tả được lưu là "Mô tả có khoảng trắng"

### TC_VT_THEM_040 - Kiểm tra Mô tả vai trò có nhiều dòng (xuống dòng bằng Enter)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 3; 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mô tả"
  5. Nhập Mô tả: "Dòng 1<Enter>Dòng 2"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Mô tả hiển thị ở Chi tiết giữ đúng 2 dòng
- **Ghi chú:** Giả định textarea cho phép xuống dòng.

### TC_VT_THEM_041 - Kiểm tra bộ đếm ký tự cập nhật khi nhập Mô tả

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Mô tả "Mô tả test" (10 ký tự)
  5. Xóa bớt 4 ký tự
- **Kết quả mong muốn:**
  1. Sau bước 4: bộ đếm hiển thị "10/255"
  2. Sau bước 5: bộ đếm hiển thị "6/255"

### TC_VT_THEM_042 - Kiểm tra lưu khi chưa chọn quyền nào

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Không quyền"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới Danh sách phân quyền: "Vui lòng chọn ít nhất 1 quyền."
  2. Không tạo vai trò

### TC_VT_THEM_043 - Kiểm tra lỗi "Vui lòng chọn ít nhất 1 quyền." tự xóa khi chọn 1 quyền

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử 13"
  5. Click nút "Lưu"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Sau bước 5: hiển thị lỗi dưới Danh sách phân quyền
  2. Sau bước 6: lỗi biến mất

### TC_VT_THEM_044 - Kiểm tra tích checkbox nhóm chọn toàn bộ quyền trong nhóm

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích checkbox nhóm "QUẢN LÝ CAMERA"
- **Kết quả mong muốn:**
  1. 5 quyền trong nhóm Quản lý camera đều được tích
  2. Checkbox nhóm ở trạng thái đã tích
  3. Các nhóm khác không thay đổi

### TC_VT_THEM_045 - Kiểm tra bỏ tích checkbox nhóm bỏ toàn bộ quyền trong nhóm

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích checkbox nhóm "QUẢN LÝ CAMERA"
  5. Bỏ tích checkbox nhóm "QUẢN LÝ CAMERA"
- **Kết quả mong muốn:**
  1. Toàn bộ 5 quyền trong nhóm Quản lý camera bị bỏ tích
  2. Checkbox nhóm ở trạng thái không tích

### TC_VT_THEM_046 - Kiểm tra checkbox nhóm hiển thị trạng thái chọn một phần

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Xem danh sách và chi tiết camera" trong nhóm QUẢN LÝ CAMERA
- **Kết quả mong muốn:**
  1. Checkbox nhóm "QUẢN LÝ CAMERA" hiển thị trạng thái chọn một phần (dấu "–")

### TC_VT_THEM_047 - Kiểm tra click checkbox nhóm đang ở trạng thái chọn một phần

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Xem danh sách và chi tiết camera"
  5. Click checkbox nhóm "QUẢN LÝ CAMERA"
- **Kết quả mong muốn:**
  1. Toàn bộ quyền trong nhóm được tích
  2. Checkbox nhóm chuyển sang trạng thái đã tích
- **Ghi chú:** Giả định click ở trạng thái một phần sẽ chọn tất cả; SRS chưa mô tả.

### TC_VT_THEM_048 - Kiểm tra tích tất cả quyền lẻ trong nhóm làm checkbox nhóm chuyển sang đã tích

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Lần lượt tích 2 quyền của nhóm "GÁN CAMERA"
- **Kết quả mong muốn:**
  1. Checkbox nhóm "GÁN CAMERA" chuyển sang trạng thái đã tích

### TC_VT_THEM_049 - Kiểm tra chọn quyền thao tác tự động chọn quyền Xem danh sách của nhóm (nhóm TK nhân viên)

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Thêm tài khoản nhân viên" (quyền Xem danh sách đang không tích)
- **Kết quả mong muốn:**
  1. Quyền "Xem danh sách và chi tiết tài khoản nhân viên" tự động được tích
  2. Quyền "Thêm tài khoản nhân viên" được tích

### TC_VT_THEM_050 - Kiểm tra chọn quyền thao tác tự động chọn quyền Xem danh sách của nhóm (nhóm Quản lý vai trò)

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Xóa vai trò"
- **Kết quả mong muốn:**
  1. Quyền "Xem danh sách vai trò" tự động được tích

### TC_VT_THEM_051 - Kiểm tra chọn quyền thao tác tự động chọn quyền Xem của nhóm Gán camera

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Cấu hình xem camera (gán/gỡ camera, khung giờ, thời hạn)"
- **Kết quả mong muốn:**
  1. Quyền "Xem cấu hình gán camera" tự động được tích

### TC_VT_THEM_052 - Kiểm tra bỏ quyền Xem danh sách bỏ toàn bộ quyền của nhóm

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Thêm tài khoản khách hàng" và "Khóa / Mở khóa tài khoản khách hàng"
  5. Bỏ tích quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Toàn bộ quyền của nhóm QUẢN LÝ TÀI KHOẢN KHÁCH HÀNG bị bỏ tích
  2. Checkbox nhóm ở trạng thái không tích

### TC_VT_THEM_053 - Kiểm tra bỏ một quyền thao tác không ảnh hưởng quyền Xem danh sách

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Thêm tài khoản khách hàng" (quyền Xem tự được tích)
  5. Bỏ tích quyền "Thêm tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Quyền "Xem danh sách và chi tiết tài khoản khách hàng" vẫn được tích

### TC_VT_THEM_054 - Kiểm tra không cho chọn quyền App Khách hàng khi đã chọn quyền nhân viên

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1 (Điều kiện đặc biệt)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  5. Tích quyền "Xem camera" trong nhóm APP KHÁCH HÀNG
- **Kết quả mong muốn:**
  1. Hệ thống không cho phép vai trò có đồng thời quyền nhân viên và quyền App Khách hàng (nhóm App Khách hàng bị disable hoặc báo lỗi khi Lưu)
- **Ghi chú:** Chờ xác nhận Q-21: SRS chưa mô tả cách chặn trên UI và nội dung thông báo.

### TC_VT_THEM_055 - Kiểm tra không cho chọn quyền nhân viên khi đã chọn quyền App Khách hàng

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Tích quyền "Xem camera" trong nhóm APP KHÁCH HÀNG
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Hệ thống không cho phép kết hợp 2 nhóm quyền (nhóm quyền nhân viên bị disable hoặc báo lỗi khi Lưu)
- **Ghi chú:** Chờ xác nhận Q-21.

### TC_VT_THEM_056 - Kiểm tra thêm vai trò thành công với đầy đủ dữ liệu hợp lệ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.2 bước 4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Thêm 01"
  5. Nhập Mô tả "Vai trò CSKH ca tối"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Tích quyền "Thêm tài khoản khách hàng"
  8. Tích quyền "Xem danh sách và chi tiết camera"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công." ở góc trên bên phải
  2. Đóng màn/drawer Thêm vai trò, tải lại màn Quản lý vai trò
  3. "Vai trò Kiểm thử Thêm 01" hiển thị ở dòng đầu danh sách
  4. Cột Số quyền hiển thị "3 Quyền"
  5. Cột Mô tả hiển thị "Vai trò CSKH ca tối"

### TC_VT_THEM_057 - Kiểm tra toast thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Toast"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
  7. Quan sát toast trong 5 giây
- **Kết quả mong muốn:**
  1. Toast "Thêm vai trò thành công." hiển thị góc trên bên phải
  2. Toast tự đóng sau khoảng 3 giây

### TC_VT_THEM_058 - Kiểm tra thêm vai trò với dữ liệu hợp lệ tối thiểu (chỉ Tên và 1 quyền)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Tối thiểu"
  5. Tích quyền "Xem danh sách và chi tiết camera"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Vai trò mới có "1 Quyền", Mô tả trống

### TC_VT_THEM_059 - Kiểm tra thêm vai trò với toàn bộ 22 quyền nhân viên

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2; Ma trận
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Đủ quyền"
  5. Tích checkbox của 5 nhóm quyền nhân viên
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Cột Số quyền hiển thị "22 Quyền"

### TC_VT_THEM_060 - Kiểm tra thêm vai trò chỉ gồm quyền App Khách hàng

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử App KH"
  5. Tích quyền "Xem thông tin cá nhân mẹ-bé" và "Xem camera"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công."
  2. Cột Số quyền hiển thị "2 Quyền"
- **Ghi chú:** SRS 3.1 mô tả chức năng là tạo vai trò nhân viên nhưng điều kiện đặc biệt cho phép chọn nhóm quyền App KH. Cần BA xác nhận có cho tạo vai trò khách hàng mới không.

### TC_VT_THEM_061 - Kiểm tra dữ liệu vai trò mới được lưu đúng ở màn Chi tiết

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.2 bước 4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Lưu"
  5. Nhập Mô tả "Kiểm tra lưu dữ liệu"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Tích quyền "Xem danh sách và chi tiết camera"
  8. Click nút "Lưu"
  9. Click tên "Vai trò Kiểm thử Lưu"
- **Kết quả mong muốn:**
  1. Tên vai trò "Vai trò Kiểm thử Lưu"
  2. Mô tả "Kiểm tra lưu dữ liệu"
  3. Đúng 2 quyền đã chọn được tích, các quyền khác không tích

### TC_VT_THEM_062 - Kiểm tra cột Tài khoản của vai trò vừa tạo

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 1.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Rỗng"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cột Tài khoản của vai trò mới để trống (chưa gán tài khoản)

### TC_VT_THEM_063 - Kiểm tra lưu thông tin audit khi thêm vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Audit Log
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Audit"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
  7. Kiểm tra bản ghi vai trò trong CSDL/API
- **Kết quả mong muốn:**
  1. Người tạo = sa.test01@momora.vn
  2. Thời gian tạo = thời điểm lưu theo giờ server GMT+7
  3. Người cập nhật/Thời gian cập nhật có giá trị theo quy ước hệ thống
- **Ghi chú:** UI không hiển thị thông tin audit; kiểm tra qua DB/API.

### TC_VT_THEM_064 - Kiểm tra double click nút "Lưu" chỉ tạo 1 vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Double"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nhanh 2 lần liên tiếp nút "Lưu"
- **Kết quả mong muốn:**
  1. Chỉ có 1 vai trò "Vai trò Kiểm thử Double" được tạo
  2. Không hiển thị lỗi trùng tên cho lần click thứ 2 làm người dùng hiểu nhầm

### TC_VT_THEM_065 - Kiểm tra nhấn F5 sau khi thêm thành công không tạo trùng

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử F5"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
  7. Nhấn F5
- **Kết quả mong muốn:**
  1. Danh sách chỉ có 1 vai trò "Vai trò Kiểm thử F5"

### TC_VT_THEM_066 - Kiểm tra mở lại màn Thêm vai trò sau khi Hủy không giữ dữ liệu cũ

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Cũ"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Hủy"
  7. Click nút "Thêm vai trò"
- **Kết quả mong muốn:**
  1. Ô Tên vai trò và Mô tả trống
  2. Tất cả checkbox quyền không được chọn

### TC_VT_THEM_067 - Kiểm tra vai trò mới xuất hiện trong dropdown Vai trò hệ thống của drawer Thêm tài khoản nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1 (Điều kiện đầu ra)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Super Admin đã tạo vai trò "Vai trò Kiểm thử Mới" (quyền: Xem danh sách và chi tiết TK khách hàng)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
  3. Click "Thêm tài khoản"
  4. Mở dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown có giá trị "Vai trò Kiểm thử Mới"

### TC_VT_THEM_068 - Kiểm tra vai trò mới xuất hiện trong dropdown Vai trò hệ thống của drawer Chỉnh sửa tài khoản nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1 (Điều kiện đầu ra)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Super Admin đã tạo vai trò "Vai trò Kiểm thử Mới" (quyền: Xem danh sách và chi tiết TK khách hàng). Tồn tại NV nv.test02@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
  3. Click icon Chỉnh sửa của nv.test02@momora.vn
  4. Mở dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown có giá trị "Vai trò Kiểm thử Mới"

### TC_VT_THEM_069 - Kiểm tra vai trò mới xuất hiện trong bộ lọc Vai trò hệ thống của Danh sách nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Super Admin đã tạo vai trò "Vai trò Kiểm thử Mới" (quyền: Xem danh sách và chi tiết TK khách hàng)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
  3. Mở dropdown lọc Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Bộ lọc có giá trị "Vai trò Kiểm thử Mới"
- **Ghi chú:** Giả định bộ lọc lấy danh sách vai trò động.

### TC_VT_THEM_070 - Kiểm tra NV được gán vai trò mới thấy đúng menu theo quyền

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Super Admin đã tạo vai trò "Vai trò Kiểm thử Mới" (quyền: Xem danh sách và chi tiết TK khách hàng). NV nv.test02@momora.vn được gán vai trò này
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.test02@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị menu Quản lý tài khoản > "Tài khoản khách hàng"
  2. Không hiển thị "Tài khoản nhân viên", "Quản lý vai trò", "Quản lý camera"

### TC_VT_THEM_071 - Kiểm tra NV được gán vai trò mới không thấy nút thao tác không được cấp

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Super Admin đã tạo vai trò "Vai trò Kiểm thử Mới" (quyền: Xem danh sách và chi tiết TK khách hàng). NV nv.test02@momora.vn được gán vai trò này
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.test02@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm tài khoản người thân"
  2. Không có tác vụ Chỉnh sửa, Khóa, Xóa

### TC_VT_THEM_072 - Kiểm tra vai trò chỉ gồm quyền App KH không xuất hiện trong dropdown vai trò nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #6 (chỉ hiển thị vai trò nhân viên)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Đã tạo vai trò "Vai trò Kiểm thử App KH" chỉ gồm quyền App Khách hàng
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
  3. Click "Thêm tài khoản"
  4. Mở dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown không có "Vai trò Kiểm thử App KH"
- **Ghi chú:** Phụ thuộc câu trả lời về việc tạo vai trò App KH (xem TC tạo vai trò App KH).

### TC_VT_THEM_073 - Kiểm tra mất kết nối mạng khi click Lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Mạng"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Ngắt kết nối mạng
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Không đóng màn Thêm vai trò, dữ liệu đã nhập được giữ nguyên
  3. Kết nối lại mạng và Lưu: tạo thành công

### TC_VT_THEM_074 - Kiểm tra 2 Super Admin cùng thêm vai trò trùng tên

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Có 2 Super Admin sa.test01 và sa.test02 trên 2 trình duyệt
- **Bước kiểm thử:**
  1. Trình duyệt A và B: mở màn Thêm vai trò, nhập Tên "Vai trò Kiểm thử Song song", tích 1 quyền
  2. Trình duyệt A: click Lưu
  3. Trình duyệt B: click Lưu
- **Kết quả mong muốn:**
  1. Trình duyệt A: thêm thành công
  2. Trình duyệt B: hiển thị lỗi "Tên vai trò đã tồn tại."
  3. Hệ thống chỉ có 1 vai trò tên này

### TC_VT_THEM_075 - Kiểm tra lưu vai trò khi tài khoản thao tác vừa bị khóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test. Có Super Admin thứ 2 sa.test02
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử Khóa"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Super Admin sa.test02 khóa tài khoản sa.test01
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Phiên đăng nhập của sa.test01 bị hủy, chuyển về màn hình Đăng nhập
  2. Vai trò không được tạo

### TC_VT_THEM_076 - Kiểm tra Super Admin thấy nút "Thêm vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút "Thêm vai trò"

### TC_VT_THEM_077 - Kiểm tra IT vận hành không thấy nút "Thêm vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12
- **Tiền điều kiện:** NV nv.it01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.it01@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm vai trò"
- **Ghi chú:** Chờ xác nhận Q-01 về quyền xem danh sách vai trò của IT vận hành.

### TC_VT_THEM_078 - Kiểm tra truy cập trực tiếp URL Thêm vai trò khi không có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò". Đã biết URL màn Thêm vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Dán URL màn Thêm vai trò, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chặn truy cập, không hiển thị form Thêm vai trò
  2. Gọi API tạo vai trò trả về lỗi 403
- **Ghi chú:** Nếu Thêm vai trò là drawer không có URL riêng thì kiểm tra bằng gọi API trực tiếp.

### TC_VT_THEM_079 - Kiểm tra truy cập URL Thêm vai trò khi chưa đăng nhập

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung
- **Tiền điều kiện:** Chưa đăng nhập. Đã biết URL màn Thêm vai trò
- **Bước kiểm thử:**
  1. Mở trình duyệt ẩn danh
  2. Dán URL màn Thêm vai trò, nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập

### TC_VT_THEM_080 - Kiểm tra nhập mã script (XSS) vào Tên vai trò

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan Bước 5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "<script>alert('xss')</script>"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
  7. Quan sát danh sách vai trò, Chi tiết vai trò, dropdown Vai trò ở drawer Thêm tài khoản nhân viên
- **Kết quả mong muốn:**
  1. Không xuất hiện hộp thoại alert ở bất kỳ màn nào
  2. Tên hiển thị nguyên văn dạng chuỗi ký tự

### TC_VT_THEM_081 - Kiểm tra nhập mã HTML/script (XSS) vào Mô tả vai trò

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan Bước 5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò "Vai trò Kiểm thử XSS"
  5. Nhập Mô tả: "<img src=x onerror=alert('xss')>"
  6. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  7. Click nút "Lưu"
  8. Hover vào mô tả ở danh sách để mở tooltip
- **Kết quả mong muốn:**
  1. Không thực thi script ở cột Mô tả và tooltip
  2. Mô tả hiển thị nguyên văn

### TC_VT_THEM_082 - Kiểm tra nhập chuỗi SQL injection vào Tên vai trò

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** huong-dan Bước 5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Chưa tồn tại vai trò trùng tên dữ liệu test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Nhập Tên vai trò: "Test' OR '1'='1"
  5. Tích chọn quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm vai trò thành công." và tên lưu nguyên văn, hoặc báo lỗi validation rõ ràng
  2. Không lỗi máy chủ, không ảnh hưởng dữ liệu vai trò khác
