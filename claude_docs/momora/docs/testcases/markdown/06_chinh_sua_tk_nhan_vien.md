# NV_SUA - Chỉnh sửa tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **68** testcase · File Excel: `../06_chinh_sua_tk_nhan_vien.xlsx` · Sinh từ `_source/06_chinh_sua_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.3; pdr/srs_tai_khoan_nhan_vien.md mục 3; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md #3; Figma frame [Tài khoản]-Nhân viên-Chỉnh sửa (section 413-51019)

**Tóm tắt:** Người có quyền Chỉnh sửa TK nhân viên mở drawer "Chỉnh sửa tài khoản" với dữ liệu hiện tại, sửa Họ và tên, Số điện thoại, Mã nhân viên, Vai trò (Email chỉ đọc); kiểm tra như Thêm mới, lưu thành công thì danh sách cập nhật và quyền mới có hiệu lực khi người dùng tải lại trang.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Câu thông báo thành công giả định là "Cập nhật tài khoản thành công.".
6. Các ràng buộc "không tự đổi vai trò của mình" và "không đổi vai trò Super Admin hoạt động cuối cùng" lấy từ ma trận phân quyền.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-03; Q-12; Q-14; Q-16; Q-23

**Thống kê:** Cao 19 · Trung bình 33 · Thấp 16

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_SUA_001 | Điều hướng | Kiểm tra mở drawer Chỉnh sửa tài khoản từ icon Chỉnh sửa | Cao |
| TC_NV_SUA_002 | Điều hướng | Kiểm tra mở drawer Chỉnh sửa cho tài khoản Đã khóa | Trung bình |
| TC_NV_SUA_003 | Giao diện | Kiểm tra tiêu đề drawer | Thấp |
| TC_NV_SUA_004 | Giao diện | Kiểm tra dòng phụ đề của drawer | Trung bình |
| TC_NV_SUA_005 | Giao diện | Kiểm tra trường Họ và tên hiển thị dữ liệu hiện tại | Trung bình |
| TC_NV_SUA_006 | Giao diện | Kiểm tra trường Email đăng nhập hiển thị dữ liệu hiện tại | Trung bình |
| TC_NV_SUA_007 | Giao diện | Kiểm tra trường Email đăng nhập ở trạng thái chỉ đọc | Cao |
| TC_NV_SUA_008 | Giao diện | Kiểm tra trường Số điện thoại hiển thị dữ liệu hiện tại | Trung bình |
| TC_NV_SUA_009 | Giao diện | Kiểm tra trường Mã nhân viên hiển thị dữ liệu hiện tại | Trung bình |
| TC_NV_SUA_010 | Giao diện | Kiểm tra trường Mã nhân viên trống khi tài khoản chưa có Mã nhân viên | Thấp |
| TC_NV_SUA_011 | Giao diện | Kiểm tra trường Vai trò hệ thống hiển thị dữ liệu hiện tại | Trung bình |
| TC_NV_SUA_012 | Giao diện | Kiểm tra dropdown Vai trò hệ thống chỉ hiển thị vai trò nhân viên | Cao |
| TC_NV_SUA_013 | Giao diện | Kiểm tra hiển thị nút "Hủy" | Thấp |
| TC_NV_SUA_014 | Giao diện | Kiểm tra hiển thị nút "Lưu" | Thấp |
| TC_NV_SUA_015 | Giao diện | Kiểm tra hiển thị icon X đóng drawer | Thấp |
| TC_NV_SUA_016 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra xóa trống Họ và tên khi click Lưu | Trung bình |
| TC_NV_SUA_017 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chỉ gồm khoảng trắng | Trung bình |
| TC_NV_SUA_018 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu | Trung bình |
| TC_NV_SUA_019 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra lỗi inline Họ và tên tự xóa khi nhập lại | Thấp |
| TC_NV_SUA_020 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra xóa trống Số điện thoại khi click Lưu | Trung bình |
| TC_NV_SUA_021 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại không hợp lệ - 9 chữ số (dưới biên) | Trung bình |
| TC_NV_SUA_022 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại không hợp lệ - 11 chữ số (trên biên) | Trung bình |
| TC_NV_SUA_023 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại không hợp lệ - không bắt đầu bằng 0 | Trung bình |
| TC_NV_SUA_024 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại không hợp lệ - chứa chữ cái | Trung bình |
| TC_NV_SUA_025 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại không hợp lệ - chứa ký tự đặc biệt | Thấp |
| TC_NV_SUA_026 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại hợp lệ 10 chữ số bắt đầu bằng 0 | Cao |
| TC_NV_SUA_027 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra sửa Số điện thoại có khoảng trắng được tự loại bỏ | Trung bình |
| TC_NV_SUA_028 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra sửa Mã nhân viên | Trung bình |
| TC_NV_SUA_029 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra xóa trống Mã nhân viên (trường không bắt buộc) | Trung bình |
| TC_NV_SUA_030 | Kiểm tra dữ liệu - Mã nhân viên | Kiểm tra Mã nhân viên có khoảng trắng đầu và cuối | Thấp |
| TC_NV_SUA_031 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra gỡ hết vai trò khi click Lưu | Trung bình |
| TC_NV_SUA_032 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra đổi sang vai trò khác | Cao |
| TC_NV_SUA_033 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra thêm vai trò thứ hai cho tài khoản | Trung bình |
| TC_NV_SUA_034 | Chức năng | Kiểm tra nút Lưu disable khi chưa có thay đổi | Trung bình |
| TC_NV_SUA_035 | Chức năng | Kiểm tra nút Lưu enable khi thay đổi 1 trường hợp lệ | Trung bình |
| TC_NV_SUA_036 | Chức năng | Kiểm tra nút Lưu khi sửa rồi đổi lại đúng giá trị ban đầu | Thấp |
| TC_NV_SUA_037 | Chức năng | Kiểm tra nút Lưu disable khi có thay đổi nhưng dữ liệu không hợp lệ | Trung bình |
| TC_NV_SUA_038 | Chức năng | Kiểm tra sửa Họ và tên thành công | Cao |
| TC_NV_SUA_039 | Chức năng | Kiểm tra sửa đồng thời nhiều trường | Cao |
| TC_NV_SUA_040 | Chức năng | Kiểm tra dữ liệu sau khi lưu hiển thị đúng khi mở lại drawer | Trung bình |
| TC_NV_SUA_041 | Chức năng | Kiểm tra click "Hủy" không lưu thay đổi | Cao |
| TC_NV_SUA_042 | Chức năng | Kiểm tra click icon X không lưu thay đổi | Trung bình |
| TC_NV_SUA_043 | Chức năng | Kiểm tra drawer không đóng và giữ dữ liệu khi có lỗi | Trung bình |
| TC_NV_SUA_044 | Chức năng | Kiểm tra sửa tài khoản Đã khóa không làm thay đổi trạng thái | Trung bình |
| TC_NV_SUA_045 | Chức năng | Kiểm tra vị trí tài khoản trong danh sách không đổi sau khi sửa | Thấp |
| TC_NV_SUA_046 | Chức năng | Kiểm tra double click nút Lưu | Thấp |
| TC_NV_SUA_047 | Chức năng | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật | Trung bình |
| TC_NV_SUA_048 | Luồng nghiệp vụ | Kiểm tra menu của nhân viên thay đổi theo vai trò mới sau khi tải lại trang | Cao |
| TC_NV_SUA_049 | Luồng nghiệp vụ | Kiểm tra nhân viên mất quyền truy cập sau khi bị đổi sang vai trò ít quyền hơn | Cao |
| TC_NV_SUA_050 | Luồng nghiệp vụ | Kiểm tra gán vai trò cho tài khoản tự tạo chưa có vai trò | Cao |
| TC_NV_SUA_051 | Luồng nghiệp vụ | Kiểm tra số tài khoản theo vai trò cập nhật trên màn Quản lý vai trò sau khi đổi vai trò | Thấp |
| TC_NV_SUA_052 | Luồng nghiệp vụ | Kiểm tra Họ và tên mới hiển thị ở lời chào Trang chủ của nhân viên | Thấp |
| TC_NV_SUA_053 | Luồng nghiệp vụ | Kiểm tra không cho phép tự đổi vai trò của chính mình | Cao |
| TC_NV_SUA_054 | Luồng nghiệp vụ | Kiểm tra không cho phép đổi vai trò của Super Admin hoạt động cuối cùng | Cao |
| TC_NV_SUA_055 | Luồng nghiệp vụ | Kiểm tra đổi vai trò của một Super Admin khi vẫn còn Super Admin khác hoạt động | Trung bình |
| TC_NV_SUA_056 | Luồng nghiệp vụ | Kiểm tra được phép sửa Họ và tên của chính mình | Trung bình |
| TC_NV_SUA_057 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc click Lưu | Trung bình |
| TC_NV_SUA_058 | Ngoại lệ | Kiểm tra 2 người cùng sửa một tài khoản | Thấp |
| TC_NV_SUA_059 | Ngoại lệ | Kiểm tra lưu khi tài khoản đã bị người khác xóa | Trung bình |
| TC_NV_SUA_060 | Ngoại lệ | Kiểm tra lưu khi tài khoản bị người khác khóa trong lúc đang sửa | Thấp |
| TC_NV_SUA_061 | Ngoại lệ | Kiểm tra nhấn F5 khi đang sửa chưa lưu | Thấp |
| TC_NV_SUA_062 | Phân quyền | Kiểm tra vai trò có quyền Chỉnh sửa sửa được tài khoản nhân viên | Cao |
| TC_NV_SUA_063 | Phân quyền | Kiểm tra vai trò không có quyền Chỉnh sửa không thấy icon Chỉnh sửa | Cao |
| TC_NV_SUA_064 | Phân quyền | Kiểm tra gọi trực tiếp API cập nhật tài khoản nhân viên khi không có quyền | Cao |
| TC_NV_SUA_065 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định sửa được tài khoản nhân viên | Cao |
| TC_NV_SUA_066 | Bảo mật | Kiểm tra không sửa được Email đăng nhập qua API | Cao |
| TC_NV_SUA_067 | Bảo mật | Kiểm tra sửa trường Email bị disable bằng DevTools | Trung bình |
| TC_NV_SUA_068 | Bảo mật | Kiểm tra nhập script (XSS) vào Họ và tên khi sửa | Cao |

