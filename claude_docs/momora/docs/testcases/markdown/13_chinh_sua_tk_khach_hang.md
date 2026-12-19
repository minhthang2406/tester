# KH_SUA - Chỉnh sửa tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **122** testcase · File Excel: `../13_chinh_sua_tk_khach_hang.xlsx` · Sinh từ `_source/13_chinh_sua_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.4; docs/ma_tran_phan_quyen.xlsx quyền #8; pdr/srs_tai_khoan_khach_hang.md mục 4; Figma 413-51205 (Chỉnh sửa TK người thân)

**Tóm tắt:** Người dùng có quyền chỉnh sửa Họ và tên, Email và liên kết giữa TK chính - TK phụ (kèm Mối quan hệ) của tài khoản khách hàng; SĐT và Vai trò không sửa được. TK chính tối đa 5 TK phụ, TK phụ tối đa 3 TK chính và bắt buộc có ít nhất 1; chuyển liên kết thì TK phụ nhận Mã gia đình và quyền camera của TK chính mới.

**Giả định:**

1. Domain email tổ chức Momora là momora.vn (theo dữ liệu mẫu Figma).
2. Quy tắc gợi ý ô tìm kiếm liên kết (gợi ý sau ≥2 ký tự, tối đa 10 kết quả) áp dụng giống chức năng Thêm TK phụ.
3. Validate Họ và tên/Email giống chức năng Thêm TK phụ (SRS 2.4.2 bước 3).
4. Thêm liên kết qua popup "thêm liên kết" giữ nguyên liên kết cũ; chuyển liên kết = thêm TK chính mới + gỡ TK chính cũ.
5. Khi 2 người cùng sửa, lần lưu sau ghi đè lần lưu trước.
6. Bộ dữ liệu test: TK chính A/B/C/D/E/K, TK phụ P1/P2/P3/P5/Q như mô tả trong tiền điều kiện, toàn bộ là dữ liệu giả.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-05; Q-14; Q-19; Q-24

