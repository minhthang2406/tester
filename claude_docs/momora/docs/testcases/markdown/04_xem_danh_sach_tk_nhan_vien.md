# NV_DS - Xem danh sách tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **104** testcase · File Excel: `../04_xem_danh_sach_tk_nhan_vien.xlsx` · Sinh từ `_source/04_xem_danh_sach_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.1; pdr/srs_tai_khoan_nhan_vien.md mục 1; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md #1-#5; Figma node 408-35187

**Tóm tắt:** Người có quyền Xem danh sách TK nhân viên mở màn Danh sách nhân viên để tìm kiếm (Họ tên/Mã NV/Email), lọc theo Vai trò và Trạng thái, phân trang, chọn hàng loạt TK Hoạt động; nút thao tác hiển thị theo trạng thái tài khoản và quyền của vai trò. Danh sách không chứa tài khoản Khách hàng.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Tìm kiếm kiểu "chứa chuỗi" và kết hợp điều kiện lọc theo phép VÀ (như màn Danh sách khách hàng, SRS màn nhân viên chưa ghi).
6. Từ khóa tìm kiếm được tính là 1 điều kiện làm nút Xóa lọc enable.
7. Truy cập trái quyền bị chặn (chuyển Trang chủ hoặc thông báo không có quyền) - SRS chưa mô tả.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-12; Q-13; Q-15; Q-23; Q-24