## Chi tiết

### TC_NV_SUA_001 - Kiểm tra mở drawer Chỉnh sửa tài khoản từ icon Chỉnh sửa

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2 bước 1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" ở bên phải màn hình
  2. Drawer hiển thị dữ liệu hiện tại của TK nv.hoatdong01

### TC_NV_SUA_002 - Kiểm tra mở drawer Chỉnh sửa cho tài khoản Đã khóa

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.1; Figma 408-35187 (icon sửa ở dòng Đã khóa)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" với dữ liệu hiện tại của TK nv.khoa01

### TC_NV_SUA_003 - Kiểm tra tiêu đề drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Tiêu đề drawer hiển thị "Chỉnh sửa tài khoản"

### TC_NV_SUA_004 - Kiểm tra dòng phụ đề của drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Dòng phụ đề hiển thị "Áp dụng cho tài khoản Trần Thị Kiểm Thử (nv.hoatdong01@momora.vn)"

### TC_NV_SUA_005 - Kiểm tra trường Họ và tên hiển thị dữ liệu hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Ô Họ và tên hiển thị "Trần Thị Kiểm Thử", nhãn có dấu *

### TC_NV_SUA_006 - Kiểm tra trường Email đăng nhập hiển thị dữ liệu hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Ô Email đăng nhập hiển thị "nv.hoatdong01@momora.vn"