**Thống kê:** Cao 43 · Trung bình 56 · Thấp 23

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_SUA_001 | Điều hướng | Kiểm tra khả năng mở drawer Chỉnh sửa TK chính từ menu Tác vụ tại Danh sách khách hàng | Cao |
| TC_KH_SUA_002 | Điều hướng | Kiểm tra khả năng mở drawer Chỉnh sửa TK phụ từ icon Chỉnh sửa trên dòng TK phụ | Cao |
| TC_KH_SUA_003 | Điều hướng | Kiểm tra khả năng mở drawer Chỉnh sửa từ nút "Chỉnh sửa" ở header màn Chi tiết TK chính | Cao |
| TC_KH_SUA_004 | Điều hướng | Kiểm tra khả năng mở drawer Chỉnh sửa từ nút "Chỉnh sửa" ở khối Thông tin tài khoản trong màn Chi tiết | Trung bình |
| TC_KH_SUA_005 | Điều hướng | Kiểm tra khả năng mở drawer Chỉnh sửa cho TK chính đang ở trạng thái Đã khóa | Trung bình |
| TC_KH_SUA_006 | Điều hướng | Kiểm tra khả năng đóng drawer bằng nút "Hủy" khi đã thay đổi dữ liệu | Trung bình |
| TC_KH_SUA_007 | Điều hướng | Kiểm tra khả năng đóng drawer bằng icon X khi đã thay đổi dữ liệu | Trung bình |
| TC_KH_SUA_008 | Giao diện | Kiểm tra tiêu đề drawer Chỉnh sửa TK chính | Thấp |
| TC_KH_SUA_009 | Giao diện | Kiểm tra dòng phụ đề của drawer Chỉnh sửa TK chính | Thấp |
| TC_KH_SUA_010 | Giao diện | Kiểm tra tag Mã gia đình trên drawer Chỉnh sửa TK chính | Thấp |
| TC_KH_SUA_011 | Giao diện | Kiểm tra trường Vai trò hệ thống của TK chính hiển thị đúng giá trị và ở trạng thái chỉ đọc | Trung bình |
| TC_KH_SUA_012 | Giao diện | Kiểm tra trường Họ và tên hiển thị giá trị hiện tại | Trung bình |
| TC_KH_SUA_013 | Giao diện | Kiểm tra trường Số điện thoại hiển thị giá trị hiện tại ở trạng thái chỉ đọc | Trung bình |
| TC_KH_SUA_014 | Giao diện | Kiểm tra trường Email hiển thị giá trị hiện tại | Thấp |
| TC_KH_SUA_015 | Giao diện | Kiểm tra khối "Tài khoản phụ được liên kết" hiển thị danh sách TK phụ hiện tại của TK chính | Trung bình |
| TC_KH_SUA_016 | Giao diện | Kiểm tra icon gỡ liên kết trên mỗi dòng TK phụ trong khối liên kết | Thấp |
| TC_KH_SUA_017 | Giao diện | Kiểm tra khối liên kết của TK chính chưa có TK phụ | Thấp |
| TC_KH_SUA_018 | Giao diện | Kiểm tra trạng thái ban đầu của nút "Lưu" khi chưa thay đổi dữ liệu | Trung bình |
| TC_KH_SUA_019 | Giao diện | Kiểm tra tiêu đề drawer Chỉnh sửa TK phụ | Thấp |
| TC_KH_SUA_020 | Giao diện | Kiểm tra trường Vai trò hệ thống của TK phụ hiển thị đúng giá trị và ở trạng thái chỉ đọc | Trung bình |
| TC_KH_SUA_021 | Giao diện | Kiểm tra danh sách TK chính đang liên kết trong trường "Liên kết với tài khoản chính" của TK phụ | Trung bình |
| TC_KH_SUA_022 | Giao diện | Kiểm tra danh sách giá trị của dropdown Mối quan hệ trên dòng TK chính | Trung bình |
| TC_KH_SUA_023 | Giao diện | Kiểm tra placeholder ô tìm kiếm tài khoản chính trong drawer TK phụ | Thấp |
| TC_KH_SUA_024 | Giao diện | Kiểm tra dòng gợi ý giới hạn liên kết dưới ô tìm kiếm tài khoản chính | Thấp |
| TC_KH_SUA_025 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra bỏ trống trường Họ và tên | Trung bình |
| TC_KH_SUA_026 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên chỉ chứa khoảng trắng | Trung bình |
| TC_KH_SUA_027 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên với độ dài 1 ký tự (biên dưới) | Thấp |
| TC_KH_SUA_028 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên với độ dài 99 ký tự | Trung bình |
| TC_KH_SUA_029 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên với độ dài 100 ký tự (biên trên) | Trung bình |
| TC_KH_SUA_030 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên với độ dài 101 ký tự (vượt biên trên) | Trung bình |
| TC_KH_SUA_031 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên hợp lệ có dấu tiếng Việt | Cao |
| TC_KH_SUA_032 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên chứa chữ số | Trung bình |
| TC_KH_SUA_033 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên chứa ký tự đặc biệt | Trung bình |
| TC_KH_SUA_034 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra trường Họ và tên chứa emoji | Thấp |
| TC_KH_SUA_035 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra hệ thống loại bỏ khoảng trắng đầu và cuối Họ và tên | Trung bình |
| TC_KH_SUA_036 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra lỗi inline Họ và tên tự xóa khi người dùng sửa giá trị trường | Thấp |
| TC_KH_SUA_037 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra chỉnh sửa Họ và tên của TK phụ với dữ liệu hợp lệ | Cao |
| TC_KH_SUA_038 | Kiểm tra dữ liệu - Email | Kiểm tra cập nhật Email hợp lệ | Cao |
| TC_KH_SUA_039 | Kiểm tra dữ liệu - Email | Kiểm tra xóa trống Email (trường không bắt buộc) | Trung bình |
| TC_KH_SUA_040 | Kiểm tra dữ liệu - Email | Kiểm tra Email thiếu ký tự @ | Trung bình |
| TC_KH_SUA_041 | Kiểm tra dữ liệu - Email | Kiểm tra Email thiếu phần tên miền | Trung bình |
| TC_KH_SUA_042 | Kiểm tra dữ liệu - Email | Kiểm tra Email thiếu phần tên trước @ | Trung bình |
| TC_KH_SUA_043 | Kiểm tra dữ liệu - Email | Kiểm tra Email chứa khoảng trắng ở giữa | Trung bình |
| TC_KH_SUA_044 | Kiểm tra dữ liệu - Email | Kiểm tra Email chứa 2 ký tự @ | Thấp |
| TC_KH_SUA_045 | Kiểm tra dữ liệu - Email | Kiểm tra hệ thống loại bỏ khoảng trắng đầu và cuối Email | Trung bình |
| TC_KH_SUA_046 | Kiểm tra dữ liệu - Email | Kiểm tra lỗi inline Email tự xóa khi người dùng sửa giá trị trường | Thấp |
| TC_KH_SUA_047 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra không cho phép chỉnh sửa Số điện thoại của TK chính | Cao |
| TC_KH_SUA_048 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra không cho phép chỉnh sửa Số điện thoại của TK phụ | Cao |
| TC_KH_SUA_049 | Kiểm tra dữ liệu - Vai trò hệ thống | Kiểm tra không cho phép đổi Vai trò hệ thống từ TK chính sang TK phụ | Cao |
| TC_KH_SUA_050 | Chức năng | Kiểm tra cập nhật Họ và tên TK chính thành công | Cao |
| TC_KH_SUA_051 | Chức năng | Kiểm tra cập nhật thành công khi mở drawer từ màn Chi tiết thì tải lại màn Chi tiết | Cao |
| TC_KH_SUA_052 | Chức năng | Kiểm tra nút "Lưu" chuyển sang enable khi có ít nhất 1 thay đổi | Trung bình |
| TC_KH_SUA_053 | Chức năng | Kiểm tra nút "Lưu" khi người dùng sửa rồi khôi phục đúng giá trị ban đầu | Thấp |
| TC_KH_SUA_054 | Chức năng | Kiểm tra toast thành công tự đóng sau 3 giây | Thấp |
| TC_KH_SUA_055 | Chức năng | Kiểm tra gợi ý tìm TK người thân khi nhập 1 ký tự | Trung bình |
| TC_KH_SUA_056 | Chức năng | Kiểm tra gợi ý tìm TK người thân khi nhập 2 ký tự | Trung bình |
| TC_KH_SUA_057 | Chức năng | Kiểm tra tìm TK người thân theo Số điện thoại | Trung bình |
| TC_KH_SUA_058 | Chức năng | Kiểm tra tìm TK người thân không phân biệt hoa thường và dấu tiếng Việt | Trung bình |
| TC_KH_SUA_059 | Chức năng | Kiểm tra gợi ý tìm TK người thân không chứa TK đã khóa | Cao |
| TC_KH_SUA_060 | Chức năng | Kiểm tra số lượng kết quả gợi ý tối đa khi tìm TK người thân | Thấp |
| TC_KH_SUA_061 | Chức năng | Kiểm tra tìm TK người thân không có kết quả | Thấp |
| TC_KH_SUA_062 | Chức năng | Kiểm tra popup xác nhận khi chọn TK người thân đang liên kết TK chính khác | Cao |
| TC_KH_SUA_063 | Chức năng | Kiểm tra chọn "Đồng ý" trên popup xác nhận thêm liên kết TK người thân | Cao |
| TC_KH_SUA_064 | Chức năng | Kiểm tra chọn "Hủy" trên popup xác nhận thêm liên kết TK người thân | Trung bình |
| TC_KH_SUA_065 | Chức năng | Kiểm tra lưu thêm liên kết TK người thân cho TK chính | Cao |
| TC_KH_SUA_066 | Chức năng | Kiểm tra lưu khi TK người thân vừa thêm chưa chọn Mối quan hệ | Trung bình |
| TC_KH_SUA_067 | Chức năng | Kiểm tra cập nhật Mối quan hệ của TK phụ đang liên kết | Trung bình |
| TC_KH_SUA_068 | Chức năng | Kiểm tra click icon gỡ TK phụ trong drawer TK chính trước khi lưu | Trung bình |
| TC_KH_SUA_069 | Chức năng | Kiểm tra gỡ TK phụ rồi nhấn Hủy thì liên kết không thay đổi | Trung bình |
| TC_KH_SUA_070 | Chức năng | Kiểm tra lưu sau khi gỡ TK phụ đang liên kết nhiều TK chính | Cao |
| TC_KH_SUA_071 | Chức năng | Kiểm tra ô tìm kiếm TK người thân bị disable khi TK chính đã đủ 5 TK phụ | Cao |
| TC_KH_SUA_072 | Chức năng | Kiểm tra tooltip trên ô tìm kiếm khi TK chính đã đủ 5 TK phụ | Trung bình |
| TC_KH_SUA_073 | Chức năng | Kiểm tra thêm TK phụ thứ 5 cho TK chính đang có 4 TK phụ (biên trên) | Cao |
| TC_KH_SUA_074 | Chức năng | Kiểm tra ô tìm kiếm enable lại khi gỡ 1 TK phụ từ TK chính đủ 5 | Trung bình |
| TC_KH_SUA_075 | Chức năng | Kiểm tra thêm TK người thân đã liên kết đủ 3 TK chính cho một TK chính khác | Trung bình |
| TC_KH_SUA_076 | Chức năng | Kiểm tra gỡ toàn bộ TK phụ khỏi TK chính | Trung bình |
| TC_KH_SUA_077 | Chức năng | Kiểm tra ô tìm TK người thân của TK chính không trả về TK chính | Thấp |
| TC_KH_SUA_078 | Chức năng | Kiểm tra tìm TK chính theo Họ và tên trong drawer TK phụ | Trung bình |
| TC_KH_SUA_079 | Chức năng | Kiểm tra tìm TK chính theo Số điện thoại trong drawer TK phụ | Trung bình |
| TC_KH_SUA_080 | Chức năng | Kiểm tra tìm TK chính theo Mã gia đình trong drawer TK phụ | Trung bình |
| TC_KH_SUA_081 | Chức năng | Kiểm tra gợi ý tìm TK chính không chứa TK chính Đã khóa | Cao |
| TC_KH_SUA_082 | Chức năng | Kiểm tra popup xác nhận khi TK phụ thêm liên kết TK chính mới | Cao |
| TC_KH_SUA_083 | Chức năng | Kiểm tra chọn "Hủy" trên popup khi TK phụ thêm liên kết TK chính | Trung bình |
| TC_KH_SUA_084 | Chức năng | Kiểm tra lưu thêm liên kết TK chính mới cho TK phụ | Cao |
| TC_KH_SUA_085 | Chức năng | Kiểm tra Mối quan hệ được lưu riêng theo từng TK chính của TK phụ | Trung bình |
| TC_KH_SUA_086 | Chức năng | Kiểm tra ô tìm kiếm TK chính bị disable khi TK phụ đã đủ 3 TK chính | Cao |
| TC_KH_SUA_087 | Chức năng | Kiểm tra tooltip ô tìm kiếm khi TK phụ đã đủ 3 TK chính | Trung bình |
| TC_KH_SUA_088 | Chức năng | Kiểm tra thêm TK chính thứ 3 cho TK phụ đang có 2 TK chính (biên trên) | Cao |
| TC_KH_SUA_089 | Chức năng | Kiểm tra gỡ 1 trong 2 TK chính của TK phụ | Cao |
| TC_KH_SUA_090 | Chức năng | Kiểm tra không cho phép lưu khi gỡ TK chính cuối cùng của TK phụ | Cao |
| TC_KH_SUA_091 | Chức năng | Kiểm tra không thể chọn trùng TK chính đã có trong bảng liên kết của TK phụ | Trung bình |
| TC_KH_SUA_092 | Chức năng | Kiểm tra TK phụ thêm liên kết với TK chính đã đủ 5 TK phụ | Cao |
| TC_KH_SUA_093 | Luồng nghiệp vụ | Kiểm tra TK phụ chuyển liên kết sang TK chính mới nhận Mã gia đình của TK chính mới | Cao |
| TC_KH_SUA_094 | Luồng nghiệp vụ | Kiểm tra TK phụ nhận quyền xem camera của TK chính mới sau khi chuyển liên kết | Cao |
| TC_KH_SUA_095 | Luồng nghiệp vụ | Kiểm tra TK phụ mất quyền xem camera của TK chính cũ sau khi chuyển liên kết | Cao |
| TC_KH_SUA_096 | Luồng nghiệp vụ | Kiểm tra quyền xem camera của TK phụ khi thêm liên kết TK chính thứ 2 (giữ liên kết cũ) | Cao |
| TC_KH_SUA_097 | Luồng nghiệp vụ | Kiểm tra TK người thân bị gỡ khỏi TK chính bị khóa và mất quyền xem camera | Cao |
| TC_KH_SUA_098 | Luồng nghiệp vụ | Kiểm tra khối Tài khoản liên kết ở màn Chi tiết TK chính cập nhật sau khi thêm TK phụ | Trung bình |
| TC_KH_SUA_099 | Luồng nghiệp vụ | Kiểm tra cột Thông tin mẹ ở Trang chủ cập nhật sau khi đổi Họ và tên TK chính | Trung bình |
| TC_KH_SUA_100 | Luồng nghiệp vụ | Kiểm tra tooltip Tài khoản người thân ở Trang chủ cập nhật sau khi đổi Họ và tên TK phụ | Thấp |
| TC_KH_SUA_101 | Luồng nghiệp vụ | Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật sau khi chỉnh sửa | Trung bình |
| TC_KH_SUA_102 | Ngoại lệ | Kiểm tra lưu khi tài khoản đã bị người khác xóa trước đó | Cao |
| TC_KH_SUA_103 | Ngoại lệ | Kiểm tra 2 người cùng chỉnh sửa 1 tài khoản | Trung bình |
| TC_KH_SUA_104 | Ngoại lệ | Kiểm tra vượt giới hạn 5 TK phụ khi 2 người cùng thêm liên kết | Trung bình |
| TC_KH_SUA_105 | Ngoại lệ | Kiểm tra vượt giới hạn 3 TK chính khi 2 người cùng thêm liên kết cho 1 TK phụ | Trung bình |
| TC_KH_SUA_106 | Ngoại lệ | Kiểm tra lưu khi mất kết nối mạng | Trung bình |
| TC_KH_SUA_107 | Ngoại lệ | Kiểm tra click nút "Lưu" 2 lần liên tiếp | Trung bình |
| TC_KH_SUA_108 | Ngoại lệ | Kiểm tra nhấn F5 khi drawer đang mở và có thay đổi chưa lưu | Thấp |
| TC_KH_SUA_109 | Ngoại lệ | Kiểm tra nhấn Back trình duyệt khi drawer đang mở | Thấp |
| TC_KH_SUA_110 | Ngoại lệ | Kiểm tra lưu khi TK người thân vừa chọn bị người khác khóa trước khi lưu | Thấp |
| TC_KH_SUA_111 | Phân quyền | Kiểm tra hiển thị thao tác Chỉnh sửa ở Danh sách khách hàng với vai trò có quyền Chỉnh sửa | Cao |
| TC_KH_SUA_112 | Phân quyền | Kiểm tra ẩn thao tác Chỉnh sửa ở Danh sách khách hàng với vai trò không có quyền Chỉnh sửa | Cao |
| TC_KH_SUA_113 | Phân quyền | Kiểm tra ẩn nút Chỉnh sửa ở màn Chi tiết với vai trò không có quyền Chỉnh sửa | Cao |
| TC_KH_SUA_114 | Phân quyền | Kiểm tra vai trò CSKH mặc định chỉnh sửa được TK khách hàng | Cao |
| TC_KH_SUA_115 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định chỉnh sửa được TK khách hàng | Cao |
| TC_KH_SUA_116 | Phân quyền | Kiểm tra lưu khi quyền Chỉnh sửa bị thu hồi lúc đang mở drawer | Trung bình |
| TC_KH_SUA_117 | Bảo mật | Kiểm tra gọi trực tiếp API cập nhật TK khách hàng khi không có quyền | Cao |
| TC_KH_SUA_118 | Bảo mật | Kiểm tra nhập mã script vào trường Họ và tên | Cao |
| TC_KH_SUA_119 | Bảo mật | Kiểm tra nhập mã HTML/JS vào trường Email | Cao |
| TC_KH_SUA_120 | Bảo mật | Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm TK liên kết | Cao |
| TC_KH_SUA_121 | Bảo mật | Kiểm tra không thể sửa Số điện thoại qua API khi trường bị khóa trên giao diện | Cao |
| TC_KH_SUA_122 | Bảo mật | Kiểm tra không thể đổi Vai trò hệ thống của TK khách hàng qua API | Cao |

