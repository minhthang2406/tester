# NV_THEM - Thêm tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **97** testcase · File Excel: `../05_them_tk_nhan_vien.xlsx` · Sinh từ `_source/05_them_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.2; pdr/srs_tai_khoan_nhan_vien.md mục 2; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md #2; Figma node 413-49971

**Tóm tắt:** Người có quyền Thêm TK nhân viên mở drawer "Thêm tài khoản", nhập Họ và tên, Email đăng nhập (duy nhất), Số điện thoại (10 số bắt đầu 0), Mã nhân viên (không bắt buộc), chọn Vai trò nhân viên; lưu thành công tạo TK trạng thái Hoạt động ở đầu danh sách, lỗi hiển thị inline và không đóng drawer.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Câu thông báo thành công giả định là "Thêm tài khoản thành công." (SRS NV chỉ ghi "thông báo tạo tài khoản thành công").
6. Câu lỗi bắt buộc theo mẫu "Vui lòng nhập [Tên field]." áp dụng cho cả Vai trò hệ thống.
7. SRS chưa có câu lỗi email sai định dạng: kết quả mong muốn ghi chung là báo lỗi định dạng.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-14; Q-15; Q-16; Q-23; Q-24

**Thống kê:** Cao 20 · Trung bình 44 · Thấp 33

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_THEM_001 | Điều hướng | Kiểm tra mở drawer Thêm tài khoản từ màn hình Danh sách nhân viên | Cao |
| TC_NV_THEM_002 | Giao diện | Kiểm tra tiêu đề drawer | Thấp |
| TC_NV_THEM_003 | Giao diện | Kiểm tra dòng phụ đề của drawer | Thấp |
| TC_NV_THEM_004 | Giao diện | Kiểm tra icon đóng (X) của drawer | Thấp |
| TC_NV_THEM_005 | Giao diện | Kiểm tra nhãn trường Họ và tên | Thấp |
| TC_NV_THEM_006 | Giao diện | Kiểm tra placeholder trường Họ và tên | Thấp |
| TC_NV_THEM_007 | Giao diện | Kiểm tra nhãn trường Email đăng nhập | Thấp |
| TC_NV_THEM_008 | Giao diện | Kiểm tra placeholder trường Email đăng nhập | Thấp |
| TC_NV_THEM_009 | Giao diện | Kiểm tra nhãn trường Số điện thoại | Thấp |
| TC_NV_THEM_010 | Giao diện | Kiểm tra placeholder trường Số điện thoại | Thấp |
| TC_NV_THEM_011 | Giao diện | Kiểm tra nhãn trường Mã nhân viên | Thấp |
| TC_NV_THEM_012 | Giao diện | Kiểm tra placeholder trường Mã nhân viên | Thấp |
| TC_NV_THEM_013 | Giao diện | Kiểm tra nhãn trường Vai trò hệ thống | Thấp |
| TC_NV_THEM_014 | Giao diện | Kiểm tra placeholder dropdown Vai trò hệ thống | Thấp |
| TC_NV_THEM_015 | Giao diện | Kiểm tra hiển thị nút "Hủy" | Thấp |
| TC_NV_THEM_016 | Giao diện | Kiểm tra hiển thị nút "Lưu" | Thấp |
| TC_NV_THEM_017 | Giao diện | Kiểm tra giá trị mặc định các trường khi mở drawer | Trung bình |
| TC_NV_THEM_018 | Giao diện | Kiểm tra dữ liệu không được giữ lại khi mở lại drawer sau khi Hủy | Trung bình |
| TC_NV_THEM_019 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra bỏ trống Họ và tên khi click Lưu | Trung bình |
| TC_NV_THEM_020 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chỉ gồm khoảng trắng | Trung bình |
| TC_NV_THEM_021 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu | Trung bình |
| TC_NV_THEM_022 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên tiếng Việt có dấu hợp lệ | Trung bình |
| TC_NV_THEM_023 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 1 ký tự | Thấp |
| TC_NV_THEM_024 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên dài 255 ký tự | Thấp |
| TC_NV_THEM_025 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chứa chữ số và ký tự đặc biệt | Thấp |
| TC_NV_THEM_026 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra lỗi inline Họ và tên tự xóa khi người dùng nhập lại | Thấp |
| TC_NV_THEM_027 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra bỏ trống Email đăng nhập khi click Lưu | Trung bình |
| TC_NV_THEM_028 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - thiếu ký tự @ | Trung bình |
| TC_NV_THEM_029 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - thiếu phần tên miền | Trung bình |
| TC_NV_THEM_030 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - thiếu phần tên trước @ | Trung bình |
| TC_NV_THEM_031 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - tên miền thiếu phần đuôi | Trung bình |
| TC_NV_THEM_032 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - có khoảng trắng ở giữa | Trung bình |
| TC_NV_THEM_033 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - có 2 ký tự @ | Trung bình |
| TC_NV_THEM_034 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - chứa ký tự không hợp lệ (dấu phẩy) | Trung bình |
| TC_NV_THEM_035 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập sai định dạng - chứa ký tự có dấu tiếng Việt | Trung bình |
| TC_NV_THEM_036 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập hợp lệ | Cao |
| TC_NV_THEM_037 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập có khoảng trắng đầu và cuối | Trung bình |
| TC_NV_THEM_038 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập trùng với tài khoản nhân viên đang Hoạt động | Cao |
| TC_NV_THEM_039 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập trùng nhưng khác chữ hoa, chữ thường | Cao |
| TC_NV_THEM_040 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập trùng sau khi bỏ khoảng trắng đầu/cuối | Trung bình |
| TC_NV_THEM_041 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập trùng với tài khoản nhân viên Đã khóa | Cao |
| TC_NV_THEM_042 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập trùng với email của tài khoản khách hàng | Trung bình |
| TC_NV_THEM_043 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra thêm tài khoản với email của tài khoản đã bị xóa | Trung bình |
| TC_NV_THEM_044 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra Email đăng nhập ngoài tổ chức Momora | Trung bình |
| TC_NV_THEM_045 | Kiểm tra dữ liệu - Email đăng nhập | Kiểm tra lỗi inline Email đăng nhập tự xóa khi người dùng sửa giá trị | Thấp |
| TC_NV_THEM_046 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra bỏ trống Số điện thoại khi click Lưu | Trung bình |
| TC_NV_THEM_047 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - 9 chữ số (dưới biên) | Trung bình |
| TC_NV_THEM_048 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại hợp lệ 10 chữ số bắt đầu bằng 0 (đúng biên) | Cao |
| TC_NV_THEM_049 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - 11 chữ số (trên biên) | Trung bình |
| TC_NV_THEM_050 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - 10 chữ số không bắt đầu bằng 0 | Trung bình |
| TC_NV_THEM_051 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - chứa chữ cái | Trung bình |
| TC_NV_THEM_052 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - chứa ký tự đặc biệt (dấu gạch ngang) | Trung bình |
| TC_NV_THEM_053 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại không hợp lệ - định dạng quốc tế +84 | Thấp |
| TC_NV_THEM_054 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại có khoảng trắng được hệ thống tự loại bỏ | Trung bình |
| TC_NV_THEM_055 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại chỉ gồm khoảng trắng | Thấp |
| TC_NV_THEM_056 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với tài khoản nhân viên khác | Thấp |
| TC_NV_THEM_057 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra bỏ trống Mã nhân viên (trường không bắt buộc) | Trung bình |
| TC_NV_THEM_058 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra nhập Mã nhân viên hợp lệ | Trung bình |
| TC_NV_THEM_059 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra Mã nhân viên có khoảng trắng đầu và cuối | Thấp |
| TC_NV_THEM_060 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra Mã nhân viên trùng với tài khoản nhân viên khác | Thấp |
| TC_NV_THEM_061 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra Mã nhân viên dài 255 ký tự | Thấp |
| TC_NV_THEM_062 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra không chọn Vai trò hệ thống khi click Lưu | Trung bình |
| TC_NV_THEM_063 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra danh sách giá trị của dropdown Vai trò hệ thống | Cao |
| TC_NV_THEM_064 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra chọn 1 vai trò | Trung bình |
| TC_NV_THEM_065 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra chọn nhiều vai trò cho 1 tài khoản | Trung bình |
| TC_NV_THEM_066 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra bỏ chọn vai trò bằng icon X trên tag | Thấp |
| TC_NV_THEM_067 | Chức năng | Kiểm tra trạng thái nút Lưu khi chưa nhập trường nào | Trung bình |
| TC_NV_THEM_068 | Chức năng | Kiểm tra trạng thái nút Lưu khi thiếu 1 trường bắt buộc | Trung bình |
| TC_NV_THEM_069 | Chức năng | Kiểm tra trạng thái nút Lưu khi đã nhập đủ trường bắt buộc hợp lệ | Trung bình |
| TC_NV_THEM_070 | Chức năng | Kiểm tra trạng thái nút Lưu khi đủ trường nhưng Số điện thoại sai định dạng | Trung bình |
| TC_NV_THEM_071 | Chức năng | Kiểm tra thêm tài khoản thành công khi nhập đầy đủ tất cả các trường | Cao |
| TC_NV_THEM_072 | Chức năng | Kiểm tra thêm tài khoản thành công khi chỉ nhập các trường bắt buộc | Cao |
| TC_NV_THEM_073 | Chức năng | Kiểm tra dữ liệu tài khoản mới được lưu đúng | Cao |
| TC_NV_THEM_074 | Chức năng | Kiểm tra toast thông báo thành công tự đóng sau 3 giây | Thấp |
| TC_NV_THEM_075 | Chức năng | Kiểm tra click "Hủy" không lưu dữ liệu | Cao |
| TC_NV_THEM_076 | Chức năng | Kiểm tra click icon X không lưu dữ liệu | Trung bình |
| TC_NV_THEM_077 | Chức năng | Kiểm tra dữ liệu đã nhập được giữ nguyên khi có lỗi | Trung bình |
| TC_NV_THEM_078 | Chức năng | Kiểm tra hiển thị đồng thời lỗi của nhiều trường | Trung bình |
| TC_NV_THEM_079 | Chức năng | Kiểm tra double click nút Lưu chỉ tạo 1 tài khoản | Trung bình |
| TC_NV_THEM_080 | Chức năng | Kiểm tra badge tổng số tài khoản tăng sau khi thêm | Thấp |
| TC_NV_THEM_081 | Chức năng | Kiểm tra ghi nhận Người tạo và Thời gian tạo của tài khoản mới | Trung bình |
| TC_NV_THEM_082 | Luồng nghiệp vụ | Kiểm tra tài khoản vừa thêm đăng nhập được Web quản trị | Cao |
| TC_NV_THEM_083 | Luồng nghiệp vụ | Kiểm tra đăng nhập lần đầu không tạo trùng tài khoản khi Super Admin đã thêm trước | Cao |
| TC_NV_THEM_084 | Luồng nghiệp vụ | Kiểm tra vai trò mới tạo xuất hiện trong dropdown Vai trò hệ thống | Cao |
| TC_NV_THEM_085 | Luồng nghiệp vụ | Kiểm tra vai trò đã xóa không xuất hiện trong dropdown Vai trò hệ thống | Trung bình |
| TC_NV_THEM_086 | Luồng nghiệp vụ | Kiểm tra số tài khoản của vai trò tăng trên màn Quản lý vai trò | Thấp |
| TC_NV_THEM_087 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc click Lưu | Trung bình |
| TC_NV_THEM_088 | Ngoại lệ | Kiểm tra 2 người cùng thêm tài khoản với cùng một email | Trung bình |
| TC_NV_THEM_089 | Ngoại lệ | Kiểm tra lưu khi vai trò đã chọn bị xóa trong lúc đang nhập | Thấp |
| TC_NV_THEM_090 | Ngoại lệ | Kiểm tra nhấn F5 khi drawer Thêm tài khoản đang mở và đã nhập dữ liệu | Thấp |
| TC_NV_THEM_091 | Ngoại lệ | Kiểm tra nhấn Back trình duyệt khi drawer Thêm tài khoản đang mở | Thấp |
| TC_NV_THEM_092 | Phân quyền | Kiểm tra vai trò có quyền Thêm thêm được tài khoản nhân viên | Cao |
| TC_NV_THEM_093 | Phân quyền | Kiểm tra vai trò không có quyền Thêm không thấy nút "Thêm tài khoản" | Cao |
| TC_NV_THEM_094 | Phân quyền | Kiểm tra gọi trực tiếp API tạo tài khoản nhân viên khi không có quyền | Cao |
| TC_NV_THEM_095 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định thêm được tài khoản nhân viên | Cao |
| TC_NV_THEM_096 | Bảo mật | Kiểm tra nhập script (XSS) vào Họ và tên | Cao |
| TC_NV_THEM_097 | Bảo mật | Kiểm tra nhập chuỗi SQL injection vào Mã nhân viên | Cao |

