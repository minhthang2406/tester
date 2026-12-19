# TCHU - Trang chủ

> Module: **Đăng nhập & Trang chủ** · Tổng: **100** testcase · File Excel: `../03_trang_chu.xlsx` · Sinh từ `_source/03_trang_chu.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_dang_nhap_v1.2.docx mục 2; pdr/srs_dang_nhap_trang_chu.md; pdr/srs_chung.md; docs/ma_tran_phan_quyen.xlsx; docs/figma/dang_nhap/homepage1.png, homepage2.png

**Tóm tắt:** Sau khi đăng nhập, người dùng vào Trang chủ: lời chào theo họ tên, 3 card thống kê realtime (TK chính đang Hoạt động, camera online, camera offline màu đỏ) và Danh sách camera kèm tác vụ theo quyền; Sidebar có 2 trạng thái mở rộng/thu gọn, menu hiển thị theo quyền Xem.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma). Tài khoản Google ngoài tổ chức dùng @gmail.com.
2. Dữ liệu đếm cho card thống kê được chuẩn bị trước với số lượng đã biết (12 TK chính Hoạt động, 3 Đã khóa, 8 TK phụ; 20 camera Active, 2 Offline, 1 Bảo trì).
3. Click mũi tên trên card Tài khoản khách hàng chuyển tới Danh sách khách hàng (chỉ có trên Figma).
4. Click Tên camera mở chi tiết camera (chưa có SRS Quản lý camera).
5. Đổi số bản ghi/trang thì quay về trang 1; nút < / > disable ở trang đầu/cuối.
6. Lượt gán có Ngày bắt đầu trong tương lai hoặc đã hết hạn không được coi là đang hiệu lực.
7. Vai trò tùy chỉnh dùng cho test phân quyền được Super Admin tạo sẵn với từng tổ hợp quyền cần kiểm tra.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01 (quyền mặc định IT vận hành, CSKH); Q-10 (phân trang mặc định 10 hay 20); Q-11 (tên card, Sidebar không có Trang chủ); Q-15 (câu thông báo danh sách rỗng); Q-24 (Figma thiếu trạng thái chưa phân quyền); Câu hỏi mới: camera Bảo trì tính vào card nào; định dạng số "02"; khu vực camera/card khi không có quyền xem camera

**Thống kê:** Cao 31 · Trung bình 39 · Thấp 30

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_TCHU_001 | Điều hướng | Kiểm tra hệ thống tự chuyển vào Trang chủ sau khi đăng nhập thành công | Cao |
| TC_TCHU_002 | Điều hướng | Kiểm tra điều hướng về Trang chủ từ menu Trang chủ trên Sidebar | Trung bình |
| TC_TCHU_003 | Điều hướng | Kiểm tra điều hướng tới Danh sách nhân viên từ Sidebar | Trung bình |
| TC_TCHU_004 | Điều hướng | Kiểm tra điều hướng tới Danh sách khách hàng từ Sidebar | Trung bình |
| TC_TCHU_005 | Điều hướng | Kiểm tra điều hướng tới Quản lý vai trò từ Sidebar | Trung bình |
| TC_TCHU_006 | Điều hướng | Kiểm tra điều hướng tới Quản lý camera từ Sidebar | Trung bình |
| TC_TCHU_007 | Điều hướng | Kiểm tra điều hướng khi click "Xem tất cả" tại khu vực Danh sách camera | Trung bình |
| TC_TCHU_008 | Điều hướng | Kiểm tra điều hướng khi click mũi tên trên card Tài khoản khách hàng | Thấp |
| TC_TCHU_009 | Điều hướng | Kiểm tra điều hướng khi click Tên camera trong Danh sách camera | Trung bình |
| TC_TCHU_010 | Điều hướng | Kiểm tra điều hướng khi click icon Gán tài khoản | Trung bình |
| TC_TCHU_011 | Giao diện | Kiểm tra hiển thị lời chào ở header Trang chủ | Trung bình |
| TC_TCHU_012 | Giao diện | Kiểm tra hiển thị tên card Tài khoản khách hàng | Thấp |
| TC_TCHU_013 | Giao diện | Kiểm tra tooltip icon (i) trên card Tài khoản khách hàng | Thấp |
| TC_TCHU_014 | Giao diện | Kiểm tra hiển thị tên card Camera hoạt động | Thấp |
| TC_TCHU_015 | Giao diện | Kiểm tra hiển thị tên card Camera không hoạt động | Thấp |
| TC_TCHU_016 | Giao diện | Kiểm tra card Camera không hoạt động hiển thị màu đỏ cảnh báo | Trung bình |
| TC_TCHU_017 | Giao diện | Kiểm tra định dạng số trên card thống kê khi giá trị nhỏ hơn 10 | Thấp |
| TC_TCHU_018 | Giao diện | Kiểm tra hiển thị tiêu đề khu vực Danh sách camera | Thấp |
| TC_TCHU_019 | Giao diện | Kiểm tra hiển thị link "Xem tất cả" | Thấp |
| TC_TCHU_020 | Giao diện | Kiểm tra hiển thị tiêu đề các cột của bảng Danh sách camera | Thấp |
| TC_TCHU_021 | Giao diện | Kiểm tra hiển thị cột Tên camera | Trung bình |
| TC_TCHU_022 | Giao diện | Kiểm tra hiển thị cột Nôi - Phòng | Trung bình |
| TC_TCHU_023 | Giao diện | Kiểm tra tooltip icon (i) tại cột Nôi - Phòng | Thấp |
| TC_TCHU_024 | Giao diện | Kiểm tra hiển thị cột Thông tin mẹ với camera đã gán và lượt gán đang hiệu lực | Cao |
| TC_TCHU_025 | Giao diện | Kiểm tra cột Thông tin mẹ để trống với camera chưa gán | Trung bình |
| TC_TCHU_026 | Giao diện | Kiểm tra hiển thị cột Bé được gán | Trung bình |
| TC_TCHU_027 | Giao diện | Kiểm tra hiển thị cột Tài khoản người thân | Trung bình |
| TC_TCHU_028 | Giao diện | Kiểm tra tooltip danh sách họ tên tại cột Tài khoản người thân | Thấp |
| TC_TCHU_029 | Giao diện | Kiểm tra cột Tài khoản người thân để trống khi TK chính không có TK phụ | Thấp |
| TC_TCHU_030 | Giao diện | Kiểm tra hiển thị trạng thái camera Active | Trung bình |
| TC_TCHU_031 | Giao diện | Kiểm tra hiển thị trạng thái camera Offline | Trung bình |
| TC_TCHU_032 | Giao diện | Kiểm tra hiển thị trạng thái camera Bảo trì | Trung bình |
| TC_TCHU_033 | Giao diện | Kiểm tra tooltip icon Gán tài khoản | Thấp |
| TC_TCHU_034 | Giao diện | Kiểm tra menu tác vụ mở rộng (⋮) của dòng camera | Thấp |
| TC_TCHU_035 | Giao diện | Kiểm tra hiển thị điều khiển phân trang | Thấp |
| TC_TCHU_036 | Giao diện | Kiểm tra giá trị mặc định số bản ghi/trang của Danh sách camera | Trung bình |
| TC_TCHU_037 | Giao diện | Kiểm tra các lựa chọn số bản ghi/trang | Thấp |
| TC_TCHU_038 | Giao diện | Kiểm tra hiển thị logo Momora trên Sidebar | Thấp |
| TC_TCHU_039 | Giao diện | Kiểm tra hiển thị Sidebar ở trạng thái mở rộng | Trung bình |
| TC_TCHU_040 | Giao diện | Kiểm tra hiển thị thông tin người dùng ở cuối Sidebar | Thấp |
| TC_TCHU_041 | Giao diện | Kiểm tra thu gọn Sidebar | Trung bình |
| TC_TCHU_042 | Giao diện | Kiểm tra tooltip tên menu khi hover icon ở Sidebar thu gọn | Thấp |
| TC_TCHU_043 | Giao diện | Kiểm tra mở rộng lại Sidebar | Thấp |
| TC_TCHU_044 | Giao diện | Kiểm tra lời chào khi Họ và tên người dùng rất dài | Thấp |
| TC_TCHU_045 | Giao diện | Kiểm tra Danh sách camera khi không có dữ liệu | Thấp |
| TC_TCHU_046 | Chức năng | Kiểm tra số liệu card Tài khoản khách hàng bằng số TK chính đang Hoạt động | Cao |
| TC_TCHU_047 | Chức năng | Kiểm tra card Tài khoản khách hàng không tính TK chính Đã khóa | Cao |
| TC_TCHU_048 | Chức năng | Kiểm tra card Tài khoản khách hàng không tính TK phụ (người thân) | Cao |
| TC_TCHU_049 | Chức năng | Kiểm tra card Tài khoản khách hàng không tính TK chính đã xóa | Trung bình |
| TC_TCHU_050 | Chức năng | Kiểm tra số liệu card Camera hoạt động bằng số camera đang online | Cao |
| TC_TCHU_051 | Chức năng | Kiểm tra số liệu card Camera không hoạt động bằng số camera đang offline | Cao |
| TC_TCHU_052 | Chức năng | Kiểm tra camera trạng thái Bảo trì được tính vào card nào | Trung bình |
| TC_TCHU_053 | Chức năng | Kiểm tra số liệu card camera cập nhật realtime khi camera mất kết nối | Cao |
| TC_TCHU_054 | Chức năng | Kiểm tra số liệu card camera cập nhật realtime khi camera kết nối lại | Trung bình |
| TC_TCHU_055 | Chức năng | Kiểm tra thứ tự sắp xếp mặc định của Danh sách camera | Trung bình |
| TC_TCHU_056 | Chức năng | Kiểm tra chuyển sang trang sau bằng nút > | Trung bình |
| TC_TCHU_057 | Chức năng | Kiểm tra quay lại trang trước bằng nút < | Trung bình |
| TC_TCHU_058 | Chức năng | Kiểm tra chuyển trang bằng cách click số trang | Trung bình |
| TC_TCHU_059 | Chức năng | Kiểm tra nút < bị vô hiệu hóa ở trang đầu | Thấp |
| TC_TCHU_060 | Chức năng | Kiểm tra nút > bị vô hiệu hóa ở trang cuối | Thấp |
| TC_TCHU_061 | Chức năng | Kiểm tra đổi số bản ghi/trang sang 20 | Trung bình |
| TC_TCHU_062 | Chức năng | Kiểm tra đổi số bản ghi/trang sang 50 | Trung bình |
| TC_TCHU_063 | Chức năng | Kiểm tra cột Thông tin mẹ không hiển thị TK chính có lượt gán đã hết hiệu lực | Cao |
| TC_TCHU_064 | Chức năng | Kiểm tra cột Thông tin mẹ không hiển thị lượt gán chưa tới ngày hiệu lực | Trung bình |
| TC_TCHU_065 | Chức năng | Kiểm tra cột Tài khoản người thân hiển thị đủ 5 avatar khi TK chính có 5 TK phụ | Trung bình |
| TC_TCHU_066 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng giảm khi khóa 1 TK chính | Cao |
| TC_TCHU_067 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng tăng khi mở khóa 1 TK chính | Trung bình |
| TC_TCHU_068 | Luồng nghiệp vụ | Kiểm tra Danh sách camera cập nhật thông tin mẹ sau khi gán camera | Cao |
| TC_TCHU_069 | Luồng nghiệp vụ | Kiểm tra trạng thái trong Danh sách camera và card thống kê khi chuyển camera sang Bảo trì | Trung bình |
| TC_TCHU_070 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối mạng lúc tải Trang chủ | Trung bình |
| TC_TCHU_071 | Ngoại lệ | Kiểm tra thông báo khi máy chủ lỗi lúc tải số liệu thống kê | Trung bình |
| TC_TCHU_072 | Ngoại lệ | Kiểm tra click vào camera vừa bị xóa bởi người khác | Thấp |
| TC_TCHU_073 | Phân quyền | Kiểm tra hiển thị menu Quản lý tài khoản > Tài khoản nhân viên khi vai trò có quyền "Xem danh sách và chi tiết tài khoản nhân viên" | Cao |
| TC_TCHU_074 | Phân quyền | Kiểm tra ẩn menu Quản lý tài khoản > Tài khoản nhân viên khi vai trò không có quyền "Xem danh sách và chi tiết tài khoản nhân viên" | Cao |
| TC_TCHU_075 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý tài khoản > Tài khoản nhân viên khi không có quyền | Cao |
| TC_TCHU_076 | Phân quyền | Kiểm tra hiển thị menu Quản lý tài khoản > Tài khoản khách hàng khi vai trò có quyền "Xem danh sách và chi tiết tài khoản khách hàng" | Cao |
| TC_TCHU_077 | Phân quyền | Kiểm tra ẩn menu Quản lý tài khoản > Tài khoản khách hàng khi vai trò không có quyền "Xem danh sách và chi tiết tài khoản khách hàng" | Cao |
| TC_TCHU_078 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý tài khoản > Tài khoản khách hàng khi không có quyền | Cao |
| TC_TCHU_079 | Phân quyền | Kiểm tra hiển thị menu Quản lý vai trò khi vai trò có quyền "Xem danh sách vai trò" | Cao |
| TC_TCHU_080 | Phân quyền | Kiểm tra ẩn menu Quản lý vai trò khi vai trò không có quyền "Xem danh sách vai trò" | Cao |
| TC_TCHU_081 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý vai trò khi không có quyền | Cao |
| TC_TCHU_082 | Phân quyền | Kiểm tra hiển thị menu Quản lý camera khi vai trò có quyền "Xem danh sách và chi tiết camera" | Cao |
| TC_TCHU_083 | Phân quyền | Kiểm tra ẩn menu Quản lý camera khi vai trò không có quyền "Xem danh sách và chi tiết camera" | Cao |
| TC_TCHU_084 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý camera khi không có quyền | Cao |
| TC_TCHU_085 | Phân quyền | Kiểm tra ẩn icon Gán tài khoản khi vai trò không có quyền cấu hình xem camera | Cao |
| TC_TCHU_086 | Phân quyền | Kiểm tra hiển thị icon Gán tài khoản khi vai trò có quyền cấu hình xem camera | Cao |
| TC_TCHU_087 | Phân quyền | Kiểm tra khu vực Danh sách camera trên Trang chủ khi vai trò không có quyền xem camera | Trung bình |
| TC_TCHU_088 | Phân quyền | Kiểm tra Trang chủ của tài khoản chưa được phân quyền | Cao |
| TC_TCHU_089 | Phân quyền | Kiểm tra Super Admin thấy đầy đủ menu | Cao |
| TC_TCHU_090 | Phân quyền | Kiểm tra menu hiển thị với vai trò CSKH | Cao |
| TC_TCHU_091 | Phân quyền | Kiểm tra menu hiển thị với vai trò IT vận hành | Cao |
| TC_TCHU_092 | Phân quyền | Kiểm tra menu cập nhật theo quyền mới sau khi tải lại trang | Cao |
| TC_TCHU_093 | Bảo mật | Kiểm tra truy cập trực tiếp URL Trang chủ khi chưa đăng nhập | Cao |
| TC_TCHU_094 | Bảo mật | Kiểm tra lời chào không thực thi mã script trong Họ và tên | Trung bình |
| TC_TCHU_095 | Tương thích | Kiểm tra hiển thị Trang chủ trên trình duyệt Google Chrome | Thấp |
| TC_TCHU_096 | Tương thích | Kiểm tra hiển thị Trang chủ trên trình duyệt Microsoft Edge | Thấp |
| TC_TCHU_097 | Tương thích | Kiểm tra hiển thị Trang chủ trên trình duyệt Mozilla Firefox | Thấp |
| TC_TCHU_098 | Tương thích | Kiểm tra hiển thị Trang chủ trên trình duyệt Safari (macOS) | Thấp |
| TC_TCHU_099 | Tương thích | Kiểm tra bố cục Trang chủ ở độ phân giải 1440px | Trung bình |
| TC_TCHU_100 | Tương thích | Kiểm tra bố cục Trang chủ ở độ phân giải 1920px | Thấp |

## Chi tiết

### TC_TCHU_001 - Kiểm tra hệ thống tự chuyển vào Trang chủ sau khi đăng nhập thành công

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.2 bước 1
- **Tiền điều kiện:** Chưa đăng nhập. Tồn tại tài khoản Super Admin Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Trang chủ

### TC_TCHU_002 - Kiểm tra điều hướng về Trang chủ từ menu Trang chủ trên Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Sidebar
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click menu "Trang chủ" trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Trang chủ
- **Ghi chú:** Chờ xác nhận Q-11: Figma không có mục "Trang chủ" trên Sidebar. Nếu thiết kế bỏ mục này, kiểm tra cách quay về Trang chủ (vd click logo).

### TC_TCHU_003 - Kiểm tra điều hướng tới Danh sách nhân viên từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click menu Quản lý tài khoản > Tài khoản nhân viên
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách nhân viên"

### TC_TCHU_004 - Kiểm tra điều hướng tới Danh sách khách hàng từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click menu Quản lý tài khoản > Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách khách hàng"

### TC_TCHU_005 - Kiểm tra điều hướng tới Quản lý vai trò từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Quản lý vai trò"

### TC_TCHU_006 - Kiểm tra điều hướng tới Quản lý camera từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click menu Quản lý camera
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Quản lý camera

### TC_TCHU_007 - Kiểm tra điều hướng khi click "Xem tất cả" tại khu vực Danh sách camera

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click link "Xem tất cả" ở góc phải tiêu đề "Danh sách camera"
- **Kết quả mong muốn:**
  1. Chuyển đến chức năng Danh sách camera (Quản lý camera)

### TC_TCHU_008 - Kiểm tra điều hướng khi click mũi tên trên card Tài khoản khách hàng

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click icon mũi tên (→) ở góc phải card "Tài khoản mẹ"
- **Kết quả mong muốn:**
  1. Chuyển đến màn hình Danh sách khách hàng
- **Ghi chú:** Chỉ có trên Figma (tooltip "Xem tất cả"), SRS chưa mô tả đích điều hướng; giả định là Danh sách khách hàng.

### TC_TCHU_009 - Kiểm tra điều hướng khi click Tên camera trong Danh sách camera

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click Tên camera (hyperlink) của dòng đầu tiên
- **Kết quả mong muốn:**
  1. Chuyển đến màn hình chi tiết của đúng camera vừa click
- **Ghi chú:** Giả định: hyperlink mở Chi tiết camera (chưa có SRS Quản lý camera).

### TC_TCHU_010 - Kiểm tra điều hướng khi click icon Gán tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #7
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Có camera Active chưa gán tài khoản
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click icon Gán tài khoản tại cột Tác vụ của camera chưa gán
- **Kết quả mong muốn:**
  1. Mở màn hình gán camera cho đúng camera đã chọn

### TC_TCHU_011 - Kiểm tra hiển thị lời chào ở header Trang chủ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Header #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát lời chào ở header Trang chủ
- **Kết quả mong muốn:**
  1. Header hiển thị "Xin chào, Nguyễn Văn Quản Trị!" (đúng Họ và tên của người đang đăng nhập)

### TC_TCHU_012 - Kiểm tra hiển thị tên card Tài khoản khách hàng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Khu vực Thống kê #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát tên card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card đầu tiên hiển thị tên "Tài khoản khách hàng"
- **Ghi chú:** Chờ xác nhận Q-11: Figma đặt tên card là "Tài khoản mẹ".

### TC_TCHU_013 - Kiểm tra tooltip icon (i) trên card Tài khoản khách hàng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, di chuột (hover) vào icon (i) trên card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hover icon (i) cạnh tên card hiển thị tooltip "Tài khoản đang hoạt động"
- **Ghi chú:** Chỉ có trên Figma, SRS chưa mô tả.

### TC_TCHU_014 - Kiểm tra hiển thị tên card Camera hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Khu vực Thống kê #2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát tên card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card thứ hai hiển thị tên "Camera hoạt động"

### TC_TCHU_015 - Kiểm tra hiển thị tên card Camera không hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Khu vực Thống kê #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát tên card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card thứ ba hiển thị tên "Camera không hoạt động"

### TC_TCHU_016 - Kiểm tra card Camera không hoạt động hiển thị màu đỏ cảnh báo

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Khu vực Thống kê #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát card Camera không hoạt động hiển thị màu đỏ cảnh báo
- **Kết quả mong muốn:**
  1. Card "Camera không hoạt động" hiển thị màu đỏ cảnh báo, phân biệt với 2 card còn lại

### TC_TCHU_017 - Kiểm tra định dạng số trên card thống kê khi giá trị nhỏ hơn 10

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát định dạng số trên card thống kê khi giá trị nhỏ hơn 10
- **Kết quả mong muốn:**
  1. Số liệu hiển thị dạng 2 chữ số có số 0 đứng trước (vd "02") theo Figma
- **Ghi chú:** SRS chưa quy định định dạng số; Figma hiển thị "02". Cần BA xác nhận.

### TC_TCHU_018 - Kiểm tra hiển thị tiêu đề khu vực Danh sách camera

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.2; Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát tiêu đề khu vực Danh sách camera
- **Kết quả mong muốn:**
  1. Hiển thị tiêu đề "Danh sách camera" phía dưới 3 card thống kê

### TC_TCHU_019 - Kiểm tra hiển thị link "Xem tất cả"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát link "Xem tất cả"
- **Kết quả mong muốn:**
  1. Link "Xem tất cả" hiển thị ở góc phải cùng hàng với tiêu đề "Danh sách camera"

### TC_TCHU_020 - Kiểm tra hiển thị tiêu đề các cột của bảng Danh sách camera

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera; Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát tiêu đề các cột của bảng Danh sách camera
- **Kết quả mong muốn:**
  1. Bảng có các cột theo thứ tự: Tên camera, Nôi - Phòng, Thông tin mẹ, Bé được gán, Tài khoản người thân, Trạng thái, Tác vụ

### TC_TCHU_021 - Kiểm tra hiển thị cột Tên camera

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Tên camera
- **Kết quả mong muốn:**
  1. Mỗi dòng hiển thị Tên camera dạng hyperlink (gạch chân)
  2. Mã thiết bị hiển thị ở dòng dưới Tên camera

### TC_TCHU_022 - Kiểm tra hiển thị cột Nôi - Phòng

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Nôi - Phòng
- **Kết quả mong muốn:**
  1. Hiển thị Mã nôi (vd "Nôi N2011")
  2. Vị trí nôi (phòng) hiển thị ở dòng dưới (vd "Phòng 201")

### TC_TCHU_023 - Kiểm tra tooltip icon (i) tại cột Nôi - Phòng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, di chuột (hover) vào icon (i) tại cột Nôi - Phòng
- **Kết quả mong muốn:**
  1. Hover icon (i) cạnh Mã nôi hiển thị tooltip "Vị trí nôi"
- **Ghi chú:** Chỉ có trên Figma, SRS chưa mô tả.

### TC_TCHU_024 - Kiểm tra hiển thị cột Thông tin mẹ với camera đã gán và lượt gán đang hiệu lực

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Thông tin mẹ với camera đã gán và lượt gán đang hiệu lực
- **Kết quả mong muốn:**
  1. Hiển thị avatar và Họ và tên của TK chính có lượt gán đang hiệu lực
  2. Hiển thị Mã khách hàng
  3. Hiển thị vị trí phòng của mẹ

### TC_TCHU_025 - Kiểm tra cột Thông tin mẹ để trống với camera chưa gán

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #3; Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Thông tin mẹ để trống với camera chưa gán
- **Kết quả mong muốn:**
  1. Dòng camera chưa gán không hiển thị thông tin mẹ

### TC_TCHU_026 - Kiểm tra hiển thị cột Bé được gán

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #4
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Bé được gán
- **Kết quả mong muốn:**
  1. Mỗi bé được gán hiển thị dạng tag Họ và tên bé

### TC_TCHU_027 - Kiểm tra hiển thị cột Tài khoản người thân

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #5
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Tài khoản người thân
- **Kết quả mong muốn:**
  1. Hiển thị avatar các TK phụ của TK chính, tối đa 5 avatar
- **Ghi chú:** Figma hiển thị thêm nhãn "+5" sau dãy avatar; SRS chưa mô tả nhãn "+N" vì tối đa chỉ có 5 TK phụ.

### TC_TCHU_028 - Kiểm tra tooltip danh sách họ tên tại cột Tài khoản người thân

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #5
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, di chuột (hover) vào danh sách họ tên tại cột Tài khoản người thân
- **Kết quả mong muốn:**
  1. Hover dãy avatar hiển thị tooltip danh sách họ tên các TK phụ

### TC_TCHU_029 - Kiểm tra cột Tài khoản người thân để trống khi TK chính không có TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 #5
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát cột Tài khoản người thân để trống khi TK chính không có TK phụ
- **Kết quả mong muốn:**
  1. Cột Tài khoản người thân không hiển thị avatar nào

### TC_TCHU_030 - Kiểm tra hiển thị trạng thái camera Active

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #6
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát trạng thái camera Active
- **Kết quả mong muốn:**
  1. Camera Active hiển thị nhãn "Hoạt động" màu xanh lá

### TC_TCHU_031 - Kiểm tra hiển thị trạng thái camera Offline

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #6
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát trạng thái camera Offline
- **Kết quả mong muốn:**
  1. Camera Offline hiển thị nhãn "Không hoạt động" màu đỏ

### TC_TCHU_032 - Kiểm tra hiển thị trạng thái camera Bảo trì

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #6
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát trạng thái camera Bảo trì
- **Kết quả mong muốn:**
  1. Camera Bảo trì hiển thị nhãn "Bảo trì" màu cam

### TC_TCHU_033 - Kiểm tra tooltip icon Gán tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, di chuột (hover) vào icon Gán tài khoản
- **Kết quả mong muốn:**
  1. Hover icon Gán tài khoản hiển thị tooltip "Gắn tài khoản"
- **Ghi chú:** Chỉ có trên Figma.

### TC_TCHU_034 - Kiểm tra menu tác vụ mở rộng (⋮) của dòng camera

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát menu tác vụ mở rộng (⋮) của dòng camera
- **Kết quả mong muốn:**
  1. Click icon ⋮ hiển thị menu gồm: Xem chi tiết, Đổi cam, Gỡ cam
- **Ghi chú:** Chỉ có trên Figma (homepage2.png); SRS Trang chủ chưa mô tả menu này, thuộc chức năng Gán camera.

### TC_TCHU_035 - Kiểm tra hiển thị điều khiển phân trang

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát điều khiển phân trang
- **Kết quả mong muốn:**
  1. Hiển thị nút trang trước (<), các số trang, nút trang sau (>) và ô chọn số bản ghi/trang

### TC_TCHU_036 - Kiểm tra giá trị mặc định số bản ghi/trang của Danh sách camera

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát giá trị mặc định số bản ghi/trang của Danh sách camera
- **Kết quả mong muốn:**
  1. Ô chọn số bản ghi/trang mặc định là 10
  2. Bảng hiển thị tối đa 10 dòng
- **Ghi chú:** Chờ xác nhận Q-10: Figma hiển thị "20/trang"; quy tắc chung mặc định 20.

### TC_TCHU_037 - Kiểm tra các lựa chọn số bản ghi/trang

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Danh sách camera #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát các lựa chọn số bản ghi/trang
- **Kết quả mong muốn:**
  1. Dropdown có các lựa chọn 10, 20, 50
- **Ghi chú:** Chờ xác nhận Q-10: quy tắc chung có thêm lựa chọn 100.

### TC_TCHU_038 - Kiểm tra hiển thị logo Momora trên Sidebar

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát logo Momora trên Sidebar
- **Kết quả mong muốn:**
  1. Logo và tên "MOMORA" hiển thị ở đầu Sidebar

### TC_TCHU_039 - Kiểm tra hiển thị Sidebar ở trạng thái mở rộng

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Bố cục chung
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát sidebar ở trạng thái mở rộng
- **Kết quả mong muốn:**
  1. Sidebar hiển thị icon và tên của từng menu

### TC_TCHU_040 - Kiểm tra hiển thị thông tin người dùng ở cuối Sidebar

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma Homepage (docs/figma/dang_nhap/homepage1.png, homepage2.png)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát thông tin người dùng ở cuối Sidebar
- **Kết quả mong muốn:**
  1. Cuối Sidebar hiển thị avatar, họ tên và email của người đang đăng nhập
- **Ghi chú:** Chỉ có trên Figma.

### TC_TCHU_041 - Kiểm tra thu gọn Sidebar

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Bố cục chung
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click nút thu gọn Sidebar (icon cạnh logo)
- **Kết quả mong muốn:**
  1. Sidebar chuyển sang trạng thái thu gọn, chỉ hiển thị icon menu
  2. Không còn hiển thị tên menu

### TC_TCHU_042 - Kiểm tra tooltip tên menu khi hover icon ở Sidebar thu gọn

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Bố cục chung
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Sidebar đang thu gọn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, hover icon menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Quản lý vai trò"

### TC_TCHU_043 - Kiểm tra mở rộng lại Sidebar

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Bố cục chung
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Sidebar đang thu gọn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click nút mở rộng Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị lại icon và tên menu

### TC_TCHU_044 - Kiểm tra lời chào khi Họ và tên người dùng rất dài

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Header #1
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản nhân viên có Họ và tên dài 100 ký tự
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản nhân viên có Họ và tên dài 100 ký tự
  2. Tại Trang chủ, quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Lời chào hiển thị đầy đủ hoặc cắt "…" gọn gàng, không đè lên các card thống kê

### TC_TCHU_045 - Kiểm tra Danh sách camera khi không có dữ liệu

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Danh sách
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống chưa có camera nào
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát khu vực Danh sách camera
- **Kết quả mong muốn:**
  1. Bảng không có dòng dữ liệu, hiển thị thông báo không có dữ liệu
  2. Card Camera hoạt động và Camera không hoạt động hiển thị 0
- **Ghi chú:** Chờ xác nhận Q-15: câu thông báo khi danh sách rỗng.

### TC_TCHU_046 - Kiểm tra số liệu card Tài khoản khách hàng bằng số TK chính đang Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.2 bước 2; 2.4 Thống kê #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát số liệu card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card hiển thị 12

### TC_TCHU_047 - Kiểm tra card Tài khoản khách hàng không tính TK chính Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 Thống kê #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Quan sát số liệu card
  3. So sánh với số TK chính trạng thái Đã khóa trong Danh sách khách hàng
- **Kết quả mong muốn:**
  1. Card hiển thị 12 (không cộng 3 TK chính Đã khóa)

### TC_TCHU_048 - Kiểm tra card Tài khoản khách hàng không tính TK phụ (người thân)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 Thống kê #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát số liệu card
- **Kết quả mong muốn:**
  1. Card hiển thị 12 (không cộng 8 TK phụ)

### TC_TCHU_049 - Kiểm tra card Tài khoản khách hàng không tính TK chính đã xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Thống kê #1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì. Có 1 TK chính đã bị xóa
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát số liệu card
- **Kết quả mong muốn:**
  1. Card hiển thị 12

### TC_TCHU_050 - Kiểm tra số liệu card Camera hoạt động bằng số camera đang online

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.2 bước 2; 2.4 Thống kê #2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát số liệu card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card hiển thị 20

### TC_TCHU_051 - Kiểm tra số liệu card Camera không hoạt động bằng số camera đang offline

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.2 bước 2; 2.4 Thống kê #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát số liệu card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card hiển thị 2

### TC_TCHU_052 - Kiểm tra camera trạng thái Bảo trì được tính vào card nào

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Thống kê #2, #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Chuẩn bị dữ liệu đã biết: 12 TK chính Hoạt động, 3 TK chính Đã khóa, 8 TK phụ Hoạt động; 20 camera Active, 2 camera Offline, 1 camera Bảo trì
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát 2 card Camera hoạt động và Camera không hoạt động
- **Kết quả mong muốn:**
  1. Camera Bảo trì được tính đúng theo quy tắc BA xác nhận; tổng 2 card khớp với quy tắc đó
- **Ghi chú:** Câu hỏi mới: SRS chưa nói camera Bảo trì tính vào card nào (hay không tính).

### TC_TCHU_053 - Kiểm tra số liệu card camera cập nhật realtime khi camera mất kết nối

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.2 bước 2 (realtime)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Camera CAM-TEST-01 đang Active
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Ghi nhận số liệu 2 card camera
  3. Ngắt nguồn/mạng của camera CAM-TEST-01
  4. Chờ hệ thống ghi nhận Offline, không tải lại trang
- **Kết quả mong muốn:**
  1. Card Camera hoạt động giảm 1
  2. Card Camera không hoạt động tăng 1
  3. Không cần tải lại trang
- **Ghi chú:** Cần hỗ trợ IT vận hành để ngắt camera thật hoặc giả lập trạng thái.

### TC_TCHU_054 - Kiểm tra số liệu card camera cập nhật realtime khi camera kết nối lại

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.2 bước 2 (realtime)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Camera CAM-TEST-01 đang Offline
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Ghi nhận số liệu 2 card camera
  3. Cấp lại nguồn/mạng cho camera CAM-TEST-01
  4. Chờ hệ thống ghi nhận online, không tải lại trang
- **Kết quả mong muốn:**
  1. Card Camera hoạt động tăng 1
  2. Card Camera không hoạt động giảm 1

### TC_TCHU_055 - Kiểm tra thứ tự sắp xếp mặc định của Danh sách camera

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Danh sách và phân trang
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, quan sát thứ tự các dòng trong Danh sách camera
- **Kết quả mong muốn:**
  1. Camera tạo mới nhất hiển thị ở đầu danh sách (sắp xếp theo Thời gian tạo giảm dần)

### TC_TCHU_056 - Kiểm tra chuyển sang trang sau bằng nút >

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click nút > tại phân trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 2 với các camera tiếp theo, không trùng camera ở trang 1
  2. Số trang 2 được đánh dấu đang chọn

### TC_TCHU_057 - Kiểm tra quay lại trang trước bằng nút <

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán. Đang ở trang 2
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click nút < tại phân trang
- **Kết quả mong muốn:**
  1. Hiển thị lại trang 1

### TC_TCHU_058 - Kiểm tra chuyển trang bằng cách click số trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click số trang "2"
- **Kết quả mong muốn:**
  1. Hiển thị dữ liệu trang 2

### TC_TCHU_059 - Kiểm tra nút < bị vô hiệu hóa ở trang đầu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, ở trang 1, click nút <
- **Kết quả mong muốn:**
  1. Nút < ở trạng thái disable, không chuyển trang
- **Ghi chú:** Giả định: nút < disable ở trang đầu.

### TC_TCHU_060 - Kiểm tra nút > bị vô hiệu hóa ở trang cuối

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán. Đang ở trang cuối
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click nút >
- **Kết quả mong muốn:**
  1. Nút > ở trạng thái disable, không chuyển trang
- **Ghi chú:** Giả định: nút > disable ở trang cuối.

### TC_TCHU_061 - Kiểm tra đổi số bản ghi/trang sang 20

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, chọn 20 tại ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Bảng hiển thị tối đa 20 dòng
  2. Số trang được tính lại theo 20 bản ghi/trang
  3. Quay về trang 1
- **Ghi chú:** Giả định: đổi số bản ghi/trang thì quay về trang 1.

### TC_TCHU_062 - Kiểm tra đổi số bản ghi/trang sang 50

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #8
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, chọn 50 tại ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Bảng hiển thị toàn bộ camera (≤50) trên 1 trang
  2. Chỉ còn 1 số trang

### TC_TCHU_063 - Kiểm tra cột Thông tin mẹ không hiển thị TK chính có lượt gán đã hết hiệu lực

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 #3 (TK chính có lượt gán đang hiệu lực)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Có camera CAM-TEST-02 gán cho TK chính với Thời hạn hiệu lực đã kết thúc hôm qua
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, tìm dòng camera CAM-TEST-02 trong Danh sách camera
- **Kết quả mong muốn:**
  1. Cột Thông tin mẹ của CAM-TEST-02 trống
  2. Cột Bé được gán và Tài khoản người thân trống

### TC_TCHU_064 - Kiểm tra cột Thông tin mẹ không hiển thị lượt gán chưa tới ngày hiệu lực

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Có camera CAM-TEST-03 gán cho TK chính với Ngày bắt đầu là ngày mai
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, tìm dòng camera CAM-TEST-03
- **Kết quả mong muốn:**
  1. Cột Thông tin mẹ của CAM-TEST-03 trống
- **Ghi chú:** Giả định: lượt gán có Ngày bắt đầu trong tương lai chưa "đang hiệu lực".

### TC_TCHU_065 - Kiểm tra cột Tài khoản người thân hiển thị đủ 5 avatar khi TK chính có 5 TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #5; SRS QLTK 2.3 (tối đa 5 TK phụ)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. TK chính có đúng 5 TK phụ, đang được gán camera hiệu lực
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, tìm dòng camera của TK chính này
- **Kết quả mong muốn:**
  1. Hiển thị đủ 5 avatar TK phụ
  2. Tooltip liệt kê đủ 5 họ tên

### TC_TCHU_066 - Kiểm tra card Tài khoản khách hàng giảm khi khóa 1 TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 Thống kê #1; SRS QLTK 2.5
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. TK chính kh.chinh02 đang Hoạt động. Mở thêm 1 tab Danh sách khách hàng
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Ghi nhận số liệu card Tài khoản khách hàng (N)
  3. Tại tab Danh sách khách hàng, khóa TK chính kh.chinh02
  4. Quay lại Trang chủ
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng hiển thị N-1

### TC_TCHU_067 - Kiểm tra card Tài khoản khách hàng tăng khi mở khóa 1 TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 Thống kê #1; SRS QLTK 2.6
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. TK chính kh.chinh02 đang Đã khóa
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Ghi nhận số liệu card (N)
  3. Mở khóa TK chính kh.chinh02 tại Danh sách khách hàng
  4. Quay lại Trang chủ
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng hiển thị N+1

### TC_TCHU_068 - Kiểm tra Danh sách camera cập nhật thông tin mẹ sau khi gán camera

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.4 #3-#5, #7
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Camera CAM-TEST-04 Active chưa gán. TK chính kh.chinh03 Hoạt động
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Click icon Gán tài khoản của CAM-TEST-04
  3. Gán cho kh.chinh03 với thời hạn từ hôm nay, khung giờ hợp lệ và lưu
  4. Quay lại Trang chủ
- **Kết quả mong muốn:**
  1. Dòng CAM-TEST-04 hiển thị Thông tin mẹ của kh.chinh03
  2. Hiển thị Bé được gán và Tài khoản người thân của kh.chinh03

### TC_TCHU_069 - Kiểm tra trạng thái trong Danh sách camera và card thống kê khi chuyển camera sang Bảo trì

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.4 #6; Ma trận #19
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Camera CAM-TEST-05 Active
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Vào Quản lý camera, chỉnh sửa CAM-TEST-05, chọn trạng thái Bảo trì và lưu
  3. Quay lại Trang chủ
- **Kết quả mong muốn:**
  1. Dòng CAM-TEST-05 hiển thị nhãn "Bảo trì" màu cam
  2. Card Camera hoạt động giảm 1
- **Ghi chú:** Phụ thuộc câu hỏi camera Bảo trì tính vào card nào.

### TC_TCHU_070 - Kiểm tra thông báo khi mất kết nối mạng lúc tải Trang chủ

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Thông báo hệ thống
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Ngắt mạng (DevTools > Network > Offline)
  3. Nhấn F5 hoặc click menu Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị toast góc trên bên phải: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Toast tự đóng sau 3 giây

### TC_TCHU_071 - Kiểm tra thông báo khi máy chủ lỗi lúc tải số liệu thống kê

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Thông báo hệ thống
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Giả lập API thống kê trả lỗi 500
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, tải lại Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Trang không bị trắng, Sidebar vẫn dùng được
- **Ghi chú:** Cần Dev hỗ trợ giả lập lỗi máy chủ.

### TC_TCHU_072 - Kiểm tra click vào camera vừa bị xóa bởi người khác

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Checklist hướng dẫn mục 3 (tài nguyên đã bị xóa)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Camera CAM-TEST-06 đang hiển thị trên Trang chủ; một Super Admin khác xóa camera này
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Tại Trang chủ, click Tên camera CAM-TEST-06 trên Trang chủ (chưa tải lại trang)
- **Kết quả mong muốn:**
  1. Hệ thống báo camera không còn tồn tại hoặc tải lại danh sách; không hiển thị trang lỗi kỹ thuật
- **Ghi chú:** SRS chưa có câu thông báo; ghi nhận thực tế.

### TC_TCHU_073 - Kiểm tra hiển thị menu Quản lý tài khoản > Tài khoản nhân viên khi vai trò có quyền "Xem danh sách và chi tiết tài khoản nhân viên"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #1
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý tài khoản > Tài khoản nhân viên

### TC_TCHU_074 - Kiểm tra ẩn menu Quản lý tài khoản > Tài khoản nhân viên khi vai trò không có quyền "Xem danh sách và chi tiết tài khoản nhân viên"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #1
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu Quản lý tài khoản > Tài khoản nhân viên

### TC_TCHU_075 - Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý tài khoản > Tài khoản nhân viên khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung; Ma trận #1
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản nhân viên"
  2. Tại Trang chủ, nhập trực tiếp URL màn hình Quản lý tài khoản > Tài khoản nhân viên vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu của màn hình
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc trang báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn hình/câu thông báo khi không có quyền; ghi nhận thực tế.

### TC_TCHU_076 - Kiểm tra hiển thị menu Quản lý tài khoản > Tài khoản khách hàng khi vai trò có quyền "Xem danh sách và chi tiết tài khoản khách hàng"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #6
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý tài khoản > Tài khoản khách hàng

### TC_TCHU_077 - Kiểm tra ẩn menu Quản lý tài khoản > Tài khoản khách hàng khi vai trò không có quyền "Xem danh sách và chi tiết tài khoản khách hàng"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #6
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu Quản lý tài khoản > Tài khoản khách hàng

### TC_TCHU_078 - Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý tài khoản > Tài khoản khách hàng khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung; Ma trận #6
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng"
  2. Tại Trang chủ, nhập trực tiếp URL màn hình Quản lý tài khoản > Tài khoản khách hàng vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu của màn hình
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc trang báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn hình/câu thông báo khi không có quyền; ghi nhận thực tế.

### TC_TCHU_079 - Kiểm tra hiển thị menu Quản lý vai trò khi vai trò có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #11
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách vai trò"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý vai trò

### TC_TCHU_080 - Kiểm tra ẩn menu Quản lý vai trò khi vai trò không có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #11
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách vai trò"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu Quản lý vai trò

### TC_TCHU_081 - Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý vai trò khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung; Ma trận #11
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách vai trò"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách vai trò"
  2. Tại Trang chủ, nhập trực tiếp URL màn hình Quản lý vai trò vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu của màn hình
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc trang báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn hình/câu thông báo khi không có quyền; ghi nhận thực tế.

### TC_TCHU_082 - Kiểm tra hiển thị menu Quản lý camera khi vai trò có quyền "Xem danh sách và chi tiết camera"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #16
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết camera"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh ĐƯỢC cấp quyền "Xem danh sách và chi tiết camera"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý camera

### TC_TCHU_083 - Kiểm tra ẩn menu Quản lý camera khi vai trò không có quyền "Xem danh sách và chi tiết camera"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận #16
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết camera"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò tùy chỉnh KHÔNG được cấp quyền "Xem danh sách và chi tiết camera"
  2. Tại Trang chủ, quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu Quản lý camera

### TC_TCHU_084 - Kiểm tra chặn truy cập trực tiếp URL của menu Quản lý camera khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung; Ma trận #16
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết camera"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản có vai trò KHÔNG được cấp quyền "Xem danh sách và chi tiết camera"
  2. Tại Trang chủ, nhập trực tiếp URL màn hình Quản lý camera vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu của màn hình
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc trang báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn hình/câu thông báo khi không có quyền; ghi nhận thực tế.

### TC_TCHU_085 - Kiểm tra ẩn icon Gán tài khoản khi vai trò không có quyền cấu hình xem camera

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.1 điều kiện đặc biệt; Ma trận #22
- **Tiền điều kiện:** Đã đăng nhập bằng vai trò có quyền Xem danh sách camera nhưng KHÔNG có quyền "Cấu hình xem camera (gán/gỡ camera, khung giờ, thời hạn)". Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản theo tiền điều kiện
  2. Tại Trang chủ, quan sát cột Tác vụ của Danh sách camera
- **Kết quả mong muốn:**
  1. Không hiển thị icon Gán tài khoản ở các dòng camera

### TC_TCHU_086 - Kiểm tra hiển thị icon Gán tài khoản khi vai trò có quyền cấu hình xem camera

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.1 điều kiện đặc biệt; Ma trận #22
- **Tiền điều kiện:** Đã đăng nhập bằng vai trò có quyền "Cấu hình xem camera". Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản theo tiền điều kiện
  2. Tại Trang chủ, quan sát cột Tác vụ của Danh sách camera
- **Kết quả mong muốn:**
  1. Hiển thị icon Gán tài khoản ở các dòng camera

### TC_TCHU_087 - Kiểm tra khu vực Danh sách camera trên Trang chủ khi vai trò không có quyền xem camera

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 2.1 điều kiện đặc biệt
- **Tiền điều kiện:** Đã đăng nhập bằng vai trò tùy chỉnh KHÔNG có quyền "Xem danh sách và chi tiết camera"
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản theo tiền điều kiện
  2. Tại Trang chủ, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu camera trong khu vực Danh sách camera
- **Ghi chú:** SRS chỉ ghi "Danh sách camera và các tác vụ chỉ hiển thị chức năng được phân quyền"; cần BA xác nhận ẩn cả khu vực hay chỉ ẩn dữ liệu, và 3 card thống kê có ẩn không.

### TC_TCHU_088 - Kiểm tra Trang chủ của tài khoản chưa được phân quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1; 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản tự tạo chưa có vai trò (nv.moi03@momora.vn)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.moi03@momora.vn
  2. Tại Trang chủ, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."
  2. Sidebar không có menu chức năng
  3. Không hiển thị Danh sách camera
- **Ghi chú:** Figma chưa có thiết kế cho trạng thái này (Q-24).

### TC_TCHU_089 - Kiểm tra Super Admin thấy đầy đủ menu

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung - Bố cục chung; Ma trận (Super Admin 22 quyền)
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản Super Admin
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin
  2. Tại Trang chủ, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị đủ: Trang chủ; Quản lý tài khoản (Tài khoản nhân viên, Tài khoản khách hàng); Quản lý vai trò; Quản lý camera; Đăng xuất

### TC_TCHU_090 - Kiểm tra menu hiển thị với vai trò CSKH

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6, #16 (cột Lễ tân = CSKH)
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản vai trò mặc định CSKH (quyền theo ma trận)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản vai trò mặc định CSKH (quyền theo ma trận)
  2. Tại Trang chủ, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị menu Quản lý tài khoản > Tài khoản khách hàng và Quản lý camera
  2. Không hiển thị menu Tài khoản nhân viên và Quản lý vai trò

### TC_TCHU_091 - Kiểm tra menu hiển thị với vai trò IT vận hành

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1, #6, #11, #16 (cột Nhân viên IT = IT vận hành)
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản vai trò mặc định IT vận hành (quyền theo ma trận)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản vai trò mặc định IT vận hành (quyền theo ma trận)
  2. Tại Trang chủ, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị menu Tài khoản nhân viên, Tài khoản khách hàng, Quản lý vai trò, Quản lý camera
- **Ghi chú:** Chờ xác nhận Q-01: SRS Quản lý TK và Vai trò chỉ ghi Super Admin cho TK nhân viên và Quản lý vai trò.

### TC_TCHU_092 - Kiểm tra menu cập nhật theo quyền mới sau khi tải lại trang

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS Vai trò 4.1 điều kiện đầu ra
- **Tiền điều kiện:** Tài khoản vai trò tùy chỉnh A đang đăng nhập, chưa có quyền Xem danh sách vai trò. Super Admin đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Super Admin chỉnh sửa vai trò A, bật quyền "Xem danh sách vai trò" và lưu
  2. Tại trình duyệt của tài khoản vai trò A, quan sát Sidebar trước khi tải lại
  3. Nhấn F5
- **Kết quả mong muốn:**
  1. Trước khi tải lại: chưa hiển thị menu Quản lý vai trò
  2. Sau khi tải lại: hiển thị menu Quản lý vai trò

### TC_TCHU_093 - Kiểm tra truy cập trực tiếp URL Trang chủ khi chưa đăng nhập

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 2.1 điều kiện đầu vào
- **Tiền điều kiện:** Chưa đăng nhập
- **Bước kiểm thử:**
  1. Nhập trực tiếp URL Trang chủ vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập
  2. Không hiển thị số liệu thống kê và Danh sách camera

### TC_TCHU_094 - Kiểm tra lời chào không thực thi mã script trong Họ và tên

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** Bước 5 hướng dẫn (XSS)
- **Tiền điều kiện:** Tài khoản nhân viên có Họ và tên "<script>alert('xss')</script>" (tạo qua drawer Thêm/Sửa tài khoản)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản này
  2. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị hộp thoại alert
  2. Lời chào hiển thị nguyên văn chuỗi ký tự dưới dạng text
- **Ghi chú:** Nếu màn Thêm/Sửa tài khoản chặn ký tự đặc biệt thì đánh dấu Hủy.

### TC_TCHU_095 - Kiểm tra hiển thị Trang chủ trên trình duyệt Google Chrome

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Dùng trình duyệt Google Chrome bản mới nhất
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Quan sát Trang chủ
  3. Thu gọn rồi mở rộng Sidebar
- **Kết quả mong muốn:**
  1. 3 card thống kê và bảng Danh sách camera hiển thị đúng bố cục
  2. Click icon thu gọn: Sidebar chỉ còn icon; click lại: Sidebar hiển thị icon + tên menu

### TC_TCHU_096 - Kiểm tra hiển thị Trang chủ trên trình duyệt Microsoft Edge

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Dùng trình duyệt Microsoft Edge bản mới nhất
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Quan sát Trang chủ
  3. Thu gọn rồi mở rộng Sidebar
- **Kết quả mong muốn:**
  1. 3 card thống kê và bảng Danh sách camera hiển thị đúng bố cục
  2. Click icon thu gọn: Sidebar chỉ còn icon; click lại: Sidebar hiển thị icon + tên menu

### TC_TCHU_097 - Kiểm tra hiển thị Trang chủ trên trình duyệt Mozilla Firefox

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Dùng trình duyệt Mozilla Firefox bản mới nhất
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Quan sát Trang chủ
  3. Thu gọn rồi mở rộng Sidebar
- **Kết quả mong muốn:**
  1. 3 card thống kê và bảng Danh sách camera hiển thị đúng bố cục
  2. Click icon thu gọn: Sidebar chỉ còn icon; click lại: Sidebar hiển thị icon + tên menu

### TC_TCHU_098 - Kiểm tra hiển thị Trang chủ trên trình duyệt Safari (macOS)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Dùng trình duyệt Safari (macOS) bản mới nhất
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị")
  2. Quan sát Trang chủ
  3. Thu gọn rồi mở rộng Sidebar
- **Kết quả mong muốn:**
  1. 3 card thống kê và bảng Danh sách camera hiển thị đúng bố cục
  2. Click icon thu gọn: Sidebar chỉ còn icon; click lại: Sidebar hiển thị icon + tên menu

### TC_TCHU_099 - Kiểm tra bố cục Trang chủ ở độ phân giải 1440px

- **Nhóm:** Tương thích · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung: tối thiểu desktop 1440px
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1440px
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. 3 card thống kê nằm trên 1 hàng
  2. Bảng Danh sách camera hiển thị đủ 7 cột, không có thanh cuộn ngang của trang
  3. Không có phần tử bị chồng lấn

### TC_TCHU_100 - Kiểm tra bố cục Trang chủ ở độ phân giải 1920px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung: tối thiểu desktop 1440px
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin (Họ và tên "Nguyễn Văn Quản Trị"), đang ở Trang chủ. Hệ thống có ít nhất 25 camera, gồm camera trạng thái Active, Offline, Bảo trì; có camera đã gán cho TK chính đang hiệu lực và camera chưa gán
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1920px
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. 3 card thống kê nằm trên 1 hàng
  2. Bảng Danh sách camera hiển thị đủ 7 cột, không có thanh cuộn ngang của trang
  3. Không có phần tử bị chồng lấn