### TC_NV_SUA_007 - Kiểm tra trường Email đăng nhập ở trạng thái chỉ đọc

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.4 #3; Figma frame "[Tài khoản]-Nhân viên-Chỉnh sửa"
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Click vào ô Email đăng nhập và thử nhập ký tự
- **Kết quả mong muốn:**
  1. Ô Email đăng nhập ở trạng thái disable (nền xám)
  2. Không nhập/sửa được nội dung

### TC_NV_SUA_008 - Kiểm tra trường Số điện thoại hiển thị dữ liệu hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Ô Số điện thoại hiển thị "0901234561", nhãn có dấu *

### TC_NV_SUA_009 - Kiểm tra trường Mã nhân viên hiển thị dữ liệu hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Ô Mã nhân viên hiển thị "NV0101"

### TC_NV_SUA_010 - Kiểm tra trường Mã nhân viên trống khi tài khoản chưa có Mã nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại TK nv.khongma01@momora.vn không có Mã nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.khongma01
- **Kết quả mong muốn:**
  1. Ô Mã nhân viên trống, hiển thị placeholder "Nhập mã nhân viên"

### TC_NV_SUA_011 - Kiểm tra trường Vai trò hệ thống hiển thị dữ liệu hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Ô Vai trò hệ thống hiển thị tag "CSKH", nhãn có dấu *