## Chi tiết

### TC_NV_THEM_001 - Kiểm tra mở drawer Thêm tài khoản từ màn hình Danh sách nhân viên

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.2 bước 1; Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Thêm tài khoản" ở bên phải màn hình
  2. Vùng Danh sách nhân viên phía sau bị làm mờ

### TC_NV_THEM_002 - Kiểm tra tiêu đề drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Tiêu đề drawer hiển thị "Thêm tài khoản"

### TC_NV_THEM_003 - Kiểm tra dòng phụ đề của drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Dưới tiêu đề hiển thị dòng "Điền các trường bắt buộc"
- **Ghi chú:** SRS không mô tả dòng phụ đề; theo Figma

### TC_NV_THEM_004 - Kiểm tra icon đóng (X) của drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.2 bước 4; Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị icon X ở góc trên bên phải drawer

### TC_NV_THEM_005 - Kiểm tra nhãn trường Họ và tên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nhãn "Họ và tên" kèm dấu * màu đỏ (bắt buộc)

### TC_NV_THEM_006 - Kiểm tra placeholder trường Họ và tên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Ô Họ và tên hiển thị placeholder "Nhập họ và tên nhân viên"

### TC_NV_THEM_007 - Kiểm tra nhãn trường Email đăng nhập

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nhãn "Email đăng nhập" kèm dấu * màu đỏ

