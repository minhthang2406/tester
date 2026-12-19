# VT_SUA - Chỉnh sửa vai trò

> Module: **Quản lý vai trò** · Tổng: **71** testcase · File Excel: `../20_chinh_sua_vai_tro.xlsx` · Sinh từ `_source/20_chinh_sua_vai_tro.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_vai_tro.docx mục 4; pdr/srs_vai_tro.md; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md; Figma node 438-34494 (Chi tiết vai trò/ Edit)

**Tóm tắt:** Super Admin sửa Tên (trừ vai trò mặc định), Mô tả và danh sách quyền; kiểm tra như Thêm (trùng loại trừ chính nó), phải còn ít nhất 1 quyền. Quyền mới áp dụng cho mọi tài khoản thuộc vai trò khi họ tải lại trang/chuyển màn. Có cảnh báo khi rời màn chưa lưu.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Danh sách quyền dùng theo ma trận phân quyền v1: 6 nhóm (Quản lý TK nhân viên, Quản lý TK khách hàng, Quản lý vai trò, Quản lý camera, Gán camera, App Khách hàng), 22 quyền nhân viên + 7 quyền App KH. Figma đang hiển thị danh sách quyền khác (Q-09).
3. Quyền "Xem chi tiết vai trò" mà SRS nhắc tới được gộp trong quyền #11 "Xem danh sách vai trò" của ma trận (ma trận không có quyền riêng).
4. Khi người dùng không có quyền truy cập trực tiếp URL, hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị trang không có quyền); SRS chưa mô tả cụ thể.
5. Khi 2 người cùng sửa một vai trò, lần lưu sau ghi đè lần lưu trước.
6. Quyền "Chỉnh sửa mô tả vai trò" (#13) và "Phân quyền cho vai trò" (#14) được tách biệt trên UI.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-03; Q-04; Q-09; Q-21

**Thống kê:** Cao 31 · Trung bình 27 · Thấp 13

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_VT_SUA_001 | Điều hướng | Kiểm tra mở màn Chỉnh sửa vai trò từ icon Chỉnh sửa tại danh sách | Cao |
| TC_VT_SUA_002 | Điều hướng | Kiểm tra chuyển sang chế độ chỉnh sửa từ nút "Chỉnh sửa" tại Chi tiết vai trò | Cao |
| TC_VT_SUA_003 | Giao diện | Kiểm tra trường Tên vai trò hiển thị giá trị hiện tại và cho phép sửa | Trung bình |
| TC_VT_SUA_004 | Giao diện | Kiểm tra trường Mô tả hiển thị giá trị hiện tại và cho phép sửa | Trung bình |
| TC_VT_SUA_005 | Giao diện | Kiểm tra bộ đếm ký tự Mô tả hiển thị đúng số ký tự hiện tại | Thấp |
| TC_VT_SUA_006 | Giao diện | Kiểm tra checkbox quyền hiển thị theo dữ liệu đã lưu và cho phép thao tác | Trung bình |
| TC_VT_SUA_007 | Giao diện | Kiểm tra nút "Hủy" disable khi chưa có thay đổi | Thấp |
| TC_VT_SUA_008 | Giao diện | Kiểm tra nút "Lưu" disable khi chưa có thay đổi | Trung bình |
| TC_VT_SUA_009 | Giao diện | Kiểm tra nút "Hủy" enable khi có thay đổi | Thấp |
| TC_VT_SUA_010 | Giao diện | Kiểm tra nút "Lưu" enable khi có thay đổi | Trung bình |
| TC_VT_SUA_011 | Giao diện | Kiểm tra nút "Lưu" khi sửa rồi hoàn tác về giá trị ban đầu | Thấp |
| TC_VT_SUA_012 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra xóa trống Tên vai trò khi chỉnh sửa | Trung bình |
| TC_VT_SUA_013 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra Tên vai trò chỉ gồm khoảng trắng khi chỉnh sửa | Trung bình |
| TC_VT_SUA_014 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên vai trò 50 ký tự (biên trên) | Trung bình |
| TC_VT_SUA_015 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên vai trò 51 ký tự (vượt biên) | Trung bình |
| TC_VT_SUA_016 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên trùng tên vai trò khác | Trung bình |
| TC_VT_SUA_017 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên trùng vai trò khác nhưng khác chữ hoa/thường | Trung bình |
| TC_VT_SUA_018 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên trùng tên vai trò hệ thống "Super Admin" | Trung bình |
| TC_VT_SUA_019 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên chỉ đổi chữ hoa/thường của chính vai trò đang sửa | Trung bình |
| TC_VT_SUA_020 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên thêm khoảng trắng đầu/cuối vào tên của chính vai trò | Thấp |
| TC_VT_SUA_021 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra sửa Tên thành tên mới hợp lệ | Cao |
| TC_VT_SUA_022 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra giữ nguyên Tên của chính vai trò, chỉ sửa Mô tả | Cao |
| TC_VT_SUA_023 | Kiểm tra dữ liệu - Tên vai trò | Kiểm tra lỗi inline Tên vai trò tự xóa khi người dùng sửa lại | Thấp |
| TC_VT_SUA_024 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra sửa Mô tả 255 ký tự (biên trên) | Trung bình |
| TC_VT_SUA_025 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra sửa Mô tả 256 ký tự (vượt biên) | Trung bình |
| TC_VT_SUA_026 | Kiểm tra dữ liệu - Mô tả vai trò | Kiểm tra xóa trống Mô tả (không bắt buộc) | Trung bình |
| TC_VT_SUA_027 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra bỏ hết quyền rồi Lưu | Cao |
| TC_VT_SUA_028 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra bỏ quyền Xem danh sách bỏ toàn bộ quyền của nhóm khi chỉnh sửa | Cao |
| TC_VT_SUA_029 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra chọn quyền thao tác tự chọn quyền Xem khi chỉnh sửa | Cao |
| TC_VT_SUA_030 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra tích checkbox nhóm khi chỉnh sửa | Trung bình |
| TC_VT_SUA_031 | Kiểm tra dữ liệu - Danh sách quyền | Kiểm tra thêm quyền App Khách hàng vào vai trò đang có quyền nhân viên | Cao |
| TC_VT_SUA_032 | Chức năng | Kiểm tra sửa Mô tả thành công | Cao |
| TC_VT_SUA_033 | Chức năng | Kiểm tra thêm quyền cập nhật Số quyền ở danh sách | Cao |
| TC_VT_SUA_034 | Chức năng | Kiểm tra bớt quyền cập nhật Số quyền ở danh sách | Cao |
| TC_VT_SUA_035 | Chức năng | Kiểm tra toast cập nhật thành công tự đóng sau 3 giây | Thấp |
| TC_VT_SUA_036 | Chức năng | Kiểm tra click "Hủy" khôi phục dữ liệu và không lưu | Cao |
| TC_VT_SUA_037 | Chức năng | Kiểm tra double click nút "Lưu" khi chỉnh sửa | Thấp |
| TC_VT_SUA_038 | Chức năng | Kiểm tra lưu thông tin audit khi chỉnh sửa vai trò | Trung bình |
| TC_VT_SUA_039 | Chức năng | Kiểm tra Tên vai trò mặc định "Super Admin" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_040 | Chức năng | Kiểm tra danh sách quyền vai trò mặc định "Super Admin" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_041 | Chức năng | Kiểm tra sửa Mô tả vai trò mặc định "Super Admin" thành công | Cao |
| TC_VT_SUA_042 | Chức năng | Kiểm tra Tên vai trò mặc định "Khách hàng (chính)" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_043 | Chức năng | Kiểm tra danh sách quyền vai trò mặc định "Khách hàng (chính)" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_044 | Chức năng | Kiểm tra sửa Mô tả vai trò mặc định "Khách hàng (chính)" thành công | Cao |
| TC_VT_SUA_045 | Chức năng | Kiểm tra Tên vai trò mặc định "Khách hàng (người thân)" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_046 | Chức năng | Kiểm tra danh sách quyền vai trò mặc định "Khách hàng (người thân)" là read-only khi chỉnh sửa | Cao |
| TC_VT_SUA_047 | Chức năng | Kiểm tra sửa Mô tả vai trò mặc định "Khách hàng (người thân)" thành công | Cao |
| TC_VT_SUA_048 | Luồng nghiệp vụ | Kiểm tra thêm quyền có hiệu lực với NV thuộc vai trò sau khi tải lại trang | Cao |
| TC_VT_SUA_049 | Luồng nghiệp vụ | Kiểm tra bỏ quyền làm menu tương ứng bị ẩn với NV thuộc vai trò sau khi tải lại trang | Cao |
| TC_VT_SUA_050 | Luồng nghiệp vụ | Kiểm tra NV đang ở màn hình bị mất quyền khi chuyển màn kế tiếp | Cao |
| TC_VT_SUA_051 | Luồng nghiệp vụ | Kiểm tra bỏ quyền thao tác làm nút tương ứng bị ẩn | Cao |
| TC_VT_SUA_052 | Luồng nghiệp vụ | Kiểm tra quyền mới chưa áp dụng khi NV chưa tải lại trang hoặc chuyển màn | Thấp |
| TC_VT_SUA_053 | Luồng nghiệp vụ | Kiểm tra thay đổi quyền áp dụng cho mọi tài khoản thuộc vai trò | Cao |
| TC_VT_SUA_054 | Luồng nghiệp vụ | Kiểm tra đổi tên vai trò cập nhật ở Danh sách nhân viên | Trung bình |
| TC_VT_SUA_055 | Luồng nghiệp vụ | Kiểm tra đổi tên vai trò cập nhật trong dropdown Vai trò của drawer Thêm tài khoản nhân viên | Trung bình |
| TC_VT_SUA_056 | Ngoại lệ | Kiểm tra lưu khi vai trò đã bị người khác xóa | Trung bình |
| TC_VT_SUA_057 | Ngoại lệ | Kiểm tra popup cảnh báo khi click menu khác lúc có thay đổi chưa lưu | Trung bình |
| TC_VT_SUA_058 | Ngoại lệ | Kiểm tra đồng ý thoát tại popup cảnh báo dữ liệu chưa lưu | Trung bình |
| TC_VT_SUA_059 | Ngoại lệ | Kiểm tra hủy thoát tại popup cảnh báo dữ liệu chưa lưu | Trung bình |
| TC_VT_SUA_060 | Ngoại lệ | Kiểm tra popup cảnh báo khi click Back trình duyệt lúc có thay đổi chưa lưu | Thấp |
| TC_VT_SUA_061 | Ngoại lệ | Kiểm tra cảnh báo khi đóng tab hoặc nhấn F5 lúc có thay đổi chưa lưu | Thấp |
| TC_VT_SUA_062 | Ngoại lệ | Kiểm tra rời màn khi không có thay đổi thì không hiện popup cảnh báo | Thấp |
| TC_VT_SUA_063 | Ngoại lệ | Kiểm tra 2 Super Admin cùng chỉnh sửa một vai trò | Thấp |
| TC_VT_SUA_064 | Ngoại lệ | Kiểm tra mất kết nối mạng khi Lưu chỉnh sửa | Trung bình |
| TC_VT_SUA_065 | Phân quyền | Kiểm tra không được phân quyền cho vai trò của chính mình | Cao |
| TC_VT_SUA_066 | Phân quyền | Kiểm tra được phân quyền cho vai trò khác vai trò của chính mình | Trung bình |
| TC_VT_SUA_067 | Phân quyền | Kiểm tra chỉ sửa được mô tả khi không có quyền Phân quyền cho vai trò | Trung bình |
| TC_VT_SUA_068 | Phân quyền | Kiểm tra IT vận hành không có chức năng chỉnh sửa vai trò | Cao |
| TC_VT_SUA_069 | Phân quyền | Kiểm tra gọi trực tiếp URL/API chỉnh sửa vai trò khi không có quyền | Cao |
| TC_VT_SUA_070 | Phân quyền | Kiểm tra gọi API sửa quyền của vai trò Super Admin | Cao |
| TC_VT_SUA_071 | Bảo mật | Kiểm tra nhập mã script (XSS) khi sửa Tên vai trò | Cao |

## Chi tiết

### TC_VT_SUA_001 - Kiểm tra mở màn Chỉnh sửa vai trò từ icon Chỉnh sửa tại danh sách

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Hiển thị màn Chỉnh sửa vai trò của "Vai trò Kiểm thử 01" với dữ liệu hiện tại
- **Ghi chú:** SRS 1.2 ghi icon Sửa mở màn Chi tiết vai trò; TC theo 4.2.

### TC_VT_SUA_002 - Kiểm tra chuyển sang chế độ chỉnh sửa từ nút "Chỉnh sửa" tại Chi tiết vai trò

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên "Vai trò Kiểm thử 01"
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Màn hình chuyển sang chế độ chỉnh sửa
  2. Dữ liệu hiện tại giữ nguyên

### TC_VT_SUA_003 - Kiểm tra trường Tên vai trò hiển thị giá trị hiện tại và cho phép sửa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Tên vai trò hiển thị "Vai trò Kiểm thử 01"
  2. Ô Tên vai trò cho phép nhập/sửa

### TC_VT_SUA_004 - Kiểm tra trường Mô tả hiển thị giá trị hiện tại và cho phép sửa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Mô tả hiển thị "Vai trò dùng cho kiểm thử"
  2. Ô Mô tả cho phép nhập/sửa

### TC_VT_SUA_005 - Kiểm tra bộ đếm ký tự Mô tả hiển thị đúng số ký tự hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 3.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Bộ đếm hiển thị "25/255" (độ dài "Vai trò dùng cho kiểm thử")
- **Ghi chú:** Giả định màn Sửa dùng cùng bộ đếm như màn Thêm.

### TC_VT_SUA_006 - Kiểm tra checkbox quyền hiển thị theo dữ liệu đã lưu và cho phép thao tác

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #3, #4
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. 3 quyền đã cấp ở trạng thái tích
  2. Các checkbox cho phép click thay đổi

### TC_VT_SUA_007 - Kiểm tra nút "Hủy" disable khi chưa có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Nút "Hủy" ở trạng thái disable

### TC_VT_SUA_008 - Kiểm tra nút "Lưu" disable khi chưa có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable

### TC_VT_SUA_009 - Kiểm tra nút "Hủy" enable khi có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả mới"
- **Kết quả mong muốn:**
  1. Nút "Hủy" chuyển sang enable

### TC_VT_SUA_010 - Kiểm tra nút "Lưu" enable khi có thay đổi

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích thêm quyền "Xem sơ đồ camera"
- **Kết quả mong muốn:**
  1. Nút "Lưu" chuyển sang enable

### TC_VT_SUA_011 - Kiểm tra nút "Lưu" khi sửa rồi hoàn tác về giá trị ban đầu

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.4 #6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả mới"
  5. Sửa Mô tả về lại "Vai trò dùng cho kiểm thử"
- **Kết quả mong muốn:**
  1. Nút "Lưu" trở về disable (không còn thay đổi)
- **Ghi chú:** Giả định so sánh với dữ liệu gốc; nếu hệ thống chỉ ghi nhận "đã chạm" thì cần BA xác nhận.

### TC_VT_SUA_012 - Kiểm tra xóa trống Tên vai trò khi chỉnh sửa

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Để trống Tên vai trò
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò không được để trống."
  2. Không cập nhật vai trò

### TC_VT_SUA_013 - Kiểm tra Tên vai trò chỉ gồm khoảng trắng khi chỉnh sửa

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập 5 dấu cách vào Tên vai trò
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò không được để trống."
  2. Không cập nhật vai trò

### TC_VT_SUA_014 - Kiểm tra sửa Tên vai trò 50 ký tự (biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "Vai trò Kiểm thử độ dài năm mươi ký tự abcdefghijk"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Tên lưu đủ 50 ký tự
- **Ghi chú:** Chuỗi test đúng 50 ký tự.

### TC_VT_SUA_015 - Kiểm tra sửa Tên vai trò 51 ký tự (vượt biên)

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "Vai trò Kiểm thử độ dài năm mươi mốt ký tự abcdefgh"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò không được vượt quá 50 ký tự."
  2. Không cập nhật vai trò
- **Ghi chú:** Chuỗi test đúng 51 ký tự.

### TC_VT_SUA_016 - Kiểm tra sửa Tên trùng tên vai trò khác

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "Vai trò Kiểm thử 02"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không cập nhật vai trò

### TC_VT_SUA_017 - Kiểm tra sửa Tên trùng vai trò khác nhưng khác chữ hoa/thường

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "vai trò kiểm thử 02"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không cập nhật vai trò

### TC_VT_SUA_018 - Kiểm tra sửa Tên trùng tên vai trò hệ thống "Super Admin"

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "Super Admin"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Tên vai trò đã tồn tại."
  2. Không cập nhật vai trò

### TC_VT_SUA_019 - Kiểm tra sửa Tên chỉ đổi chữ hoa/thường của chính vai trò đang sửa

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "VAI TRÒ KIỂM THỬ 01"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công." (không báo trùng với chính nó)
  2. Tên mới "VAI TRÒ KIỂM THỬ 01" hiển thị ở Chi tiết và danh sách
- **Ghi chú:** Kiểm tra trùng loại trừ chính vai trò đang sửa (SRS 4.2).

### TC_VT_SUA_020 - Kiểm tra sửa Tên thêm khoảng trắng đầu/cuối vào tên của chính vai trò

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "  Vai trò Kiểm thử 01  "
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Không báo lỗi trùng
  2. Tên lưu là "Vai trò Kiểm thử 01" (đã trim)

### TC_VT_SUA_021 - Kiểm tra sửa Tên thành tên mới hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 2-3; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Tồn tại vai trò "Vai trò Kiểm thử 02"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Tên vai trò hiện tại
  5. Nhập Tên vai trò: "Vai trò Kiểm thử 01 Đã sửa"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Chi tiết vai trò tải lại, Tên hiển thị "Vai trò Kiểm thử 01 Đã sửa"
  3. Danh sách vai trò hiển thị tên mới

### TC_VT_SUA_022 - Kiểm tra giữ nguyên Tên của chính vai trò, chỉ sửa Mô tả

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả cập nhật 01"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Không báo lỗi trùng tên

### TC_VT_SUA_023 - Kiểm tra lỗi inline Tên vai trò tự xóa khi người dùng sửa lại

- **Nhóm:** Kiểm tra dữ liệu - Tên vai trò · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa trống Tên vai trò
  5. Click nút "Lưu"
  6. Nhập Tên vai trò "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Sau bước 5: hiển thị lỗi "Tên vai trò không được để trống."
  2. Sau bước 6: lỗi biến mất

### TC_VT_SUA_024 - Kiểm tra sửa Mô tả 255 ký tự (biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa Mô tả hiện tại
  5. Nhập Mô tả chuỗi đúng 255 ký tự
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Mô tả lưu đủ 255 ký tự

### TC_VT_SUA_025 - Kiểm tra sửa Mô tả 256 ký tự (vượt biên)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #2; 3.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa Mô tả hiện tại
  5. Nhập Mô tả chuỗi đúng 256 ký tự
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Mô tả vai trò không được vượt quá 255 ký tự."
  2. Không cập nhật vai trò

### TC_VT_SUA_026 - Kiểm tra xóa trống Mô tả (không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Mô tả vai trò · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa toàn bộ Mô tả
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Cột Mô tả ở danh sách để trống

### TC_VT_SUA_027 - Kiểm tra bỏ hết quyền rồi Lưu

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1; 4.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Bỏ tích toàn bộ 3 quyền đang được cấp
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Vai trò phải có ít nhất 1 quyền."
  2. Không cập nhật vai trò, vẫn giữ 3 quyền cũ
- **Ghi chú:** Lưu ý SRS: màn Thêm báo lỗi inline "Vui lòng chọn ít nhất 1 quyền.", màn Sửa báo toast.

### TC_VT_SUA_028 - Kiểm tra bỏ quyền Xem danh sách bỏ toàn bộ quyền của nhóm khi chỉnh sửa

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 2; 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Bỏ tích quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Quyền "Thêm tài khoản khách hàng" cũng bị bỏ tích
  2. Checkbox nhóm "QUẢN LÝ TÀI KHOẢN KHÁCH HÀNG" về trạng thái không tích

### TC_VT_SUA_029 - Kiểm tra chọn quyền thao tác tự chọn quyền Xem khi chỉnh sửa

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 2; 3.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích quyền "Thêm camera" (nhóm Quản lý camera đang có quyền Xem)
  5. Tích quyền "Cấu hình xem camera (gán/gỡ camera, khung giờ, thời hạn)" (nhóm Gán camera chưa có quyền nào)
- **Kết quả mong muốn:**
  1. Quyền "Xem cấu hình gán camera" tự động được tích
  2. Quyền "Xem danh sách và chi tiết camera" vẫn tích

### TC_VT_SUA_030 - Kiểm tra tích checkbox nhóm khi chỉnh sửa

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.4 #3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích checkbox nhóm "QUẢN LÝ CAMERA"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Toàn bộ 5 quyền nhóm Quản lý camera được tích
  2. Sau khi lưu: cột Số quyền hiển thị "7 Quyền"

### TC_VT_SUA_031 - Kiểm tra thêm quyền App Khách hàng vào vai trò đang có quyền nhân viên

- **Nhóm:** Kiểm tra dữ liệu - Danh sách quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích quyền "Xem camera" trong nhóm APP KHÁCH HÀNG
- **Kết quả mong muốn:**
  1. Hệ thống không cho phép kết hợp quyền nhân viên và quyền App Khách hàng
- **Ghi chú:** Chờ xác nhận Q-21.

### TC_VT_SUA_032 - Kiểm tra sửa Mô tả thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả cập nhật 02"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Chi tiết vai trò tải lại, Mô tả hiển thị "Mô tả cập nhật 02"
  3. Cột Mô tả ở danh sách hiển thị "Mô tả cập nhật 02"

### TC_VT_SUA_033 - Kiểm tra thêm quyền cập nhật Số quyền ở danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích thêm quyền "Xem sơ đồ camera"
  5. Click nút "Lưu"
  6. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Cột Số quyền của "Vai trò Kiểm thử 01" hiển thị "4 Quyền"

### TC_VT_SUA_034 - Kiểm tra bớt quyền cập nhật Số quyền ở danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.2 bước 3
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Bỏ tích quyền "Thêm tài khoản khách hàng"
  5. Click nút "Lưu"
  6. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Cột Số quyền hiển thị "2 Quyền"
  3. Chi tiết vai trò hiển thị đúng 2 quyền còn lại

### TC_VT_SUA_035 - Kiểm tra toast cập nhật thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả toast"
  5. Click nút "Lưu"
  6. Quan sát toast trong 5 giây
- **Kết quả mong muốn:**
  1. Toast "Cập nhật vai trò thành công." hiển thị góc trên bên phải
  2. Toast tự đóng sau khoảng 3 giây

### TC_VT_SUA_036 - Kiểm tra click "Hủy" khôi phục dữ liệu và không lưu

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.4 #5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Tên thành "Tên chưa lưu"
  5. Bỏ tích quyền "Thêm tài khoản khách hàng"
  6. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Tên trở về "Vai trò Kiểm thử 01"
  2. Quyền "Thêm tài khoản khách hàng" trở về trạng thái tích
  3. Dữ liệu trong hệ thống không thay đổi (kiểm tra lại ở danh sách)

### TC_VT_SUA_037 - Kiểm tra double click nút "Lưu" khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.2
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả double"
  5. Click nhanh 2 lần nút "Lưu"
- **Kết quả mong muốn:**
  1. Vai trò được cập nhật 1 lần
  2. Không hiển thị lỗi cho lần click thứ 2

### TC_VT_SUA_038 - Kiểm tra lưu thông tin audit khi chỉnh sửa vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Audit Log
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả audit"
  5. Click nút "Lưu"
  6. Kiểm tra bản ghi vai trò trong CSDL/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm lưu (GMT+7)
  3. Người tạo/Thời gian tạo không thay đổi
- **Ghi chú:** Kiểm tra qua DB/API.

### TC_VT_SUA_039 - Kiểm tra Tên vai trò mặc định "Super Admin" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Super Admin"
  4. Thử sửa ô Tên vai trò
- **Kết quả mong muốn:**
  1. Ô Tên vai trò không cho nhập/sửa

### TC_VT_SUA_040 - Kiểm tra danh sách quyền vai trò mặc định "Super Admin" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #14
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Super Admin"
  4. Thử click các checkbox quyền và checkbox nhóm
- **Kết quả mong muốn:**
  1. Các checkbox quyền không thay đổi trạng thái

### TC_VT_SUA_041 - Kiểm tra sửa Mô tả vai trò mặc định "Super Admin" thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #13
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Super Admin"
  4. Sửa Mô tả thành "Mô tả Super Admin - cập nhật"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Mô tả mới hiển thị ở danh sách vai trò dòng "Super Admin"

### TC_VT_SUA_042 - Kiểm tra Tên vai trò mặc định "Khách hàng (chính)" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (chính)"
  4. Thử sửa ô Tên vai trò
- **Kết quả mong muốn:**
  1. Ô Tên vai trò không cho nhập/sửa

### TC_VT_SUA_043 - Kiểm tra danh sách quyền vai trò mặc định "Khách hàng (chính)" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #14
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (chính)"
  4. Thử click các checkbox quyền và checkbox nhóm
- **Kết quả mong muốn:**
  1. Các checkbox quyền không thay đổi trạng thái

### TC_VT_SUA_044 - Kiểm tra sửa Mô tả vai trò mặc định "Khách hàng (chính)" thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #13
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (chính)"
  4. Sửa Mô tả thành "Mô tả Khách hàng (chính) - cập nhật"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Mô tả mới hiển thị ở danh sách vai trò dòng "Khách hàng (chính)"

### TC_VT_SUA_045 - Kiểm tra Tên vai trò mặc định "Khách hàng (người thân)" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (người thân)"
  4. Thử sửa ô Tên vai trò
- **Kết quả mong muốn:**
  1. Ô Tên vai trò không cho nhập/sửa

### TC_VT_SUA_046 - Kiểm tra danh sách quyền vai trò mặc định "Khách hàng (người thân)" là read-only khi chỉnh sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #14
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (người thân)"
  4. Thử click các checkbox quyền và checkbox nhóm
- **Kết quả mong muốn:**
  1. Các checkbox quyền không thay đổi trạng thái
- **Ghi chú:** Chờ xác nhận Q-04: SRS 1.1 cho phép sửa danh sách quyền của Khách hàng (người thân), SRS 4.1 và ma trận #14 thì không.

### TC_VT_SUA_047 - Kiểm tra sửa Mô tả vai trò mặc định "Khách hàng (người thân)" thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1; Ma trận #13
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Khách hàng (người thân)"
  4. Sửa Mô tả thành "Mô tả Khách hàng (người thân) - cập nhật"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."
  2. Mô tả mới hiển thị ở danh sách vai trò dòng "Khách hàng (người thân)"

### TC_VT_SUA_048 - Kiểm tra thêm quyền có hiệu lực với NV thuộc vai trò sau khi tải lại trang

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1 (Điều kiện đầu ra)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 15" chỉ có quyền Xem danh sách và chi tiết camera, gán cho NV nv.test03@momora.vn đang đăng nhập ở trình duyệt B
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin thêm quyền "Xem danh sách và chi tiết tài khoản khách hàng" cho "Vai trò Kiểm thử 15", Lưu
  2. Trình duyệt B: nv.test03 nhấn F5
  3. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar của nv.test03 hiển thị menu Quản lý tài khoản > "Tài khoản khách hàng"

### TC_VT_SUA_049 - Kiểm tra bỏ quyền làm menu tương ứng bị ẩn với NV thuộc vai trò sau khi tải lại trang

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Vai trò "Vai trò Kiểm thử 15" có quyền Xem danh sách TK khách hàng và Xem camera, gán cho NV nv.test03 đang đăng nhập
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin bỏ quyền "Xem danh sách và chi tiết tài khoản khách hàng" của "Vai trò Kiểm thử 15", Lưu
  2. Trình duyệt B: nv.test03 nhấn F5
- **Kết quả mong muốn:**
  1. Sidebar của nv.test03 không còn menu "Tài khoản khách hàng"

### TC_VT_SUA_050 - Kiểm tra NV đang ở màn hình bị mất quyền khi chuyển màn kế tiếp

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. NV nv.test03 (vai trò "Vai trò Kiểm thử 15" có quyền Xem TK khách hàng) đang mở màn Danh sách khách hàng
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin bỏ quyền Xem danh sách TK khách hàng của vai trò, Lưu
  2. Trình duyệt B: nv.test03 click một menu khác rồi thử quay lại màn Danh sách khách hàng bằng URL
- **Kết quả mong muốn:**
  1. nv.test03 không còn truy cập được màn Danh sách khách hàng
  2. Menu Tài khoản khách hàng bị ẩn sau khi chuyển màn
- **Ghi chú:** SRS không mô tả hành vi khi người dùng đứng yên trên màn hình đã bị mất quyền.

### TC_VT_SUA_051 - Kiểm tra bỏ quyền thao tác làm nút tương ứng bị ẩn

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1; srs_chung - Bố cục
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. NV nv.test03 thuộc "Vai trò Kiểm thử 15" có quyền Xem và Thêm TK khách hàng
- **Bước kiểm thử:**
  1. Super Admin bỏ quyền "Thêm tài khoản khách hàng" của "Vai trò Kiểm thử 15", Lưu
  2. nv.test03 nhấn F5 tại màn Danh sách khách hàng
- **Kết quả mong muốn:**
  1. Không còn nút "Thêm tài khoản người thân"
  2. Danh sách khách hàng vẫn xem được

### TC_VT_SUA_052 - Kiểm tra quyền mới chưa áp dụng khi NV chưa tải lại trang hoặc chuyển màn

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. NV nv.test03 đang đăng nhập, thuộc "Vai trò Kiểm thử 15"
- **Bước kiểm thử:**
  1. Super Admin thêm quyền "Xem danh sách và chi tiết tài khoản khách hàng" cho "Vai trò Kiểm thử 15"
  2. nv.test03 không thao tác, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar của nv.test03 chưa thay đổi cho tới khi tải lại trang hoặc chuyển màn

### TC_VT_SUA_053 - Kiểm tra thay đổi quyền áp dụng cho mọi tài khoản thuộc vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. "Vai trò Kiểm thử 15" gán cho 2 NV nv.test03 và nv.test04
- **Bước kiểm thử:**
  1. Super Admin thêm quyền "Xem danh sách và chi tiết tài khoản khách hàng" cho vai trò, Lưu
  2. Đăng nhập lần lượt nv.test03 và nv.test04
- **Kết quả mong muốn:**
  1. Cả 2 NV đều thấy menu "Tài khoản khách hàng"

### TC_VT_SUA_054 - Kiểm tra đổi tên vai trò cập nhật ở Danh sách nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. "Vai trò Kiểm thử 15" gán cho NV nv.test03
- **Bước kiểm thử:**
  1. Đổi tên "Vai trò Kiểm thử 15" thành "Vai trò Kiểm thử 15 Mới", Lưu
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
- **Kết quả mong muốn:**
  1. Cột Vai trò hệ thống của nv.test03 hiển thị "Vai trò Kiểm thử 15 Mới"
  2. nv.test03 vẫn giữ nguyên quyền như trước

### TC_VT_SUA_055 - Kiểm tra đổi tên vai trò cập nhật trong dropdown Vai trò của drawer Thêm tài khoản nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại "Vai trò Kiểm thử 15"
- **Bước kiểm thử:**
  1. Đổi tên "Vai trò Kiểm thử 15" thành "Vai trò Kiểm thử 15 Mới", Lưu
  2. Mở drawer Thêm tài khoản nhân viên, mở dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown hiển thị "Vai trò Kiểm thử 15 Mới", không còn tên cũ

### TC_VT_SUA_056 - Kiểm tra lưu khi vai trò đã bị người khác xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Có Super Admin thứ 2 sa.test02
- **Bước kiểm thử:**
  1. Trình duyệt A: sa.test01 mở Chỉnh sửa "Vai trò Kiểm thử 01", sửa Mô tả
  2. Trình duyệt B: sa.test02 xóa "Vai trò Kiểm thử 01"
  3. Trình duyệt A: click Lưu
- **Kết quả mong muốn:**
  1. Hiển thị toast "Vai trò không còn tồn tại."
  2. Tải lại màn hình, vai trò không còn trong danh sách

### TC_VT_SUA_057 - Kiểm tra popup cảnh báo khi click menu khác lúc có thay đổi chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Chưa lưu"
  5. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Dữ liệu chưa được lưu. Bạn có chắc chắn muốn thoát không?"

### TC_VT_SUA_058 - Kiểm tra đồng ý thoát tại popup cảnh báo dữ liệu chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Chưa lưu"
  5. Click menu khác trên Sidebar
  6. Click nút đồng ý thoát trên popup
- **Kết quả mong muốn:**
  1. Chuyển sang màn hình đã chọn
  2. Mô tả vai trò vẫn là "Vai trò dùng cho kiểm thử" (không lưu)
- **Ghi chú:** SRS chưa nêu tên nút trên popup.

### TC_VT_SUA_059 - Kiểm tra hủy thoát tại popup cảnh báo dữ liệu chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Chưa lưu"
  5. Click menu khác trên Sidebar
  6. Click nút hủy trên popup
- **Kết quả mong muốn:**
  1. Popup đóng, ở lại màn Chỉnh sửa
  2. Ô Mô tả vẫn là "Chưa lưu"

### TC_VT_SUA_060 - Kiểm tra popup cảnh báo khi click Back trình duyệt lúc có thay đổi chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Bỏ tích quyền "Thêm tài khoản khách hàng"
  5. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Hiển thị popup "Dữ liệu chưa được lưu. Bạn có chắc chắn muốn thoát không?"

### TC_VT_SUA_061 - Kiểm tra cảnh báo khi đóng tab hoặc nhấn F5 lúc có thay đổi chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.1 (Ngoại lệ)
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Chưa lưu"
  5. Nhấn F5
- **Kết quả mong muốn:**
  1. Trình duyệt hiển thị hộp thoại xác nhận rời trang
  2. Chọn ở lại: dữ liệu đang sửa giữ nguyên
- **Ghi chú:** Giả định dùng cảnh báo mặc định của trình duyệt (beforeunload).

### TC_VT_SUA_062 - Kiểm tra rời màn khi không có thay đổi thì không hiện popup cảnh báo

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Click menu khác trên Sidebar
- **Kết quả mong muốn:**
  1. Chuyển màn ngay, không hiển thị popup cảnh báo

### TC_VT_SUA_063 - Kiểm tra 2 Super Admin cùng chỉnh sửa một vai trò

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** huong-dan Bước 6
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào. Có Super Admin thứ 2 sa.test02
- **Bước kiểm thử:**
  1. Trình duyệt A và B cùng mở Chỉnh sửa "Vai trò Kiểm thử 01"
  2. Trình duyệt A: sửa Mô tả "Mô tả A", Lưu
  3. Trình duyệt B: sửa Mô tả "Mô tả B", Lưu
  4. Mở lại Chi tiết vai trò
- **Kết quả mong muốn:**
  1. Cả 2 lần lưu không gây lỗi máy chủ
  2. Mô tả cuối cùng là "Mô tả B" (lần lưu sau ghi đè)
- **Ghi chú:** SRS chưa quy định xử lý xung đột chỉnh sửa đồng thời; giả định lần lưu sau ghi đè.

### TC_VT_SUA_064 - Kiểm tra mất kết nối mạng khi Lưu chỉnh sửa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Sửa Mô tả thành "Mô tả mạng"
  5. Ngắt kết nối mạng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Vẫn ở màn Chỉnh sửa, dữ liệu đang sửa giữ nguyên

### TC_VT_SUA_065 - Kiểm tra không được phân quyền cho vai trò của chính mình

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14
- **Tiền điều kiện:** NV nv.qtphu@momora.vn có vai trò "Quản trị phụ" được cấp quyền "Xem danh sách vai trò", "Chỉnh sửa mô tả vai trò", "Phân quyền cho vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.qtphu@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Quản trị phụ"
- **Kết quả mong muốn:**
  1. Các checkbox quyền của vai trò "Quản trị phụ" ở trạng thái read-only
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc chỉ có trong ma trận, SRS chưa mô tả UI.

### TC_VT_SUA_066 - Kiểm tra được phân quyền cho vai trò khác vai trò của chính mình

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #14
- **Tiền điều kiện:** NV nv.qtphu@momora.vn có vai trò "Quản trị phụ" được cấp quyền "Phân quyền cho vai trò". Tồn tại "Vai trò Kiểm thử 01"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.qtphu@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Tích thêm quyền "Xem sơ đồ camera"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật vai trò thành công."

### TC_VT_SUA_067 - Kiểm tra chỉ sửa được mô tả khi không có quyền Phân quyền cho vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #13, #14
- **Tiền điều kiện:** NV nv.mota@momora.vn có vai trò được cấp "Xem danh sách vai trò" và "Chỉnh sửa mô tả vai trò", không có "Phân quyền cho vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.mota@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Ô Mô tả cho phép sửa
  2. Các checkbox quyền ở trạng thái read-only
- **Ghi chú:** Giả định quyền #13 và #14 tách biệt trên UI; SRS chưa mô tả.

### TC_VT_SUA_068 - Kiểm tra IT vận hành không có chức năng chỉnh sửa vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13, #14
- **Tiền điều kiện:** NV nv.it01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.it01@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Chỉnh sửa trên danh sách
  2. Chi tiết vai trò không có nút "Chỉnh sửa"
- **Ghi chú:** Chờ xác nhận Q-01.

### TC_VT_SUA_069 - Kiểm tra gọi trực tiếp URL/API chỉnh sửa vai trò khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13, #14
- **Tiền điều kiện:** NV nv.xemvt@momora.vn chỉ có quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của nv.xemvt@momora.vn
  2. Mở trực tiếp URL chế độ chỉnh sửa của "Vai trò Kiểm thử 01" (hoặc gửi request API cập nhật vai trò)
- **Kết quả mong muốn:**
  1. Hệ thống chặn, không cho sửa
  2. API trả về lỗi 403, dữ liệu vai trò không đổi

### TC_VT_SUA_070 - Kiểm tra gọi API sửa quyền của vai trò Super Admin

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 1.1; 4.1
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Gửi request API cập nhật danh sách quyền của vai trò Super Admin (bỏ 1 quyền)
- **Kết quả mong muốn:**
  1. API từ chối yêu cầu
  2. Vai trò Super Admin vẫn đủ 22 quyền
- **Ghi chú:** Kiểm tra bảo vệ phía server, không chỉ ẩn trên UI.

### TC_VT_SUA_071 - Kiểm tra nhập mã script (XSS) khi sửa Tên vai trò

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan Bước 5
- **Tiền điều kiện:** Tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Tồn tại vai trò "Vai trò Kiểm thử 01" (mô tả "Vai trò dùng cho kiểm thử", 3 quyền: Xem danh sách và chi tiết TK khách hàng, Thêm TK khách hàng, Xem danh sách và chi tiết camera), chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Chỉnh sửa trên dòng "Vai trò Kiểm thử 01"
  4. Xóa Tên hiện tại
  5. Nhập Tên: "<script>alert(1)</script>"
  6. Click nút "Lưu"
  7. Quan sát danh sách vai trò và Danh sách nhân viên
- **Kết quả mong muốn:**
  1. Không thực thi script
  2. Tên hiển thị nguyên văn
