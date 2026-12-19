# NV_KHOA - Khóa tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **37** testcase · File Excel: `../07_khoa_tk_nhan_vien.xlsx` · Sinh từ `_source/07_khoa_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.4; pdr/srs_tai_khoan_nhan_vien.md mục 4; pdr/ma_tran_phan_quyen.md #4; Figma node 414-41746

**Tóm tắt:** Người có quyền Khóa/Mở khóa TK nhân viên khóa 1 tài khoản Hoạt động (icon Khóa) hoặc nhiều tài khoản (chọn hàng loạt) qua popup xác nhận; tài khoản chuyển sang Đã khóa, không đăng nhập được và phiên đang mở bị hủy ở thao tác kế tiếp.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Có toast thông báo sau khi khóa thành công (SRS không ghi rõ).
6. Ràng buộc không khóa chính mình và không khóa Super Admin hoạt động cuối cùng lấy từ ma trận phân quyền.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-03; Q-13

**Thống kê:** Cao 13 · Trung bình 14 · Thấp 10

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_KHOA_001 | Giao diện | Kiểm tra icon Khóa hiển thị trên dòng tài khoản Hoạt động | Trung bình |
| TC_NV_KHOA_002 | Giao diện | Kiểm tra icon Khóa không hiển thị trên dòng tài khoản Đã khóa | Trung bình |
| TC_NV_KHOA_003 | Giao diện | Kiểm tra click icon Khóa mở popup xác nhận | Cao |
| TC_NV_KHOA_004 | Giao diện | Kiểm tra tiêu đề popup Khóa tài khoản | Thấp |
| TC_NV_KHOA_005 | Giao diện | Kiểm tra nội dung xác nhận khi khóa 1 tài khoản | Trung bình |
| TC_NV_KHOA_006 | Giao diện | Kiểm tra hiển thị nút "Khóa tài khoản" trên popup | Thấp |
| TC_NV_KHOA_007 | Giao diện | Kiểm tra hiển thị nút "Hủy" trên popup | Thấp |
| TC_NV_KHOA_008 | Giao diện | Kiểm tra hiển thị icon X đóng popup | Thấp |
| TC_NV_KHOA_009 | Giao diện | Kiểm tra nội dung xác nhận khi khóa nhiều tài khoản | Trung bình |
| TC_NV_KHOA_010 | Chức năng | Kiểm tra khóa 1 tài khoản thành công | Cao |
| TC_NV_KHOA_011 | Chức năng | Kiểm tra icon thao tác thay đổi sau khi khóa | Trung bình |
| TC_NV_KHOA_012 | Chức năng | Kiểm tra thông báo sau khi khóa thành công | Thấp |
| TC_NV_KHOA_013 | Chức năng | Kiểm tra click "Hủy" trên popup không khóa tài khoản | Cao |
| TC_NV_KHOA_014 | Chức năng | Kiểm tra click icon X trên popup không khóa tài khoản | Trung bình |
| TC_NV_KHOA_015 | Chức năng | Kiểm tra khóa hàng loạt nhiều tài khoản thành công | Cao |
| TC_NV_KHOA_016 | Chức năng | Kiểm tra số lượng trong popup đúng với số tài khoản đã chọn | Trung bình |
| TC_NV_KHOA_017 | Chức năng | Kiểm tra nội dung popup khi chọn hàng loạt nhưng chỉ chọn 1 tài khoản | Thấp |
| TC_NV_KHOA_018 | Chức năng | Kiểm tra hủy khóa hàng loạt | Trung bình |
| TC_NV_KHOA_019 | Chức năng | Kiểm tra trạng thái checkbox sau khi khóa hàng loạt | Thấp |
| TC_NV_KHOA_020 | Chức năng | Kiểm tra double click nút "Khóa tài khoản" | Thấp |
| TC_NV_KHOA_021 | Chức năng | Kiểm tra lọc trạng thái Đã khóa hiển thị tài khoản vừa khóa | Thấp |
| TC_NV_KHOA_022 | Chức năng | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi khóa | Trung bình |
| TC_NV_KHOA_023 | Luồng nghiệp vụ | Kiểm tra tài khoản bị khóa không đăng nhập được | Cao |
| TC_NV_KHOA_024 | Luồng nghiệp vụ | Kiểm tra phiên đăng nhập của tài khoản bị khóa bị hủy ở thao tác kế tiếp | Cao |
| TC_NV_KHOA_025 | Luồng nghiệp vụ | Kiểm tra phiên đăng nhập của tài khoản bị khóa khi tải lại trang | Cao |
| TC_NV_KHOA_026 | Luồng nghiệp vụ | Kiểm tra thao tác lưu của tài khoản vừa bị khóa bị từ chối | Trung bình |
| TC_NV_KHOA_027 | Luồng nghiệp vụ | Kiểm tra tài khoản Đã khóa vẫn được tính là đang gán vai trò | Trung bình |
| TC_NV_KHOA_028 | Luồng nghiệp vụ | Kiểm tra không cho phép tự khóa tài khoản của chính mình | Cao |
| TC_NV_KHOA_029 | Luồng nghiệp vụ | Kiểm tra checkbox chọn hàng loạt của chính mình | Trung bình |
| TC_NV_KHOA_030 | Luồng nghiệp vụ | Kiểm tra không cho phép khóa Super Admin hoạt động cuối cùng | Cao |
| TC_NV_KHOA_031 | Luồng nghiệp vụ | Kiểm tra khóa một Super Admin khi vẫn còn Super Admin khác hoạt động | Trung bình |
| TC_NV_KHOA_032 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận khóa | Trung bình |
| TC_NV_KHOA_033 | Ngoại lệ | Kiểm tra xác nhận khóa khi tài khoản đã bị người khác khóa trước | Thấp |
| TC_NV_KHOA_034 | Phân quyền | Kiểm tra vai trò có quyền Khóa/Mở khóa khóa được tài khoản | Cao |
| TC_NV_KHOA_035 | Phân quyền | Kiểm tra vai trò không có quyền Khóa/Mở khóa không thấy icon Khóa | Cao |
| TC_NV_KHOA_036 | Phân quyền | Kiểm tra gọi trực tiếp API khóa tài khoản khi không có quyền | Cao |
| TC_NV_KHOA_037 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định khóa được tài khoản nhân viên | Cao |