## Chi tiết

### TC_KH_SUA_001 - Kiểm tra khả năng mở drawer Chỉnh sửa TK chính từ menu Tác vụ tại Danh sách khách hàng

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #1; SRS QLTK 2.1.2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" của TK chính A ở bên phải màn hình
  2. Danh sách khách hàng phía sau bị làm mờ

### TC_KH_SUA_002 - Kiểm tra khả năng mở drawer Chỉnh sửa TK phụ từ icon Chỉnh sửa trên dòng TK phụ

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1; SRS QLTK 2.1.4 bảng TK phụ #7; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" của TK phụ P1

### TC_KH_SUA_003 - Kiểm tra khả năng mở drawer Chỉnh sửa từ nút "Chỉnh sửa" ở header màn Chi tiết TK chính

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1; SRS QLTK 2.2.4 Header #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A để mở màn Chi tiết tài khoản
  4. Click nút "Chỉnh sửa" ở header
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" của TK chính A trên nền màn Chi tiết tài khoản

### TC_KH_SUA_004 - Kiểm tra khả năng mở drawer Chỉnh sửa từ nút "Chỉnh sửa" ở khối Thông tin tài khoản trong màn Chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Thông tin tài khoản #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết tại dòng TK chính A
  4. Click nút "Chỉnh sửa" tại khối Thông tin tài khoản
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" của TK chính A

### TC_KH_SUA_005 - Kiểm tra khả năng mở drawer Chỉnh sửa cho TK chính đang ở trạng thái Đã khóa

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 (Đã khóa: Chỉnh sửa, Mở khóa, Xóa)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính K, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Menu Tác vụ của TK Đã khóa có mục "Chỉnh sửa"
  2. Hiển thị drawer "Chỉnh sửa tài khoản" của TK chính K với dữ liệu hiện tại

### TC_KH_SUA_006 - Kiểm tra khả năng đóng drawer bằng nút "Hủy" khi đã thay đổi dữ liệu

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #7
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thử Sửa"
  6. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Dòng TK chính A trong danh sách vẫn hiển thị Họ và tên "Trần Thị Kiểm Thử"
  3. Mở lại drawer Chỉnh sửa của A: Họ và tên vẫn là "Trần Thị Kiểm Thử"

### TC_KH_SUA_007 - Kiểm tra khả năng đóng drawer bằng icon X khi đã thay đổi dữ liệu

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #7
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Email thành "me.a.moi@test.vn"
  6. Click icon X ở góc trên drawer
- **Kết quả mong muốn:**
  1. Drawer đóng
  2. Email của TK chính A không thay đổi (vẫn là "me.a@test.vn" tại màn Chi tiết)

### TC_KH_SUA_008 - Kiểm tra tiêu đề drawer Chỉnh sửa TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Tiêu đề drawer hiển thị "Chỉnh sửa tài khoản"

### TC_KH_SUA_009 - Kiểm tra dòng phụ đề của drawer Chỉnh sửa TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.2 #1; SRS QLTK 2.4.4 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Dòng phụ đề hiển thị "Áp dụng cho tài khoản Trần Thị Kiểm Thử (0901000001)"
- **Ghi chú:** SRS không thống nhất: mục 2.4.2 ghi "([SĐT])", mục 2.4.4 ghi "([Tên đăng nhập]) – Mã gia đình", Figma ghi "(ID: …)". Đang viết theo 2.4.2 - cần BA xác nhận.

### TC_KH_SUA_010 - Kiểm tra tag Mã gia đình trên drawer Chỉnh sửa TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.2 #1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Hiển thị tag Mã gia đình "FAM-TEST-01" cạnh dòng phụ đề

### TC_KH_SUA_011 - Kiểm tra trường Vai trò hệ thống của TK chính hiển thị đúng giá trị và ở trạng thái chỉ đọc

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #5; SRS QLTK 2.4.1
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Trường Vai trò hệ thống hiển thị "Khách hàng (chính)"
  2. Trường ở trạng thái disable (nền xám), có dấu * bắt buộc

### TC_KH_SUA_012 - Kiểm tra trường Họ và tên hiển thị giá trị hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Trường Họ và tên (có dấu * bắt buộc) hiển thị "Trần Thị Kiểm Thử"
  2. Trường cho phép chỉnh sửa

### TC_KH_SUA_013 - Kiểm tra trường Số điện thoại hiển thị giá trị hiện tại ở trạng thái chỉ đọc

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Trường Số điện thoại hiển thị "0901000001"
  2. Trường ở trạng thái disable (nền xám)
- **Ghi chú:** Figma màn Chi tiết hiển thị SĐT dạng "+84…" - chờ xác nhận Q-24 về định dạng hiển thị.

### TC_KH_SUA_014 - Kiểm tra trường Email hiển thị giá trị hiện tại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Trường Email hiển thị "me.a@test.vn"
  2. Trường cho phép chỉnh sửa, không có dấu * bắt buộc

### TC_KH_SUA_015 - Kiểm tra khối "Tài khoản phụ được liên kết" hiển thị danh sách TK phụ hiện tại của TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.4.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Khối "Tài khoản phụ được liên kết" hiển thị 2 dòng: "Nguyễn Văn Bố Test" và "Lê Thị Ngoại Test"
  2. Mỗi dòng gồm Avatar, Họ và tên, SĐT, Mối quan hệ (lần lượt 0902000001 - Bố; 0902000002 - Bà ngoại)

### TC_KH_SUA_016 - Kiểm tra icon gỡ liên kết trên mỗi dòng TK phụ trong khối liên kết

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Mỗi dòng TK phụ có icon gỡ liên kết ở cột Tác vụ

### TC_KH_SUA_017 - Kiểm tra khối liên kết của TK chính chưa có TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #6 (TK chính không bắt buộc có TK liên kết)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Khối "Tài khoản phụ được liên kết" không có dòng TK phụ nào
  2. Ô tìm kiếm TK người thân ở trạng thái enable

### TC_KH_SUA_018 - Kiểm tra trạng thái ban đầu của nút "Lưu" khi chưa thay đổi dữ liệu

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable
  2. Nút "Hủy" ở trạng thái enable

### TC_KH_SUA_019 - Kiểm tra tiêu đề drawer Chỉnh sửa TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #1; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
- **Kết quả mong muốn:**
  1. Tiêu đề drawer hiển thị "Chỉnh sửa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-24: Figma ghi tiêu đề "Chỉnh sửa tài khoản người thân".

### TC_KH_SUA_020 - Kiểm tra trường Vai trò hệ thống của TK phụ hiển thị đúng giá trị và ở trạng thái chỉ đọc

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #5; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
- **Kết quả mong muốn:**
  1. Trường Vai trò hệ thống hiển thị "Khách hàng (người thân)"
  2. Trường ở trạng thái disable

### TC_KH_SUA_021 - Kiểm tra danh sách TK chính đang liên kết trong trường "Liên kết với tài khoản chính" của TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2 (TK phụ); SRS QLTK 2.4.4 #6; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
- **Kết quả mong muốn:**
  1. Bảng liên kết hiển thị 2 dòng TK chính A và B
  2. Mỗi dòng gồm Avatar, Họ và tên, SĐT, Mã gia đình, Mối quan hệ, icon gỡ
  3. Mối quan hệ hiển thị đúng theo từng TK chính: A - Bà nội, B - Bà ngoại
- **Ghi chú:** Figma hiển thị ID + Phòng dưới tên TK chính thay vì SĐT - chờ xác nhận Q-24.

### TC_KH_SUA_022 - Kiểm tra danh sách giá trị của dropdown Mối quan hệ trên dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
  5. Click dropdown Mối quan hệ tại dòng TK chính A
- **Kết quả mong muốn:**
  1. Dropdown hiển thị đủ 5 giá trị: Bố, Bà ngoại, Ông ngoại, Bà nội, Ông nội
  2. Không có giá trị nào khác

### TC_KH_SUA_023 - Kiểm tra placeholder ô tìm kiếm tài khoản chính trong drawer TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #6; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
- **Kết quả mong muốn:**
  1. Ô tìm kiếm hiển thị placeholder "Tìm tên khách hàng, SĐT hoặc mã gia đình"