### TC_NV_SUA_012 - Kiểm tra dropdown Vai trò hệ thống chỉ hiển thị vai trò nhân viên

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Click dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Hiển thị các vai trò nhân viên
  2. Không hiển thị "Khách hàng (chính)", "Khách hàng (người thân)"

### TC_NV_SUA_013 - Kiểm tra hiển thị nút "Hủy"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.4 #7
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy" ở chân drawer

### TC_NV_SUA_014 - Kiểm tra hiển thị nút "Lưu"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Lưu" ở chân drawer

### TC_NV_SUA_015 - Kiểm tra hiển thị icon X đóng drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị icon X ở góc trên bên phải drawer

### TC_NV_SUA_016 - Kiểm tra xóa trống Họ và tên khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.2 bước 3; SRS QLTK 1.2.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Xóa toàn bộ nội dung ô Họ và tên
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Họ và tên: "Vui lòng nhập Họ và tên."
  2. Drawer không đóng, dữ liệu không thay đổi
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_017 - Kiểm tra Họ và tên chỉ gồm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "     "
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống coi Họ và tên là trống, hiển thị "Vui lòng nhập Họ và tên." (hoặc nút Lưu disable)
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_018 - Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "  Trần Thị Sửa Trim  "
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Danh sách hiển thị Họ và tên "Trần Thị Sửa Trim"

### TC_NV_SUA_019 - Kiểm tra lỗi inline Họ và tên tự xóa khi nhập lại

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Xóa trống Họ và tên
  5. Click nút "Lưu"
  6. Nhập lại "Trần Thị Kiểm Thử"
- **Kết quả mong muốn:**
  1. Lỗi "Vui lòng nhập Họ và tên." biến mất
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_020 - Kiểm tra xóa trống Số điện thoại khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Xóa toàn bộ nội dung ô Số điện thoại
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Vui lòng nhập Số điện thoại."
  2. Drawer không đóng
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_021 - Kiểm tra sửa Số điện thoại không hợp lệ - 9 chữ số (dưới biên)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "090123456"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, dữ liệu không thay đổi

### TC_NV_SUA_022 - Kiểm tra sửa Số điện thoại không hợp lệ - 11 chữ số (trên biên)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "09012345678"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, dữ liệu không thay đổi

### TC_NV_SUA_023 - Kiểm tra sửa Số điện thoại không hợp lệ - không bắt đầu bằng 0

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "9012345678"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, dữ liệu không thay đổi

### TC_NV_SUA_024 - Kiểm tra sửa Số điện thoại không hợp lệ - chứa chữ cái

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "09012abc67"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, dữ liệu không thay đổi

### TC_NV_SUA_025 - Kiểm tra sửa Số điện thoại không hợp lệ - chứa ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.2.4 Thông báo lỗi #3; SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "090.123.4567"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới ô Số điện thoại: "Số điện thoại không hợp lệ."
  2. Drawer không đóng, dữ liệu không thay đổi

### TC_NV_SUA_026 - Kiểm tra sửa Số điện thoại hợp lệ 10 chữ số bắt đầu bằng 0

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "0909876543"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo cập nhật thành công ở góc trên bên phải
  2. Drawer đóng
  3. Cột Số điện thoại của TK hiển thị 0909876543