**Thống kê:** Cao 27 · Trung bình 41 · Thấp 36

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_DS_001 | Điều hướng | Kiểm tra khả năng điều hướng tới màn hình Danh sách nhân viên từ Sidebar | Cao |
| TC_NV_DS_002 | Điều hướng | Kiểm tra menu Quản lý tài khoản trên Sidebar hiển thị 2 mục con | Trung bình |
| TC_NV_DS_003 | Điều hướng | Kiểm tra mục "Tài khoản nhân viên" được đánh dấu đang chọn trên Sidebar | Thấp |
| TC_NV_DS_004 | Điều hướng | Kiểm tra truy cập trực tiếp URL màn hình Danh sách nhân viên khi đã đăng nhập và có quyền | Trung bình |
| TC_NV_DS_005 | Điều hướng | Kiểm tra tải lại trang (F5) khi đang ở màn hình Danh sách nhân viên | Thấp |
| TC_NV_DS_006 | Giao diện | Kiểm tra tiêu đề màn hình | Thấp |
| TC_NV_DS_007 | Giao diện | Kiểm tra badge số lượng tài khoản cạnh tiêu đề màn hình | Thấp |
| TC_NV_DS_008 | Giao diện | Kiểm tra hiển thị nút "Thêm tài khoản" | Trung bình |
| TC_NV_DS_009 | Giao diện | Kiểm tra hiển thị ô Tìm kiếm và placeholder | Thấp |
| TC_NV_DS_010 | Giao diện | Kiểm tra giá trị mặc định của dropdown Vai trò hệ thống | Thấp |
| TC_NV_DS_011 | Giao diện | Kiểm tra danh sách giá trị của dropdown Vai trò hệ thống | Trung bình |
| TC_NV_DS_012 | Giao diện | Kiểm tra giá trị mặc định của dropdown Trạng thái | Thấp |
| TC_NV_DS_013 | Giao diện | Kiểm tra danh sách giá trị của dropdown Trạng thái | Trung bình |
| TC_NV_DS_014 | Giao diện | Kiểm tra trạng thái mặc định của nút "Xóa lọc" | Thấp |
| TC_NV_DS_015 | Giao diện | Kiểm tra hiển thị nút "Tìm kiếm" | Thấp |
| TC_NV_DS_016 | Giao diện | Kiểm tra nhãn tiêu đề các cột của bảng Danh sách nhân viên | Thấp |
| TC_NV_DS_017 | Giao diện | Kiểm tra hiển thị cột Họ và tên | Trung bình |
| TC_NV_DS_018 | Giao diện | Kiểm tra hiển thị cột Mã nhân viên khi tài khoản có Mã nhân viên | Trung bình |
| TC_NV_DS_019 | Giao diện | Kiểm tra hiển thị cột Mã nhân viên khi tài khoản không có Mã nhân viên | Thấp |
| TC_NV_DS_020 | Giao diện | Kiểm tra hiển thị cột Email | Trung bình |
| TC_NV_DS_021 | Giao diện | Kiểm tra hiển thị cột Số điện thoại | Thấp |
| TC_NV_DS_022 | Giao diện | Kiểm tra hiển thị cột Vai trò hệ thống | Trung bình |
| TC_NV_DS_023 | Giao diện | Kiểm tra hiển thị cột Vai trò hệ thống khi tài khoản có nhiều vai trò | Thấp |
| TC_NV_DS_024 | Giao diện | Kiểm tra hiển thị trạng thái Hoạt động | Trung bình |
| TC_NV_DS_025 | Giao diện | Kiểm tra hiển thị trạng thái Đã khóa | Trung bình |
| TC_NV_DS_026 | Giao diện | Kiểm tra icon thao tác hiển thị trên dòng tài khoản Hoạt động | Cao |
| TC_NV_DS_027 | Giao diện | Kiểm tra icon Xóa không hiển thị trên dòng tài khoản Hoạt động | Cao |
| TC_NV_DS_028 | Giao diện | Kiểm tra icon Mở khóa không hiển thị trên dòng tài khoản Hoạt động | Trung bình |
| TC_NV_DS_029 | Giao diện | Kiểm tra icon thao tác hiển thị trên dòng tài khoản Đã khóa | Cao |
| TC_NV_DS_030 | Giao diện | Kiểm tra icon Khóa không hiển thị trên dòng tài khoản Đã khóa | Trung bình |
| TC_NV_DS_031 | Giao diện | Kiểm tra số bản ghi mặc định trên một trang | Trung bình |
| TC_NV_DS_032 | Giao diện | Kiểm tra danh sách lựa chọn số bản ghi trên một trang | Thấp |
| TC_NV_DS_033 | Chức năng | Kiểm tra tài khoản vừa tạo hiển thị ở đầu danh sách | Cao |
| TC_NV_DS_034 | Chức năng | Kiểm tra danh sách sắp xếp theo thời gian tạo giảm dần | Trung bình |
| TC_NV_DS_035 | Chức năng | Kiểm tra danh sách không hiển thị tài khoản có vai trò Khách hàng | Cao |
| TC_NV_DS_036 | Chức năng | Kiểm tra hiển thị tài khoản nhân viên tự tạo khi đăng nhập Google lần đầu | Cao |
| TC_NV_DS_037 | Chức năng | Kiểm tra tìm kiếm theo Họ và tên đầy đủ | Cao |
| TC_NV_DS_038 | Chức năng | Kiểm tra tìm kiếm theo một phần Họ và tên | Trung bình |
| TC_NV_DS_039 | Chức năng | Kiểm tra tìm kiếm không phân biệt dấu tiếng Việt | Trung bình |
| TC_NV_DS_040 | Chức năng | Kiểm tra tìm kiếm không phân biệt chữ hoa, chữ thường | Trung bình |
| TC_NV_DS_041 | Chức năng | Kiểm tra tìm kiếm theo Mã nhân viên | Cao |
| TC_NV_DS_042 | Chức năng | Kiểm tra tìm kiếm theo Mã nhân viên viết thường | Thấp |
| TC_NV_DS_043 | Chức năng | Kiểm tra tìm kiếm theo Email đầy đủ | Cao |
| TC_NV_DS_044 | Chức năng | Kiểm tra tìm kiếm theo một phần Email | Trung bình |
| TC_NV_DS_045 | Chức năng | Kiểm tra tìm kiếm theo Số điện thoại (không thuộc tiêu chí tìm kiếm) | Thấp |
| TC_NV_DS_046 | Chức năng | Kiểm tra tìm kiếm với từ khóa có khoảng trắng đầu và cuối | Trung bình |
| TC_NV_DS_047 | Chức năng | Kiểm tra tìm kiếm không có kết quả | Trung bình |
| TC_NV_DS_048 | Chức năng | Kiểm tra danh sách chưa thay đổi khi chỉ nhập từ khóa mà chưa click nút Tìm kiếm | Thấp |
| TC_NV_DS_049 | Chức năng | Kiểm tra tìm kiếm bằng phím Enter trong ô Tìm kiếm | Thấp |
| TC_NV_DS_050 | Chức năng | Kiểm tra tìm kiếm khi để trống ô Tìm kiếm | Thấp |
| TC_NV_DS_051 | Chức năng | Kiểm tra tìm kiếm với từ khóa rất dài (255 ký tự) | Thấp |
| TC_NV_DS_052 | Chức năng | Kiểm tra lọc theo Vai trò hệ thống = Super Admin | Cao |
| TC_NV_DS_053 | Chức năng | Kiểm tra lọc theo Vai trò hệ thống = CSKH | Trung bình |
| TC_NV_DS_054 | Chức năng | Kiểm tra lọc theo vai trò chưa được gán cho tài khoản nào | Trung bình |
| TC_NV_DS_055 | Chức năng | Kiểm tra lọc theo Trạng thái = Hoạt động | Cao |
| TC_NV_DS_056 | Chức năng | Kiểm tra lọc theo Trạng thái = Đã khóa | Cao |
| TC_NV_DS_057 | Chức năng | Kiểm tra lọc kết hợp Từ khóa + Vai trò + Trạng thái | Cao |
| TC_NV_DS_058 | Chức năng | Kiểm tra lọc kết hợp không có bản ghi thỏa mãn | Trung bình |
| TC_NV_DS_059 | Chức năng | Kiểm tra nút "Xóa lọc" enable khi chọn điều kiện Vai trò hệ thống | Trung bình |
| TC_NV_DS_060 | Chức năng | Kiểm tra nút "Xóa lọc" enable khi chọn điều kiện Trạng thái | Trung bình |
| TC_NV_DS_061 | Chức năng | Kiểm tra nút "Xóa lọc" enable khi chỉ nhập từ khóa tìm kiếm | Thấp |
| TC_NV_DS_062 | Chức năng | Kiểm tra click "Xóa lọc" đưa toàn bộ điều kiện về mặc định | Trung bình |
| TC_NV_DS_063 | Chức năng | Kiểm tra bỏ chọn điều kiện thủ công về mặc định thì nút "Xóa lọc" disable | Thấp |
| TC_NV_DS_064 | Chức năng | Kiểm tra chọn hiển thị 10 bản ghi/trang | Trung bình |
| TC_NV_DS_065 | Chức năng | Kiểm tra chọn hiển thị 50 bản ghi/trang | Trung bình |
| TC_NV_DS_066 | Chức năng | Kiểm tra chọn hiển thị 100 bản ghi/trang | Trung bình |
| TC_NV_DS_067 | Chức năng | Kiểm tra chuyển sang trang kế tiếp bằng nút ">" | Trung bình |
| TC_NV_DS_068 | Chức năng | Kiểm tra quay lại trang trước bằng nút "<" | Trung bình |
| TC_NV_DS_069 | Chức năng | Kiểm tra chuyển trang bằng cách click số trang | Trung bình |
| TC_NV_DS_070 | Chức năng | Kiểm tra nút "<" ở trang đầu tiên | Thấp |
| TC_NV_DS_071 | Chức năng | Kiểm tra nút ">" ở trang cuối cùng | Thấp |
| TC_NV_DS_072 | Chức năng | Kiểm tra quay về trang 1 khi thay đổi điều kiện lọc ở trang khác | Thấp |
| TC_NV_DS_073 | Chức năng | Kiểm tra phân trang khi tổng số bản ghi nhỏ hơn số bản ghi/trang | Thấp |
| TC_NV_DS_074 | Chức năng | Kiểm tra chọn checkbox của tài khoản Hoạt động | Trung bình |
| TC_NV_DS_075 | Chức năng | Kiểm tra không chọn được checkbox của tài khoản Đã khóa | Trung bình |
| TC_NV_DS_076 | Chức năng | Kiểm tra hiển thị thanh thao tác nhanh khi chọn tài khoản | Trung bình |
| TC_NV_DS_077 | Chức năng | Kiểm tra checkbox chọn tất cả ở tiêu đề bảng | Trung bình |
| TC_NV_DS_078 | Chức năng | Kiểm tra bỏ chọn toàn bộ tài khoản thì ẩn thanh thao tác nhanh | Thấp |
| TC_NV_DS_079 | Luồng nghiệp vụ | Kiểm tra vai trò mới tạo xuất hiện trong dropdown lọc Vai trò hệ thống | Trung bình |
| TC_NV_DS_080 | Luồng nghiệp vụ | Kiểm tra dữ liệu cập nhật khi tài khoản bị người khác thay đổi trạng thái | Thấp |
| TC_NV_DS_081 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc tải danh sách | Trung bình |
| TC_NV_DS_082 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc tìm kiếm | Thấp |
| TC_NV_DS_083 | Phân quyền | Kiểm tra menu Tài khoản nhân viên hiển thị với vai trò có quyền Xem | Cao |
| TC_NV_DS_084 | Phân quyền | Kiểm tra menu Tài khoản nhân viên bị ẩn với vai trò không có quyền Xem | Cao |
| TC_NV_DS_085 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL Danh sách nhân viên khi không có quyền | Cao |
| TC_NV_DS_086 | Phân quyền | Kiểm tra truy cập trực tiếp URL Danh sách nhân viên khi chưa đăng nhập | Cao |
| TC_NV_DS_087 | Phân quyền | Kiểm tra ẩn nút "Thêm tài khoản" khi không có quyền Thêm | Cao |
| TC_NV_DS_088 | Phân quyền | Kiểm tra ẩn icon Chỉnh sửa khi không có quyền Chỉnh sửa | Cao |
| TC_NV_DS_089 | Phân quyền | Kiểm tra ẩn icon Khóa/Mở khóa khi không có quyền Khóa/Mở khóa | Cao |
| TC_NV_DS_090 | Phân quyền | Kiểm tra ẩn icon Xóa khi không có quyền Xóa | Cao |
| TC_NV_DS_091 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định được xem và thao tác Danh sách nhân viên | Cao |
| TC_NV_DS_092 | Phân quyền | Kiểm tra vai trò CSKH mặc định không thấy menu Tài khoản nhân viên | Cao |
| TC_NV_DS_093 | Phân quyền | Kiểm tra tài khoản chưa có vai trò không thấy menu Tài khoản nhân viên | Cao |
| TC_NV_DS_094 | Bảo mật | Kiểm tra ô Tìm kiếm với chuỗi SQL injection | Cao |
| TC_NV_DS_095 | Bảo mật | Kiểm tra ô Tìm kiếm với chuỗi script (XSS) | Cao |
| TC_NV_DS_096 | Bảo mật | Kiểm tra ô Tìm kiếm với ký tự đại diện "%" và "_" | Trung bình |
| TC_NV_DS_097 | Bảo mật | Kiểm tra dữ liệu chứa thẻ HTML được hiển thị dạng văn bản trong bảng | Trung bình |
| TC_NV_DS_098 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên trên Google Chrome bản mới nhất | Thấp |
| TC_NV_DS_099 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên trên Microsoft Edge bản mới nhất | Thấp |
| TC_NV_DS_100 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên trên Mozilla Firefox bản mới nhất | Thấp |
| TC_NV_DS_101 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên trên Safari bản mới nhất (macOS) | Thấp |
| TC_NV_DS_102 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên ở độ phân giải 1440px | Thấp |
| TC_NV_DS_103 | Tương thích | Kiểm tra hiển thị màn hình Danh sách nhân viên ở độ phân giải 1920px | Thấp |
| TC_NV_DS_104 | Tương thích | Kiểm tra hiển thị màn hình khi Sidebar ở trạng thái thu gọn | Thấp |

