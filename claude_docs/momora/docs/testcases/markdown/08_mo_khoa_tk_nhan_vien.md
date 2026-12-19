# NV_MOKHOA - Mở khóa tài khoản nhân viên

> Module: **Quản lý tài khoản nhân viên** · Tổng: **26** testcase · File Excel: `../08_mo_khoa_tk_nhan_vien.xlsx` · Sinh từ `_source/08_mo_khoa_tk_nhan_vien.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 1.5; pdr/srs_tai_khoan_nhan_vien.md mục 5; pdr/ma_tran_phan_quyen.md #4; Figma node 414-41746

**Tóm tắt:** Người có quyền Khóa/Mở khóa TK nhân viên click icon Mở khóa trên dòng tài khoản Đã khóa, xác nhận trên popup; tài khoản chuyển sang Hoạt động và đăng nhập lại được với vai trò cũ.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma).
2. Bộ dữ liệu test: Super Admin sa.test01@momora.vn và sa.test02@momora.vn; IT vận hành it.test01@momora.vn; CSKH cskh.test01@momora.vn; TK nhân viên Hoạt động nv.hoatdong01@momora.vn (Họ tên "Trần Thị Kiểm Thử", Mã NV "NV0101", SĐT 0901234561, vai trò CSKH); TK nhân viên Đã khóa nv.khoa01@momora.vn (Họ tên "Lê Văn Khóa", Mã NV "NV0102", SĐT 0901234562, vai trò CSKH).
3. Vai trò được cấu hình được: TC phân quyền viết theo quyền trong ma trận (vai trò có/không có quyền), riêng mapping mặc định IT vận hành/CSKH viết theo ma trận phân quyền v1.
4. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
5. Có toast thông báo sau khi mở khóa thành công (SRS không ghi rõ).
6. Không có mở khóa hàng loạt (chọn hàng loạt chỉ áp dụng TK Hoạt động).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-24

**Thống kê:** Cao 8 · Trung bình 8 · Thấp 10

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_NV_MOKHOA_001 | Giao diện | Kiểm tra icon Mở khóa hiển thị trên dòng tài khoản Đã khóa | Trung bình |
| TC_NV_MOKHOA_002 | Giao diện | Kiểm tra icon Mở khóa không hiển thị trên dòng tài khoản Hoạt động | Trung bình |
| TC_NV_MOKHOA_003 | Giao diện | Kiểm tra click icon Mở khóa mở popup xác nhận | Cao |
| TC_NV_MOKHOA_004 | Giao diện | Kiểm tra tiêu đề popup Mở khóa tài khoản | Thấp |
| TC_NV_MOKHOA_005 | Giao diện | Kiểm tra nội dung xác nhận của popup Mở khóa tài khoản | Trung bình |
| TC_NV_MOKHOA_006 | Giao diện | Kiểm tra nút xác nhận trên popup | Thấp |
| TC_NV_MOKHOA_007 | Giao diện | Kiểm tra nút hủy trên popup | Thấp |
| TC_NV_MOKHOA_008 | Giao diện | Kiểm tra icon X và icon ổ khóa trên popup | Thấp |
| TC_NV_MOKHOA_009 | Chức năng | Kiểm tra mở khóa tài khoản thành công | Cao |
| TC_NV_MOKHOA_010 | Chức năng | Kiểm tra icon thao tác thay đổi sau khi mở khóa | Trung bình |
| TC_NV_MOKHOA_011 | Chức năng | Kiểm tra thông báo sau khi mở khóa thành công | Thấp |
| TC_NV_MOKHOA_012 | Chức năng | Kiểm tra click "Hủy" không mở khóa tài khoản | Cao |
| TC_NV_MOKHOA_013 | Chức năng | Kiểm tra click icon X không mở khóa tài khoản | Trung bình |
| TC_NV_MOKHOA_014 | Chức năng | Kiểm tra checkbox chọn hàng loạt khả dụng sau khi mở khóa | Thấp |
| TC_NV_MOKHOA_015 | Chức năng | Kiểm tra không có thao tác mở khóa hàng loạt | Thấp |
| TC_NV_MOKHOA_016 | Chức năng | Kiểm tra double click nút "Mở khóa tài khoản" | Thấp |
| TC_NV_MOKHOA_017 | Chức năng | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi mở khóa | Trung bình |
| TC_NV_MOKHOA_018 | Luồng nghiệp vụ | Kiểm tra tài khoản sau khi mở khóa đăng nhập được | Cao |
| TC_NV_MOKHOA_019 | Luồng nghiệp vụ | Kiểm tra vai trò và thông tin tài khoản được giữ nguyên sau khi mở khóa | Trung bình |
| TC_NV_MOKHOA_020 | Luồng nghiệp vụ | Kiểm tra khóa rồi mở khóa liên tiếp một tài khoản | Thấp |
| TC_NV_MOKHOA_021 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận mở khóa | Trung bình |
| TC_NV_MOKHOA_022 | Ngoại lệ | Kiểm tra xác nhận mở khóa khi tài khoản đã bị người khác xóa | Thấp |
| TC_NV_MOKHOA_023 | Phân quyền | Kiểm tra vai trò có quyền Khóa/Mở khóa mở khóa được tài khoản | Cao |
| TC_NV_MOKHOA_024 | Phân quyền | Kiểm tra vai trò không có quyền Khóa/Mở khóa không thấy icon Mở khóa | Cao |
| TC_NV_MOKHOA_025 | Phân quyền | Kiểm tra gọi trực tiếp API mở khóa tài khoản khi không có quyền | Cao |
| TC_NV_MOKHOA_026 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định mở khóa được tài khoản nhân viên | Cao |

## Chi tiết

### TC_NV_MOKHOA_001 - Kiểm tra icon Mở khóa hiển thị trên dòng tài khoản Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.khoa01 hiển thị icon Mở khóa

### TC_NV_MOKHOA_002 - Kiểm tra icon Mở khóa không hiển thị trên dòng tài khoản Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.hoatdong01@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK nv.hoatdong01 không hiển thị icon Mở khóa

### TC_NV_MOKHOA_003 - Kiểm tra click icon Mở khóa mở popup xác nhận

- **Nhóm:** Giao diện · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.5.2 bước 1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Mở khóa tài khoản", nền phía sau bị làm mờ

### TC_NV_MOKHOA_004 - Kiểm tra tiêu đề popup Mở khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.5.4 #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Tiêu đề popup hiển thị "Mở khóa tài khoản"

### TC_NV_MOKHOA_005 - Kiểm tra nội dung xác nhận của popup Mở khóa tài khoản

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.4 #2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Popup hiển thị nội dung: "Bạn có chắc chắn muốn mở khóa tài khoản nv.khoa01@momora.vn?"

### TC_NV_MOKHOA_006 - Kiểm tra nút xác nhận trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.5.4 #3; Figma 414-41746
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Mở khóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-24: Figma ghi nhãn nút là "Mở khoá"

### TC_NV_MOKHOA_007 - Kiểm tra nút hủy trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.5.4 #4; Figma 414-41746
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị nút "Hủy"
- **Ghi chú:** Chờ xác nhận Q-24: Figma ghi nhãn nút là "Discard"

### TC_NV_MOKHOA_008 - Kiểm tra icon X và icon ổ khóa trên popup

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 414-41746
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị icon ổ khóa ở đầu popup
  2. Hiển thị icon X ở góc trên bên phải popup
- **Ghi chú:** Theo Figma; SRS không mô tả

### TC_NV_MOKHOA_009 - Kiểm tra mở khóa tài khoản thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.5.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 chuyển trạng thái từ "Đã khóa" sang "Hoạt động" (màu xanh)

### TC_NV_MOKHOA_010 - Kiểm tra icon thao tác thay đổi sau khi mở khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.1, 1.6.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Dòng TK nv.khoa01 hiển thị icon Khóa
  2. Không còn icon Mở khóa và icon Xóa

### TC_NV_MOKHOA_011 - Kiểm tra thông báo sau khi mở khóa thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast thông báo mở khóa thành công ở góc trên bên phải, tự đóng sau 3 giây
- **Ghi chú:** SRS không mô tả toast sau khi mở khóa; giả định có toast thành công theo quy tắc chung

### TC_NV_MOKHOA_012 - Kiểm tra click "Hủy" không mở khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.5.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 vẫn ở trạng thái "Đã khóa"

### TC_NV_MOKHOA_013 - Kiểm tra click icon X không mở khóa tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.2 bước 3
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click icon X trên popup
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK nv.khoa01 vẫn ở trạng thái "Đã khóa"

### TC_NV_MOKHOA_014 - Kiểm tra checkbox chọn hàng loạt khả dụng sau khi mở khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
  5. Tick checkbox tại dòng TK nv.khoa01
- **Kết quả mong muốn:**
  1. Checkbox tick được (tài khoản đã Hoạt động)

### TC_NV_MOKHOA_015 - Kiểm tra không có thao tác mở khóa hàng loạt

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.1.4 Bảng #1, 1.5.1
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tick checkbox tại dòng TK nv.khoa01
- **Kết quả mong muốn:**
  1. Checkbox của TK Đã khóa ở trạng thái disable, không có nút "Mở khóa" trên thanh thao tác nhanh

### TC_NV_MOKHOA_016 - Kiểm tra double click nút "Mở khóa tài khoản"

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Double click nhanh nút "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Chỉ thực hiện mở khóa 1 lần, không hiển thị lỗi
  2. TK ở trạng thái "Hoạt động"

### TC_NV_MOKHOA_017 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật khi mở khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Audit Log
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
  5. Kiểm tra bản ghi TK trong CSDL/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm xác nhận mở khóa
- **Ghi chú:** Kiểm tra qua DB/API

### TC_NV_MOKHOA_018 - Kiểm tra tài khoản sau khi mở khóa đăng nhập được

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.5.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
  5. Mở trình duyệt khác, click "Đăng nhập với Google" và chọn tài khoản nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, chuyển vào Trang chủ

### TC_NV_MOKHOA_019 - Kiểm tra vai trò và thông tin tài khoản được giữ nguyên sau khi mở khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.5.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Click nút "Mở khóa tài khoản" trên popup
  5. Đăng nhập bằng tài khoản Google nv.khoa01@momora.vn ở trình duyệt khác
- **Kết quả mong muốn:**
  1. Họ và tên, Mã NV, SĐT, Vai trò của nv.khoa01 không thay đổi so với trước khi khóa
  2. Menu hiển thị theo quyền của vai trò CSKH

### TC_NV_MOKHOA_020 - Kiểm tra khóa rồi mở khóa liên tiếp một tài khoản

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.4, 1.5
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. nv.khoa02@momora.vn bị khóa khi đang đăng nhập (phiên đã bị hủy)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa02
  4. Click nút "Mở khóa tài khoản" trên popup
  5. Click icon Khóa tại dòng TK nv.khoa02
  6. Click "Khóa tài khoản"
  7. Click icon Mở khóa tại dòng TK nv.khoa02
  8. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Mỗi lần thao tác trạng thái chuyển đúng: Đã khóa → Hoạt động → Đã khóa → Hoạt động
  2. nv.khoa02 đăng nhập được sau lần mở khóa cuối

### TC_NV_MOKHOA_021 - Kiểm tra thông báo khi mất kết nối máy chủ lúc xác nhận mở khóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. Ngắt kết nối mạng
  5. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. TK vẫn ở trạng thái "Đã khóa"

### TC_NV_MOKHOA_022 - Kiểm tra xác nhận mở khóa khi tài khoản đã bị người khác xóa

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 1.5.2
- **Tiền điều kiện:** Người thực hiện: Super Admin (sa.test01@momora.vn) trạng thái Hoạt động. Tồn tại nv.khoa01@momora.vn trạng thái Đã khóa (vai trò CSKH). sa.test02@momora.vn đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01@momora.vn
  4. sa.test02@momora.vn xóa TK nv.khoa01
  5. sa.test01 click "Mở khóa tài khoản" trên popup đang mở
- **Kết quả mong muốn:**
  1. Hệ thống không mở khóa, hiển thị thông báo tài khoản không còn tồn tại
  2. Danh sách được tải lại, không còn TK nv.khoa01
- **Ghi chú:** Câu hỏi mới: SRS TK nhân viên chưa có thông báo cho trường hợp này

### TC_NV_MOKHOA_023 - Kiểm tra vai trò có quyền Khóa/Mở khóa mở khóa được tài khoản

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq05@momora.vn gán vai trò có quyền Xem và Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq05@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01
  4. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK nv.khoa01 chuyển sang "Hoạt động"

### TC_NV_MOKHOA_024 - Kiểm tra vai trò không có quyền Khóa/Mở khóa không thấy icon Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq01@momora.vn có quyền Xem nhưng không có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị icon Mở khóa trên dòng TK Đã khóa

### TC_NV_MOKHOA_025 - Kiểm tra gọi trực tiếp API mở khóa tài khoản khi không có quyền

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK nv.pq01@momora.vn không có quyền Khóa/Mở khóa TK nhân viên
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google nv.pq01@momora.vn
  2. Gửi trực tiếp request API mở khóa TK nv.khoa01 (token của nv.pq01)
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403)
  2. TK vẫn Đã khóa
- **Ghi chú:** Cần tài liệu API để thực hiện

### TC_NV_MOKHOA_026 - Kiểm tra vai trò IT vận hành mặc định mở khóa được tài khoản nhân viên

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #4
- **Tiền điều kiện:** TK it.test01@momora.vn có vai trò mặc định IT vận hành
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản Google it.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Mở khóa tại dòng TK nv.khoa01
  4. Click nút "Mở khóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. TK chuyển sang "Hoạt động"
- **Ghi chú:** Chờ xác nhận Q-01: SRS QLTK 1.5 chỉ ghi tác nhân Super Admin