## Chi tiết

### TC_NV_KHOA_001 - Kiểm tra icon Khóa hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.hoatdong01 hiển thị icon Khóa (ổ khóa)

### TC_NV_KHOA_002 - Kiểm tra icon Khóa không hiển thị trên dòng tài khoản Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.khoa01 không hiển thị icon Khóa (hiển thị icon Mở khóa)

### TC_NV_KHOA_003 - Kiểm tra click icon Khóa mở popup xác nhận

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2 bước 1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Khóa tài khoản" ở giữa màn hình, nền phía sau bị làm mờ

### TC_NV_KHOA_004 - Kiểm tra tiêu đề popup Khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Khóa tài khoản"

### TC_NV_KHOA_005 - Kiểm tra nội dung xác nhận khi khóa 1 tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Popup hiển thị nội dung: "Bạn có chắc chắn muốn khóa tài khoản nv.hoatdong01@momora.vn? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."

### TC_NV_KHOA_006 - Kiểm tra hiển thị nút "Khóa tài khoản" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4.4 #3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Khóa tài khoản"

### TC_NV_KHOA_007 - Kiểm tra hiển thị nút "Hủy" trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4.4 #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy"

### TC_NV_KHOA_008 - Kiểm tra hiển thị icon X đóng popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma frame popup khóa/mở khóa (414-41746)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị icon X ở góc trên bên phải popup
- **Ghi chú:** SRS không mô tả icon X trên popup Khóa; theo Figma

### TC_NV_KHOA_009 - Kiểm tra nội dung xác nhận khi khóa nhiều tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 3 TK nhân viên Hoạt động: nv.bulk01, nv.bulk02, nv.bulk03 (@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 3 dòng nv.bulk01, nv.bulk02, nv.bulk03
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
- **Kết quả mong muốn:**
  1. Popup "Khóa tài khoản" hiển thị nội dung: "Bạn có chắc chắn muốn khóa 3 tài khoản? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống."

### TC_NV_KHOA_010 - Kiểm tra khóa 1 tài khoản thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.1 Điều kiện đầu ra; SRS QLTK 1.4.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.hoatdong01 chuyển trạng thái từ "Hoạt động" sang "Đã khóa" (màu đỏ)

### TC_NV_KHOA_011 - Kiểm tra icon thao tác thay đổi sau khi khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.1, 1.6.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Dòng TK nv.hoatdong01 không còn icon Khóa
  2. Hiển thị icon Mở khóa và icon Xóa

### TC_NV_KHOA_012 - Kiểm tra thông báo sau khi khóa thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo khóa thành công ở góc trên bên phải, tự đóng sau 3 giây
- **Ghi chú:** SRS không mô tả toast sau khi khóa; giả định có toast thành công theo quy tắc chung

### TC_NV_KHOA_013 - Kiểm tra click "Hủy" trên popup không khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.hoatdong01 vẫn ở trạng thái "Hoạt động"

### TC_NV_KHOA_014 - Kiểm tra click icon X trên popup không khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click icon X trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.hoatdong01 vẫn ở trạng thái "Hoạt động"