- **Ghi chú:** Figma ghi "Tìm kiếm tên khách hàng, SĐT hoặc mã gia đình" - chờ xác nhận Q-24.

### TC_KH_SUA_024 - Kiểm tra dòng gợi ý giới hạn liên kết dưới ô tìm kiếm tài khoản chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
- **Kết quả mong muốn:**
  1. Dưới ô tìm kiếm hiển thị dòng gợi ý "Liên kết tối đa đến 3 tài khoản chính"
- **Ghi chú:** Nội dung lấy từ Figma, SRS không mô tả.

### TC_KH_SUA_025 - Kiểm tra bỏ trống trường Họ và tên

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập giá trị rỗng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline chữ đỏ dưới trường Họ và tên: "Họ và tên không được để trống."
  2. Drawer không đóng, dữ liệu không được lưu
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu disable khi có trường bắt buộc trống thì kết quả là nút Lưu disable, không hiển thị lỗi.

### TC_KH_SUA_026 - Kiểm tra trường Họ và tên chỉ chứa khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "     " (5 khoảng trắng)
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống loại bỏ khoảng trắng và coi là rỗng
  2. Hiển thị lỗi inline: "Họ và tên không được để trống."

### TC_KH_SUA_027 - Kiểm tra trường Họ và tên với độ dài 1 ký tự (biên dưới)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "A"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, hiển thị toast "Cập nhật tài khoản thành công."
  2. Danh sách hiển thị Họ và tên "A"

### TC_KH_SUA_028 - Kiểm tra trường Họ và tên với độ dài 99 ký tự

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập chuỗi 99 ký tự chữ cái (vd "Nguyễn" lặp lại, có khoảng trắng)
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, hiển thị toast "Cập nhật tài khoản thành công."

### TC_KH_SUA_029 - Kiểm tra trường Họ và tên với độ dài 100 ký tự (biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập chuỗi đúng 100 ký tự chữ cái và khoảng trắng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, hiển thị toast "Cập nhật tài khoản thành công."
  2. Họ và tên lưu đủ 100 ký tự, không bị cắt

### TC_KH_SUA_030 - Kiểm tra trường Họ và tên với độ dài 101 ký tự (vượt biên trên)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập chuỗi 101 ký tự chữ cái và khoảng trắng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Họ và tên không được vượt quá 100 ký tự."
  2. Dữ liệu không được lưu
- **Ghi chú:** Nếu ô nhập chặn không cho gõ quá 100 ký tự thì kết quả là ô chỉ nhận 100 ký tự - cần xác nhận cách xử lý.

### TC_KH_SUA_031 - Kiểm tra trường Họ và tên hợp lệ có dấu tiếng Việt

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "Trần Thị Ánh Nguyệt"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, danh sách và màn Chi tiết hiển thị đúng "Trần Thị Ánh Nguyệt" (đủ dấu)

### TC_KH_SUA_032 - Kiểm tra trường Họ và tên chứa chữ số

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "Trần Thị 123"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên, dữ liệu không được lưu
- **Ghi chú:** SRS quy định chỉ gồm chữ cái (có dấu) và khoảng trắng nhưng chưa có nội dung lỗi - chờ xác nhận Q-19.

### TC_KH_SUA_033 - Kiểm tra trường Họ và tên chứa ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "Trần Thị @#$%"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên, dữ liệu không được lưu
- **Ghi chú:** Chưa có nội dung lỗi - chờ xác nhận Q-19.

### TC_KH_SUA_034 - Kiểm tra trường Họ và tên chứa emoji

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "Trần Thị 😀"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên, dữ liệu không được lưu
- **Ghi chú:** Chưa có nội dung lỗi - chờ xác nhận Q-19.

### TC_KH_SUA_035 - Kiểm tra hệ thống loại bỏ khoảng trắng đầu và cuối Họ và tên

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #2; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Họ và tên và nhập "   Trần Thị Kiểm Thử Mới   "
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công
  2. Họ và tên được lưu là "Trần Thị Kiểm Thử Mới" (không còn khoảng trắng đầu/cuối) tại danh sách và màn Chi tiết

### TC_KH_SUA_036 - Kiểm tra lỗi inline Họ và tên tự xóa khi người dùng sửa giá trị trường

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa trống trường Họ và tên
  6. Click nút "Lưu"
  7. Nhập lại "Trần Thị Kiểm Thử" vào trường Họ và tên
- **Kết quả mong muốn:**
  1. Sau bước 6: hiển thị lỗi "Họ và tên không được để trống."
  2. Sau bước 7: lỗi inline biến mất ngay khi nhập
- **Ghi chú:** Chờ xác nhận Q-14.

### TC_KH_SUA_037 - Kiểm tra chỉnh sửa Họ và tên của TK phụ với dữ liệu hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Sửa Họ và tên thành "Nguyễn Văn Bố Sửa"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Drawer đóng, danh sách tải lại
  3. Dòng TK phụ P1 dưới TK chính A hiển thị "Nguyễn Văn Bố Sửa"

### TC_KH_SUA_038 - Kiểm tra cập nhật Email hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "me.a.moi@test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Màn Chi tiết TK chính A hiển thị Email "me.a.moi@test.vn"

### TC_KH_SUA_039 - Kiểm tra xóa trống Email (trường không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập giá trị rỗng
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, hiển thị toast "Cập nhật tài khoản thành công."
  2. Màn Chi tiết TK chính A hiển thị Email trống
- **Ghi chú:** SRS không quy định cách hiển thị Email trống ở màn Chi tiết ("-" hay để trống).

### TC_KH_SUA_040 - Kiểm tra Email thiếu ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "me.a.test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Email không hợp lệ."
  2. Dữ liệu không được lưu

### TC_KH_SUA_041 - Kiểm tra Email thiếu phần tên miền

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "me.a@"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Email không hợp lệ."
  2. Dữ liệu không được lưu

### TC_KH_SUA_042 - Kiểm tra Email thiếu phần tên trước @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "@test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Email không hợp lệ."
  2. Dữ liệu không được lưu

### TC_KH_SUA_043 - Kiểm tra Email chứa khoảng trắng ở giữa

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "me a@test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Email không hợp lệ."
  2. Dữ liệu không được lưu

### TC_KH_SUA_044 - Kiểm tra Email chứa 2 ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "me@a@test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline: "Email không hợp lệ."
  2. Dữ liệu không được lưu

### TC_KH_SUA_045 - Kiểm tra hệ thống loại bỏ khoảng trắng đầu và cuối Email

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Xóa nội dung trường Email và nhập "   me.a.trim@test.vn   "
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Lưu thành công, không báo lỗi định dạng
  2. Email được lưu là "me.a.trim@test.vn"

### TC_KH_SUA_046 - Kiểm tra lỗi inline Email tự xóa khi người dùng sửa giá trị trường

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập Email "me.a.test.vn"
  6. Click nút "Lưu"
  7. Sửa Email thành "me.a@test.vn"
- **Kết quả mong muốn:**
  1. Sau bước 6: hiển thị lỗi "Email không hợp lệ."
  2. Sau bước 7: lỗi inline biến mất

### TC_KH_SUA_047 - Kiểm tra không cho phép chỉnh sửa Số điện thoại của TK chính

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt; SRS QLTK 2.4.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click vào trường Số điện thoại
  6. Thử nhập "0909999999"
- **Kết quả mong muốn:**
  1. Không đặt được con trỏ / không nhập được ký tự vào trường Số điện thoại
  2. Trường vẫn hiển thị "0901000001"

### TC_KH_SUA_048 - Kiểm tra không cho phép chỉnh sửa Số điện thoại của TK phụ

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt; SRS QLTK 2.4.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Click vào trường Số điện thoại
  6. Thử nhập "0909999998"
- **Kết quả mong muốn:**
  1. Không nhập được ký tự vào trường Số điện thoại
  2. Trường vẫn hiển thị "0902000001"

### TC_KH_SUA_049 - Kiểm tra không cho phép đổi Vai trò hệ thống từ TK chính sang TK phụ

- **Nhóm:** Kiểm tra dữ liệu - Vai trò hệ thống · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt; SRS QLTK 2.4.4 #5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click vào dropdown Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Dropdown không mở danh sách giá trị
  2. Vai trò vẫn là "Khách hàng (chính)"

### TC_KH_SUA_050 - Kiểm tra cập nhật Họ và tên TK chính thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thử Sửa"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công." ở góc trên bên phải
  2. Drawer đóng
  3. Danh sách khách hàng tải lại, dòng TK chính A hiển thị "Trần Thị Kiểm Thử Sửa"

### TC_KH_SUA_051 - Kiểm tra cập nhật thành công khi mở drawer từ màn Chi tiết thì tải lại màn Chi tiết

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4 (tải lại màn hình đang mở)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A
  4. Click nút "Chỉnh sửa" ở header
  5. Sửa Họ và tên thành "Trần Thị Chi Tiết"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Drawer đóng, người dùng vẫn ở màn Chi tiết tài khoản
  3. Header và khối Thông tin tài khoản hiển thị "Trần Thị Chi Tiết"

### TC_KH_SUA_052 - Kiểm tra nút "Lưu" chuyển sang enable khi có ít nhất 1 thay đổi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thử 2" (thêm ký tự)
- **Kết quả mong muốn:**
  1. Nút "Lưu" chuyển từ disable sang enable
- **Ghi chú:** Ký tự số dùng để tạo thay đổi; nếu hệ thống validate ngay khi nhập thì dùng "Trần Thị Kiểm Thửa".