### TC_NV_THEM_008 - Kiểm tra placeholder trường Email đăng nhập

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Ô Email đăng nhập hiển thị placeholder "Nhập email nhân viên."
- **Ghi chú:** Figma hiển thị "Nhập mail nhân viên" (khác SRS) - chờ xác nhận Q-24

### TC_NV_THEM_009 - Kiểm tra nhãn trường Số điện thoại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nhãn "Số điện thoại" kèm dấu * màu đỏ

### TC_NV_THEM_010 - Kiểm tra placeholder trường Số điện thoại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Ô Số điện thoại hiển thị placeholder "XXXX XXX XXX"

### TC_NV_THEM_011 - Kiểm tra nhãn trường Mã nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nhãn "Mã nhân viên", không có dấu * (không bắt buộc)

### TC_NV_THEM_012 - Kiểm tra placeholder trường Mã nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Ô Mã nhân viên hiển thị placeholder "Nhập mã nhân viên"

### TC_NV_THEM_013 - Kiểm tra nhãn trường Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nhãn "Vai trò hệ thống" kèm dấu * màu đỏ

### TC_NV_THEM_014 - Kiểm tra placeholder dropdown Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Dropdown Vai trò hệ thống hiển thị placeholder "Chọn vai trò hệ thống của nhân viên"
- **Ghi chú:** SRS không ghi placeholder; theo Figma

### TC_NV_THEM_015 - Kiểm tra hiển thị nút "Hủy"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy" ở chân drawer