- **Ghi chú:** SRS NV không ghi nguyên văn thông báo; giả định "Cập nhật tài khoản thành công." như màn khách hàng

### TC_NV_SUA_027 - Kiểm tra sửa Số điện thoại có khoảng trắng được tự loại bỏ

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Định dạng dữ liệu
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "0909 876 544"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Số điện thoại được lưu là "0909876544"

### TC_NV_SUA_028 - Kiểm tra sửa Mã nhân viên

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Mã nhân viên thành "NV0999"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Cột Mã nhân viên hiển thị "NV0999"

### TC_NV_SUA_029 - Kiểm tra xóa trống Mã nhân viên (trường không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Xóa toàn bộ nội dung ô Mã nhân viên
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Cột Mã nhân viên của TK để trống

### TC_NV_SUA_030 - Kiểm tra Mã nhân viên có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Mã nhân viên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - trim
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Mã nhân viên thành "  NV0998  "
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công, Mã nhân viên lưu là "NV0998"

### TC_NV_SUA_031 - Kiểm tra gỡ hết vai trò khi click Lưu

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.2.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Click icon X trên tag "CSKH" để gỡ vai trò
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới Vai trò hệ thống: "Vui lòng nhập Vai trò hệ thống."
  2. Drawer không đóng, vai trò không thay đổi
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_032 - Kiểm tra đổi sang vai trò khác

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Gỡ tag "CSKH"
  5. Chọn Vai trò hệ thống = "IT vận hành"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo cập nhật thành công ở góc trên bên phải
  2. Cột Vai trò hệ thống của TK hiển thị "IT vận hành"
- **Ghi chú:** SRS NV không ghi nguyên văn thông báo; giả định "Cập nhật tài khoản thành công." như màn khách hàng

### TC_NV_SUA_033 - Kiểm tra thêm vai trò thứ hai cho tài khoản

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Trung bình · **Tham chiếu:** Figma - drawer sửa có multi-select
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Chọn thêm Vai trò hệ thống = "IT vận hành" (giữ "CSKH")
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Cột Vai trò hệ thống hiển thị 2 tag "CSKH", "IT vận hành"
- **Ghi chú:** Chờ xác nhận Q-23

### TC_NV_SUA_034 - Kiểm tra nút Lưu disable khi chưa có thay đổi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable

### TC_NV_SUA_035 - Kiểm tra nút Lưu enable khi thay đổi 1 trường hợp lệ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "Trần Thị Kiểm Thử Sửa"
- **Kết quả mong muốn:**
  1. Nút "Lưu" chuyển sang trạng thái enable

### TC_NV_SUA_036 - Kiểm tra nút Lưu khi sửa rồi đổi lại đúng giá trị ban đầu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "Trần Thị Kiểm Thử Sửa"
  5. Sửa Họ và tên lại thành "Trần Thị Kiểm Thử"
- **Kết quả mong muốn:**
  1. Nút "Lưu" trở về trạng thái disable (không còn thay đổi)
- **Ghi chú:** Giả định so sánh với dữ liệu ban đầu

### TC_NV_SUA_037 - Kiểm tra nút Lưu disable khi có thay đổi nhưng dữ liệu không hợp lệ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #8
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "090123456"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_038 - Kiểm tra sửa Họ và tên thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "Trần Thị Đã Sửa"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo cập nhật thành công ở góc trên bên phải
  2. Drawer đóng
  3. Danh sách hiển thị Họ và tên mới "Trần Thị Đã Sửa"
- **Ghi chú:** SRS NV không ghi nguyên văn thông báo; giả định "Cập nhật tài khoản thành công." như màn khách hàng

### TC_NV_SUA_039 - Kiểm tra sửa đồng thời nhiều trường

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Sửa Nhiều"
  5. Sửa Số điện thoại = "0909876545"
  6. Sửa Mã nhân viên = "NV0997"
  7. Đổi Vai trò = "IT vận hành"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. Dòng TK hiển thị đúng cả 4 giá trị mới
  3. Email đăng nhập giữ nguyên "nv.hoatdong01@momora.vn"

