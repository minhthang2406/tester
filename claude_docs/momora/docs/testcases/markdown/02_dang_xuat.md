# DX - Đăng xuất

> Module: **Đăng nhập & Trang chủ** · Tổng: **20** testcase · File Excel: `../02_dang_xuat.xlsx` · Sinh từ `_source/02_dang_xuat.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_dang_nhap_v1.2.docx mục 1.2; pdr/srs_dang_nhap_trang_chu.md; docs/ma_tran_phan_quyen.xlsx (chức năng mặc định); docs/figma/dang_nhap/homepage1.png

**Tóm tắt:** Nhân viên đã đăng nhập click icon Đăng xuất trên Sidebar ở bất kỳ màn hình nào; hệ thống kết thúc phiên và chuyển về màn hình Đăng nhập. Đăng xuất là chức năng mặc định cho mọi vai trò.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma). Tài khoản Google ngoài tổ chức dùng @gmail.com.
2. Đăng xuất không có popup xác nhận (SRS chỉ mô tả click là kết thúc phiên).
3. Đăng xuất Web không đăng xuất tài khoản Google trên trình duyệt.
4. Icon Đăng xuất hiển thị ở cả 2 trạng thái Sidebar mở rộng / thu gọn.
5. Đăng xuất khi đang sửa vai trò có thay đổi chưa lưu được coi là rời màn hình (hiện popup xác nhận thoát).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-11 (bố cục Sidebar trên Figma)

**Thống kê:** Cao 5 · Trung bình 11 · Thấp 4

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_DX_001 | Giao diện | Kiểm tra hiển thị icon Đăng xuất trên Sidebar khi Sidebar mở rộng | Trung bình |
| TC_DX_002 | Giao diện | Kiểm tra hiển thị icon Đăng xuất khi Sidebar thu gọn | Thấp |
| TC_DX_003 | Chức năng | Kiểm tra khả năng đăng xuất tại màn hình Trang chủ | Cao |
| TC_DX_004 | Chức năng | Kiểm tra khả năng đăng xuất tại màn hình Danh sách nhân viên | Trung bình |
| TC_DX_005 | Chức năng | Kiểm tra khả năng đăng xuất tại màn hình Chi tiết tài khoản khách hàng | Trung bình |
| TC_DX_006 | Chức năng | Kiểm tra khả năng đăng xuất khi đang mở drawer Thêm tài khoản nhân viên | Trung bình |
| TC_DX_007 | Chức năng | Kiểm tra đăng xuất khi đang chỉnh sửa vai trò có thay đổi chưa lưu | Thấp |
| TC_DX_008 | Chức năng | Kiểm tra đăng xuất không hiển thị popup xác nhận | Trung bình |
| TC_DX_009 | Chức năng | Kiểm tra khả năng đăng nhập lại sau khi đăng xuất | Cao |
| TC_DX_010 | Chức năng | Kiểm tra khả năng đăng nhập bằng tài khoản khác sau khi đăng xuất | Trung bình |
| TC_DX_011 | Chức năng | Kiểm tra double click icon Đăng xuất | Thấp |
| TC_DX_012 | Ngoại lệ | Kiểm tra đăng xuất khi mất kết nối mạng | Thấp |
| TC_DX_013 | Phân quyền | Kiểm tra khả năng đăng xuất với CSKH | Trung bình |
| TC_DX_014 | Phân quyền | Kiểm tra khả năng đăng xuất với IT vận hành | Trung bình |
| TC_DX_015 | Phân quyền | Kiểm tra khả năng đăng xuất với vai trò nhân viên tùy chỉnh | Trung bình |
| TC_DX_016 | Phân quyền | Kiểm tra khả năng đăng xuất với tài khoản tự tạo chưa có vai trò | Cao |
| TC_DX_017 | Bảo mật | Kiểm tra click nút Back trình duyệt sau khi đăng xuất | Cao |
| TC_DX_018 | Bảo mật | Kiểm tra truy cập trực tiếp URL nội bộ sau khi đăng xuất | Cao |
| TC_DX_019 | Bảo mật | Kiểm tra tải lại trang (F5) sau khi đăng xuất | Trung bình |
| TC_DX_020 | Bảo mật | Kiểm tra đăng xuất ở một tab thì tab còn lại không thao tác được | Trung bình |

## Chi tiết

### TC_DX_001 - Kiểm tra hiển thị icon Đăng xuất trên Sidebar khi Sidebar mở rộng

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.3 (Footer - Icon Đăng xuất); Figma Homepage
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Tại Trang chủ, quan sát khu vực cuối Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất hiển thị ở cuối Sidebar, cạnh avatar, họ tên và email của người dùng

### TC_DX_002 - Kiểm tra hiển thị icon Đăng xuất khi Sidebar thu gọn

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Sidebar 2 trạng thái
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Quan sát khu vực cuối Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất vẫn hiển thị và click được khi Sidebar thu gọn
- **Ghi chú:** Giả định: icon Đăng xuất luôn hiển thị ở cả 2 trạng thái Sidebar.

### TC_DX_003 - Kiểm tra khả năng đăng xuất tại màn hình Trang chủ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống kết thúc phiên đăng nhập
  2. Chuyển về màn hình Đăng nhập

### TC_DX_004 - Kiểm tra khả năng đăng xuất tại màn hình Danh sách nhân viên

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.2 bước 1 (màn hình bất kỳ)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập

### TC_DX_005 - Kiểm tra khả năng đăng xuất tại màn hình Chi tiết tài khoản khách hàng

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.2 bước 1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn. Tồn tại ít nhất 1 tài khoản khách hàng (chính)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn.
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên của 1 tài khoản chính
  4. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập

### TC_DX_006 - Kiểm tra khả năng đăng xuất khi đang mở drawer Thêm tài khoản nhân viên

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên
  3. Click nút "Thêm tài khoản"
  4. Nhập Họ và tên "Nguyễn Văn Kiểm Thử"
  5. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập
  2. Tài khoản "Nguyễn Văn Kiểm Thử" không được tạo
- **Ghi chú:** Giả định: drawer che Sidebar thì đóng drawer trước rồi đăng xuất; ghi nhận hành vi thực tế.

### TC_DX_007 - Kiểm tra đăng xuất khi đang chỉnh sửa vai trò có thay đổi chưa lưu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Vai trò 4.1 (Ngoại lệ rời màn hình)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click menu Quản lý vai trò
  3. Mở Chi tiết 1 vai trò tùy chỉnh, click "Chỉnh sửa"
  4. Sửa Mô tả vai trò
  5. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị popup "Dữ liệu chưa được lưu. Bạn có chắc chắn muốn thoát không?"
  2. Xác nhận thoát thì đăng xuất về màn hình Đăng nhập, thay đổi không được lưu
- **Ghi chú:** Giả định: đăng xuất được coi là rời màn hình.

### TC_DX_008 - Kiểm tra đăng xuất không hiển thị popup xác nhận

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.2 bước 2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị popup xác nhận đăng xuất
  2. Chuyển thẳng về màn hình Đăng nhập

### TC_DX_009 - Kiểm tra khả năng đăng nhập lại sau khi đăng xuất

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.2.1 điều kiện đầu ra
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click icon "Đăng xuất" trên Sidebar
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, chuyển vào Trang chủ

### TC_DX_010 - Kiểm tra khả năng đăng nhập bằng tài khoản khác sau khi đăng xuất

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn. Có thêm tài khoản CSKH nv.cskh01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn.
  2. Click icon "Đăng xuất" trên Sidebar
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn "Sử dụng tài khoản khác" và chọn nv.cskh01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công bằng nv.cskh01@momora.vn
  2. Lời chào Trang chủ hiển thị họ tên của nv.cskh01@momora.vn
  3. Sidebar hiển thị menu theo vai trò CSKH
- **Ghi chú:** Giả định: đăng xuất Web không đăng xuất tài khoản Google trên trình duyệt.

### TC_DX_011 - Kiểm tra double click icon Đăng xuất

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Checklist hướng dẫn mục 3
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Tại Trang chủ, double click nhanh icon "Đăng xuất"
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập
  2. Không hiển thị lỗi

### TC_DX_012 - Kiểm tra đăng xuất khi mất kết nối mạng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Thông báo hệ thống
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Ngắt mạng (DevTools > Network > Offline)
  3. Click icon "Đăng xuất" trên Sidebar
  4. Bật lại mạng, truy cập URL Trang chủ
- **Kết quả mong muốn:**
  1. Sau khi có mạng lại, truy cập URL nội bộ vẫn yêu cầu đăng nhập (phiên đã kết thúc) hoặc hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." và phiên còn nguyên
  2. Không có trạng thái nửa vời: giao diện không ở màn Đăng nhập trong khi phiên vẫn còn hiệu lực
- **Ghi chú:** SRS chưa mô tả; ghi nhận hành vi thực tế và báo BA.

### TC_DX_013 - Kiểm tra khả năng đăng xuất với CSKH

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận - Chức năng mặc định #5 (Đăng xuất)
- **Tiền điều kiện:** Đã đăng nhập bằng nv.cskh01@momora.vn (CSKH)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.cskh01@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất hiển thị trên Sidebar
  2. Click icon thì chuyển về màn hình Đăng nhập

### TC_DX_014 - Kiểm tra khả năng đăng xuất với IT vận hành

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận - Chức năng mặc định #5 (Đăng xuất)
- **Tiền điều kiện:** Đã đăng nhập bằng nv.itvh01@momora.vn (IT vận hành)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.itvh01@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất hiển thị trên Sidebar
  2. Click icon thì chuyển về màn hình Đăng nhập

### TC_DX_015 - Kiểm tra khả năng đăng xuất với vai trò nhân viên tùy chỉnh

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận - Chức năng mặc định #5 (Đăng xuất)
- **Tiền điều kiện:** Đã đăng nhập bằng nv.vaitro01@momora.vn (vai trò nhân viên tùy chỉnh)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.vaitro01@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất hiển thị trên Sidebar
  2. Click icon thì chuyển về màn hình Đăng nhập

### TC_DX_016 - Kiểm tra khả năng đăng xuất với tài khoản tự tạo chưa có vai trò

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #5 (Đăng xuất)
- **Tiền điều kiện:** Đã đăng nhập bằng nv.moi03@momora.vn (tài khoản tự tạo chưa có vai trò)
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.moi03@momora.vn
  2. Tại Trang chủ, click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất hiển thị trên Sidebar
  2. Click icon thì chuyển về màn hình Đăng nhập

### TC_DX_017 - Kiểm tra click nút Back trình duyệt sau khi đăng xuất

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.2.1 (kết thúc phiên)
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng
  3. Click icon "Đăng xuất" trên Sidebar
  4. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Không hiển thị lại dữ liệu Danh sách khách hàng
  2. Hệ thống giữ/chuyển về màn hình Đăng nhập

### TC_DX_018 - Kiểm tra truy cập trực tiếp URL nội bộ sau khi đăng xuất

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.2.1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Copy URL màn hình Danh sách nhân viên
  3. Click icon "Đăng xuất" trên Sidebar
  4. Dán URL vừa copy vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu nhân viên

### TC_DX_019 - Kiểm tra tải lại trang (F5) sau khi đăng xuất

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Click icon "Đăng xuất" trên Sidebar
  3. Nhấn F5
- **Kết quả mong muốn:**
  1. Vẫn ở màn hình Đăng nhập, không tự đăng nhập lại

### TC_DX_020 - Kiểm tra đăng xuất ở một tab thì tab còn lại không thao tác được

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.2.1
- **Tiền điều kiện:** Đã đăng nhập Web quản trị bằng tài khoản Super Admin nv.superadmin01@momora.vn, mở 2 tab: tab A Trang chủ, tab B Danh sách nhân viên
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click nút "Đăng nhập với Google" và chọn tài khoản Google nv.superadmin01@momora.vn
  2. Tại tab A, click icon "Đăng xuất" trên Sidebar
  3. Chuyển sang tab B, click menu Quản lý vai trò
- **Kết quả mong muốn:**
  1. Tab B chuyển về màn hình Đăng nhập
  2. Không hiển thị Danh sách vai trò