### TC_KH_SUA_053 - Kiểm tra nút "Lưu" khi người dùng sửa rồi khôi phục đúng giá trị ban đầu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thửa"
  6. Sửa lại Họ và tên về "Trần Thị Kiểm Thử"
- **Kết quả mong muốn:**
  1. Nút "Lưu" trở về trạng thái disable
- **Ghi chú:** Giả định: "có thay đổi" được so với dữ liệu ban đầu - cần BA xác nhận.

### TC_KH_SUA_054 - Kiểm tra toast thành công tự đóng sau 3 giây

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thửa"
  6. Click nút "Lưu"
  7. Quan sát toast trong 5 giây
- **Kết quả mong muốn:**
  1. Toast "Cập nhật tài khoản thành công." hiển thị ở góc trên bên phải
  2. Toast tự đóng sau khoảng 3 giây

### TC_KH_SUA_055 - Kiểm tra gợi ý tìm TK người thân khi nhập 1 ký tự

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.3.4 #6 (gợi ý sau tối thiểu 2 ký tự)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Đ" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Không hiển thị danh sách gợi ý
- **Ghi chú:** Giả định quy tắc gợi ý (≥2 ký tự, tối đa 10 kết quả) giống trường Liên kết ở chức năng Thêm.

### TC_KH_SUA_056 - Kiểm tra gợi ý tìm TK người thân khi nhập 2 ký tự

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Đặ" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Hiển thị danh sách gợi ý chứa TK phụ "Đặng Văn Ông Test"

### TC_KH_SUA_057 - Kiểm tra tìm TK người thân theo Số điện thoại

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "0902000005" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị TK phụ "Đặng Văn Ông Test" - 0902000005

### TC_KH_SUA_058 - Kiểm tra tìm TK người thân không phân biệt hoa thường và dấu tiếng Việt

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "dang van ong" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị TK phụ "Đặng Văn Ông Test"

### TC_KH_SUA_059 - Kiểm tra gợi ý tìm TK người thân không chứa TK đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #6 (chỉ hiển thị TK Hoạt động)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05); tồn tại TK phụ Q "Đặng Văn Khóa" - SĐT 0902000019 - Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Đặng Văn" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Danh sách gợi ý có "Đặng Văn Ông Test"
  2. Danh sách gợi ý không có "Đặng Văn Khóa"

### TC_KH_SUA_060 - Kiểm tra số lượng kết quả gợi ý tối đa khi tìm TK người thân

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05); tồn tại 12 TK phụ Hoạt động có Họ và tên chứa "Gợi Ý Test"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Gợi Ý Test" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị tối đa 10 kết quả
- **Ghi chú:** Giả định áp dụng quy tắc tối đa 10 kết quả của chức năng Thêm.

### TC_KH_SUA_061 - Kiểm tra tìm TK người thân không có kết quả

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Không Tồn Tại XYZ" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Hiển thị "Không tìm thấy kết quả."

### TC_KH_SUA_062 - Kiểm tra popup xác nhận khi chọn TK người thân đang liên kết TK chính khác

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "0902000005" vào ô tìm kiếm TK người thân
  6. Chọn "Đặng Văn Ông Test" trong danh sách gợi ý
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận với nội dung: "Tài khoản Đặng Văn Ông Test đang liên kết với tài khoản chính Bùi Thị Mẹ E. Bạn có muốn thêm liên kết với tài khoản hiện tại không?"
  2. Popup có 2 nút "Đồng ý" và "Hủy"

### TC_KH_SUA_063 - Kiểm tra chọn "Đồng ý" trên popup xác nhận thêm liên kết TK người thân

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tìm và chọn "Đặng Văn Ông Test"
  6. Click "Đồng ý" trên popup xác nhận
- **Kết quả mong muốn:**
  1. Popup đóng
  2. Khối "Tài khoản phụ được liên kết" có thêm dòng "Đặng Văn Ông Test" - 0902000005
  3. Dòng mới có dropdown Mối quan hệ chưa chọn giá trị
  4. Nút "Lưu" enable

### TC_KH_SUA_064 - Kiểm tra chọn "Hủy" trên popup xác nhận thêm liên kết TK người thân

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tìm và chọn "Đặng Văn Ông Test"
  6. Click "Hủy" trên popup xác nhận
- **Kết quả mong muốn:**
  1. Popup đóng
  2. TK "Đặng Văn Ông Test" không được thêm vào khối liên kết (bỏ chọn)
  3. Khối liên kết vẫn chỉ có 2 TK phụ ban đầu

### TC_KH_SUA_065 - Kiểm tra lưu thêm liên kết TK người thân cho TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tìm và chọn "Đặng Văn Ông Test"
  6. Click "Đồng ý"
  7. Chọn Mối quan hệ "Ông nội" cho dòng vừa thêm
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Mở rộng TK chính A: có dòng TK phụ "Đặng Văn Ông Test" với Mối quan hệ "Ông nội"
  3. Mở rộng TK chính E: vẫn còn dòng TK phụ "Đặng Văn Ông Test" (liên kết cũ được giữ)
- **Ghi chú:** Viết theo nội dung popup "thêm liên kết" (giữ liên kết cũ). Mã gia đình/quyền camera của TK phụ khi có nhiều TK chính chưa được mô tả - xem câu hỏi mới về R7.

### TC_KH_SUA_066 - Kiểm tra lưu khi TK người thân vừa thêm chưa chọn Mối quan hệ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK phụ P5: "Đặng Văn Ông Test" - SĐT 0902000005 - Hoạt động - đang liên kết TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tìm và chọn "Đặng Văn Ông Test"
  6. Click "Đồng ý"
  7. Không chọn Mối quan hệ
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline tại dòng TK phụ vừa thêm yêu cầu chọn Mối quan hệ
  2. Dữ liệu không được lưu
- **Ghi chú:** SRS chưa quy định Mối quan hệ bắt buộc và nội dung lỗi - chờ xác nhận Q-19.

### TC_KH_SUA_067 - Kiểm tra cập nhật Mối quan hệ của TK phụ đang liên kết

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tại dòng "Nguyễn Văn Bố Test", đổi Mối quan hệ từ "Bố" sang "Ông nội"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Mở rộng TK chính A: dòng "Nguyễn Văn Bố Test" hiển thị Mối quan hệ "Ông nội"

### TC_KH_SUA_068 - Kiểm tra click icon gỡ TK phụ trong drawer TK chính trước khi lưu

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại dòng "Lê Thị Ngoại Test"
- **Kết quả mong muốn:**
  1. Dòng "Lê Thị Ngoại Test" bị bỏ khỏi khối liên kết trong drawer
  2. Nút "Lưu" enable
  3. Dữ liệu chưa được lưu (danh sách phía sau không đổi)

### TC_KH_SUA_069 - Kiểm tra gỡ TK phụ rồi nhấn Hủy thì liên kết không thay đổi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại dòng "Lê Thị Ngoại Test"
  6. Click nút "Hủy"
  7. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. TK chính A vẫn hiển thị 2 TK phụ, có "Lê Thị Ngoại Test"

### TC_KH_SUA_070 - Kiểm tra lưu sau khi gỡ TK phụ đang liên kết nhiều TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A liên kết 2 TK phụ, trong đó TK phụ P2 "Trịnh Thị Hai Mẹ" còn liên kết thêm TK chính B
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại dòng "Trịnh Thị Hai Mẹ"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Mở rộng TK chính A: không còn dòng "Trịnh Thị Hai Mẹ"
  3. Mở rộng TK chính B: vẫn còn dòng "Trịnh Thị Hai Mẹ"

### TC_KH_SUA_071 - Kiểm tra ô tìm kiếm TK người thân bị disable khi TK chính đã đủ 5 TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.3.1 (tối đa 5)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính C: "Đỗ Thị Đủ Năm" - SĐT 0901000003 - Mã gia đình FAM-TEST-03 - Hoạt động - đã liên kết đủ 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính C, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Khối liên kết hiển thị 5 TK phụ
  2. Ô tìm kiếm TK người thân ở trạng thái disable

### TC_KH_SUA_072 - Kiểm tra tooltip trên ô tìm kiếm khi TK chính đã đủ 5 TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính C: "Đỗ Thị Đủ Năm" - SĐT 0901000003 - Mã gia đình FAM-TEST-03 - Hoạt động - đã liên kết đủ 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính C, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Di chuột vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."

### TC_KH_SUA_073 - Kiểm tra thêm TK phụ thứ 5 cho TK chính đang có 4 TK phụ (biên trên)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính D: "Vũ Thị Bốn Phụ" - SĐT 0901000004 - Mã gia đình FAM-TEST-04 - Hoạt động - đang liên kết 4 TK phụ; tồn tại TK phụ P5 "Đặng Văn Ông Test" (0902000005, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính D, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Tìm và chọn "Đặng Văn Ông Test"
  6. Click "Đồng ý" trên popup
  7. Chọn Mối quan hệ "Ông nội"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Sau bước 6: khối liên kết có 5 dòng, ô tìm kiếm chuyển sang disable
  2. Sau bước 8: toast "Cập nhật tài khoản thành công."
  3. TK chính D hiển thị 5 TK phụ khi mở rộng

### TC_KH_SUA_074 - Kiểm tra ô tìm kiếm enable lại khi gỡ 1 TK phụ từ TK chính đủ 5

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính C: "Đỗ Thị Đủ Năm" - SĐT 0901000003 - Mã gia đình FAM-TEST-03 - Hoạt động - đã liên kết đủ 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính C, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại 1 dòng TK phụ bất kỳ
- **Kết quả mong muốn:**
  1. Khối liên kết còn 4 dòng
  2. Ô tìm kiếm TK người thân chuyển sang enable