### TC_NV_THEM_016 - Kiểm tra hiển thị nút "Lưu"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Lưu" ở chân drawer, bên phải nút "Hủy"

### TC_NV_THEM_017 - Kiểm tra giá trị mặc định các trường khi mở drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Họ và tên, Email đăng nhập, Số điện thoại, Mã nhân viên trống
  2. Vai trò hệ thống chưa chọn giá trị nào

### TC_NV_THEM_018 - Kiểm tra dữ liệu không được giữ lại khi mở lại drawer sau khi Hủy

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Hủy"
  9. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Drawer mở lại với tất cả các trường trống

### TC_NV_THEM_019 - Kiểm tra bỏ trống Họ và tên khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Để trống Họ và tên
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Họ và tên: "Vui lòng nhập Họ và tên."
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_020 - Kiểm tra Họ và tên chỉ gồm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - trim; SRS QLTK 1.2.4 Thông báo lỗi #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "     "
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống coi Họ và tên là trống sau khi bỏ khoảng trắng
  2. Hiển thị lỗi "Vui lòng nhập Họ và tên." (hoặc nút Lưu disable)
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_021 - Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "   Nguyễn Văn Trim   "
  5. Nhập Email đăng nhập = "nv.trim01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Cột Họ và tên trong danh sách hiển thị "Nguyễn Văn Trim" (không có khoảng trắng đầu/cuối)

### TC_NV_THEM_022 - Kiểm tra Họ và tên tiếng Việt có dấu hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Đặng Thị Ánh Hồng"
  5. Nhập Email đăng nhập = "nv.codau01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Họ và tên hiển thị đúng "Đặng Thị Ánh Hồng", không lỗi font

### TC_NV_THEM_023 - Kiểm tra Họ và tên 1 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "A"
  5. Nhập Email đăng nhập = "nv.motkytu01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công với Họ và tên "A"
- **Ghi chú:** SRS không quy định độ dài tối thiểu

### TC_NV_THEM_024 - Kiểm tra Họ và tên dài 255 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "<chuỗi 255 ký tự chữ cái>"
  5. Nhập Email đăng nhập = "nv.dai01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống xử lý không lỗi (lưu thành công hoặc báo lỗi giới hạn độ dài rõ ràng)
  2. Họ và tên dài hiển thị trong danh sách không làm vỡ bố cục bảng
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa quy định độ dài tối đa Họ và tên NV (TK khách hàng giới hạn 100)

### TC_NV_THEM_025 - Kiểm tra Họ và tên chứa chữ số và ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn 123 @#"
  5. Nhập Email đăng nhập = "nv.kytu01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống xử lý theo quy tắc được BA xác nhận (SRS chưa có ràng buộc ký tự cho Họ và tên NV)
- **Ghi chú:** Chờ xác nhận Q-16: TK khách hàng chỉ cho chữ cái và khoảng trắng, TK nhân viên chưa quy định

### TC_NV_THEM_026 - Kiểm tra lỗi inline Họ và tên tự xóa khi người dùng nhập lại

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Để trống Họ và tên
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
- **Kết quả mong muốn:**
  1. Lỗi "Vui lòng nhập Họ và tên." biến mất ngay khi nhập giá trị
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_027 - Kiểm tra bỏ trống Email đăng nhập khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Để trống Email đăng nhập
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Email đăng nhập: "Vui lòng nhập Email đăng nhập."
  2. Drawer không đóng
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_028 - Kiểm tra Email đăng nhập sai định dạng - thiếu ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.test01momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_029 - Kiểm tra Email đăng nhập sai định dạng - thiếu phần tên miền

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.test01@"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_030 - Kiểm tra Email đăng nhập sai định dạng - thiếu phần tên trước @

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_031 - Kiểm tra Email đăng nhập sai định dạng - tên miền thiếu phần đuôi

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.test01@momora"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_032 - Kiểm tra Email đăng nhập sai định dạng - có khoảng trắng ở giữa

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv test01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_033 - Kiểm tra Email đăng nhập sai định dạng - có 2 ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.test01@@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_034 - Kiểm tra Email đăng nhập sai định dạng - chứa ký tự không hợp lệ (dấu phẩy)

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv,test01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_035 - Kiểm tra Email đăng nhập sai định dạng - chứa ký tự có dấu tiếng Việt

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nguyễn.văn@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline màu đỏ dưới ô Email đăng nhập báo email không đúng định dạng
  2. Drawer không đóng, tài khoản không được tạo
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa có câu thông báo cho email sai định dạng

### TC_NV_THEM_036 - Kiểm tra Email đăng nhập hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.hople01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Cột Email hiển thị "nv.hople01@momora.vn"

### TC_NV_THEM_037 - Kiểm tra Email đăng nhập có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "   nv.trimmail01@momora.vn   "
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Email được lưu là "nv.trimmail01@momora.vn" (đã bỏ khoảng trắng)

### TC_NV_THEM_038 - Kiểm tra Email đăng nhập trùng với tài khoản nhân viên đang Hoạt động

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.hoatdong01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Email đăng nhập: "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_039 - Kiểm tra Email đăng nhập trùng nhưng khác chữ hoa, chữ thường

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Cao · **Tham chiếu:** SRS chung - trùng không phân biệt hoa thường
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "NV.HoatDong01@Momora.VN"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."

### TC_NV_THEM_040 - Kiểm tra Email đăng nhập trùng sau khi bỏ khoảng trắng đầu/cuối

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "  nv.hoatdong01@momora.vn  "
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."

