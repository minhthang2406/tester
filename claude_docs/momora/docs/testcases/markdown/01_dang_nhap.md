# DN - Đăng nhập

> Module: **Đăng nhập & Trang chủ** · Tổng: **60** testcase · File Excel: `../01_dang_nhap.xlsx` · Sinh từ `_source/01_dang_nhap.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_dang_nhap_v1.2.docx mục 1.1; pdr/srs_dang_nhap_trang_chu.md; pdr/srs_chung.md; Figma node 367-550; docs/figma/dang_nhap/man-dang-nhap.png

**Tóm tắt:** Nhân viên đăng nhập Web quản trị chỉ bằng SSO Google. Hệ thống kiểm tra lần lượt: tài khoản Google có thuộc tổ chức Momora, email đã có tài khoản và trạng thái tài khoản; email đúng tổ chức chưa có tài khoản được tự tạo tài khoản chưa có vai trò.

**Giả định:**

1. Domain email tổ chức Momora là @momora.vn (theo dữ liệu mẫu trên Figma). Tài khoản Google ngoài tổ chức dùng @gmail.com.
2. Tài khoản test được chuẩn bị sẵn: Super Admin, CSKH, IT vận hành, vai trò tùy chỉnh, tài khoản Đã khóa, tài khoản đã xóa, các email đúng tổ chức chưa có tài khoản (nv.moi01..08@momora.vn).
3. Phiên đăng nhập còn hiệu lực thì truy cập lại URL sẽ vào thẳng Trang chủ.
4. Đóng cửa sổ chọn tài khoản Google hoặc từ chối cấp quyền không hiển thị thông báo lỗi.
5. Thông báo lỗi đăng nhập là inline, không tự đóng như toast.
6. Hệ thống không giới hạn số phiên đăng nhập đồng thời của một tài khoản.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-12 (tài khoản tự tạo chưa có vai trò); Q-16 (email NV có bắt buộc domain Momora); Q-22 (Quên mật khẩu trên Web); Q-24 (Figma thiếu frame lỗi đăng nhập, Trang chủ chưa phân quyền)

**Thống kê:** Cao 19 · Trung bình 22 · Thấp 19

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_DN_001 | Điều hướng | Kiểm tra khả năng hiển thị màn hình Đăng nhập khi truy cập đường dẫn Web quản trị Momora | Cao |
| TC_DN_002 | Điều hướng | Kiểm tra khả năng mở cửa sổ chọn tài khoản Google khi click nút "Đăng nhập với Google" | Cao |
| TC_DN_003 | Điều hướng | Kiểm tra khả năng tự vào Trang chủ khi truy cập lại đường dẫn Web quản trị lúc phiên đăng nhập còn hiệu lực | Trung bình |
| TC_DN_004 | Giao diện | Kiểm tra hiển thị ảnh minh họa ở nửa trái màn hình Đăng nhập | Thấp |
| TC_DN_005 | Giao diện | Kiểm tra hiển thị khẩu hiệu giới thiệu trên ảnh minh họa | Thấp |
| TC_DN_006 | Giao diện | Kiểm tra ảnh minh họa và khẩu hiệu chỉ để hiển thị | Thấp |
| TC_DN_007 | Giao diện | Kiểm tra hiển thị logo Momora | Thấp |
| TC_DN_008 | Giao diện | Kiểm tra hiển thị tiêu đề "Momora" cạnh logo | Thấp |
| TC_DN_009 | Giao diện | Kiểm tra hiển thị text chào mừng | Thấp |
| TC_DN_010 | Giao diện | Kiểm tra hiển thị nút "Đăng nhập với Google" | Trung bình |
| TC_DN_011 | Giao diện | Kiểm tra trạng thái hover của nút "Đăng nhập với Google" | Thấp |
| TC_DN_012 | Giao diện | Kiểm tra màn hình Đăng nhập không có ô nhập tên đăng nhập và mật khẩu | Trung bình |
| TC_DN_013 | Giao diện | Kiểm tra không hiển thị thông báo lỗi khi mới mở màn hình Đăng nhập | Thấp |
| TC_DN_014 | Chức năng | Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò Super Admin | Cao |
| TC_DN_015 | Chức năng | Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò CSKH | Cao |
| TC_DN_016 | Chức năng | Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò IT vận hành | Cao |
| TC_DN_017 | Chức năng | Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò vai trò nhân viên tùy chỉnh do Super Admin tạo (vd "Kế toán test") | Trung bình |
| TC_DN_018 | Chức năng | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google cá nhân không thuộc tổ chức Momora | Cao |
| TC_DN_019 | Chức năng | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google Workspace thuộc tổ chức khác Momora | Trung bình |
| TC_DN_020 | Chức năng | Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị khóa | Cao |
| TC_DN_021 | Chức năng | Kiểm tra thông báo khi đăng nhập bằng email của tài khoản nhân viên đã bị xóa | Cao |
| TC_DN_022 | Chức năng | Kiểm tra hệ thống không tự tạo lại tài khoản cho email đã bị xóa | Cao |
| TC_DN_023 | Chức năng | Kiểm tra khả năng tự tạo tài khoản và chuyển vào Trang chủ khi đăng nhập lần đầu bằng email đúng tổ chức chưa có tài khoản | Cao |
| TC_DN_024 | Chức năng | Kiểm tra Họ và tên của tài khoản tự tạo được lấy từ tài khoản Google | Trung bình |
| TC_DN_025 | Chức năng | Kiểm tra Email của tài khoản tự tạo được lấy từ tài khoản Google | Trung bình |
| TC_DN_026 | Chức năng | Kiểm tra trạng thái của tài khoản tự tạo là Hoạt động | Trung bình |
| TC_DN_027 | Chức năng | Kiểm tra tài khoản tự tạo chưa được gán vai trò | Trung bình |
| TC_DN_028 | Chức năng | Kiểm tra Trang chủ không có menu chức năng với tài khoản tự tạo chưa có vai trò | Cao |
| TC_DN_029 | Chức năng | Kiểm tra thông báo chưa được phân quyền trên Trang chủ với tài khoản chưa có vai trò | Cao |
| TC_DN_030 | Chức năng | Kiểm tra đăng nhập lần thứ hai bằng tài khoản tự tạo không sinh thêm tài khoản trùng | Trung bình |
| TC_DN_031 | Chức năng | Kiểm tra đăng nhập không phân biệt chữ hoa, chữ thường của email | Trung bình |
| TC_DN_032 | Chức năng | Kiểm tra thứ tự kiểm tra: kiểm tra tổ chức Momora trước khi kiểm tra tài khoản trên Web | Trung bình |
| TC_DN_033 | Chức năng | Kiểm tra hiển thị thông báo lỗi ở đúng vị trí inline dưới nút Đăng nhập | Trung bình |
| TC_DN_034 | Chức năng | Kiểm tra khả năng đăng nhập lại thành công sau khi đã nhận thông báo lỗi | Trung bình |
| TC_DN_035 | Chức năng | Kiểm tra khi người dùng đóng cửa sổ chọn tài khoản Google mà không chọn tài khoản | Trung bình |
| TC_DN_036 | Chức năng | Kiểm tra khi người dùng từ chối cấp quyền (consent) trên màn hình Google | Thấp |
| TC_DN_037 | Chức năng | Kiểm tra phiên đăng nhập được giữ khi tải lại trang (F5) | Trung bình |
| TC_DN_038 | Chức năng | Kiểm tra click nút Back trình duyệt ngay sau khi đăng nhập thành công | Trung bình |
| TC_DN_039 | Chức năng | Kiểm tra double click nút "Đăng nhập với Google" | Thấp |
| TC_DN_040 | Chức năng | Kiểm tra đăng nhập cùng một tài khoản trên 2 trình duyệt cùng lúc | Thấp |
| TC_DN_041 | Luồng nghiệp vụ | Kiểm tra tài khoản tự tạo có menu theo vai trò sau khi được Super Admin gán vai trò | Cao |
| TC_DN_042 | Luồng nghiệp vụ | Kiểm tra tài khoản tự tạo hiển thị ở đầu Danh sách nhân viên | Trung bình |
| TC_DN_043 | Luồng nghiệp vụ | Kiểm tra audit log của tài khoản tự tạo (Người tạo, Thời gian tạo) | Thấp |
| TC_DN_044 | Luồng nghiệp vụ | Kiểm tra đăng nhập thành công sau khi tài khoản được mở khóa | Cao |
| TC_DN_045 | Luồng nghiệp vụ | Kiểm tra phiên đăng nhập bị hủy khi tài khoản đang đăng nhập bị khóa | Cao |
| TC_DN_046 | Luồng nghiệp vụ | Kiểm tra thông báo khi tài khoản vừa bị khóa đăng nhập lại | Trung bình |
| TC_DN_047 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối mạng trong lúc xác thực đăng nhập | Trung bình |
| TC_DN_048 | Ngoại lệ | Kiểm tra thông báo khi máy chủ lỗi trong lúc xác thực đăng nhập | Trung bình |
| TC_DN_049 | Ngoại lệ | Kiểm tra khi dịch vụ đăng nhập Google không khả dụng | Thấp |
| TC_DN_050 | Phân quyền | Kiểm tra tài khoản có vai trò Khách hàng không đăng nhập được Web quản trị | Cao |
| TC_DN_051 | Bảo mật | Kiểm tra truy cập trực tiếp URL màn hình nội bộ khi chưa đăng nhập | Cao |
| TC_DN_052 | Bảo mật | Kiểm tra tài khoản đã bị khóa không dùng lại được phiên cũ qua URL | Cao |
| TC_DN_053 | Bảo mật | Kiểm tra tài khoản đã bị xóa không dùng lại được phiên cũ | Cao |
| TC_DN_054 | Bảo mật | Kiểm tra Web quản trị chỉ chạy qua HTTPS | Thấp |
| TC_DN_055 | Tương thích | Kiểm tra đăng nhập trên trình duyệt Google Chrome | Thấp |
| TC_DN_056 | Tương thích | Kiểm tra đăng nhập trên trình duyệt Microsoft Edge | Thấp |
| TC_DN_057 | Tương thích | Kiểm tra đăng nhập trên trình duyệt Mozilla Firefox | Thấp |
| TC_DN_058 | Tương thích | Kiểm tra đăng nhập trên trình duyệt Safari (macOS) | Thấp |
| TC_DN_059 | Tương thích | Kiểm tra bố cục màn hình Đăng nhập ở độ phân giải 1440px | Trung bình |
| TC_DN_060 | Tương thích | Kiểm tra bố cục màn hình Đăng nhập ở độ phân giải 1920px | Thấp |

## Chi tiết

### TC_DN_001 - Kiểm tra khả năng hiển thị màn hình Đăng nhập khi truy cập đường dẫn Web quản trị Momora

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 bước 1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Đăng nhập

### TC_DN_002 - Kiểm tra khả năng mở cửa sổ chọn tài khoản Google khi click nút "Đăng nhập với Google"

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 bước 2; 1.1.4 #4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Hiển thị cửa sổ/trang chọn tài khoản Google (SSO Google)
  2. Màn hình Đăng nhập Web quản trị vẫn giữ nguyên phía sau

### TC_DN_003 - Kiểm tra khả năng tự vào Trang chủ khi truy cập lại đường dẫn Web quản trị lúc phiên đăng nhập còn hiệu lực

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra
- **Tiền điều kiện:** Đã đăng nhập thành công bằng tài khoản Super Admin nv.superadmin01@momora.vn (phiên còn hiệu lực)
- **Bước kiểm thử:**
  1. Mở tab mới trên cùng trình duyệt
  2. Truy cập đường dẫn Web quản trị Momora (môi trường test)
- **Kết quả mong muốn:**
  1. Hệ thống chuyển thẳng vào màn hình Trang chủ
  2. Không hiển thị lại màn hình Đăng nhập
- **Ghi chú:** Giả định: phiên đăng nhập còn hiệu lực thì không bắt đăng nhập lại (SRS chưa mô tả).

### TC_DN_004 - Kiểm tra hiển thị ảnh minh họa ở nửa trái màn hình Đăng nhập

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #1; Figma 367-550
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Ảnh minh họa hiển thị ở nửa trái màn hình
  2. Ảnh hiển thị đầy đủ, không méo, không vỡ

### TC_DN_005 - Kiểm tra hiển thị khẩu hiệu giới thiệu trên ảnh minh họa

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #1; Figma 367-550
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Khẩu hiệu "Secure Monitoring, Peace of Mind" hiển thị ở góc dưới bên trái của ảnh minh họa
- **Ghi chú:** SRS chỉ ghi "ảnh minh họa và mô tả giới thiệu", nội dung khẩu hiệu lấy theo Figma.

### TC_DN_006 - Kiểm tra ảnh minh họa và khẩu hiệu chỉ để hiển thị

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #1 (Read-only)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Di chuột (hover) và click vào phần tử cần kiểm tra
- **Kết quả mong muốn:**
  1. Click vào ảnh minh họa và khẩu hiệu không mở liên kết, không chuyển màn hình
  2. Con trỏ chuột không đổi sang dạng bàn tay khi hover

### TC_DN_007 - Kiểm tra hiển thị logo Momora

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #2; Figma 367-550
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Logo Momora hiển thị ở nửa phải màn hình, phía trên text chào mừng và nút "Đăng nhập với Google"

### TC_DN_008 - Kiểm tra hiển thị tiêu đề "Momora" cạnh logo

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #2; Figma 367-550
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Tiêu đề "MOMORA" hiển thị bên phải logo, cùng hàng với logo

### TC_DN_009 - Kiểm tra hiển thị text chào mừng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Hiển thị text "Chào mừng bạn quay lại!"
  2. Text nằm dưới logo và phía trên nút "Đăng nhập với Google"

### TC_DN_010 - Kiểm tra hiển thị nút "Đăng nhập với Google"

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.4 #4; Figma 367-550
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Nút hiển thị icon Google bên trái và nhãn "Đăng nhập với Google"
  2. Nút ở trạng thái enable

### TC_DN_011 - Kiểm tra trạng thái hover của nút "Đăng nhập với Google"

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 #4; Yêu cầu chung (Design System)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Di chuột (hover) và click vào phần tử cần kiểm tra
- **Kết quả mong muốn:**
  1. Khi hover, con trỏ chuột đổi sang dạng bàn tay
  2. Nút có hiệu ứng hover theo Momora Design System

### TC_DN_012 - Kiểm tra màn hình Đăng nhập không có ô nhập tên đăng nhập và mật khẩu

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.1 (đăng nhập bằng tài khoản Google)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Không hiển thị ô nhập tên đăng nhập/email
  2. Không hiển thị ô nhập mật khẩu
  3. Không hiển thị liên kết "Quên mật khẩu"
- **Ghi chú:** Chờ xác nhận Q-22: ma trận ghi "Đăng nhập, Quên mật khẩu" là chức năng mặc định cho mọi vai trò.

### TC_DN_013 - Kiểm tra không hiển thị thông báo lỗi khi mới mở màn hình Đăng nhập

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.4 Thông báo lỗi
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Quan sát màn hình Đăng nhập
- **Kết quả mong muốn:**
  1. Khu vực dưới nút "Đăng nhập với Google" không hiển thị thông báo lỗi nào

### TC_DN_014 - Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò Super Admin

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.superadmin01@momora.vn trạng thái Hoạt động, vai trò Super Admin
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công
  2. Hệ thống chuyển vào màn hình Trang chủ
  3. Sidebar chỉ hiển thị các menu mà vai trò được cấp quyền Xem

### TC_DN_015 - Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò CSKH

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.cskh01@momora.vn trạng thái Hoạt động, vai trò CSKH
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.cskh01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công
  2. Hệ thống chuyển vào màn hình Trang chủ
  3. Sidebar chỉ hiển thị các menu mà vai trò được cấp quyền Xem

### TC_DN_016 - Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò IT vận hành

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.itvh01@momora.vn trạng thái Hoạt động, vai trò IT vận hành
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.itvh01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công
  2. Hệ thống chuyển vào màn hình Trang chủ
  3. Sidebar chỉ hiển thị các menu mà vai trò được cấp quyền Xem

### TC_DN_017 - Kiểm tra khả năng đăng nhập thành công bằng tài khoản Google đúng tổ chức, tài khoản Hoạt động, vai trò vai trò nhân viên tùy chỉnh do Super Admin tạo (vd "Kế toán test")

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.vaitro01@momora.vn trạng thái Hoạt động, vai trò vai trò nhân viên tùy chỉnh do Super Admin tạo (vd "Kế toán test")
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.vaitro01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công
  2. Hệ thống chuyển vào màn hình Trang chủ
  3. Sidebar chỉ hiển thị các menu mà vai trò được cấp quyền Xem

### TC_DN_018 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google cá nhân không thuộc tổ chức Momora

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 bước 3; 1.1.4 Thông báo lỗi #1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản Google cá nhân kiemthu.ngoai01@gmail.com (không thuộc tổ chức Momora)
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kiemthu.ngoai01@gmail.com
- **Kết quả mong muốn:**
  1. Hiển thị thông báo inline dưới nút "Đăng nhập với Google": "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Không chuyển màn hình, vẫn ở màn hình Đăng nhập
  3. Không tạo tài khoản mới trong Danh sách nhân viên

### TC_DN_019 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google Workspace thuộc tổ chức khác Momora

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 bước 3; 1.1.4 Thông báo lỗi #1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản Google Workspace của tổ chức khác: kiemthu01@tochuckhac.vn
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kiemthu01@tochuckhac.vn
- **Kết quả mong muốn:**
  1. Hiển thị thông báo inline dưới nút "Đăng nhập với Google": "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Không chuyển màn hình

### TC_DN_020 - Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 bước 3; 1.1.4 Thông báo lỗi #2
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị thông báo inline dưới nút "Đăng nhập với Google": "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."
  2. Không chuyển màn hình, vẫn ở màn hình Đăng nhập

### TC_DN_021 - Kiểm tra thông báo khi đăng nhập bằng email của tài khoản nhân viên đã bị xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung; 1.1.4 Thông báo lỗi #3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản nhân viên nv.daxoa01@momora.vn đã bị khóa rồi bị xóa trên Web quản trị
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.daxoa01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị thông báo inline dưới nút "Đăng nhập với Google": "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."
  2. Không chuyển màn hình, vẫn ở màn hình Đăng nhập

### TC_DN_022 - Kiểm tra hệ thống không tự tạo lại tài khoản cho email đã bị xóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản nhân viên nv.daxoa01@momora.vn đã bị xóa. Có tài khoản Super Admin để kiểm tra danh sách
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.daxoa01@momora.vn
  4. Đăng nhập bằng tài khoản Super Admin trên trình duyệt khác
  5. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  6. Tìm kiếm theo email "nv.daxoa01@momora.vn"
- **Kết quả mong muốn:**
  1. Lần đăng nhập bằng email đã xóa hiển thị thông báo "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."
  2. Danh sách nhân viên không có bản ghi nào với email nv.daxoa01@momora.vn

### TC_DN_023 - Kiểm tra khả năng tự tạo tài khoản và chuyển vào Trang chủ khi đăng nhập lần đầu bằng email đúng tổ chức chưa có tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1 điều kiện đầu ra; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Email nv.moi01@momora.vn thuộc tổ chức Momora, chưa có tài khoản trên Web quản trị
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, hệ thống chuyển vào màn hình Trang chủ
  2. Hệ thống tự tạo tài khoản nhân viên cho email nv.moi01@momora.vn

### TC_DN_024 - Kiểm tra Họ và tên của tài khoản tự tạo được lấy từ tài khoản Google

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Email nv.moi02@momora.vn (Họ tên trên Google: "Trần Thị Kiểm Thử") vừa đăng nhập lần đầu và được tự tạo tài khoản. Có tài khoản Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm theo email "nv.moi02@momora.vn"
- **Kết quả mong muốn:**
  1. Bản ghi của nv.moi02@momora.vn có Họ và tên "Trần Thị Kiểm Thử" (đúng họ tên trên tài khoản Google)

### TC_DN_025 - Kiểm tra Email của tài khoản tự tạo được lấy từ tài khoản Google

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Email nv.moi02@momora.vn vừa đăng nhập lần đầu và được tự tạo tài khoản. Có tài khoản Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm theo email "nv.moi02@momora.vn"
- **Kết quả mong muốn:**
  1. Bản ghi có cột Email là "nv.moi02@momora.vn"

### TC_DN_026 - Kiểm tra trạng thái của tài khoản tự tạo là Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Email nv.moi02@momora.vn vừa đăng nhập lần đầu và được tự tạo tài khoản. Có tài khoản Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm theo email "nv.moi02@momora.vn"
- **Kết quả mong muốn:**
  1. Bản ghi có Trạng thái "Hoạt động" (màu xanh)

### TC_DN_027 - Kiểm tra tài khoản tự tạo chưa được gán vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.1; 1.1.2 bước 3
- **Tiền điều kiện:** Email nv.moi02@momora.vn vừa đăng nhập lần đầu và được tự tạo tài khoản. Có tài khoản Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm theo email "nv.moi02@momora.vn"
- **Kết quả mong muốn:**
  1. Cột Vai trò hệ thống của bản ghi không có vai trò nào
- **Ghi chú:** Chờ xác nhận Q-12: SRS chưa mô tả cột Vai trò hiển thị gì khi tài khoản chưa có vai trò.

### TC_DN_028 - Kiểm tra Trang chủ không có menu chức năng với tài khoản tự tạo chưa có vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1; 1.1.2 bước 3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Email nv.moi03@momora.vn đúng tổ chức, chưa có tài khoản
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi03@momora.vn
  4. Quan sát Sidebar tại Trang chủ
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu Quản lý tài khoản, Quản lý vai trò, Quản lý camera
  2. Sidebar vẫn hiển thị chức năng mặc định Đăng xuất

### TC_DN_029 - Kiểm tra thông báo chưa được phân quyền trên Trang chủ với tài khoản chưa có vai trò

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Email nv.moi04@momora.vn đúng tổ chức, chưa có tài khoản
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi04@momora.vn
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."
- **Ghi chú:** Figma chưa có frame Trang chủ cho trạng thái này (Q-24); vị trí hiển thị thông báo cần đối chiếu khi có thiết kế.

### TC_DN_030 - Kiểm tra đăng nhập lần thứ hai bằng tài khoản tự tạo không sinh thêm tài khoản trùng

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 bước 3; Ma trận: email duy nhất toàn hệ thống
- **Tiền điều kiện:** Tài khoản nv.moi03@momora.vn đã được tự tạo ở lần đăng nhập trước, vẫn chưa có vai trò. Có tài khoản Super Admin
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi03@momora.vn
  4. Đăng xuất
  5. Đăng nhập bằng tài khoản Super Admin
  6. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  7. Tìm kiếm theo email "nv.moi03@momora.vn"
- **Kết quả mong muốn:**
  1. Lần đăng nhập thứ hai vào Trang chủ với thông báo chưa được phân quyền
  2. Danh sách nhân viên chỉ có đúng 1 bản ghi với email nv.moi03@momora.vn

### TC_DN_031 - Kiểm tra đăng nhập không phân biệt chữ hoa, chữ thường của email

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung: kiểm tra trùng không phân biệt hoa thường
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Email NV.Moi05@Momora.vn (viết hoa khác thường) đúng tổ chức. Đã tồn tại tài khoản nhân viên nv.moi05@momora.vn trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản NV.Moi05@Momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập vào đúng tài khoản nv.moi05@momora.vn đã có
  2. Không tự tạo tài khoản mới
- **Ghi chú:** Google thường trả email dạng chữ thường; nếu không tạo được email viết hoa thì đánh dấu Hủy.

### TC_DN_032 - Kiểm tra thứ tự kiểm tra: kiểm tra tổ chức Momora trước khi kiểm tra tài khoản trên Web

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 bước 3 (Quy tắc kiểm tra theo thứ tự)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản Google gmail khách (kiemthu.ngoai02@gmail.com) đã được Super Admin thêm làm tài khoản nhân viên Hoạt động trên Web quản trị
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kiemthu.ngoai02@gmail.com
- **Kết quả mong muốn:**
  1. Hiển thị thông báo "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Không đăng nhập được vào Trang chủ
- **Ghi chú:** Phụ thuộc Q-16: nếu màn Thêm tài khoản NV chặn email ngoài domain Momora thì không tạo được dữ liệu, đánh dấu Hủy.

### TC_DN_033 - Kiểm tra hiển thị thông báo lỗi ở đúng vị trí inline dưới nút Đăng nhập

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.4 Thông báo lỗi (Display Location)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nhân viên nv.khoa01@momora.vn trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Thông báo lỗi hiển thị ngay dưới nút "Đăng nhập với Google", không hiển thị dạng toast
  2. Thông báo không tự biến mất sau 3 giây
- **Ghi chú:** Giả định: thông báo inline giữ nguyên cho tới khi người dùng thao tác lại.

### TC_DN_034 - Kiểm tra khả năng đăng nhập lại thành công sau khi đã nhận thông báo lỗi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Đang hiển thị thông báo lỗi tài khoản ngoài tổ chức. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kiemthu.ngoai01@gmail.com
  4. Click nút "Đăng nhập với Google"
  5. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Lần đăng nhập thứ hai thành công, chuyển vào Trang chủ
  2. Thông báo lỗi của lần trước không còn hiển thị

### TC_DN_035 - Kiểm tra khi người dùng đóng cửa sổ chọn tài khoản Google mà không chọn tài khoản

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2 bước 2-3
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Đóng cửa sổ/tab chọn tài khoản Google (click X hoặc nhấn Esc)
- **Kết quả mong muốn:**
  1. Vẫn ở màn hình Đăng nhập
  2. Không đăng nhập vào hệ thống
  3. Không hiển thị thông báo lỗi tổ chức/khóa/xóa
- **Ghi chú:** Giả định: hủy chọn tài khoản Google không hiển thị lỗi.

### TC_DN_036 - Kiểm tra khi người dùng từ chối cấp quyền (consent) trên màn hình Google

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tài khoản Google nv.superadmin01@momora.vn chưa từng cấp quyền cho ứng dụng Web quản trị Momora
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
  4. Tại màn hình xin quyền của Google, click "Hủy"
- **Kết quả mong muốn:**
  1. Quay về màn hình Đăng nhập, không đăng nhập vào hệ thống
- **Ghi chú:** Chỉ áp dụng nếu Google hiển thị màn hình xin quyền; nếu không có thì đánh dấu Hủy.

### TC_DN_037 - Kiểm tra phiên đăng nhập được giữ khi tải lại trang (F5)

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.1
- **Tiền điều kiện:** Đã đăng nhập thành công bằng nv.superadmin01@momora.vn, đang ở Trang chủ
- **Bước kiểm thử:**
  1. Nhấn F5 tại Trang chủ
- **Kết quả mong muốn:**
  1. Vẫn ở Trang chủ, không bị chuyển về màn hình Đăng nhập

### TC_DN_038 - Kiểm tra click nút Back trình duyệt ngay sau khi đăng nhập thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** Checklist hướng dẫn mục 3 (back button)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
  4. Tại Trang chủ, click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Không quay lại màn hình Đăng nhập ở trạng thái chờ đăng nhập; hệ thống giữ người dùng trong Web quản trị (Trang chủ)
  2. Phiên đăng nhập vẫn hiệu lực
- **Ghi chú:** Giả định: đã đăng nhập thì màn Đăng nhập tự chuyển về Trang chủ.

### TC_DN_039 - Kiểm tra double click nút "Đăng nhập với Google"

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** Checklist hướng dẫn mục 3 (submit 2 lần)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Double click nhanh nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Chỉ mở 1 cửa sổ chọn tài khoản Google
  2. Đăng nhập thành công 1 lần, vào Trang chủ, không có lỗi

### TC_DN_040 - Kiểm tra đăng nhập cùng một tài khoản trên 2 trình duyệt cùng lúc

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS ĐN 1.1
- **Tiền điều kiện:** Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động. Có 2 trình duyệt (Chrome, Edge)
- **Bước kiểm thử:**
  1. Trên Chrome: Truy cập đường dẫn Web quản trị Momora (môi trường test) → Click nút "Đăng nhập với Google" → Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
  2. Trên Edge: Truy cập đường dẫn Web quản trị Momora (môi trường test) → Click nút "Đăng nhập với Google" → Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
  3. Thao tác chuyển menu trên cả 2 trình duyệt
- **Kết quả mong muốn:**
  1. Cả 2 trình duyệt đều vào Trang chủ; thao tác (chuyển menu, F5) ở trình duyệt này không làm trình duyệt kia bị đăng xuất
- **Ghi chú:** Giả định: hệ thống không giới hạn số phiên đồng thời (SRS chưa mô tả).

### TC_DN_041 - Kiểm tra tài khoản tự tạo có menu theo vai trò sau khi được Super Admin gán vai trò

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.1; SRS Vai trò 4.1 (quyền mới hiệu lực khi tải lại trang)
- **Tiền điều kiện:** Tài khoản nv.moi06@momora.vn đã được tự tạo, chưa có vai trò. Super Admin đăng nhập trên trình duyệt khác
- **Bước kiểm thử:**
  1. Super Admin vào Quản lý tài khoản > Tài khoản nhân viên, chỉnh sửa nv.moi06@momora.vn, chọn vai trò CSKH, click "Lưu"
  2. Trên trình duyệt của nv.moi06@momora.vn, tải lại trang (F5) hoặc đăng nhập lại
- **Kết quả mong muốn:**
  1. Trang chủ không còn thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."
  2. Sidebar hiển thị các menu theo quyền của vai trò CSKH

### TC_DN_042 - Kiểm tra tài khoản tự tạo hiển thị ở đầu Danh sách nhân viên

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS ĐN 1.1.2; SRS QLTK 1.1.2 (mới nhất ở đầu)
- **Tiền điều kiện:** Email nv.moi07@momora.vn đúng tổ chức, chưa có tài khoản. Super Admin đã đăng nhập trên trình duyệt khác, đang ở Danh sách nhân viên
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi07@momora.vn
  4. Trên trình duyệt của Super Admin, tải lại Danh sách nhân viên
- **Kết quả mong muốn:**
  1. Bản ghi nv.moi07@momora.vn hiển thị ở dòng đầu tiên của trang 1

### TC_DN_043 - Kiểm tra audit log của tài khoản tự tạo (Người tạo, Thời gian tạo)

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung - Audit Log
- **Tiền điều kiện:** Email nv.moi08@momora.vn vừa được tự tạo tài khoản qua đăng nhập lần đầu
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi08@momora.vn
  4. Kiểm tra bản ghi tài khoản nv.moi08@momora.vn qua DB/API
- **Kết quả mong muốn:**
  1. Thời gian tạo là thời điểm đăng nhập lần đầu theo giờ server GMT+7
  2. Người tạo được ghi nhận (giá trị cần BA xác nhận)
- **Ghi chú:** Chờ xác nhận Q-12: Người tạo của tài khoản tự tạo là ai (hệ thống / chính người dùng).

### TC_DN_044 - Kiểm tra đăng nhập thành công sau khi tài khoản được mở khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2; SRS QLTK 1.5
- **Tiền điều kiện:** Tài khoản nv.khoa02@momora.vn ở trạng thái Đã khóa. Super Admin đăng nhập trên trình duyệt khác
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa02@momora.vn
  4. Super Admin mở khóa tài khoản nv.khoa02@momora.vn
  5. Click nút "Đăng nhập với Google"
  6. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa02@momora.vn
- **Kết quả mong muốn:**
  1. Lần 1 hiển thị "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."
  2. Lần 2 (sau khi mở khóa) đăng nhập thành công, vào Trang chủ

### TC_DN_045 - Kiểm tra phiên đăng nhập bị hủy khi tài khoản đang đăng nhập bị khóa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2 bước 2
- **Tiền điều kiện:** nv.cskh02@momora.vn (Hoạt động, vai trò CSKH) đang đăng nhập trên Chrome. Super Admin đăng nhập trên Edge
- **Bước kiểm thử:**
  1. Super Admin khóa tài khoản nv.cskh02@momora.vn
  2. Trên Chrome của nv.cskh02@momora.vn, click một menu bất kỳ trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập ngay ở thao tác kế tiếp
  2. Không truy cập được màn hình vừa chọn

### TC_DN_046 - Kiểm tra thông báo khi tài khoản vừa bị khóa đăng nhập lại

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 1.4.2; SRS ĐN 1.1.4
- **Tiền điều kiện:** nv.cskh02@momora.vn vừa bị khóa và bị đưa về màn hình Đăng nhập
- **Bước kiểm thử:**
  1. Click nút "Đăng nhập với Google"
  2. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.cskh02@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị thông báo "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."

### TC_DN_047 - Kiểm tra thông báo khi mất kết nối mạng trong lúc xác thực đăng nhập

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Thông báo hệ thống
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
  4. Ngắt mạng ngay sau khi Google chuyển hướng về Web quản trị (dùng DevTools > Network > Offline)
- **Kết quả mong muốn:**
  1. Hiển thị toast góc trên bên phải: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Không vào được Trang chủ
  3. Toast tự đóng sau 3 giây

### TC_DN_048 - Kiểm tra thông báo khi máy chủ lỗi trong lúc xác thực đăng nhập

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung - Thông báo hệ thống
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động. Giả lập API xác thực trả lỗi 500
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Hiển thị toast: "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Vẫn ở màn hình Đăng nhập
- **Ghi chú:** Cần Dev hỗ trợ giả lập lỗi máy chủ (mock API/tắt service).

### TC_DN_049 - Kiểm tra khi dịch vụ đăng nhập Google không khả dụng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Checklist hướng dẫn mục 3 (bên thứ 3 lỗi/timeout)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Giả lập dịch vụ Google SSO không phản hồi (chặn domain accounts.google.com)
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Không đăng nhập được vào hệ thống
  2. Không hiển thị trang trắng/treo trên màn hình Đăng nhập Web quản trị; người dùng có thể thử lại
- **Ghi chú:** SRS chưa mô tả thông báo cho trường hợp này.

### TC_DN_050 - Kiểm tra tài khoản có vai trò Khách hàng không đăng nhập được Web quản trị

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung: chỉ tài khoản nhân viên (vai trò khác Khách hàng) được đăng nhập Web
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Tồn tại tài khoản Google tổ chức kh.chinh01@momora.vn đang được dùng làm email của một tài khoản vai trò Khách hàng (chính)
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kh.chinh01@momora.vn
- **Kết quả mong muốn:**
  1. Không vào được Trang chủ Web quản trị
  2. Không tự tạo tài khoản nhân viên mới cho email này
- **Ghi chú:** SRS chưa có câu thông báo cho trường hợp này; ghi nhận câu thực tế và báo BA. Nếu không tạo được dữ liệu thì đánh dấu Hủy.

### TC_DN_051 - Kiểm tra truy cập trực tiếp URL màn hình nội bộ khi chưa đăng nhập

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Yêu cầu chung; SRS ĐN 1.1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Nhập trực tiếp URL màn hình Danh sách nhân viên (vd <URL>/accounts/staff) vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu của màn hình nội bộ

### TC_DN_052 - Kiểm tra tài khoản đã bị khóa không dùng lại được phiên cũ qua URL

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4.2
- **Tiền điều kiện:** nv.cskh03@momora.vn đang đăng nhập, đã copy URL màn hình Danh sách khách hàng. Super Admin khóa tài khoản này
- **Bước kiểm thử:**
  1. Trên trình duyệt của nv.cskh03@momora.vn, dán URL Danh sách khách hàng vào tab mới
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu khách hàng

### TC_DN_053 - Kiểm tra tài khoản đã bị xóa không dùng lại được phiên cũ

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.4, 1.6
- **Tiền điều kiện:** nv.daxoa02@momora.vn đang đăng nhập. Super Admin khóa rồi xóa tài khoản này
- **Bước kiểm thử:**
  1. Trên trình duyệt của nv.daxoa02@momora.vn, click một menu bất kỳ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập

### TC_DN_054 - Kiểm tra Web quản trị chỉ chạy qua HTTPS

- **Nhóm:** Bảo mật · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (bảo mật)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị bằng giao thức http://
- **Kết quả mong muốn:**
  1. Trình duyệt được chuyển sang https://
  2. Màn hình Đăng nhập hiển thị với kết nối bảo mật (biểu tượng ổ khóa)
- **Ghi chú:** Giả định: hệ thống bắt buộc HTTPS.

### TC_DN_055 - Kiểm tra đăng nhập trên trình duyệt Google Chrome

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Dùng trình duyệt Google Chrome bản mới nhất. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Màn hình Đăng nhập hiển thị đúng bố cục
  2. Cửa sổ chọn tài khoản Google mở được (không bị chặn popup)
  3. Đăng nhập thành công vào Trang chủ

### TC_DN_056 - Kiểm tra đăng nhập trên trình duyệt Microsoft Edge

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Dùng trình duyệt Microsoft Edge bản mới nhất. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Màn hình Đăng nhập hiển thị đúng bố cục
  2. Cửa sổ chọn tài khoản Google mở được (không bị chặn popup)
  3. Đăng nhập thành công vào Trang chủ

### TC_DN_057 - Kiểm tra đăng nhập trên trình duyệt Mozilla Firefox

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Dùng trình duyệt Mozilla Firefox bản mới nhất. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Màn hình Đăng nhập hiển thị đúng bố cục
  2. Cửa sổ chọn tài khoản Google mở được (không bị chặn popup)
  3. Đăng nhập thành công vào Trang chủ

### TC_DN_058 - Kiểm tra đăng nhập trên trình duyệt Safari (macOS)

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Bước 7 hướng dẫn (tương thích)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Dùng trình duyệt Safari (macOS) bản mới nhất. Tồn tại tài khoản nv.superadmin01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora (môi trường test)
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.superadmin01@momora.vn
- **Kết quả mong muốn:**
  1. Màn hình Đăng nhập hiển thị đúng bố cục
  2. Cửa sổ chọn tài khoản Google mở được (không bị chặn popup)
  3. Đăng nhập thành công vào Trang chủ

### TC_DN_059 - Kiểm tra bố cục màn hình Đăng nhập ở độ phân giải 1440px

- **Nhóm:** Tương thích · **Ưu tiên:** Trung bình · **Tham chiếu:** Yêu cầu chung: tối thiểu desktop 1440px
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Màn hình desktop độ rộng 1440px
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1440px
  2. Truy cập đường dẫn Web quản trị Momora (môi trường test)
- **Kết quả mong muốn:**
  1. Ảnh minh họa nửa trái và khối đăng nhập nửa phải hiển thị đầy đủ
  2. Không có thanh cuộn ngang
  3. Không có phần tử bị chồng lấn

### TC_DN_060 - Kiểm tra bố cục màn hình Đăng nhập ở độ phân giải 1920px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** Yêu cầu chung: tối thiểu desktop 1440px
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora; trình duyệt đã xóa cookie/phiên cũ. Màn hình desktop độ rộng 1920px
- **Bước kiểm thử:**
  1. Đặt cửa sổ trình duyệt rộng 1920px
  2. Truy cập đường dẫn Web quản trị Momora (môi trường test)
- **Kết quả mong muốn:**
  1. Ảnh minh họa nửa trái và khối đăng nhập nửa phải hiển thị đầy đủ
  2. Không có thanh cuộn ngang
  3. Không có phần tử bị chồng lấn