## Chi tiết

### TC_NV_DS_001 - Kiểm tra khả năng điều hướng tới màn hình Danh sách nhân viên từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.2 bước 1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách nhân viên"
  2. Danh sách tài khoản nhân viên được tải và hiển thị trong bảng

### TC_NV_DS_002 - Kiểm tra menu Quản lý tài khoản trên Sidebar hiển thị 2 mục con

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Bố cục
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Menu Quản lý tài khoản mở rộng
  2. Hiển thị 2 mục con: "Tài khoản nhân viên", "Tài khoản khách hàng"

### TC_NV_DS_003 - Kiểm tra mục "Tài khoản nhân viên" được đánh dấu đang chọn trên Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Mục "Tài khoản nhân viên" trên Sidebar được highlight (trạng thái đang chọn)

### TC_NV_DS_004 - Kiểm tra truy cập trực tiếp URL màn hình Danh sách nhân viên khi đã đăng nhập và có quyền

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhập trực tiếp URL của màn hình Danh sách nhân viên vào thanh địa chỉ trình duyệt
  3. Nhấn Enter
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách nhân viên" với đầy đủ dữ liệu
- **Ghi chú:** URL màn hình lấy từ môi trường DEV khi có

### TC_NV_DS_005 - Kiểm tra tải lại trang (F5) khi đang ở màn hình Danh sách nhân viên

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhấn F5
- **Kết quả mong muốn:**
  1. Màn hình "Danh sách nhân viên" được tải lại
  2. Người dùng vẫn ở trạng thái đăng nhập, không bị chuyển về màn Đăng nhập

### TC_NV_DS_006 - Kiểm tra tiêu đề màn hình

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị tiêu đề "Danh sách nhân viên" ở đầu vùng nội dung

### TC_NV_DS_007 - Kiểm tra badge số lượng tài khoản cạnh tiêu đề màn hình

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị badge số lượng cạnh tiêu đề "Danh sách nhân viên"
  2. Giá trị badge bằng tổng số tài khoản nhân viên trong hệ thống
- **Ghi chú:** SRS không mô tả badge; theo Figma (badge "123")

### TC_NV_DS_008 - Kiểm tra hiển thị nút "Thêm tài khoản"

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút "Thêm tài khoản" ở khu vực header của màn hình
- **Ghi chú:** Chờ xác nhận Q-24: frame Danh sách nhân viên trên Figma không có nút "Thêm tài khoản"

### TC_NV_DS_009 - Kiểm tra hiển thị ô Tìm kiếm và placeholder

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #2; Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị ô tìm kiếm có icon kính lúp
  2. Placeholder gợi ý tìm theo Họ và tên / Mã nhân viên / Email