### TC_NV_THEM_041 - Kiểm tra Email đăng nhập trùng với tài khoản nhân viên Đã khóa

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.khoa01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."

### TC_NV_THEM_042 - Kiểm tra Email đăng nhập trùng với email của tài khoản khách hàng

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận phân quyền #2 (email duy nhất toàn hệ thống)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK khách hàng có email kh.test01@gmail.com
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "kh.test01@gmail.com"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."
- **Ghi chú:** Câu hỏi mới: email TK khách hàng (không bắt buộc) có tính vào ràng buộc duy nhất toàn hệ thống với TK nhân viên không

### TC_NV_THEM_043 - Kiểm tra thêm tài khoản với email của tài khoản đã bị xóa

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.3 bước 3; SRS ĐN 1.1.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. TK nv.daxoa01@momora.vn đã bị xóa trước đó
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.daxoa01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công (tài khoản đã xóa không còn tồn tại trên hệ thống)
  2. Email nv.daxoa01 đăng nhập Google được vào Trang chủ theo vai trò mới
- **Ghi chú:** Câu hỏi mới: SRS Đăng nhập chặn tự tạo lại email đã xóa, chưa rõ Super Admin có được tạo lại thủ công không

### TC_NV_THEM_044 - Kiểm tra Email đăng nhập ngoài tổ chức Momora

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #3; SRS ĐN 1.1.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.ngoai01@gmail.com"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Theo SRS hiện tại: tạo tài khoản thành công (SRS không giới hạn tên miền)
  2. Email này không đăng nhập được Web vì không thuộc tổ chức Momora
- **Ghi chú:** Chờ xác nhận Q-16: có bắt buộc email thuộc tổ chức Momora không

### TC_NV_THEM_045 - Kiểm tra lỗi inline Email đăng nhập tự xóa khi người dùng sửa giá trị

- **Nhóm:** Kiểm tra dữ liệu - Email đăng nhập · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.hoatdong01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Sửa Email đăng nhập thành "nv.moi02@momora.vn"
- **Kết quả mong muốn:**
  1. Lỗi dưới ô Email đăng nhập biến mất khi sửa giá trị

### TC_NV_THEM_046 - Kiểm tra bỏ trống Số điện thoại khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Để trống Số điện thoại
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Vui lòng nhập Số điện thoại."
  2. Drawer không đóng
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_047 - Kiểm tra Số điện thoại không hợp lệ - 9 chữ số (dưới biên)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "090123456"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_048 - Kiểm tra Số điện thoại hợp lệ 10 chữ số bắt đầu bằng 0 (đúng biên)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.sdt10@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Cột Số điện thoại hiển thị 0901234567

### TC_NV_THEM_049 - Kiểm tra Số điện thoại không hợp lệ - 11 chữ số (trên biên)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "09012345678"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_050 - Kiểm tra Số điện thoại không hợp lệ - 10 chữ số không bắt đầu bằng 0

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "9012345678"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_051 - Kiểm tra Số điện thoại không hợp lệ - chứa chữ cái

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "09012abc67"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_052 - Kiểm tra Số điện thoại không hợp lệ - chứa ký tự đặc biệt (dấu gạch ngang)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "090-123-456"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_053 - Kiểm tra Số điện thoại không hợp lệ - định dạng quốc tế +84

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "+84901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, tài khoản không được tạo

### TC_NV_THEM_054 - Kiểm tra Số điện thoại có khoảng trắng được hệ thống tự loại bỏ

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.sdtcach@momora.vn"
  6. Nhập Số điện thoại = "0901 234 568"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Số điện thoại được lưu là "0901234568" (đã bỏ khoảng trắng)

### TC_NV_THEM_055 - Kiểm tra Số điện thoại chỉ gồm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "          "
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống coi Số điện thoại là trống
  2. Hiển thị lỗi "Vui lòng nhập Số điện thoại." (hoặc nút Lưu disable)
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_056 - Kiểm tra Số điện thoại trùng với tài khoản nhân viên khác

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn SĐT 0901234561
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.trungsdt@momora.vn"
  6. Nhập Số điện thoại = "0901234561"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Theo SRS hiện tại: tạo tài khoản thành công (SRS không yêu cầu SĐT nhân viên là duy nhất)
- **Ghi chú:** Chờ xác nhận Q-16: SĐT nhân viên có cần duy nhất không

### TC_NV_THEM_057 - Kiểm tra bỏ trống Mã nhân viên (trường không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.khongma02@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Cột Mã nhân viên của TK mới để trống

### TC_NV_THEM_058 - Kiểm tra nhập Mã nhân viên hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.coma01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Nhập Mã nhân viên = "NV0201"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Cột Mã nhân viên hiển thị "NV0201"

### TC_NV_THEM_059 - Kiểm tra Mã nhân viên có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.coma02@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Nhập Mã nhân viên = "  NV0202  "
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mã nhân viên được lưu là "NV0202"

### TC_NV_THEM_060 - Kiểm tra Mã nhân viên trùng với tài khoản nhân viên khác

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn Mã NV "NV0101"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.trungma@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Nhập Mã nhân viên = "NV0101"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Theo SRS hiện tại: tạo tài khoản thành công (SRS không yêu cầu Mã nhân viên duy nhất)
- **Ghi chú:** Chờ xác nhận Q-16: Mã nhân viên có cần duy nhất không