### TC_NV_SUA_040 - Kiểm tra dữ liệu sau khi lưu hiển thị đúng khi mở lại drawer

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Mở Lại"
  5. Click nút "Lưu"
  6. Click lại icon Chỉnh sửa tại dòng TK nv.hoatdong01
- **Kết quả mong muốn:**
  1. Drawer hiển thị Họ và tên "Trần Thị Mở Lại"
  2. Phụ đề cập nhật "Áp dụng cho tài khoản Trần Thị Mở Lại (nv.hoatdong01@momora.vn)"

### TC_NV_SUA_041 - Kiểm tra click "Hủy" không lưu thay đổi

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên thành "Tên Không Lưu"
  5. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Danh sách vẫn hiển thị Họ và tên "Trần Thị Kiểm Thử"

### TC_NV_SUA_042 - Kiểm tra click icon X không lưu thay đổi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.2 bước 4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Số điện thoại thành "0909876546"
  5. Click icon X
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Số điện thoại vẫn là 0901234561

### TC_NV_SUA_043 - Kiểm tra drawer không đóng và giữ dữ liệu khi có lỗi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Giữ"
  5. Sửa Số điện thoại = "123"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Drawer không đóng
  2. Ô Họ và tên vẫn là "Trần Thị Giữ"
  3. Ô Số điện thoại hiển thị lỗi
- **Ghi chú:** Chờ xác nhận Q-14: SRS ghi nút Lưu chỉ enable khi có thay đổi và dữ liệu hợp lệ, nếu đúng như vậy thì thông báo này không xuất hiện khi click Lưu

### TC_NV_SUA_044 - Kiểm tra sửa tài khoản Đã khóa không làm thay đổi trạng thái

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.khoa01
  4. Sửa Họ và tên thành "Lê Văn Khóa Sửa"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. TK nv.khoa01 vẫn ở trạng thái "Đã khóa"

### TC_NV_SUA_045 - Kiểm tra vị trí tài khoản trong danh sách không đổi sau khi sửa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Danh sách
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Vị Trí"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. TK nv.hoatdong01 vẫn ở vị trí cũ trong danh sách (sắp xếp theo thời gian tạo, không theo thời gian cập nhật)

### TC_NV_SUA_046 - Kiểm tra double click nút Lưu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Double"
  5. Double click nhanh nút "Lưu"
- **Kết quả mong muốn:**
  1. Chỉ gửi 1 lần cập nhật, không hiển thị lỗi
  2. Dữ liệu cập nhật đúng "Trần Thị Double"

### TC_NV_SUA_047 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Audit Log
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Audit"
  5. Click nút "Lưu"
  6. Kiểm tra bản ghi TK trong CSDL/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm click Lưu (giờ server, GMT+7)
  3. Người tạo, Thời gian tạo không thay đổi
- **Ghi chú:** Giao diện không hiển thị audit; kiểm tra qua DB/API

### TC_NV_SUA_048 - Kiểm tra menu của nhân viên thay đổi theo vai trò mới sau khi tải lại trang

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS Vai trò 4.1 Điều kiện đầu ra; Ma trận phân quyền
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động). NV nv.hoatdong01 đang đăng nhập Web ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Đổi vai trò từ "CSKH" sang "IT vận hành"
  5. Click nút "Lưu"
  6. Tại trình duyệt của nv.hoatdong01, nhấn F5
- **Kết quả mong muốn:**
  1. Sidebar của nv.hoatdong01 hiển thị menu theo quyền của IT vận hành (có Tài khoản nhân viên, Quản lý vai trò)

### TC_NV_SUA_049 - Kiểm tra nhân viên mất quyền truy cập sau khi bị đổi sang vai trò ít quyền hơn

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS Vai trò 4.1; Ma trận phân quyền #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. TK it.doivt01@momora.vn vai trò IT vận hành đang đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK it.doivt01
  4. Đổi vai trò sang "CSKH"
  5. Click nút "Lưu"
  6. Tại trình duyệt của it.doivt01, đang ở màn Danh sách nhân viên, nhấn F5