- **Ghi chú:** Chờ xác nhận Q-24: placeholder Figma là "Tìm kiếm tên hoặc mã nhân viên" (thiếu Email so với SRS)

### TC_NV_DS_010 - Kiểm tra giá trị mặc định của dropdown Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dropdown Vai trò hệ thống hiển thị giá trị mặc định "Tất cả vai trò"
- **Ghi chú:** Figma hiển thị "Vai trò: Tất cả"

### TC_NV_DS_011 - Kiểm tra danh sách giá trị của dropdown Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #3; SRS QLTK 1.1.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Hiển thị giá trị "Tất cả vai trò" và toàn bộ vai trò nhân viên đang có trong hệ thống (Super Admin, IT vận hành, CSKH và vai trò do Super Admin tạo)
  2. Không hiển thị vai trò "Khách hàng (chính)", "Khách hàng (người thân)"
- **Ghi chú:** Giả định: danh sách nhân viên không chứa TK khách hàng nên dropdown không có vai trò Khách hàng

### TC_NV_DS_012 - Kiểm tra giá trị mặc định của dropdown Trạng thái

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dropdown Trạng thái hiển thị giá trị mặc định "Tất cả trạng thái"
- **Ghi chú:** Figma hiển thị "Trạng thái: Tất cả"

### TC_NV_DS_013 - Kiểm tra danh sách giá trị của dropdown Trạng thái

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click dropdown Trạng thái
- **Kết quả mong muốn:**
  1. Hiển thị 3 giá trị: "Tất cả trạng thái", "Hoạt động", "Đã khóa"

### TC_NV_DS_014 - Kiểm tra trạng thái mặc định của nút "Xóa lọc"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" hiển thị ở trạng thái disable khi chưa có điều kiện lọc nào

### TC_NV_DS_015 - Kiểm tra hiển thị nút "Tìm kiếm"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #6; Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút "Tìm kiếm" bên phải nút "Xóa lọc"

### TC_NV_DS_016 - Kiểm tra nhãn tiêu đề các cột của bảng Danh sách nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng hiển thị các cột theo thứ tự: Checkbox chọn hàng loạt, Họ và tên, Mã nhân viên, Email, Số điện thoại, Vai trò hệ thống, Trạng thái, cột thao tác
- **Ghi chú:** Figma: cột Mã nhân viên hiển thị dưới Họ và tên, tiêu đề cột thao tác là "Tác vụ"

### TC_NV_DS_017 - Kiểm tra hiển thị cột Họ và tên

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #2; Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng của TK nv.hoatdong01 hiển thị Họ và tên "Trần Thị Kiểm Thử" kèm avatar

### TC_NV_DS_018 - Kiểm tra hiển thị cột Mã nhân viên khi tài khoản có Mã nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn có Mã NV "NV0101"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng của TK nv.hoatdong01 hiển thị Mã nhân viên "NV0101"

### TC_NV_DS_019 - Kiểm tra hiển thị cột Mã nhân viên khi tài khoản không có Mã nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK nv.khongma01@momora.vn không có Mã nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Ô Mã nhân viên của TK nv.khongma01 để trống (hoặc hiển thị "-")
  2. Không hiển thị giá trị rác như "null", "undefined"
- **Ghi chú:** SRS ghi "Mã nhân viên (nếu có)", chưa quy định ký hiệu khi trống

### TC_NV_DS_020 - Kiểm tra hiển thị cột Email

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng của TK hiển thị Email đăng nhập "nv.hoatdong01@momora.vn"

### TC_NV_DS_021 - Kiểm tra hiển thị cột Số điện thoại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #5; Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn có SĐT 0901234561
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng của TK hiển thị Số điện thoại 0901234561 (Figma hiển thị kèm icon điện thoại, dạng "0901 234 561")

### TC_NV_DS_022 - Kiểm tra hiển thị cột Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn vai trò CSKH
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng của TK hiển thị tag vai trò "CSKH"

### TC_NV_DS_023 - Kiểm tra hiển thị cột Vai trò hệ thống khi tài khoản có nhiều vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #6; Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK nv.nhieuvaitro@momora.vn được gán 2 vai trò CSKH và IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Vai trò hệ thống hiển thị đủ 2 tag "CSKH" và "IT vận hành"
- **Ghi chú:** Chờ xác nhận Q-23: Figma cho chọn nhiều vai trò, SRS chưa mô tả hiển thị nhiều vai trò

### TC_NV_DS_024 - Kiểm tra hiển thị trạng thái Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Trạng thái hiển thị "Hoạt động" màu xanh

### TC_NV_DS_025 - Kiểm tra hiển thị trạng thái Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Trạng thái hiển thị "Đã khóa" màu đỏ

### TC_NV_DS_026 - Kiểm tra icon thao tác hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #8, #9; SRS QLTK 1.4.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK Hoạt động hiển thị icon Chỉnh sửa và icon Khóa

### TC_NV_DS_027 - Kiểm tra icon Xóa không hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #10
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK Hoạt động không hiển thị icon Xóa
- **Ghi chú:** Chờ xác nhận Q-24: Figma hiển thị icon Xóa ở trạng thái mờ (disable) thay vì ẩn

### TC_NV_DS_028 - Kiểm tra icon Mở khóa không hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK Hoạt động không hiển thị icon Mở khóa

### TC_NV_DS_029 - Kiểm tra icon thao tác hiển thị trên dòng tài khoản Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #8-#10; SRS QLTK 1.5.1, 1.6.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK Đã khóa hiển thị icon Chỉnh sửa, icon Mở khóa và icon Xóa

### TC_NV_DS_030 - Kiểm tra icon Khóa không hiển thị trên dòng tài khoản Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK Đã khóa không hiển thị icon Khóa

### TC_NV_DS_031 - Kiểm tra số bản ghi mặc định trên một trang

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có trên 20 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng hiển thị tối đa 20 bản ghi trên trang 1
  2. Ô chọn số bản ghi hiển thị "20/trang"

### TC_NV_DS_032 - Kiểm tra danh sách lựa chọn số bản ghi trên một trang

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click ô chọn số bản ghi/trang ở khu vực phân trang
- **Kết quả mong muốn:**
  1. Hiển thị 4 lựa chọn: 10, 20, 50, 100