### TC_KH_SUA_075 - Kiểm tra thêm TK người thân đã liên kết đủ 3 TK chính cho một TK chính khác

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 (TK phụ tối đa 3 TK chính)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; tồn tại TK phụ P3: "Hoàng Văn Ba Mẹ" - SĐT 0902000003 - Hoạt động - đã liên kết đủ 3 TK chính (A - Ông nội, B - Ông ngoại, E - Ông nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính B, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "0902000003" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. TK phụ "Hoàng Văn Ba Mẹ" không thể được thêm (không hiển thị trong gợi ý hoặc báo lỗi "Tài khoản phụ đã liên kết tối đa 3 tài khoản chính." khi chọn/Lưu)
- **Ghi chú:** SRS chưa mô tả cách chặn khi thêm từ phía TK chính - cần BA xác nhận (câu hỏi mới).

### TC_KH_SUA_076 - Kiểm tra gỡ toàn bộ TK phụ khỏi TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.4 #6 (TK chính không bắt buộc có TK liên kết); SRS QLTK 2.2.4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại cả 2 dòng TK phụ
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. TK chính A không còn icon mở rộng (+) trên danh sách
  3. Màn Chi tiết TK chính A, khối Tài khoản liên kết hiển thị "Chưa có tài khoản liên kết."
- **Ghi chú:** TK phụ chỉ liên kết với A sẽ không còn TK chính nào (trái R5) - chờ xác nhận Q-05.

### TC_KH_SUA_077 - Kiểm tra ô tìm TK người thân của TK chính không trả về TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); tồn tại TK chính khác có Họ và tên "Trần Thị Mẹ Khác" (Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "Trần Thị Mẹ Khác" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Không hiển thị TK chính "Trần Thị Mẹ Khác" trong gợi ý
- **Ghi chú:** Giả định: ô tìm của TK chính chỉ trả về TK người thân.

### TC_KH_SUA_078 - Kiểm tra tìm TK chính theo Họ và tên trong drawer TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6; 2.4.2 #2 TK phụ
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Nhập "Phạm Thị" vào ô tìm kiếm tài khoản chính
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị "Phạm Thị Mẹ Hai"
  2. Mỗi dòng gợi ý gồm Họ và tên và SĐT

### TC_KH_SUA_079 - Kiểm tra tìm TK chính theo Số điện thoại trong drawer TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Nhập "0901000002" vào ô tìm kiếm tài khoản chính
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị "Phạm Thị Mẹ Hai" - 0901000002

### TC_KH_SUA_080 - Kiểm tra tìm TK chính theo Mã gia đình trong drawer TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Nhập "FAM-TEST-02" vào ô tìm kiếm tài khoản chính
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị "Phạm Thị Mẹ Hai"

### TC_KH_SUA_081 - Kiểm tra gợi ý tìm TK chính không chứa TK chính Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #6; SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; tồn tại TK chính K: "Lý Thị Đã Khóa" - SĐT 0901000009 - Mã gia đình FAM-TEST-09 - trạng thái Đã khóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Nhập "Lý Thị" vào ô tìm kiếm tài khoản chính
- **Kết quả mong muốn:**
  1. Không hiển thị "Lý Thị Đã Khóa" trong danh sách gợi ý

### TC_KH_SUA_082 - Kiểm tra popup xác nhận khi TK phụ thêm liên kết TK chính mới

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2 (TK phụ)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Tìm và chọn "Phạm Thị Mẹ Hai"
- **Kết quả mong muốn:**
  1. Hiển thị popup với nội dung: "Tài khoản Nguyễn Văn Bố Test đang liên kết với tài khoản chính Trần Thị Kiểm Thử. Bạn có muốn thêm liên kết với tài khoản hiện tại không?"
  2. Popup có nút "Đồng ý" và "Hủy"
- **Ghi chú:** Nội dung popup dùng chung cho 2 chiều; ở chiều TK phụ câu chữ có thể cần BA điều chỉnh.

### TC_KH_SUA_083 - Kiểm tra chọn "Hủy" trên popup khi TK phụ thêm liên kết TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Tìm và chọn "Phạm Thị Mẹ Hai"
  6. Click "Hủy"
- **Kết quả mong muốn:**
  1. Popup đóng
  2. Bảng liên kết vẫn chỉ có TK chính A

### TC_KH_SUA_084 - Kiểm tra lưu thêm liên kết TK chính mới cho TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2; SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Tìm và chọn "Phạm Thị Mẹ Hai"
  6. Click "Đồng ý"
  7. Chọn Mối quan hệ "Bố" tại dòng TK chính B
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Mở rộng TK chính B: có dòng TK phụ "Nguyễn Văn Bố Test" - Bố
  3. Mở rộng TK chính A: vẫn có dòng "Nguyễn Văn Bố Test"

### TC_KH_SUA_085 - Kiểm tra Mối quan hệ được lưu riêng theo từng TK chính của TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2; Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
  5. Đổi Mối quan hệ tại dòng TK chính A sang "Ông nội" (giữ B là "Bà ngoại")
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Mở rộng TK chính A: dòng "Trịnh Thị Hai Mẹ" hiển thị "Ông nội"
  2. Mở rộng TK chính B: dòng "Trịnh Thị Hai Mẹ" vẫn hiển thị "Bà ngoại"

### TC_KH_SUA_086 - Kiểm tra ô tìm kiếm TK chính bị disable khi TK phụ đã đủ 3 TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2 (TK phụ); Figma 413-51205
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P3: "Hoàng Văn Ba Mẹ" - SĐT 0902000003 - Hoạt động - đã liên kết đủ 3 TK chính (A - Ông nội, B - Ông ngoại, E - Ông nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P3
- **Kết quả mong muốn:**
  1. Bảng liên kết hiển thị 3 TK chính
  2. Ô tìm kiếm tài khoản chính ở trạng thái disable

### TC_KH_SUA_087 - Kiểm tra tooltip ô tìm kiếm khi TK phụ đã đủ 3 TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P3: "Hoàng Văn Ba Mẹ" - SĐT 0902000003 - Hoạt động - đã liên kết đủ 3 TK chính (A - Ông nội, B - Ông ngoại, E - Ông nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P3
  5. Di chuột vào ô tìm kiếm tài khoản chính
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Tài khoản phụ đã liên kết tối đa 3 tài khoản chính."

### TC_KH_SUA_088 - Kiểm tra thêm TK chính thứ 3 cho TK phụ đang có 2 TK chính (biên trên)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại); tồn tại TK chính E "Bùi Thị Mẹ E" (FAM-TEST-05, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
  5. Tìm và chọn "Bùi Thị Mẹ E"
  6. Click "Đồng ý"
  7. Chọn Mối quan hệ "Bà nội"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Sau bước 6: bảng có 3 TK chính, ô tìm kiếm chuyển sang disable
  2. Sau bước 8: toast "Cập nhật tài khoản thành công."
  3. TK phụ "Trịnh Thị Hai Mẹ" hiển thị dưới cả 3 TK chính A, B, E

### TC_KH_SUA_089 - Kiểm tra gỡ 1 trong 2 TK chính của TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
  5. Click icon gỡ tại dòng TK chính B
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. Mở rộng TK chính B: không còn dòng "Trịnh Thị Hai Mẹ"
  3. Mở rộng TK chính A: vẫn có dòng "Trịnh Thị Hai Mẹ"

### TC_KH_SUA_090 - Kiểm tra không cho phép lưu khi gỡ TK chính cuối cùng của TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #6 (TK phụ bắt buộc có TK liên kết); SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Click icon gỡ tại dòng TK chính A (TK chính duy nhất)
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Liên kết: "Vui lòng chọn tài khoản chính để liên kết."
  2. Dữ liệu không được lưu, TK phụ P1 vẫn liên kết TK chính A

### TC_KH_SUA_091 - Kiểm tra không thể chọn trùng TK chính đã có trong bảng liên kết của TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.2 #2
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P2
  5. Nhập "0901000001" (SĐT của TK chính A) vào ô tìm kiếm
- **Kết quả mong muốn:**
  1. TK chính A không hiển thị trong gợi ý hoặc không chọn được
  2. Bảng liên kết không có 2 dòng TK chính A
- **Ghi chú:** Giả định: hệ thống loại bỏ TK chính đã liên kết khỏi gợi ý.

### TC_KH_SUA_092 - Kiểm tra TK phụ thêm liên kết với TK chính đã đủ 5 TK phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.3 (kiểm tra như Thêm); SRS QLTK 2.3.2 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính C: "Đỗ Thị Đủ Năm" - SĐT 0901000003 - Mã gia đình FAM-TEST-03 - Hoạt động - đã liên kết đủ 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Tìm và chọn "Đỗ Thị Đủ Năm"
  6. Click "Đồng ý"
  7. Chọn Mối quan hệ "Bố"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Liên kết: "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."
  2. Dữ liệu không được lưu

### TC_KH_SUA_093 - Kiểm tra TK phụ chuyển liên kết sang TK chính mới nhận Mã gia đình của TK chính mới

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4; SRS QLTK 2.4.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Tìm và chọn TK chính B, click "Đồng ý", chọn Mối quan hệ "Bố"
  6. Click icon gỡ tại dòng TK chính A
  7. Click nút "Lưu"
  8. Tìm kiếm "0902000001" tại Danh sách khách hàng
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. TK phụ "Nguyễn Văn Bố Test" hiển thị dưới TK chính B (FAM-TEST-02)
  3. TK phụ không còn hiển thị dưới TK chính A
  4. Mở lại drawer Chỉnh sửa TK phụ: tag Mã gia đình hiển thị "FAM-TEST-02"

### TC_KH_SUA_094 - Kiểm tra TK phụ nhận quyền xem camera của TK chính mới sau khi chuyển liên kết

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4 (R7)
- **Tiền điều kiện:** Đã thực hiện chuyển liên kết TK phụ P1 từ TK chính A sang B (TC trước); TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập App Momora bằng TK phụ P1 (0902000001)
  2. Mở danh sách camera được xem
- **Kết quả mong muốn:**
  1. Hiển thị camera "Cam 02 - Baby Room" với khung giờ, thời hạn giống TK chính B
- **Ghi chú:** Cần App Momora để kiểm tra; nếu chưa có App thì kiểm tra dữ liệu quyền qua API/DB.

### TC_KH_SUA_095 - Kiểm tra TK phụ mất quyền xem camera của TK chính cũ sau khi chuyển liên kết

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4 (R7)
- **Tiền điều kiện:** Đã thực hiện chuyển liên kết TK phụ P1 từ TK chính A sang B; TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập App Momora bằng TK phụ P1
  2. Mở danh sách camera được xem
- **Kết quả mong muốn:**
  1. Không còn camera "Cam 01 - Baby Room" của TK chính A trong danh sách
- **Ghi chú:** Cần App Momora hoặc kiểm tra qua API/DB.

### TC_KH_SUA_096 - Kiểm tra quyền xem camera của TK phụ khi thêm liên kết TK chính thứ 2 (giữ liên kết cũ)

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.2 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P1: "Nguyễn Văn Bố Test" - SĐT 0902000001 - Hoạt động - liên kết 1 TK chính là A (Bố); tồn tại TK chính B: "Phạm Thị Mẹ Hai" - SĐT 0901000002 - Mã gia đình FAM-TEST-02 - Hoạt động - chưa có TK phụ; TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Thêm liên kết TK chính B (Đồng ý, chọn Mối quan hệ "Bố")
  6. Click nút "Lưu"
  7. Đăng nhập App Momora bằng TK phụ P1 và xem danh sách camera
- **Kết quả mong muốn:**
  1. TK phụ P1 xem được cả "Cam 01 - Baby Room" (của A) và "Cam 02 - Baby Room" (của B)
- **Ghi chú:** SRS chỉ mô tả trường hợp chuyển liên kết; trường hợp TK phụ thuộc nhiều TK chính chưa rõ Mã gia đình và quyền camera - câu hỏi mới, cần BA xác nhận.

### TC_KH_SUA_097 - Kiểm tra TK người thân bị gỡ khỏi TK chính bị khóa và mất quyền xem camera

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận phân quyền #8
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực); có App Momora
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Click icon gỡ tại dòng "Lê Thị Ngoại Test" (TK phụ chỉ liên kết A)
  6. Click nút "Lưu"
  7. Tìm "0902000002" tại Danh sách khách hàng
  8. Đăng nhập App bằng TK 0902000002
- **Kết quả mong muốn:**
  1. TK "Lê Thị Ngoại Test" ở trạng thái Đã khóa
  2. Không đăng nhập được App / không còn xem được "Cam 01 - Baby Room"
- **Ghi chú:** Chờ xác nhận Q-05: quy tắc khóa khi gỡ liên kết chỉ có trong ma trận, SRS không mô tả.

### TC_KH_SUA_098 - Kiểm tra khối Tài khoản liên kết ở màn Chi tiết TK chính cập nhật sau khi thêm TK phụ

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4 Khối Tài khoản liên kết
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Thêm liên kết TK phụ "Đặng Văn Ông Test" (Đồng ý, Mối quan hệ "Ông nội")
  6. Click nút "Lưu"
  7. Click Họ và tên TK chính A để mở màn Chi tiết
- **Kết quả mong muốn:**
  1. Khối Tài khoản liên kết hiển thị thêm dòng "Đặng Văn Ông Test" - 0902000005 - Ông nội

### TC_KH_SUA_099 - Kiểm tra cột Thông tin mẹ ở Trang chủ cập nhật sau khi đổi Họ và tên TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Đăng nhập 2.4 Danh sách camera #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Kiểm Thử Mới"
  6. Click nút "Lưu"
  7. Click logo/Trang chủ để về Trang chủ
- **Kết quả mong muốn:**
  1. Dòng camera "Cam 01 - Baby Room" ở Danh sách camera, cột Thông tin mẹ hiển thị "Trần Thị Kiểm Thử Mới"

### TC_KH_SUA_100 - Kiểm tra tooltip Tài khoản người thân ở Trang chủ cập nhật sau khi đổi Họ và tên TK phụ

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS Đăng nhập 2.4 Danh sách camera #5
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); TK chính A đang được gán camera "Cam 01 - Baby Room" (khung giờ 08:00-20:00, còn hiệu lực); TK chính B được gán camera "Cam 02 - Baby Room" (còn hiệu lực)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) tại dòng TK chính A
  4. Click icon Chỉnh sửa tại dòng TK phụ P1
  5. Sửa Họ và tên thành "Nguyễn Văn Bố Mới"
  6. Click nút "Lưu"
  7. Về Trang chủ, di chuột vào cụm avatar Tài khoản người thân của camera "Cam 01 - Baby Room"