- **Kết quả mong muốn:**
  1. it.doivt01 không còn thấy menu "Tài khoản nhân viên"
  2. Màn Danh sách nhân viên không còn truy cập được (bị chặn/chuyển màn)

### TC_NV_SUA_050 - Kiểm tra gán vai trò cho tài khoản tự tạo chưa có vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. TK nv.moi01@momora.vn tự tạo khi đăng nhập lần đầu, chưa có vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.moi01
  4. Chọn Vai trò hệ thống = "CSKH"
  5. Click nút "Lưu"
  6. nv.moi01 tải lại trang ở trình duyệt của mình
- **Kết quả mong muốn:**
  1. Cập nhật thành công, cột Vai trò hiển thị "CSKH"
  2. nv.moi01 thấy menu theo quyền CSKH, không còn thông báo chưa được phân quyền
- **Ghi chú:** Chờ xác nhận Q-12

### TC_NV_SUA_051 - Kiểm tra số tài khoản theo vai trò cập nhật trên màn Quản lý vai trò sau khi đổi vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Vai trò 1.4 #6
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Đổi vai trò từ "CSKH" sang "IT vận hành"
  5. Click nút "Lưu"
  6. Click menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Cột Tài khoản của vai trò CSKH giảm 1, của IT vận hành tăng 1

### TC_NV_SUA_052 - Kiểm tra Họ và tên mới hiển thị ở lời chào Trang chủ của nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 2.4 Header
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Lời Chào"
  5. Click nút "Lưu"
  6. Đăng nhập bằng tài khoản Google nv.hoatdong01 ở trình duyệt khác
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị "Xin chào, Trần Thị Lời Chào!"
- **Ghi chú:** Giả định Họ và tên trên Web không bị ghi đè bởi tên Google khi đăng nhập

### TC_NV_SUA_053 - Kiểm tra không cho phép tự đổi vai trò của chính mình

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK của chính mình (sa.test01@momora.vn)
  4. Gỡ vai trò "Super Admin", chọn "CSKH"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không cho đổi vai trò (trường Vai trò bị khóa hoặc hiển thị thông báo lỗi)
  2. Vai trò của sa.test01 vẫn là Super Admin
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_SUA_054 - Kiểm tra không cho phép đổi vai trò của Super Admin hoạt động cuối cùng

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** Hệ thống chỉ còn 1 Super Admin Hoạt động là sa.test01@momora.vn; it.test01@momora.vn là IT vận hành có quyền Chỉnh sửa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK sa.test01@momora.vn
  4. Đổi vai trò sang "CSKH"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống chặn thao tác và hiển thị thông báo lỗi
  2. sa.test01@momora.vn vẫn giữ vai trò Super Admin
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_SUA_055 - Kiểm tra đổi vai trò của một Super Admin khi vẫn còn Super Admin khác hoạt động

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Có 2 Super Admin Hoạt động: sa.test01@momora.vn và sa.test02@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK sa.test02@momora.vn
  4. Đổi vai trò sang "IT vận hành"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
  2. sa.test02@momora.vn có vai trò IT vận hành
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_SUA_056 - Kiểm tra được phép sửa Họ và tên của chính mình

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK sa.test01@momora.vn
  4. Sửa Họ và tên = "Super Admin Test Sửa"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công (ràng buộc chỉ áp dụng cho vai trò)
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_SUA_057 - Kiểm tra thông báo khi mất kết nối máy chủ lúc click Lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Trần Thị Mất Mạng"
  5. Ngắt kết nối mạng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Drawer không đóng, dữ liệu chưa được cập nhật

### TC_NV_SUA_058 - Kiểm tra 2 người cùng sửa một tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động). sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. sa.test01 và sa.test02@momora.vn cùng mở drawer Chỉnh sửa TK nv.hoatdong01
  2. sa.test02@momora.vn sửa Họ và tên = "Tên Người Hai" và click Lưu
  3. sa.test01 sửa Số điện thoại = "0909876547" và click Lưu
  4. Tải lại danh sách