### TC_NV_DS_033 - Kiểm tra tài khoản vừa tạo hiển thị ở đầu danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.2 Quy tắc hiển thị
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click "Thêm tài khoản"
  4. Nhập Họ và tên "Phạm Văn Sắp Xếp", Email "nv.sapxep01@momora.vn", SĐT "0901234570", chọn Vai trò "CSKH"
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. TK nv.sapxep01@momora.vn hiển thị ở dòng đầu tiên của trang 1

### TC_NV_DS_034 - Kiểm tra danh sách sắp xếp theo thời gian tạo giảm dần

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.2; SRS chung - Danh sách
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Đã tạo lần lượt 3 TK: nv.sx01, nv.sx02, nv.sx03 (@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. 3 TK hiển thị theo thứ tự: nv.sx03, nv.sx02, nv.sx01

### TC_NV_DS_035 - Kiểm tra danh sách không hiển thị tài khoản có vai trò Khách hàng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK khách hàng (chính) và (người thân) trong hệ thống
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập SĐT/tên của 1 TK khách hàng vào ô tìm kiếm
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không hiển thị tài khoản khách hàng nào trong Danh sách nhân viên

### TC_NV_DS_036 - Kiểm tra hiển thị tài khoản nhân viên tự tạo khi đăng nhập Google lần đầu

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 Quy tắc bổ sung
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Email nv.moi01@momora.vn (thuộc tổ chức Momora) chưa có tài khoản, đã đăng nhập Web lần đầu nên hệ thống tự tạo tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm "nv.moi01"
- **Kết quả mong muốn:**
  1. Hiển thị TK nv.moi01@momora.vn, Họ và tên lấy từ tài khoản Google
  2. Trạng thái "Hoạt động"
  3. Cột Vai trò hệ thống để trống
- **Ghi chú:** Chờ xác nhận Q-12: cách hiển thị cột vai trò của TK chưa có vai trò

### TC_NV_DS_037 - Kiểm tra tìm kiếm theo Họ và tên đầy đủ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Trần Thị Kiểm Thử" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị các TK có Họ và tên chứa "Trần Thị Kiểm Thử", trong đó có nv.hoatdong01

### TC_NV_DS_038 - Kiểm tra tìm kiếm theo một phần Họ và tên

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Kiểm Thử" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị tất cả TK có Họ và tên chứa "Kiểm Thử"
- **Ghi chú:** Giả định tìm kiếm kiểu "chứa chuỗi" như mô tả tại màn Danh sách khách hàng

### TC_NV_DS_039 - Kiểm tra tìm kiếm không phân biệt dấu tiếng Việt

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Ô Tìm kiếm
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "tran thi kiem thu" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK "Trần Thị Kiểm Thử"

### TC_NV_DS_040 - Kiểm tra tìm kiếm không phân biệt chữ hoa, chữ thường

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Ô Tìm kiếm
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "TRẦN THỊ KIỂM THỬ" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK "Trần Thị Kiểm Thử"

### TC_NV_DS_041 - Kiểm tra tìm kiếm theo Mã nhân viên

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn Mã NV "NV0101"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "NV0101" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK có Mã nhân viên "NV0101"

### TC_NV_DS_042 - Kiểm tra tìm kiếm theo Mã nhân viên viết thường

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Ô Tìm kiếm
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn Mã NV "NV0101"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "nv0101" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK có Mã nhân viên "NV0101"

### TC_NV_DS_043 - Kiểm tra tìm kiếm theo Email đầy đủ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "nv.hoatdong01@momora.vn" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị đúng 1 TK có Email "nv.hoatdong01@momora.vn"
- **Ghi chú:** Chờ xác nhận Q-24: placeholder trên Figma không nhắc tới Email

### TC_NV_DS_044 - Kiểm tra tìm kiếm theo một phần Email

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "hoatdong01" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK có Email chứa "hoatdong01" (gồm nv.hoatdong01@momora.vn)

### TC_NV_DS_045 - Kiểm tra tìm kiếm theo Số điện thoại (không thuộc tiêu chí tìm kiếm)

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn SĐT 0901234561
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "0901234561" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không trả về TK nv.hoatdong01 do SĐT không thuộc tiêu chí tìm kiếm
  2. Hiển thị thông báo "Không tìm thấy kết quả." nếu không có TK nào khớp theo Họ tên/Mã NV/Email
- **Ghi chú:** SRS chỉ cho tìm theo Họ và tên / Mã nhân viên / Email

### TC_NV_DS_046 - Kiểm tra tìm kiếm với từ khóa có khoảng trắng đầu và cuối

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Định dạng dữ liệu (trim)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "   Trần Thị Kiểm Thử   " vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hệ thống bỏ khoảng trắng đầu/cuối và hiển thị TK "Trần Thị Kiểm Thử"

### TC_NV_DS_047 - Kiểm tra tìm kiếm không có kết quả

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Ô Tìm kiếm
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "khongtontai_xyz" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị thông báo "Không tìm thấy kết quả."
  2. Không hiển thị bản ghi nào
- **Ghi chú:** Chờ xác nhận Q-15: SRS chung còn câu "Không có dữ liệu thỏa mãn điều kiện tìm kiếm." cho trường hợp lọc

### TC_NV_DS_048 - Kiểm tra danh sách chưa thay đổi khi chỉ nhập từ khóa mà chưa click nút Tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Trần Thị Kiểm Thử" vào ô Tìm kiếm
  4. Không click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách vẫn hiển thị toàn bộ tài khoản như trước khi nhập
- **Ghi chú:** SRS: nút Tìm kiếm "Click để bắt đầu tìm kiếm theo bộ lọc"

### TC_NV_DS_049 - Kiểm tra tìm kiếm bằng phím Enter trong ô Tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Trần Thị Kiểm Thử" vào ô Tìm kiếm
  4. Nhấn phím Enter
- **Kết quả mong muốn:**
  1. Hệ thống thực hiện tìm kiếm và hiển thị TK "Trần Thị Kiểm Thử"
- **Ghi chú:** Giả định: Enter tương đương click nút Tìm kiếm (SRS chưa mô tả)

### TC_NV_DS_050 - Kiểm tra tìm kiếm khi để trống ô Tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Để trống ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị toàn bộ tài khoản nhân viên (không áp dụng điều kiện từ khóa)

### TC_NV_DS_051 - Kiểm tra tìm kiếm với từ khóa rất dài (255 ký tự)

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Ô Tìm kiếm
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "<chuỗi 255 ký tự "a">" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hệ thống không lỗi
  2. Hiển thị "Không tìm thấy kết quả."
- **Ghi chú:** SRS không quy định độ dài tối đa ô tìm kiếm tại màn này (màn khách hàng giới hạn 100 ký tự)

### TC_NV_DS_052 - Kiểm tra lọc theo Vai trò hệ thống = Super Admin

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK có vai trò Super Admin và TK có vai trò CSKH
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn dropdown Vai trò hệ thống = "Super Admin"
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị các TK có vai trò Super Admin

### TC_NV_DS_053 - Kiểm tra lọc theo Vai trò hệ thống = CSKH

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn vai trò CSKH
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn dropdown Vai trò hệ thống = "CSKH"
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị các TK có vai trò CSKH, trong đó có nv.hoatdong01

### TC_NV_DS_054 - Kiểm tra lọc theo vai trò chưa được gán cho tài khoản nào

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại vai trò "Vai trò Test Trống" chưa gán cho tài khoản nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn dropdown Vai trò hệ thống = "Vai trò Test Trống"
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."

### TC_NV_DS_055 - Kiểm tra lọc theo Trạng thái = Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK Hoạt động và TK Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn dropdown Trạng thái = "Hoạt động"
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK có trạng thái "Hoạt động"

### TC_NV_DS_056 - Kiểm tra lọc theo Trạng thái = Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK Hoạt động và TK Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn dropdown Trạng thái = "Đã khóa"
  4. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK có trạng thái "Đã khóa", trong đó có nv.khoa01

### TC_NV_DS_057 - Kiểm tra lọc kết hợp Từ khóa + Vai trò + Trạng thái

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.1.4 Header
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (CSKH, Hoạt động) và nv.khoa01@momora.vn (CSKH, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Kiểm Thử" vào ô Tìm kiếm
  4. Chọn Vai trò hệ thống = "CSKH"
  5. Chọn Trạng thái = "Hoạt động"
  6. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK thỏa mãn đồng thời cả 3 điều kiện (có nv.hoatdong01)
  2. Không hiển thị nv.khoa01
- **Ghi chú:** Giả định kết hợp các điều kiện theo phép VÀ như màn Danh sách khách hàng

### TC_NV_DS_058 - Kiểm tra lọc kết hợp không có bản ghi thỏa mãn

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Trần Thị Kiểm Thử" vào ô Tìm kiếm
  4. Chọn Trạng thái = "Đã khóa"
  5. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."

### TC_NV_DS_059 - Kiểm tra nút "Xóa lọc" enable khi chọn điều kiện Vai trò hệ thống

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn Vai trò hệ thống = "CSKH"
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable

### TC_NV_DS_060 - Kiểm tra nút "Xóa lọc" enable khi chọn điều kiện Trạng thái

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn Trạng thái = "Đã khóa"
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable

### TC_NV_DS_061 - Kiểm tra nút "Xóa lọc" enable khi chỉ nhập từ khóa tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Kiểm Thử" vào ô Tìm kiếm
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable
- **Ghi chú:** Giả định từ khóa tìm kiếm cũng được tính là 1 điều kiện lọc

### TC_NV_DS_062 - Kiểm tra click "Xóa lọc" đưa toàn bộ điều kiện về mặc định

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "Kiểm Thử" vào ô Tìm kiếm
  4. Chọn Vai trò hệ thống = "CSKH"
  5. Chọn Trạng thái = "Hoạt động"
  6. Click "Tìm kiếm"
  7. Click "Xóa lọc"
- **Kết quả mong muốn:**
  1. Ô Tìm kiếm trống
  2. Vai trò hệ thống = "Tất cả vai trò"
  3. Trạng thái = "Tất cả trạng thái"
  4. Danh sách hiển thị lại toàn bộ tài khoản nhân viên
  5. Nút "Xóa lọc" trở về trạng thái disable

### TC_NV_DS_063 - Kiểm tra bỏ chọn điều kiện thủ công về mặc định thì nút "Xóa lọc" disable

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Header #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn Trạng thái = "Đã khóa"
  4. Chọn lại Trạng thái = "Tất cả trạng thái"
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" trở về trạng thái disable

### TC_NV_DS_064 - Kiểm tra chọn hiển thị 10 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn số bản ghi/trang = 10
- **Kết quả mong muốn:**
  1. Bảng hiển thị 10 bản ghi
  2. Tổng số trang = 12

### TC_NV_DS_065 - Kiểm tra chọn hiển thị 50 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn số bản ghi/trang = 50
- **Kết quả mong muốn:**
  1. Bảng hiển thị 50 bản ghi
  2. Tổng số trang = 3

### TC_NV_DS_066 - Kiểm tra chọn hiển thị 100 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Chọn số bản ghi/trang = 100
- **Kết quả mong muốn:**
  1. Bảng hiển thị 100 bản ghi
  2. Tổng số trang = 2

### TC_NV_DS_067 - Kiểm tra chuyển sang trang kế tiếp bằng nút ">"

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút ">" ở khu vực phân trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 2 gồm bản ghi thứ 21 đến 40
  2. Số trang 2 được đánh dấu đang chọn

### TC_NV_DS_068 - Kiểm tra quay lại trang trước bằng nút "<"

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút ">"
  4. Click nút "<"
- **Kết quả mong muốn:**
  1. Hiển thị lại trang 1 gồm bản ghi thứ 1 đến 20

### TC_NV_DS_069 - Kiểm tra chuyển trang bằng cách click số trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click số trang "3"
- **Kết quả mong muốn:**
  1. Hiển thị trang 3 gồm bản ghi thứ 41 đến 60

### TC_NV_DS_070 - Kiểm tra nút "<" ở trang đầu tiên

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Tại trang 1, nút "<" ở trạng thái disable
- **Ghi chú:** Giả định theo hành vi phân trang thông thường

### TC_NV_DS_071 - Kiểm tra nút ">" ở trang cuối cùng

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click số trang cuối cùng
- **Kết quả mong muốn:**
  1. Tại trang cuối, nút ">" ở trạng thái disable
- **Ghi chú:** Giả định theo hành vi phân trang thông thường

### TC_NV_DS_072 - Kiểm tra quay về trang 1 khi thay đổi điều kiện lọc ở trang khác

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 120 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click số trang "3"
  4. Chọn Trạng thái = "Hoạt động"
  5. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả lọc hiển thị từ trang 1
- **Ghi chú:** Giả định (SRS chưa mô tả)

### TC_NV_DS_073 - Kiểm tra phân trang khi tổng số bản ghi nhỏ hơn số bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #11; SRS chung - Danh sách và phân trang
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Hệ thống có 15 tài khoản nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng hiển thị đủ 15 bản ghi
  2. Phân trang chỉ có 1 trang

### TC_NV_DS_074 - Kiểm tra chọn checkbox của tài khoản Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; Figma frame "[Tài khoản]-Nhân viên-select"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại dòng TK nv.hoatdong01
- **Kết quả mong muốn:**
  1. Checkbox được tick

### TC_NV_DS_075 - Kiểm tra không chọn được checkbox của tài khoản Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; Figma frame "[Tài khoản]-Nhân viên-select"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại dòng TK nv.khoa01
- **Kết quả mong muốn:**
  1. Checkbox tại dòng TK Đã khóa ở trạng thái disable, không tick được
- **Ghi chú:** SRS: chỉ cho phép chọn hàng loạt với tài khoản có trạng thái Hoạt động

### TC_NV_DS_076 - Kiểm tra hiển thị thanh thao tác nhanh khi chọn tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; Figma frame "[Tài khoản]-Nhân viên-select"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại ít nhất 2 TK Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 2 dòng TK Hoạt động
- **Kết quả mong muốn:**
  1. Hiển thị thanh thao tác nhanh gồm nút "Khóa tài khoản" và nút "Xóa"
- **Ghi chú:** Chờ xác nhận Q-13: thao tác nhanh có "Xóa" nhưng chỉ chọn được TK Hoạt động (Xóa chỉ áp dụng TK Đã khóa)

### TC_NV_DS_077 - Kiểm tra checkbox chọn tất cả ở tiêu đề bảng

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; Figma frame "[Tài khoản]-Nhân viên-select"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Trang hiện tại có TK Hoạt động và TK Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox ở tiêu đề bảng
- **Kết quả mong muốn:**
  1. Tất cả TK Hoạt động trên trang hiện tại được tick
  2. Các TK Đã khóa không được tick
- **Ghi chú:** Giả định checkbox tiêu đề chỉ áp dụng cho trang hiện tại

### TC_NV_DS_078 - Kiểm tra bỏ chọn toàn bộ tài khoản thì ẩn thanh thao tác nhanh

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1; Figma frame "[Tài khoản]-Nhân viên-select"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Đã tick chọn 2 TK Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 2 dòng TK Hoạt động
  4. Bỏ tick cả 2 checkbox
- **Kết quả mong muốn:**
  1. Thanh thao tác nhanh bị ẩn

### TC_NV_DS_079 - Kiểm tra vai trò mới tạo xuất hiện trong dropdown lọc Vai trò hệ thống

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 3.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò, thêm vai trò nhân viên "Vai trò Test Lọc" (có quyền Xem danh sách TK nhân viên)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  4. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown hiển thị giá trị "Vai trò Test Lọc"

### TC_NV_DS_080 - Kiểm tra dữ liệu cập nhật khi tài khoản bị người khác thay đổi trạng thái

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Super Admin thứ 2 (sa.test02@momora.vn) đang mở cùng màn hình
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Ở trình duyệt khác, sa.test02@momora.vn khóa TK nv.hoatdong01@momora.vn
  4. Tại trình duyệt của sa.test01, nhấn F5
- **Kết quả mong muốn:**
  1. Dòng TK nv.hoatdong01 hiển thị trạng thái "Đã khóa" và icon thao tác tương ứng

### TC_NV_DS_081 - Kiểm tra thông báo khi mất kết nối máy chủ lúc tải danh sách

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Ngắt kết nối mạng (DevTools > Network > Offline)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị toast góc trên bên phải: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Toast tự đóng sau 3 giây

### TC_NV_DS_082 - Kiểm tra thông báo khi mất kết nối máy chủ lúc tìm kiếm

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Ngắt kết nối mạng
  4. Nhập "Kiểm Thử" vào ô Tìm kiếm
  5. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."

### TC_NV_DS_083 - Kiểm tra menu Tài khoản nhân viên hiển thị với vai trò có quyền Xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #1; SRS chung - Bố cục
- **Tiền điều kiện:** Tồn tại vai trò "Vai trò Test Xem NV" chỉ có quyền Xem danh sách và chi tiết TK nhân viên; TK nv.pq01@momora.vn gán vai trò này
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị mục "Tài khoản nhân viên"
  2. Click mục này hiển thị màn hình "Danh sách nhân viên"

### TC_NV_DS_084 - Kiểm tra menu Tài khoản nhân viên bị ẩn với vai trò không có quyền Xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #1; SRS chung - Bố cục
- **Tiền điều kiện:** TK nv.pq02@momora.vn gán vai trò không có quyền Xem danh sách TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq02@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị mục "Tài khoản nhân viên" trên Sidebar

### TC_NV_DS_085 - Kiểm tra chặn truy cập trực tiếp URL Danh sách nhân viên khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #1
- **Tiền điều kiện:** TK nv.pq02@momora.vn gán vai trò không có quyền Xem danh sách TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq02@momora.vn
  2. Nhập trực tiếp URL màn hình Danh sách nhân viên
  3. Nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống không hiển thị dữ liệu tài khoản nhân viên
  2. Người dùng bị chặn truy cập (chuyển về Trang chủ hoặc thông báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn hình/thông báo khi truy cập trái quyền

### TC_NV_DS_086 - Kiểm tra truy cập trực tiếp URL Danh sách nhân viên khi chưa đăng nhập

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora
- **Bước kiểm thử:**
  1. Mở trình duyệt ẩn danh
  2. Nhập trực tiếp URL màn hình Danh sách nhân viên
  3. Nhấn Enter
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu tài khoản nhân viên

### TC_NV_DS_087 - Kiểm tra ẩn nút "Thêm tài khoản" khi không có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #2; SRS chung - Bố cục
- **Tiền điều kiện:** nv.pq01@momora.vn có quyền Xem nhưng không có quyền Thêm TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm tài khoản"

### TC_NV_DS_088 - Kiểm tra ẩn icon Chỉnh sửa khi không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** nv.pq01@momora.vn có quyền Xem nhưng không có quyền Chỉnh sửa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Chỉnh sửa trên các dòng tài khoản

### TC_NV_DS_089 - Kiểm tra ẩn icon Khóa/Mở khóa khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** nv.pq01@momora.vn có quyền Xem nhưng không có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Khóa trên dòng TK Hoạt động
  2. Không hiển thị icon Mở khóa trên dòng TK Đã khóa
  3. Không hiển thị nút "Khóa tài khoản" ở thanh thao tác nhanh khi chọn hàng loạt

### TC_NV_DS_090 - Kiểm tra ẩn icon Xóa khi không có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #5
- **Tiền điều kiện:** nv.pq01@momora.vn có quyền Xem nhưng không có quyền Xóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Xóa trên dòng TK Đã khóa
  2. Không hiển thị nút "Xóa" ở thanh thao tác nhanh

### TC_NV_DS_091 - Kiểm tra vai trò IT vận hành mặc định được xem và thao tác Danh sách nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #1-#5
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách nhân viên"
  2. Hiển thị nút "Thêm tài khoản", icon Chỉnh sửa, Khóa/Mở khóa, Xóa theo trạng thái
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK chỉ ghi tác nhân Super Admin, ma trận cấp đủ quyền cho IT vận hành

### TC_NV_DS_092 - Kiểm tra vai trò CSKH mặc định không thấy menu Tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #1, #6
- **Tiền điều kiện:** TK cskh.test01@momora.vn có vai trò mặc định CSKH
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google cskh.test01@momora.vn
  2. Click menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị mục "Tài khoản nhân viên"
  2. Vẫn hiển thị mục "Tài khoản khách hàng"

### TC_NV_DS_093 - Kiểm tra tài khoản chưa có vai trò không thấy menu Tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** TK nv.moi01@momora.vn tự tạo khi đăng nhập lần đầu, chưa có vai trò
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.moi01@momora.vn
- **Kết quả mong muốn:**
  1. Trang chủ không có menu chức năng
  2. Hiển thị "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_NV_DS_094 - Kiểm tra ô Tìm kiếm với chuỗi SQL injection

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "' OR '1'='1" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hệ thống không lỗi
  2. Không trả về toàn bộ danh sách do câu truy vấn bị chèn
  3. Hiển thị "Không tìm thấy kết quả."

### TC_NV_DS_095 - Kiểm tra ô Tìm kiếm với chuỗi script (XSS)

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "<script>alert('xss')</script>" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert nào bật lên
  2. Chuỗi được xử lý như văn bản thường

### TC_NV_DS_096 - Kiểm tra ô Tìm kiếm với ký tự đại diện "%" và "_"

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Nhập "%" vào ô Tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không trả về toàn bộ danh sách do ký tự "%" bị hiểu là ký tự đại diện
  2. Chỉ trả về TK có Họ tên/Mã NV/Email chứa ký tự "%" (nếu có)

### TC_NV_DS_097 - Kiểm tra dữ liệu chứa thẻ HTML được hiển thị dạng văn bản trong bảng

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK có Họ và tên "<b>Test</b> XSS" (tạo qua API/DB)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Họ và tên hiển thị nguyên văn "<b>Test</b> XSS", không render in đậm

### TC_NV_DS_098 - Kiểm tra hiển thị màn hình Danh sách nhân viên trên Google Chrome bản mới nhất

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Bước 7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Mở Google Chrome bản mới nhất
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng, phân trang hiển thị đầy đủ, không vỡ giao diện
  2. Tìm kiếm, lọc, phân trang trả về cùng kết quả như khi thực hiện trên Google Chrome với cùng dữ liệu test

### TC_NV_DS_099 - Kiểm tra hiển thị màn hình Danh sách nhân viên trên Microsoft Edge bản mới nhất

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Bước 7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Mở Microsoft Edge bản mới nhất
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng, phân trang hiển thị đầy đủ, không vỡ giao diện
  2. Tìm kiếm, lọc, phân trang trả về cùng kết quả như khi thực hiện trên Google Chrome với cùng dữ liệu test

### TC_NV_DS_100 - Kiểm tra hiển thị màn hình Danh sách nhân viên trên Mozilla Firefox bản mới nhất

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Bước 7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Mở Mozilla Firefox bản mới nhất
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng, phân trang hiển thị đầy đủ, không vỡ giao diện
  2. Tìm kiếm, lọc, phân trang trả về cùng kết quả như khi thực hiện trên Google Chrome với cùng dữ liệu test

### TC_NV_DS_101 - Kiểm tra hiển thị màn hình Danh sách nhân viên trên Safari bản mới nhất (macOS)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Bước 7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Mở Safari bản mới nhất (macOS)
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng, phân trang hiển thị đầy đủ, không vỡ giao diện
  2. Tìm kiếm, lọc, phân trang trả về cùng kết quả như khi thực hiện trên Google Chrome với cùng dữ liệu test

### TC_NV_DS_102 - Kiểm tra hiển thị màn hình Danh sách nhân viên ở độ phân giải 1440px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Môi trường sử dụng
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1440px
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bảng hiển thị đủ các cột, không bị chồng chéo
  2. Không xuất hiện thanh cuộn ngang ở cấp trang

### TC_NV_DS_103 - Kiểm tra hiển thị màn hình Danh sách nhân viên ở độ phân giải 1920px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1920px
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Bố cục hiển thị đầy đủ, đúng như thiết kế Figma (frame 1920×1120)

### TC_NV_DS_104 - Kiểm tra hiển thị màn hình khi Sidebar ở trạng thái thu gọn

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Bố cục
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút thu gọn Sidebar
- **Kết quả mong muốn:**
  1. Sidebar chỉ hiển thị icon
  2. Bảng Danh sách nhân viên mở rộng chiếm phần không gian còn lại, không vỡ bố cục