### TC_NV_THEM_061 - Kiểm tra Mã nhân viên dài 255 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.madai@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Nhập Mã nhân viên = "<chuỗi 255 ký tự>"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống xử lý không lỗi (lưu thành công hoặc báo lỗi giới hạn độ dài rõ ràng)
- **Ghi chú:** Chờ xác nhận Q-16: SRS chưa quy định độ dài tối đa Mã nhân viên

### TC_NV_THEM_062 - Kiểm tra không chọn Vai trò hệ thống khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Không chọn Vai trò hệ thống
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới dropdown Vai trò hệ thống: "Vui lòng nhập Vai trò hệ thống."
  2. Drawer không đóng
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu. Câu thông báo theo mẫu "Vui lòng nhập [Tên field]."

### TC_NV_THEM_063 - Kiểm tra danh sách giá trị của dropdown Vai trò hệ thống

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Hiển thị toàn bộ vai trò nhân viên (Super Admin, IT vận hành, CSKH và vai trò nhân viên do Super Admin tạo)
  2. Không hiển thị vai trò "Khách hàng (chính)", "Khách hàng (người thân)"

### TC_NV_THEM_064 - Kiểm tra chọn 1 vai trò

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Click dropdown Vai trò hệ thống
  5. Chọn "CSKH"
- **Kết quả mong muốn:**
  1. Vai trò "CSKH" hiển thị trong ô dạng tag

### TC_NV_THEM_065 - Kiểm tra chọn nhiều vai trò cho 1 tài khoản

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #6 ("chọn ít nhất 1"); Figma 413-49971
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.nhieuvt01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Mở lại dropdown và chọn thêm "IT vận hành"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Ô Vai trò hiển thị 2 tag "CSKH", "IT vận hành"
  2. Tạo tài khoản thành công, cột Vai trò hệ thống hiển thị đủ 2 vai trò
- **Ghi chú:** Chờ xác nhận Q-23: 1 nhân viên có nhiều vai trò hay không, và quyền được cộng gộp thế nào

### TC_NV_THEM_066 - Kiểm tra bỏ chọn vai trò bằng icon X trên tag

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-49971 (tag có icon ×)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Chọn Vai trò hệ thống = "CSKH"
  5. Click icon X trên tag "CSKH"
- **Kết quả mong muốn:**
  1. Tag "CSKH" bị gỡ khỏi ô Vai trò hệ thống
  2. Ô trở về trạng thái chưa chọn

### TC_NV_THEM_067 - Kiểm tra trạng thái nút Lưu khi chưa nhập trường nào

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable

### TC_NV_THEM_068 - Kiểm tra trạng thái nút Lưu khi thiếu 1 trường bắt buộc

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Không chọn Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Nút "Lưu" vẫn ở trạng thái disable khi chưa chọn Vai trò hệ thống
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_069 - Kiểm tra trạng thái nút Lưu khi đã nhập đủ trường bắt buộc hợp lệ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
- **Kết quả mong muốn:**
  1. Nút "Lưu" chuyển sang trạng thái enable

### TC_NV_THEM_070 - Kiểm tra trạng thái nút Lưu khi đủ trường nhưng Số điện thoại sai định dạng

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.them01@momora.vn"
  6. Nhập Số điện thoại = "090123456"
  7. Chọn Vai trò hệ thống = "CSKH"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_071 - Kiểm tra thêm tài khoản thành công khi nhập đầy đủ tất cả các trường

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.1 Điều kiện đầu ra; SRS QLTK 1.2.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Đầy Đủ"
  5. Nhập Email đăng nhập = "nv.daydu01@momora.vn"
  6. Nhập Số điện thoại = "0901234571"
  7. Nhập Mã nhân viên = "NV0301"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo tạo tài khoản thành công ở góc trên bên phải
  2. Drawer đóng
  3. TK nv.daydu01@momora.vn hiển thị ở dòng đầu tiên của Danh sách nhân viên
  4. Trạng thái của TK mới là "Hoạt động"
- **Ghi chú:** SRS không ghi nguyên văn câu thông báo thành công; giả định "Thêm tài khoản thành công." như màn khách hàng

### TC_NV_THEM_072 - Kiểm tra thêm tài khoản thành công khi chỉ nhập các trường bắt buộc

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Bắt Buộc"
  5. Nhập Email đăng nhập = "nv.batbuoc01@momora.vn"
  6. Nhập Số điện thoại = "0901234572"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo tạo tài khoản thành công ở góc trên bên phải
  2. Drawer đóng
  3. TK mới hiển thị ở đầu danh sách với Mã nhân viên trống
- **Ghi chú:** SRS không ghi nguyên văn câu thông báo thành công; giả định "Thêm tài khoản thành công." như màn khách hàng

### TC_NV_THEM_073 - Kiểm tra dữ liệu tài khoản mới được lưu đúng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Đúng Dữ Liệu"
  5. Nhập Email đăng nhập = "nv.dungdl01@momora.vn"
  6. Nhập Số điện thoại = "0901234573"
  7. Nhập Mã nhân viên = "NV0302"
  8. Chọn Vai trò hệ thống = "IT vận hành"
  9. Click nút "Lưu"
  10. Click icon Chỉnh sửa tại dòng TK nv.dungdl01