### TC_NV_KHOA_015 - Kiểm tra khóa hàng loạt nhiều tài khoản thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.1 Điều kiện đầu vào
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 3 TK nhân viên Hoạt động: nv.bulk01, nv.bulk02, nv.bulk03 (@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 3 dòng nv.bulk01, nv.bulk02, nv.bulk03
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. Cả 3 TK nv.bulk01, nv.bulk02, nv.bulk03 chuyển sang "Đã khóa"
  3. Các TK khác không bị ảnh hưởng

### TC_NV_KHOA_016 - Kiểm tra số lượng trong popup đúng với số tài khoản đã chọn

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 2 TK Hoạt động nv.bulk04, nv.bulk05
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 2 dòng nv.bulk04, nv.bulk05
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
- **Kết quả mong muốn:**
  1. Nội dung popup hiển thị "Bạn có chắc chắn muốn khóa 2 tài khoản? ..."

### TC_NV_KHOA_017 - Kiểm tra nội dung popup khi chọn hàng loạt nhưng chỉ chọn 1 tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 1 TK Hoạt động nv.bulk06
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại dòng nv.bulk06
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
- **Kết quả mong muốn:**
  1. Popup hiển thị nội dung dạng 1 tài khoản (kèm email nv.bulk06@momora.vn) hoặc dạng "khóa 1 tài khoản"
- **Ghi chú:** Câu hỏi mới: SRS chưa rõ chọn hàng loạt 1 tài khoản dùng câu nào

### TC_NV_KHOA_018 - Kiểm tra hủy khóa hàng loạt

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 3 TK nhân viên Hoạt động: nv.bulk01, nv.bulk02, nv.bulk03 (@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 3 dòng nv.bulk01, nv.bulk02, nv.bulk03
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
  5. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. Cả 3 TK vẫn "Hoạt động"
  3. Các checkbox vẫn đang được chọn
- **Ghi chú:** Giả định giữ nguyên lựa chọn sau khi Hủy

### TC_NV_KHOA_019 - Kiểm tra trạng thái checkbox sau khi khóa hàng loạt

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại 3 TK nhân viên Hoạt động: nv.bulk01, nv.bulk02, nv.bulk03 (@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại 3 dòng nv.bulk01, nv.bulk02, nv.bulk03
  4. Click nút "Khóa tài khoản" trên thanh thao tác nhanh
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Các checkbox được bỏ chọn, thanh thao tác nhanh ẩn
  2. Checkbox của 3 TK vừa khóa chuyển sang disable

### TC_NV_KHOA_020 - Kiểm tra double click nút "Khóa tài khoản"

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Double click nhanh nút "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Chỉ thực hiện khóa 1 lần, không hiển thị lỗi
  2. TK ở trạng thái "Đã khóa"

### TC_NV_KHOA_021 - Kiểm tra lọc trạng thái Đã khóa hiển thị tài khoản vừa khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Chọn Trạng thái = "Đã khóa"
  6. Click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách có TK nv.hoatdong01

### TC_NV_KHOA_022 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Audit Log
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Kiểm tra bản ghi TK trong CSDL/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm xác nhận khóa
- **Ghi chú:** Kiểm tra qua DB/API

### TC_NV_KHOA_023 - Kiểm tra tài khoản bị khóa không đăng nhập được

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.1 Điều kiện đầu ra; SRS ĐN 1.1.4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. nv.hoatdong01 đang đăng xuất
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Mở trình duyệt khác, truy cập Web quản trị Momora
  6. Click "Đăng nhập với Google" và chọn tài khoản nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Không chuyển màn hình
  2. Hiển thị lỗi inline dưới nút đăng nhập: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."

### TC_NV_KHOA_024 - Kiểm tra phiên đăng nhập của tài khoản bị khóa bị hủy ở thao tác kế tiếp

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. nv.hoatdong01 đang đăng nhập Web ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Tại trình duyệt của nv.hoatdong01, click một menu bất kỳ trên Sidebar
- **Kết quả mong muốn:**
  1. nv.hoatdong01 bị chuyển về màn hình Đăng nhập
  2. Không thực hiện được thao tác vừa click

### TC_NV_KHOA_025 - Kiểm tra phiên đăng nhập của tài khoản bị khóa khi tải lại trang

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. nv.hoatdong01 đang đăng nhập Web ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Tại trình duyệt của nv.hoatdong01, nhấn F5
- **Kết quả mong muốn:**
  1. nv.hoatdong01 bị chuyển về màn hình Đăng nhập

### TC_NV_KHOA_026 - Kiểm tra thao tác lưu của tài khoản vừa bị khóa bị từ chối

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.2 bước 2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. nv.hoatdong01 đang mở drawer có dữ liệu chưa lưu ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Tại trình duyệt của nv.hoatdong01, click "Lưu" trên drawer đang mở
- **Kết quả mong muốn:**
  1. Dữ liệu không được lưu
  2. nv.hoatdong01 bị chuyển về màn hình Đăng nhập

### TC_NV_KHOA_027 - Kiểm tra tài khoản Đã khóa vẫn được tính là đang gán vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 5.1 (kể cả tài khoản Đã khóa)
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. Vai trò CSKH chỉ được gán cho nv.hoatdong01
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
  5. Click menu Quản lý vai trò
  6. Xóa vai trò được gán cho nv.hoatdong01
- **Kết quả mong muốn:**
  1. Hệ thống không cho xóa vai trò, hiển thị toast "Không thể xóa vai trò [Tên vai trò] vì đang được gán cho [N] tài khoản. ..."
- **Ghi chú:** Nên dùng vai trò test riêng thay cho CSKH khi thực hiện

### TC_NV_KHOA_028 - Kiểm tra không cho phép tự khóa tài khoản của chính mình

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm dòng TK của chính mình (sa.test01@momora.vn)
- **Kết quả mong muốn:**
  1. Icon Khóa không hiển thị (hoặc bị disable) trên dòng TK của chính mình
  2. Nếu click được, hệ thống chặn thao tác và hiển thị thông báo lỗi; TK vẫn Hoạt động
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_KHOA_029 - Kiểm tra checkbox chọn hàng loạt của chính mình

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại dòng TK của chính mình (sa.test01@momora.vn)
- **Kết quả mong muốn:**
  1. Không cho chọn TK của chính mình, hoặc khi xác nhận khóa hàng loạt thì TK của chính mình không bị khóa và có thông báo
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_KHOA_030 - Kiểm tra không cho phép khóa Super Admin hoạt động cuối cùng

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** Hệ thống chỉ còn 1 Super Admin Hoạt động là sa.test01@momora.vn; it.test01@momora.vn có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK sa.test01@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hệ thống chặn thao tác, hiển thị thông báo lỗi
  2. sa.test01@momora.vn vẫn ở trạng thái Hoạt động
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_KHOA_031 - Kiểm tra khóa một Super Admin khi vẫn còn Super Admin khác hoạt động

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Có 2 Super Admin Hoạt động: sa.test01@momora.vn và sa.test02@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK sa.test02@momora.vn
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. sa.test02@momora.vn chuyển sang "Đã khóa"
- **Ghi chú:** Chờ xác nhận Q-03: ràng buộc có trong ma trận phân quyền, SRS chưa mô tả cách chặn và câu thông báo

### TC_NV_KHOA_032 - Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận khóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. Ngắt kết nối mạng
  5. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. TK vẫn ở trạng thái "Hoạt động"

### TC_NV_KHOA_033 - Kiểm tra xác nhận khóa khi tài khoản đã bị người khác khóa trước

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động. sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01@momora.vn
  4. sa.test02@momora.vn khóa TK nv.hoatdong01
  5. sa.test01 click "Khóa tài khoản" trên popup đang mở
- **Kết quả mong muốn:**
  1. Hệ thống không lỗi
  2. TK ở trạng thái "Đã khóa"; danh sách được tải lại hiển thị trạng thái mới
- **Ghi chú:** Câu hỏi mới: SRS chưa mô tả thông báo khi trạng thái đã bị thay đổi bởi người khác

### TC_NV_KHOA_034 - Kiểm tra vai trò có quyền Khóa/Mở khóa khóa được tài khoản

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq05@momora.vn gán vai trò có quyền Xem và Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq05@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK nv.hoatdong01 chuyển sang "Đã khóa"

### TC_NV_KHOA_035 - Kiểm tra vai trò không có quyền Khóa/Mở khóa không thấy icon Khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq01@momora.vn có quyền Xem nhưng không có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox 1 TK Hoạt động (nếu có)
- **Kết quả mong muốn:**
  1. Không hiển thị icon Khóa trên dòng TK Hoạt động
  2. Thanh thao tác nhanh không có nút "Khóa tài khoản"

### TC_NV_KHOA_036 - Kiểm tra gọi trực tiếp API khóa tài khoản khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq01@momora.vn không có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Gửi trực tiếp request API khóa TK nv.hoatdong01 (token của nv.pq01)
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403)
  2. TK vẫn Hoạt động
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_KHOA_037 - Kiểm tra vai trò IT vận hành mặc định khóa được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng TK nv.hoatdong01
  4. Click nút "Khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK chuyển sang "Đã khóa"
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK 1.4 chỉ ghi tác nhân Super Admin