- **Kết quả mong muốn:**
  1. Tooltip danh sách họ tên có "Nguyễn Văn Bố Mới"

### TC_KH_SUA_101 - Kiểm tra ghi nhận Người cập nhật và Thời gian cập nhật sau khi chỉnh sửa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Audit Log
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Audit"
  6. Click nút "Lưu" lúc 10:15 (ghi lại giờ thực hiện)
  7. Kiểm tra bản ghi TK chính A qua DB/API
- **Kết quả mong muốn:**
  1. Người cập nhật = sa.test01@momora.vn
  2. Thời gian cập nhật = thời điểm lưu theo giờ server GMT+7, định dạng HH:mm - DD/MM/YYYY
- **Ghi chú:** UI chưa hiển thị audit; kiểm tra qua DB/API.

### TC_KH_SUA_102 - Kiểm tra lưu khi tài khoản đã bị người khác xóa trước đó

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Các yêu cầu ngoại lệ
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ Q "Mai Văn Phụ Khóa" (Đã khóa) liên kết TK chính B; có Super Admin thứ 2 (sa.test02@momora.vn) trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở drawer Chỉnh sửa TK phụ Q
  4. Sửa Họ và tên thành "Mai Văn Phụ Sửa"
  5. Trên trình duyệt 2, sa.test02 xóa TK phụ Q
  6. Trên trình duyệt 1, click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Tài khoản không còn tồn tại."
  2. Danh sách khách hàng được tải lại, không còn TK phụ Q

### TC_KH_SUA_103 - Kiểm tra 2 người cùng chỉnh sửa 1 tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); có Super Admin thứ 2 (sa.test02@momora.vn) trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở drawer Chỉnh sửa TK chính A
  4. Trình duyệt 2: sa.test02 mở drawer Chỉnh sửa TK chính A, sửa Họ và tên thành "Tên Người Hai" và Lưu
  5. Trình duyệt 1: sửa Họ và tên thành "Tên Người Một" và click "Lưu"
- **Kết quả mong muốn:**
  1. Trình duyệt 1 lưu thành công, toast "Cập nhật tài khoản thành công."
  2. Họ và tên TK chính A là "Tên Người Một" (lần lưu sau ghi đè)
- **Ghi chú:** SRS không mô tả xử lý đồng thời; giả định lần lưu sau ghi đè - cần BA xác nhận.

### TC_KH_SUA_104 - Kiểm tra vượt giới hạn 5 TK phụ khi 2 người cùng thêm liên kết

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt (tối đa 5)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính D: "Vũ Thị Bốn Phụ" - SĐT 0901000004 - Mã gia đình FAM-TEST-04 - Hoạt động - đang liên kết 4 TK phụ; tồn tại 2 TK phụ Hoạt động X1 (0902000011) và X2 (0902000012); có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở drawer Chỉnh sửa TK chính D, thêm X1 (Đồng ý, chọn Mối quan hệ)
  4. Trình duyệt 2: mở drawer Chỉnh sửa TK chính D, thêm X2 và Lưu thành công
  5. Trình duyệt 1: click "Lưu"
- **Kết quả mong muốn:**
  1. Trình duyệt 1 hiển thị lỗi "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."
  2. TK chính D chỉ có 5 TK phụ (có X2, không có X1)
- **Ghi chú:** Kiểm tra ràng buộc ở phía server.

### TC_KH_SUA_105 - Kiểm tra vượt giới hạn 3 TK chính khi 2 người cùng thêm liên kết cho 1 TK phụ

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt (tối đa 3)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P2: "Trịnh Thị Hai Mẹ" - SĐT 0902000004 - Hoạt động - đang liên kết 2 TK chính (A - Bà nội, B - Bà ngoại); tồn tại TK chính E và F Hoạt động; có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở drawer Chỉnh sửa TK phụ P2, thêm TK chính E
  4. Trình duyệt 2: mở drawer Chỉnh sửa TK phụ P2, thêm TK chính F và Lưu thành công
  5. Trình duyệt 1: click "Lưu"
- **Kết quả mong muốn:**
  1. Trình duyệt 1 không lưu được, hiển thị lỗi "Tài khoản phụ đã liên kết tối đa 3 tài khoản chính."
  2. TK phụ P2 chỉ liên kết 3 TK chính (A, B, F)
- **Ghi chú:** SRS chỉ có câu này dạng tooltip; nội dung lỗi khi lưu cần BA xác nhận.