- **Kết quả mong muốn:**
  1. Danh sách hiển thị đúng Họ và tên "Nguyễn Văn Đúng Dữ Liệu", Mã NV "NV0302", Email "nv.dungdl01@momora.vn", SĐT 0901234573, Vai trò "IT vận hành"
  2. Drawer Chỉnh sửa hiển thị đúng các giá trị vừa nhập

### TC_NV_THEM_074 - Kiểm tra toast thông báo thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.toast01@momora.vn"
  6. Nhập Số điện thoại = "0901234574"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Quan sát toast trong 4 giây
- **Kết quả mong muốn:**
  1. Toast hiển thị ở góc trên bên phải màn hình
  2. Toast tự đóng sau 3 giây

### TC_NV_THEM_075 - Kiểm tra click "Hủy" không lưu dữ liệu

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.2.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.huy01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Không tạo TK nv.huy01@momora.vn (tìm kiếm không có kết quả)

### TC_NV_THEM_076 - Kiểm tra click icon X không lưu dữ liệu

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.dongx01@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click icon X trên drawer
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Không tạo TK nv.dongx01@momora.vn

### TC_NV_THEM_077 - Kiểm tra dữ liệu đã nhập được giữ nguyên khi có lỗi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Giữ"
  5. Nhập Email đăng nhập = "nv.hoatdong01@momora.vn"
  6. Nhập Số điện thoại = "0901234575"
  7. Nhập Mã nhân viên = "NV0303"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Drawer không đóng
  2. Các trường Họ và tên, Số điện thoại, Mã nhân viên, Vai trò giữ nguyên giá trị đã nhập
  3. Chỉ ô Email hiển thị lỗi trùng

### TC_NV_THEM_078 - Kiểm tra hiển thị đồng thời lỗi của nhiều trường

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Để trống Họ và tên
  5. Để trống Email đăng nhập
  6. Để trống Số điện thoại
  7. Không chọn Vai trò hệ thống
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới cả 4 trường bắt buộc: Họ và tên, Email đăng nhập, Số điện thoại, Vai trò hệ thống
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi đủ trường bắt buộc và hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_THEM_079 - Kiểm tra double click nút Lưu chỉ tạo 1 tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.double01@momora.vn"
  6. Nhập Số điện thoại = "0901234576"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Double click nhanh nút "Lưu"
- **Kết quả mong muốn:**
  1. Chỉ tạo 1 TK nv.double01@momora.vn
  2. Không xuất hiện lỗi trùng email cho lần submit thứ 2 ở giao diện

### TC_NV_THEM_080 - Kiểm tra badge tổng số tài khoản tăng sau khi thêm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 408-35187
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Ghi nhận giá trị badge số lượng cạnh tiêu đề
  4. Click "Thêm tài khoản"
  5. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  6. Nhập Email đăng nhập = "nv.badge01@momora.vn"
  7. Nhập Số điện thoại = "0901234577"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Giá trị badge tăng thêm 1

### TC_NV_THEM_081 - Kiểm tra ghi nhận Người tạo và Thời gian tạo của tài khoản mới

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Audit Log
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.audit01@momora.vn"
  6. Nhập Số điện thoại = "0901234578"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Kiểm tra bản ghi TK nv.audit01 trong CSDL/API
- **Kết quả mong muốn:**
  1. Người tạo = sa.test01@momora.vn
  2. Thời gian tạo = thời điểm click Lưu (giờ server, GMT+7)
- **Ghi chú:** Giao diện không hiển thị audit; kiểm tra qua DB/API

### TC_NV_THEM_082 - Kiểm tra tài khoản vừa thêm đăng nhập được Web quản trị

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Email nv.dangnhap01@momora.vn thuộc tổ chức Momora, chưa có tài khoản Web
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.dangnhap01@momora.vn"
  6. Nhập Số điện thoại = "0901234579"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Đăng xuất
  10. Đăng nhập bằng tài khoản Google nv.dangnhap01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, chuyển vào Trang chủ
  2. Menu hiển thị theo quyền của vai trò CSKH

### TC_NV_THEM_083 - Kiểm tra đăng nhập lần đầu không tạo trùng tài khoản khi Super Admin đã thêm trước

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Email nv.dangnhap02@momora.vn chưa từng đăng nhập Web
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.dangnhap02@momora.vn"
  6. Nhập Số điện thoại = "0901234580"
  7. Chọn Vai trò hệ thống = "IT vận hành"
  8. Click nút "Lưu"
  9. Đăng xuất
  10. Đăng nhập bằng tài khoản Google nv.dangnhap02@momora.vn
  11. Đăng xuất, đăng nhập lại Super Admin và tìm kiếm "nv.dangnhap02"
- **Kết quả mong muốn:**
  1. NV vào Trang chủ với menu theo vai trò IT vận hành (không phải trạng thái chưa phân quyền)
  2. Danh sách chỉ có 1 TK nv.dangnhap02@momora.vn

### TC_NV_THEM_084 - Kiểm tra vai trò mới tạo xuất hiện trong dropdown Vai trò hệ thống

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS Vai trò 3.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý vai trò, thêm vai trò nhân viên "Vai trò Test Thêm NV"
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  4. Click nút "Thêm tài khoản"
  5. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown hiển thị "Vai trò Test Thêm NV"