- **Kết quả mong muốn:**
  1. Cả 2 lần lưu không gây lỗi hệ thống
  2. Dữ liệu cuối cùng phản ánh lần lưu sau (hoặc hệ thống cảnh báo dữ liệu đã bị thay đổi)
- **Ghi chú:** Câu hỏi mới: SRS chưa quy định xử lý xung đột khi 2 người cùng sửa

### TC_NV_SUA_059 - Kiểm tra lưu khi tài khoản đã bị người khác xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn; sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.khoa01
  4. sa.test02@momora.vn xóa TK nv.khoa01
  5. sa.test01 sửa Họ và tên và click Lưu
- **Kết quả mong muốn:**
  1. Hệ thống không cập nhật
  2. Hiển thị thông báo tài khoản không còn tồn tại và tải lại danh sách
- **Ghi chú:** Câu hỏi mới: SRS TK nhân viên chưa có ngoại lệ này (TK khách hàng dùng toast "Tài khoản không còn tồn tại.")

### TC_NV_SUA_060 - Kiểm tra lưu khi tài khoản bị người khác khóa trong lúc đang sửa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.3.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động). sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. sa.test02@momora.vn khóa TK nv.hoatdong01
  5. sa.test01 sửa Họ và tên = "Trần Thị Bị Khóa" và click Lưu
- **Kết quả mong muốn:**
  1. Cập nhật Họ và tên thành công
  2. TK vẫn ở trạng thái "Đã khóa" (thao tác sửa không mở khóa tài khoản)

### TC_NV_SUA_061 - Kiểm tra nhấn F5 khi đang sửa chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "Tên F5"
  5. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại, drawer đóng
  2. Họ và tên vẫn là "Trần Thị Kiểm Thử"

### TC_NV_SUA_062 - Kiểm tra vai trò có quyền Chỉnh sửa sửa được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** TK nv.pq04@momora.vn gán vai trò có quyền Xem và Chỉnh sửa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq04@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01
  4. Sửa Họ và tên = "Sửa Bởi PQ04"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị icon Chỉnh sửa
  2. Cập nhật thành công

### TC_NV_SUA_063 - Kiểm tra vai trò không có quyền Chỉnh sửa không thấy icon Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** TK nv.pq01@momora.vn có quyền Xem nhưng không có quyền Chỉnh sửa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Chỉnh sửa trên các dòng tài khoản

### TC_NV_SUA_064 - Kiểm tra gọi trực tiếp API cập nhật tài khoản nhân viên khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** TK nv.pq01@momora.vn không có quyền Chỉnh sửa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Gửi trực tiếp request API cập nhật TK nv.hoatdong01 (token của nv.pq01)
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403)
  2. Dữ liệu TK không thay đổi
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_SUA_065 - Kiểm tra vai trò IT vận hành mặc định sửa được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #3
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01
  4. Sửa Mã nhân viên = "NV0996"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Cập nhật thành công
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK 1.3 chỉ ghi tác nhân Super Admin

### TC_NV_SUA_066 - Kiểm tra không sửa được Email đăng nhập qua API

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Gửi request API cập nhật TK nv.hoatdong01 với Email = "nv.doiemail@momora.vn"
- **Kết quả mong muốn:**
  1. Hệ thống từ chối hoặc bỏ qua thay đổi Email
  2. Email đăng nhập vẫn là "nv.hoatdong01@momora.vn"
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_SUA_067 - Kiểm tra sửa trường Email bị disable bằng DevTools

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.3.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Dùng DevTools gỡ thuộc tính disabled của ô Email, sửa thành "nv.devtools@momora.vn"
  5. Sửa Họ và tên để enable nút Lưu
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Email đăng nhập không bị thay đổi
  2. Danh sách vẫn hiển thị "nv.hoatdong01@momora.vn"

### TC_NV_SUA_068 - Kiểm tra nhập script (XSS) vào Họ và tên khi sửa

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Hướng dẫn viết TC - Bước 5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng TK nv.hoatdong01@momora.vn
  4. Sửa Họ và tên = "<img src=x onerror=alert(1)>"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert bật lên
  2. Nếu lưu được, Họ và tên hiển thị nguyên văn dạng văn bản ở danh sách và phụ đề drawer