### TC_KH_SUA_106 - Kiểm tra lưu khi mất kết nối mạng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo hệ thống
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Mất Mạng"
  6. Ngắt kết nối mạng (DevTools > Network > Offline)
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Drawer không đóng, giữ nguyên dữ liệu đang nhập
  3. Bật lại mạng, tải lại danh sách: Họ và tên TK chính A không đổi

### TC_KH_SUA_107 - Kiểm tra click nút "Lưu" 2 lần liên tiếp

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Thêm liên kết TK phụ "Đặng Văn Ông Test" (Đồng ý, Mối quan hệ "Ông nội")
  6. Double click nhanh nút "Lưu"
- **Kết quả mong muốn:**
  1. Chỉ 1 lần cập nhật được thực hiện, hiển thị 1 toast "Cập nhật tài khoản thành công."
  2. TK chính A chỉ có 1 dòng "Đặng Văn Ông Test" (không bị liên kết trùng)

### TC_KH_SUA_108 - Kiểm tra nhấn F5 khi drawer đang mở và có thay đổi chưa lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị F5"
  6. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại, drawer đóng
  2. Họ và tên TK chính A vẫn là "Trần Thị Kiểm Thử"

### TC_KH_SUA_109 - Kiểm tra nhấn Back trình duyệt khi drawer đang mở

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** Hướng dẫn viết TC - Checklist mục 3 (thao tác lặp lại / F5 / Back)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Sửa Họ và tên thành "Trần Thị Back"
  6. Nhấn nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Drawer đóng hoặc trang quay lại màn trước đó
  2. Dữ liệu chưa lưu không được ghi nhận

### TC_KH_SUA_110 - Kiểm tra lưu khi TK người thân vừa chọn bị người khác khóa trước khi lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.4.4 #6 (chỉ liên kết TK Hoạt động)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK phụ P5 "Đặng Văn Ông Test" Hoạt động; tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); có Super Admin thứ 2 trên trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1: mở drawer Chỉnh sửa TK chính A, thêm "Đặng Văn Ông Test" (Đồng ý, chọn Mối quan hệ)
  4. Trình duyệt 2: khóa TK phụ "Đặng Văn Ông Test"
  5. Trình duyệt 1: click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không thêm liên kết với TK đã khóa và hiển thị thông báo lỗi
  2. TK chính A không có dòng "Đặng Văn Ông Test"
- **Ghi chú:** SRS chưa có thông báo cho trường hợp này - cần BA xác nhận.

### TC_KH_SUA_111 - Kiểm tra hiển thị thao tác Chỉnh sửa ở Danh sách khách hàng với vai trò có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #8
- **Tiền điều kiện:** Người thực hiện có vai trò được cấp quyền "Xem danh sách và chi tiết TK KH" và "Chỉnh sửa TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính A
  4. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Chỉnh sửa"
  2. Dòng TK phụ có icon Chỉnh sửa

### TC_KH_SUA_112 - Kiểm tra ẩn thao tác Chỉnh sửa ở Danh sách khách hàng với vai trò không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #8
- **Tiền điều kiện:** Người thực hiện có vai trò chỉ được cấp quyền "Xem danh sách và chi tiết TK KH" (không có "Chỉnh sửa TK KH"). Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ (⋮) tại TK chính A
  4. Click icon mở rộng (+) tại TK chính A
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Chỉnh sửa"
  2. Dòng TK phụ không có icon Chỉnh sửa

### TC_KH_SUA_113 - Kiểm tra ẩn nút Chỉnh sửa ở màn Chi tiết với vai trò không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.2.1 Điều kiện đặc biệt; 2.2.4
- **Tiền điều kiện:** Người thực hiện có vai trò chỉ được cấp quyền "Xem danh sách và chi tiết TK KH". Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có vai trò trên
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên TK chính A
- **Kết quả mong muốn:**
  1. Header màn Chi tiết không có nút "Chỉnh sửa"
  2. Khối Thông tin tài khoản không có nút "Chỉnh sửa"

### TC_KH_SUA_114 - Kiểm tra vai trò CSKH mặc định chỉnh sửa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Tác nhân; Ma trận #8
- **Tiền điều kiện:** Người thực hiện có vai trò CSKH mặc định. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của CSKH (cskh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở drawer Chỉnh sửa TK chính A
  4. Sửa Họ và tên thành "Trần Thị CSKH Sửa"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Cập nhật tài khoản thành công."
  2. TK chính A hiển thị "Trần Thị CSKH Sửa"

### TC_KH_SUA_115 - Kiểm tra vai trò IT vận hành mặc định chỉnh sửa được TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8
- **Tiền điều kiện:** Người thực hiện có vai trò IT vận hành mặc định. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của IT vận hành (itvh.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở drawer Chỉnh sửa TK chính A
  4. Sửa Họ và tên thành "Trần Thị IT Sửa"
  5. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Chỉnh sửa"
  2. Hiển thị toast "Cập nhật tài khoản thành công."
- **Ghi chú:** Chờ xác nhận Q-01: SRS 2.4.1 chỉ ghi tác nhân Super Admin, CSKH; ma trận cấp quyền cho IT vận hành.

### TC_KH_SUA_116 - Kiểm tra lưu khi quyền Chỉnh sửa bị thu hồi lúc đang mở drawer

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 4.1 (quyền mới hiệu lực khi tải lại trang)
- **Tiền điều kiện:** Người thực hiện có vai trò có quyền Chỉnh sửa TK KH; Super Admin thu hồi quyền này của vai trò trong khi người thực hiện đang mở drawer. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản có quyền Chỉnh sửa
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở drawer Chỉnh sửa TK chính A, sửa Họ và tên
  4. Super Admin (trình duyệt khác) bỏ quyền "Chỉnh sửa TK KH" của vai trò và Lưu
  5. Click "Lưu" trên drawer
- **Kết quả mong muốn:**
  1. Hệ thống từ chối cập nhật, Họ và tên TK chính A không đổi
  2. Sau khi tải lại trang, menu Tác vụ không còn "Chỉnh sửa"
- **Ghi chú:** SRS chưa quy định thông báo khi bị từ chối - cần BA xác nhận.

### TC_KH_SUA_117 - Kiểm tra gọi trực tiếp API cập nhật TK khách hàng khi không có quyền

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8
- **Tiền điều kiện:** Người thực hiện có vai trò không có quyền "Chỉnh sửa TK KH"; có công cụ gọi API (Postman/DevTools). Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập bằng tài khoản không có quyền Chỉnh sửa, lấy token phiên
  2. Gửi request cập nhật Họ và tên TK chính A thành "Hack Test" tới API chỉnh sửa tài khoản
- **Kết quả mong muốn:**
  1. API trả lỗi không có quyền (HTTP 403)
  2. Họ và tên TK chính A không thay đổi
- **Ghi chú:** Cần endpoint API từ Dev.

### TC_KH_SUA_118 - Kiểm tra nhập mã script vào trường Họ và tên

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập Họ và tên "<script>alert(1)</script>"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert nào được thực thi
  2. Hiển thị lỗi inline dưới trường Họ và tên (ký tự không hợp lệ), dữ liệu không được lưu
- **Ghi chú:** Chờ xác nhận Q-19 về nội dung lỗi.

### TC_KH_SUA_119 - Kiểm tra nhập mã HTML/JS vào trường Email

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.4 #4
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập Email "\"><img src=x onerror=alert(1)>@test.vn"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert nào được thực thi
  2. Hiển thị lỗi inline "Email không hợp lệ."

### TC_KH_SUA_120 - Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm TK liên kết

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tại dòng TK chính A, click icon Tác vụ mở rộng (⋮)
  4. Click "Chỉnh sửa"
  5. Nhập "' OR 1=1 --" vào ô tìm kiếm TK người thân
- **Kết quả mong muốn:**
  1. Không phát sinh lỗi hệ thống
  2. Không trả về toàn bộ tài khoản; hiển thị "Không tìm thấy kết quả." hoặc chỉ các bản ghi chứa chuỗi đã nhập

### TC_KH_SUA_121 - Kiểm tra không thể sửa Số điện thoại qua API khi trường bị khóa trên giao diện

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt (không cho phép thay đổi SĐT)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); có công cụ gọi API
- **Bước kiểm thử:**
  1. Đăng nhập Super Admin, lấy token phiên
  2. Gửi request cập nhật TK chính A với SĐT = "0909999999" tới API chỉnh sửa tài khoản
- **Kết quả mong muốn:**
  1. API từ chối hoặc bỏ qua trường SĐT
  2. SĐT TK chính A vẫn là "0901000001"
- **Ghi chú:** Cần endpoint API từ Dev.

### TC_KH_SUA_122 - Kiểm tra không thể đổi Vai trò hệ thống của TK khách hàng qua API

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.4.1 Điều kiện đặc biệt (Vai trò Read-only)
- **Tiền điều kiện:** Người thực hiện có vai trò Super Admin. Tồn tại TK chính A: "Trần Thị Kiểm Thử" - SĐT 0901000001 - Mã gia đình FAM-TEST-01 - Hoạt động - email me.a@test.vn - liên kết 2 TK phụ: "Nguyễn Văn Bố Test" (0902000001, Bố) và "Lê Thị Ngoại Test" (0902000002, Bà ngoại); có công cụ gọi API
- **Bước kiểm thử:**
  1. Đăng nhập Super Admin, lấy token phiên
  2. Gửi request cập nhật TK chính A với vai trò = "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. API từ chối hoặc bỏ qua trường vai trò
  2. TK A vẫn là "Khách hàng (chính)"
- **Ghi chú:** Cần endpoint API từ Dev.