### TC_NV_THEM_085 - Kiểm tra vai trò đã xóa không xuất hiện trong dropdown Vai trò hệ thống

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Vai trò "Vai trò Test Đã Xóa" đã bị xóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown không hiển thị "Vai trò Test Đã Xóa"

### TC_NV_THEM_086 - Kiểm tra số tài khoản của vai trò tăng trên màn Quản lý vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Vai trò 1.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.demvt01@momora.vn"
  6. Nhập Số điện thoại = "0901234581"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
  9. Click menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Cột Tài khoản của vai trò CSKH hiển thị thêm avatar/tăng số "+N" tương ứng TK mới

### TC_NV_THEM_087 - Kiểm tra thông báo khi mất kết nối máy chủ lúc click Lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.matmang01@momora.vn"
  6. Nhập Số điện thoại = "0901234582"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Ngắt kết nối mạng (DevTools > Network > Offline)
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Drawer không đóng, dữ liệu đã nhập được giữ nguyên
  3. Không tạo tài khoản

### TC_NV_THEM_088 - Kiểm tra 2 người cùng thêm tài khoản với cùng một email

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. sa.test01 và sa.test02@momora.vn cùng mở drawer Thêm tài khoản
  2. Cả 2 nhập Email "nv.dongthoi01@momora.vn" cùng các trường hợp lệ
  3. sa.test01 click Lưu
  4. sa.test02@momora.vn click Lưu
- **Kết quả mong muốn:**
  1. sa.test01 tạo tài khoản thành công
  2. sa.test02@momora.vn nhận lỗi "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."
  3. Hệ thống chỉ có 1 TK nv.dongthoi01

### TC_NV_THEM_089 - Kiểm tra lưu khi vai trò đã chọn bị xóa trong lúc đang nhập

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại vai trò "Vai trò Test Xóa Giữa Chừng" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.vtxoa01@momora.vn"
  6. Nhập Số điện thoại = "0901234583"
  7. Chọn Vai trò hệ thống = "Vai trò Test Xóa Giữa Chừng"
  8. Ở trình duyệt khác, sa.test02@momora.vn xóa vai trò "Vai trò Test Xóa Giữa Chừng"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không tạo tài khoản gắn với vai trò đã xóa
  2. Hiển thị thông báo lỗi cho người dùng
- **Ghi chú:** Câu hỏi mới: SRS chưa có thông báo khi vai trò được chọn không còn tồn tại

### TC_NV_THEM_090 - Kiểm tra nhấn F5 khi drawer Thêm tài khoản đang mở và đã nhập dữ liệu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.f5@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại về màn Danh sách nhân viên, drawer đóng
  2. Không tạo tài khoản nv.f5@momora.vn

### TC_NV_THEM_091 - Kiểm tra nhấn Back trình duyệt khi drawer Thêm tài khoản đang mở

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.back@momora.vn"
  6. Nhập Số điện thoại = "0901234567"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Nhấn nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Drawer đóng hoặc chuyển về màn trước đó
  2. Không tạo tài khoản nv.back@momora.vn

### TC_NV_THEM_092 - Kiểm tra vai trò có quyền Thêm thêm được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #2
- **Tiền điều kiện:** TK nv.pq03@momora.vn gán vai trò có quyền Xem và Thêm TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq03@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.pq03them@momora.vn"
  6. Nhập Số điện thoại = "0901234584"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị nút "Thêm tài khoản"
  2. Tạo tài khoản thành công

### TC_NV_THEM_093 - Kiểm tra vai trò không có quyền Thêm không thấy nút "Thêm tài khoản"

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #2; SRS chung - Bố cục
- **Tiền điều kiện:** TK nv.pq01@momora.vn có quyền Xem nhưng không có quyền Thêm TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm tài khoản"

### TC_NV_THEM_094 - Kiểm tra gọi trực tiếp API tạo tài khoản nhân viên khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #2
- **Tiền điều kiện:** TK nv.pq01@momora.vn không có quyền Thêm TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Gửi trực tiếp request API tạo tài khoản nhân viên (dùng token của nv.pq01) với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403)
  2. Không tạo tài khoản
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_THEM_095 - Kiểm tra vai trò IT vận hành mặc định thêm được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #2
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.itthem01@momora.vn"
  6. Nhập Số điện thoại = "0901234585"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK 1.2 chỉ ghi tác nhân Super Admin

### TC_NV_THEM_096 - Kiểm tra nhập script (XSS) vào Họ và tên

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "<script>alert('xss')</script>"
  5. Nhập Email đăng nhập = "nv.xss01@momora.vn"
  6. Nhập Số điện thoại = "0901234586"
  7. Chọn Vai trò hệ thống = "CSKH"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert bật lên ở drawer và ở Danh sách nhân viên
  2. Nếu lưu được, Họ và tên hiển thị nguyên văn dạng văn bản

### TC_NV_THEM_097 - Kiểm tra nhập chuỗi SQL injection vào Mã nhân viên

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên = "Nguyễn Văn Kiểm Thử"
  5. Nhập Email đăng nhập = "nv.sqli01@momora.vn"
  6. Nhập Số điện thoại = "0901234587"
  7. Nhập Mã nhân viên = "'; DROP TABLE users; --"
  8. Chọn Vai trò hệ thống = "CSKH"
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không lỗi, không ảnh hưởng dữ liệu khác
  2. Mã nhân viên được lưu như chuỗi văn bản
