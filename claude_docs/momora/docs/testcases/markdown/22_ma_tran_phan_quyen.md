# PQ - Ma trận phân quyền

> Module: **Phân quyền** · Tổng: **142** testcase · File Excel: `../22_ma_tran_phan_quyen.xlsx` · Sinh từ `_source/22_ma_tran_phan_quyen.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/ma_tran_phan_quyen.xlsx (v1 - 12/10/2026); pdr/ma_tran_phan_quyen.md; SRS Vai trò 1.1, 3.1, 3.4, 4.1; SRS chung - Bố cục

**Tóm tắt:** Kiểm tra ma trận phân quyền theo góc nhìn từng vai trò: cấu hình quyền của vai trò mặc định, hành vi của từng ô (vai trò × quyền nhân viên #1-#22), tổng số quyền, các ràng buộc trong ma trận, vai trò tùy chỉnh, nhiều vai trò, hiệu lực khi đổi quyền và chức năng mặc định. Bổ sung cho nhóm "Phân quyền" trong 21 file chức năng (góc nhìn từng màn hình).

**Giả định:**

1. Vai trò CSKH, IT vận hành được kiểm trên cấu hình khởi tạo theo ma trận (trước khi bị chỉnh sửa).
2. Tài khoản test: sa.test01/sa.test02 (Super Admin), it.test01 (IT vận hành), cskh.test01 (CSKH), nv.pqXX (vai trò tùy chỉnh), domain @momora.vn.
3. Ô có quyền: kiểm nút/menu hiển thị và mở được chức năng (bấm Hủy, không thay đổi dữ liệu). Ô không có quyền nhưng vào được màn: kiểm nút/menu ẩn. Ô không có quyền và không vào được màn: kiểm chặn ở API.
4. Quyền #16-#22 (Camera, Gán camera) chưa có SRS: tên màn/nút giả định theo ma trận và Figma.
5. Quyền #23-#29 (App Khách hàng) ngoài phạm vi Web, không viết testcase trong file này.
6. Tài khoản nhiều vai trò có quyền bằng hợp các quyền của các vai trò (Q-23).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-02; Q-03; Q-04; Q-05; Q-07; Q-09; Q-21; Q-22; Q-23; Q-24; Q-29; Q-30; Q-53; Q-56

**Thống kê:** Cao 109 · Trung bình 30 · Thấp 3

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_PQ_001 | Phân quyền - Cấu hình Super Admin | Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò Super Admin khớp ma trận | Cao |
| TC_PQ_002 | Phân quyền - Cấu hình Super Admin | Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò Super Admin khớp ma trận | Cao |
| TC_PQ_003 | Phân quyền - Cấu hình Super Admin | Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò Super Admin khớp ma trận | Cao |
| TC_PQ_004 | Phân quyền - Cấu hình Super Admin | Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò Super Admin khớp ma trận | Cao |
| TC_PQ_005 | Phân quyền - Cấu hình Super Admin | Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò Super Admin khớp ma trận | Cao |
| TC_PQ_006 | Phân quyền - Cấu hình IT vận hành | Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò IT vận hành khớp ma trận | Cao |
| TC_PQ_007 | Phân quyền - Cấu hình IT vận hành | Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò IT vận hành khớp ma trận | Cao |
| TC_PQ_008 | Phân quyền - Cấu hình IT vận hành | Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò IT vận hành khớp ma trận | Cao |
| TC_PQ_009 | Phân quyền - Cấu hình IT vận hành | Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò IT vận hành khớp ma trận | Cao |
| TC_PQ_010 | Phân quyền - Cấu hình IT vận hành | Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò IT vận hành khớp ma trận | Cao |
| TC_PQ_011 | Phân quyền - Cấu hình CSKH | Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò CSKH khớp ma trận | Cao |
| TC_PQ_012 | Phân quyền - Cấu hình CSKH | Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò CSKH khớp ma trận | Cao |
| TC_PQ_013 | Phân quyền - Cấu hình CSKH | Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò CSKH khớp ma trận | Cao |
| TC_PQ_014 | Phân quyền - Cấu hình CSKH | Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò CSKH khớp ma trận | Cao |
| TC_PQ_015 | Phân quyền - Cấu hình CSKH | Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò CSKH khớp ma trận | Cao |
| TC_PQ_016 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết tài khoản nhân viên" | Cao |
| TC_PQ_017 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Thêm tài khoản nhân viên" | Cao |
| TC_PQ_018 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa tài khoản nhân viên" | Cao |
| TC_PQ_019 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Khóa / Mở khóa tài khoản nhân viên" | Cao |
| TC_PQ_020 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xóa tài khoản nhân viên" | Cao |
| TC_PQ_021 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết tài khoản khách hàng" | Cao |
| TC_PQ_022 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Thêm tài khoản khách hàng (chính, người thân)" | Cao |
| TC_PQ_023 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa tài khoản khách hàng" | Cao |
| TC_PQ_024 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Khóa / Mở khóa tài khoản khách hàng" | Cao |
| TC_PQ_025 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xóa tài khoản khách hàng" | Cao |
| TC_PQ_026 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem danh sách vai trò" | Cao |
| TC_PQ_027 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Thêm vai trò" | Cao |
| TC_PQ_028 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa mô tả vai trò" | Cao |
| TC_PQ_029 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Phân quyền cho vai trò" | Cao |
| TC_PQ_030 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xóa vai trò" | Cao |
| TC_PQ_031 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết camera" | Cao |
| TC_PQ_032 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem trực tiếp camera" | Trung bình |
| TC_PQ_033 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Thêm camera" | Trung bình |
| TC_PQ_034 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa thông tin camera" | Trung bình |
| TC_PQ_035 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem sơ đồ camera" | Trung bình |
| TC_PQ_036 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Xem cấu hình gán camera" | Trung bình |
| TC_PQ_037 | Phân quyền - Super Admin | Kiểm tra vai trò Super Admin có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" | Trung bình |
| TC_PQ_038 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết tài khoản nhân viên" | Cao |
| TC_PQ_039 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Thêm tài khoản nhân viên" | Cao |
| TC_PQ_040 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa tài khoản nhân viên" | Cao |
| TC_PQ_041 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Khóa / Mở khóa tài khoản nhân viên" | Cao |
| TC_PQ_042 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xóa tài khoản nhân viên" | Cao |
| TC_PQ_043 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết tài khoản khách hàng" | Cao |
| TC_PQ_044 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Thêm tài khoản khách hàng (chính, người thân)" | Cao |
| TC_PQ_045 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa tài khoản khách hàng" | Cao |
| TC_PQ_046 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Khóa / Mở khóa tài khoản khách hàng" | Cao |
| TC_PQ_047 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xóa tài khoản khách hàng" | Cao |
| TC_PQ_048 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem danh sách vai trò" | Cao |
| TC_PQ_049 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành không có quyền "Thêm vai trò" | Cao |
| TC_PQ_050 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành không có quyền "Chỉnh sửa mô tả vai trò" | Cao |
| TC_PQ_051 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành không có quyền "Phân quyền cho vai trò" | Cao |
| TC_PQ_052 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành không có quyền "Xóa vai trò" | Cao |
| TC_PQ_053 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết camera" | Cao |
| TC_PQ_054 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem trực tiếp camera" | Trung bình |
| TC_PQ_055 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Thêm camera" | Trung bình |
| TC_PQ_056 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa thông tin camera" | Trung bình |
| TC_PQ_057 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem sơ đồ camera" | Trung bình |
| TC_PQ_058 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Xem cấu hình gán camera" | Trung bình |
| TC_PQ_059 | Phân quyền - IT vận hành | Kiểm tra vai trò IT vận hành có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" | Trung bình |
| TC_PQ_060 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không có quyền "Xem danh sách và chi tiết tài khoản nhân viên" | Cao |
| TC_PQ_061 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Thêm tài khoản nhân viên" qua API | Cao |
| TC_PQ_062 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Chỉnh sửa tài khoản nhân viên" qua API | Cao |
| TC_PQ_063 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Khóa / Mở khóa tài khoản nhân viên" qua API | Cao |
| TC_PQ_064 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Xóa tài khoản nhân viên" qua API | Cao |
| TC_PQ_065 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Xem danh sách và chi tiết tài khoản khách hàng" | Cao |
| TC_PQ_066 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Thêm tài khoản khách hàng (chính, người thân)" | Cao |
| TC_PQ_067 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Chỉnh sửa tài khoản khách hàng" | Cao |
| TC_PQ_068 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Khóa / Mở khóa tài khoản khách hàng" | Cao |
| TC_PQ_069 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không có quyền "Xóa tài khoản khách hàng" | Cao |
| TC_PQ_070 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không có quyền "Xem danh sách vai trò" | Cao |
| TC_PQ_071 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Thêm vai trò" qua API | Cao |
| TC_PQ_072 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Chỉnh sửa mô tả vai trò" qua API | Cao |
| TC_PQ_073 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Phân quyền cho vai trò" qua API | Cao |
| TC_PQ_074 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không thực hiện được "Xóa vai trò" qua API | Cao |
| TC_PQ_075 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Xem danh sách và chi tiết camera" | Cao |
| TC_PQ_076 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Xem trực tiếp camera" | Trung bình |
| TC_PQ_077 | Phân quyền - CSKH | Kiểm tra vai trò CSKH không có quyền "Thêm camera" | Cao |
| TC_PQ_078 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Chỉnh sửa thông tin camera" | Trung bình |
| TC_PQ_079 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Xem sơ đồ camera" | Trung bình |
| TC_PQ_080 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Xem cấu hình gán camera" | Trung bình |
| TC_PQ_081 | Phân quyền - CSKH | Kiểm tra vai trò CSKH có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" | Trung bình |
| TC_PQ_082 | Phân quyền - Tổng số quyền | Kiểm tra cột Số quyền của vai trò Super Admin trên Danh sách vai trò | Trung bình |
| TC_PQ_083 | Phân quyền - Tổng số quyền | Kiểm tra cột Số quyền của vai trò IT vận hành trên Danh sách vai trò | Trung bình |
| TC_PQ_084 | Phân quyền - Tổng số quyền | Kiểm tra cột Số quyền của vai trò CSKH trên Danh sách vai trò | Trung bình |
| TC_PQ_085 | Phân quyền - Tổng số quyền | Kiểm tra cột Số quyền của vai trò Khách hàng (chính) trên Danh sách vai trò | Trung bình |
| TC_PQ_086 | Phân quyền - Tổng số quyền | Kiểm tra cột Số quyền của vai trò Khách hàng (người thân) trên Danh sách vai trò | Trung bình |
| TC_PQ_087 | Phân quyền - Ràng buộc | Kiểm tra email đăng nhập nhân viên là duy nhất toàn hệ thống | Cao |
| TC_PQ_088 | Phân quyền - Ràng buộc | Kiểm tra không tự đổi vai trò của chính mình | Cao |
| TC_PQ_089 | Phân quyền - Ràng buộc | Kiểm tra không đổi vai trò của Super Admin hoạt động cuối cùng | Cao |
| TC_PQ_090 | Phân quyền - Ràng buộc | Kiểm tra không khóa được chính mình | Cao |
| TC_PQ_091 | Phân quyền - Ràng buộc | Kiểm tra không khóa được Super Admin hoạt động cuối cùng | Cao |
| TC_PQ_092 | Phân quyền - Ràng buộc | Kiểm tra chỉ xóa được tài khoản nhân viên Đã khóa | Cao |
| TC_PQ_093 | Phân quyền - Ràng buộc | Kiểm tra thêm tài khoản khách hàng chính phải khớp hồ sơ MySpa theo SĐT | Trung bình |
| TC_PQ_094 | Phân quyền - Ràng buộc | Kiểm tra mỗi TK chính liên kết tối đa 5 người thân | Cao |
| TC_PQ_095 | Phân quyền - Ràng buộc | Kiểm tra gỡ liên kết người thân thì tài khoản người thân bị khóa và mất quyền xem camera | Cao |
| TC_PQ_096 | Phân quyền - Ràng buộc | Kiểm tra khóa TK chính thì khóa toàn bộ người thân cùng Mã gia đình | Cao |
| TC_PQ_097 | Phân quyền - Ràng buộc | Kiểm tra chỉ xóa được tài khoản khách hàng Đã khóa | Cao |
| TC_PQ_098 | Phân quyền - Ràng buộc | Kiểm tra xóa TK chính Đã khóa còn người thân liên kết | Cao |
| TC_PQ_099 | Phân quyền - Ràng buộc | Kiểm tra tên vai trò mới không trùng tên vai trò hệ thống | Cao |
| TC_PQ_100 | Phân quyền - Ràng buộc | Kiểm tra không đổi được tên vai trò "Super Admin" | Cao |
| TC_PQ_101 | Phân quyền - Ràng buộc | Kiểm tra không đổi được tên vai trò "Khách hàng (chính)" | Cao |
| TC_PQ_102 | Phân quyền - Ràng buộc | Kiểm tra không đổi được tên vai trò "Khách hàng (người thân)" | Cao |
| TC_PQ_103 | Phân quyền - Ràng buộc | Kiểm tra không phân quyền được cho vai trò "Super Admin" | Cao |
| TC_PQ_104 | Phân quyền - Ràng buộc | Kiểm tra không phân quyền được cho vai trò "Khách hàng (chính)" | Cao |
| TC_PQ_105 | Phân quyền - Ràng buộc | Kiểm tra phân quyền cho vai trò "Khách hàng (người thân)" | Cao |
| TC_PQ_106 | Phân quyền - Ràng buộc | Kiểm tra không phân quyền được cho vai trò của chính mình | Cao |
| TC_PQ_107 | Phân quyền - Ràng buộc | Kiểm tra chỉ xóa được vai trò không gán cho tài khoản nào | Cao |
| TC_PQ_108 | Phân quyền - Ràng buộc | Kiểm tra không xóa được vai trò "Super Admin" | Cao |
| TC_PQ_109 | Phân quyền - Ràng buộc | Kiểm tra không xóa được vai trò "Khách hàng (chính)" | Cao |
| TC_PQ_110 | Phân quyền - Ràng buộc | Kiểm tra không xóa được vai trò "Khách hàng (người thân)" | Cao |
| TC_PQ_111 | Phân quyền - Ràng buộc | Kiểm tra nhân viên xem trực tiếp camera không bị giới hạn khung giờ của khách hàng | Trung bình |
| TC_PQ_112 | Phân quyền - Ràng buộc | Kiểm tra nhân viên xem trực tiếp camera không bị giới hạn thời hạn của khách hàng | Trung bình |
| TC_PQ_113 | Phân quyền - Ràng buộc | Kiểm tra tự dừng xem trực tiếp sau 10 phút xem liên tục | Trung bình |
| TC_PQ_114 | Phân quyền - Ràng buộc | Kiểm tra Tên camera và Mã thiết bị là duy nhất | Trung bình |
| TC_PQ_115 | Phân quyền - Ràng buộc | Kiểm tra chỉnh sửa camera chỉ chọn được trạng thái Active / Bảo trì | Trung bình |
| TC_PQ_116 | Phân quyền - Ràng buộc | Kiểm tra người có quyền Chỉnh sửa camera nhận thông báo camera mất kết nối | Trung bình |
| TC_PQ_117 | Phân quyền - Ràng buộc | Kiểm tra 1 camera chỉ gán cho 1 TK chính trong 1 khoảng thời gian | Cao |
| TC_PQ_118 | Phân quyền - Vai trò tùy chỉnh | Kiểm tra vai trò chỉ có quyền Xem danh sách tài khoản khách hàng | Cao |
| TC_PQ_119 | Phân quyền - Vai trò tùy chỉnh | Kiểm tra chọn quyền thao tác thì tự chọn quyền Xem danh sách của nhóm | Cao |
| TC_PQ_120 | Phân quyền - Vai trò tùy chỉnh | Kiểm tra bỏ quyền Xem danh sách thì bỏ toàn bộ quyền của nhóm | Cao |
| TC_PQ_121 | Phân quyền - Vai trò tùy chỉnh | Kiểm tra không cho phân quyền đồng thời nhóm quyền nhân viên và nhóm quyền App Khách hàng | Cao |
| TC_PQ_122 | Phân quyền - Vai trò tùy chỉnh | Kiểm tra tài khoản có vai trò chỉ gồm quyền App Khách hàng đăng nhập Web | Trung bình |
| TC_PQ_123 | Phân quyền - Nhiều vai trò | Kiểm tra quyền của tài khoản có nhiều vai trò là hợp các quyền | Cao |
| TC_PQ_124 | Phân quyền - Nhiều vai trò | Kiểm tra bỏ 1 vai trò khỏi tài khoản nhiều vai trò | Cao |
| TC_PQ_125 | Phân quyền - Hiệu lực thay đổi | Kiểm tra bỏ quyền có hiệu lực khi tải lại trang | Cao |
| TC_PQ_126 | Phân quyền - Hiệu lực thay đổi | Kiểm tra thêm quyền có hiệu lực khi chuyển màn hình kế tiếp | Cao |
| TC_PQ_127 | Phân quyền - Hiệu lực thay đổi | Kiểm tra thao tác khi quyền bị thu hồi trong lúc đang mở chức năng | Cao |
| TC_PQ_128 | Phân quyền - Hiệu lực thay đổi | Kiểm tra đổi vai trò của tài khoản có hiệu lực khi tải lại trang | Cao |
| TC_PQ_129 | Phân quyền - Hiệu lực thay đổi | Kiểm tra tài khoản chưa có vai trò được gán vai trò | Cao |
| TC_PQ_130 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản Super Admin vào được Trang chủ | Cao |
| TC_PQ_131 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản Super Admin đăng xuất được | Cao |
| TC_PQ_132 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản IT vận hành vào được Trang chủ | Cao |
| TC_PQ_133 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản IT vận hành đăng xuất được | Cao |
| TC_PQ_134 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản CSKH vào được Trang chủ | Cao |
| TC_PQ_135 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản CSKH đăng xuất được | Cao |
| TC_PQ_136 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản chưa có vai trò vào được Trang chủ | Cao |
| TC_PQ_137 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản chưa có vai trò đăng xuất được | Cao |
| TC_PQ_138 | Phân quyền - Chức năng mặc định | Kiểm tra chức năng mặc định "Tài khoản của tôi" trên Web quản trị | Thấp |
| TC_PQ_139 | Phân quyền - Chức năng mặc định | Kiểm tra chức năng mặc định "Đổi mật khẩu" trên Web quản trị | Thấp |
| TC_PQ_140 | Phân quyền - Chức năng mặc định | Kiểm tra chức năng mặc định "Quên mật khẩu" trên Web quản trị | Thấp |
| TC_PQ_141 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản Khách hàng (chính) không đăng nhập được Web quản trị | Cao |
| TC_PQ_142 | Phân quyền - Chức năng mặc định | Kiểm tra tài khoản Khách hàng (người thân) không đăng nhập được Web quản trị | Cao |

## Chi tiết

### TC_PQ_001 - Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò Super Admin khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1-#5 (cột Super Admin)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò Super Admin ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Quan sát nhóm quyền "Quản lý TK nhân viên" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản nhân viên" ở trạng thái được chọn
  2. Checkbox quyền "Thêm tài khoản nhân viên" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản nhân viên" ở trạng thái được chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản nhân viên" ở trạng thái được chọn
  5. Checkbox quyền "Xóa tài khoản nhân viên" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý TK nhân viên" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_002 - Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò Super Admin khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6-#10 (cột Super Admin)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò Super Admin ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Quan sát nhóm quyền "Quản lý TK khách hàng" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản khách hàng" ở trạng thái được chọn
  2. Checkbox quyền "Thêm tài khoản khách hàng (chính, người thân)" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản khách hàng" ở trạng thái được chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản khách hàng" ở trạng thái được chọn
  5. Checkbox quyền "Xóa tài khoản khách hàng" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý TK khách hàng" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_003 - Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò Super Admin khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11-#15 (cột Super Admin)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò Super Admin ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Quan sát nhóm quyền "Quản lý vai trò" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách vai trò" ở trạng thái được chọn
  2. Checkbox quyền "Thêm vai trò" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa mô tả vai trò" ở trạng thái được chọn
  4. Checkbox quyền "Phân quyền cho vai trò" ở trạng thái được chọn
  5. Checkbox quyền "Xóa vai trò" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý vai trò" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_004 - Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò Super Admin khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16-#20 (cột Super Admin)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò Super Admin ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Quan sát nhóm quyền "Quản lý camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết camera" ở trạng thái được chọn
  2. Checkbox quyền "Xem trực tiếp camera" ở trạng thái được chọn
  3. Checkbox quyền "Thêm camera" ở trạng thái được chọn
  4. Checkbox quyền "Chỉnh sửa thông tin camera" ở trạng thái được chọn
  5. Checkbox quyền "Xem sơ đồ camera" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý camera" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_005 - Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò Super Admin khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #21-#22 (cột Super Admin)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò Super Admin ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Quan sát nhóm quyền "Gán camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem cấu hình gán camera" ở trạng thái được chọn
  2. Checkbox quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" ở trạng thái được chọn
  3. Checkbox nhóm "Gán camera" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_006 - Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò IT vận hành khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1-#5 (cột IT vận hành)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò IT vận hành ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "IT vận hành"
  4. Quan sát nhóm quyền "Quản lý TK nhân viên" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản nhân viên" ở trạng thái được chọn
  2. Checkbox quyền "Thêm tài khoản nhân viên" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản nhân viên" ở trạng thái được chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản nhân viên" ở trạng thái được chọn
  5. Checkbox quyền "Xóa tài khoản nhân viên" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý TK nhân viên" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_007 - Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò IT vận hành khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6-#10 (cột IT vận hành)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò IT vận hành ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "IT vận hành"
  4. Quan sát nhóm quyền "Quản lý TK khách hàng" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản khách hàng" ở trạng thái được chọn
  2. Checkbox quyền "Thêm tài khoản khách hàng (chính, người thân)" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản khách hàng" ở trạng thái được chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản khách hàng" ở trạng thái được chọn
  5. Checkbox quyền "Xóa tài khoản khách hàng" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý TK khách hàng" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_008 - Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò IT vận hành khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11-#15 (cột IT vận hành)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò IT vận hành ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "IT vận hành"
  4. Quan sát nhóm quyền "Quản lý vai trò" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách vai trò" ở trạng thái được chọn
  2. Checkbox quyền "Thêm vai trò" ở trạng thái không chọn
  3. Checkbox quyền "Chỉnh sửa mô tả vai trò" ở trạng thái không chọn
  4. Checkbox quyền "Phân quyền cho vai trò" ở trạng thái không chọn
  5. Checkbox quyền "Xóa vai trò" ở trạng thái không chọn
  6. Checkbox nhóm "Quản lý vai trò" ở trạng thái chọn một phần
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_009 - Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò IT vận hành khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16-#20 (cột IT vận hành)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò IT vận hành ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "IT vận hành"
  4. Quan sát nhóm quyền "Quản lý camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết camera" ở trạng thái được chọn
  2. Checkbox quyền "Xem trực tiếp camera" ở trạng thái được chọn
  3. Checkbox quyền "Thêm camera" ở trạng thái được chọn
  4. Checkbox quyền "Chỉnh sửa thông tin camera" ở trạng thái được chọn
  5. Checkbox quyền "Xem sơ đồ camera" ở trạng thái được chọn
  6. Checkbox nhóm "Quản lý camera" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_010 - Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò IT vận hành khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #21-#22 (cột IT vận hành)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò IT vận hành ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "IT vận hành"
  4. Quan sát nhóm quyền "Gán camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem cấu hình gán camera" ở trạng thái được chọn
  2. Checkbox quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" ở trạng thái được chọn
  3. Checkbox nhóm "Gán camera" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_011 - Kiểm tra cấu hình nhóm quyền "Quản lý TK nhân viên" của vai trò CSKH khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1-#5 (cột CSKH)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò CSKH ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "CSKH"
  4. Quan sát nhóm quyền "Quản lý TK nhân viên" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản nhân viên" ở trạng thái không chọn
  2. Checkbox quyền "Thêm tài khoản nhân viên" ở trạng thái không chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản nhân viên" ở trạng thái không chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản nhân viên" ở trạng thái không chọn
  5. Checkbox quyền "Xóa tài khoản nhân viên" ở trạng thái không chọn
  6. Checkbox nhóm "Quản lý TK nhân viên" ở trạng thái không chọn
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_012 - Kiểm tra cấu hình nhóm quyền "Quản lý TK khách hàng" của vai trò CSKH khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6-#10 (cột CSKH)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò CSKH ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "CSKH"
  4. Quan sát nhóm quyền "Quản lý TK khách hàng" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết tài khoản khách hàng" ở trạng thái được chọn
  2. Checkbox quyền "Thêm tài khoản khách hàng (chính, người thân)" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa tài khoản khách hàng" ở trạng thái được chọn
  4. Checkbox quyền "Khóa / Mở khóa tài khoản khách hàng" ở trạng thái được chọn
  5. Checkbox quyền "Xóa tài khoản khách hàng" ở trạng thái không chọn
  6. Checkbox nhóm "Quản lý TK khách hàng" ở trạng thái chọn một phần
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_013 - Kiểm tra cấu hình nhóm quyền "Quản lý vai trò" của vai trò CSKH khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11-#15 (cột CSKH)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò CSKH ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "CSKH"
  4. Quan sát nhóm quyền "Quản lý vai trò" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách vai trò" ở trạng thái không chọn
  2. Checkbox quyền "Thêm vai trò" ở trạng thái không chọn
  3. Checkbox quyền "Chỉnh sửa mô tả vai trò" ở trạng thái không chọn
  4. Checkbox quyền "Phân quyền cho vai trò" ở trạng thái không chọn
  5. Checkbox quyền "Xóa vai trò" ở trạng thái không chọn
  6. Checkbox nhóm "Quản lý vai trò" ở trạng thái không chọn
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. 

### TC_PQ_014 - Kiểm tra cấu hình nhóm quyền "Quản lý camera" của vai trò CSKH khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16-#20 (cột CSKH)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò CSKH ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "CSKH"
  4. Quan sát nhóm quyền "Quản lý camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem danh sách và chi tiết camera" ở trạng thái được chọn
  2. Checkbox quyền "Xem trực tiếp camera" ở trạng thái được chọn
  3. Checkbox quyền "Chỉnh sửa thông tin camera" ở trạng thái được chọn
  4. Checkbox quyền "Xem sơ đồ camera" ở trạng thái được chọn
  5. Checkbox quyền "Thêm camera" ở trạng thái không chọn
  6. Checkbox nhóm "Quản lý camera" ở trạng thái chọn một phần
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_015 - Kiểm tra cấu hình nhóm quyền "Gán camera" của vai trò CSKH khớp ma trận

- **Nhóm:** Phân quyền - Cấu hình CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #21-#22 (cột CSKH)
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Vai trò CSKH ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "CSKH"
  4. Quan sát nhóm quyền "Gán camera" trong Danh sách quyền
- **Kết quả mong muốn:**
  1. Checkbox quyền "Xem cấu hình gán camera" ở trạng thái được chọn
  2. Checkbox quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)" ở trạng thái được chọn
  3. Checkbox nhóm "Gán camera" ở trạng thái chọn tất cả
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị danh sách quyền khác ma trận. Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_016 - Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết tài khoản nhân viên"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Tài khoản nhân viên" trong nhóm "Quản lý tài khoản"
  2. Click menu mở màn hình "Danh sách nhân viên" có dữ liệu

### TC_PQ_017 - Kiểm tra vai trò Super Admin có quyền "Thêm tài khoản nhân viên"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #2 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản" hiển thị trên màn Danh sách nhân viên
  2. Click nút mở drawer "Thêm tài khoản"

### TC_PQ_018 - Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa tài khoản nhân viên"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #3 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng tài khoản nv.hoatdong01@momora.vn
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Icon Chỉnh sửa hiển thị trên các dòng tài khoản
  2. Click icon mở drawer "Chỉnh sửa tài khoản"

### TC_PQ_019 - Kiểm tra vai trò Super Admin có quyền "Khóa / Mở khóa tài khoản nhân viên"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #4 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng tài khoản nv.hoatdong01@momora.vn (Hoạt động)
  4. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Icon Khóa hiển thị ở dòng Hoạt động, icon Mở khóa hiển thị ở dòng Đã khóa
  2. Click icon Khóa mở popup "Khóa tài khoản"

### TC_PQ_020 - Kiểm tra vai trò Super Admin có quyền "Xóa tài khoản nhân viên"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #5 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng tài khoản nv.khoa01@momora.vn (Đã khóa)
  4. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Icon Xóa hiển thị ở dòng Đã khóa
  2. Click icon mở popup "Xóa tài khoản"

### TC_PQ_021 - Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết tài khoản khách hàng"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Tài khoản khách hàng" trong nhóm "Quản lý tài khoản"
  2. Click menu mở màn hình "Danh sách khách hàng" có dữ liệu
  3. Click icon Xem chi tiết mở màn Chi tiết tài khoản khách hàng

### TC_PQ_022 - Kiểm tra vai trò Super Admin có quyền "Thêm tài khoản khách hàng (chính, người thân)"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản người thân" hiển thị trên màn Danh sách khách hàng
  2. Click nút mở drawer "Thêm tài khoản người thân"

### TC_PQ_023 - Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa tài khoản khách hàng"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Chỉnh sửa"
  5. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Chỉnh sửa"
  2. Click "Chỉnh sửa" mở drawer "Chỉnh sửa tài khoản"

### TC_PQ_024 - Kiểm tra vai trò Super Admin có quyền "Khóa / Mở khóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Khóa tài khoản"
  5. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Hoạt động có mục "Khóa tài khoản"
  2. Click mục mở popup "Khóa tài khoản"

### TC_PQ_025 - Kiểm tra vai trò Super Admin có quyền "Xóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Hoàng Thị Khóa Test" (Đã khóa)
  4. Click "Xóa tài khoản"
  5. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Đã khóa có mục "Xóa tài khoản"
  2. Click mục mở popup "Xóa tài khoản"

### TC_PQ_026 - Kiểm tra vai trò Super Admin có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Quan sát Sidebar
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý vai trò"
  2. Click menu mở màn hình "Quản lý vai trò" có danh sách vai trò

### TC_PQ_027 - Kiểm tra vai trò Super Admin có quyền "Thêm vai trò"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click nút "Thêm vai trò"
  4. Click "Hủy" để quay lại
- **Kết quả mong muốn:**
  1. Nút "Thêm vai trò" hiển thị trên màn Quản lý vai trò
  2. Click nút mở màn / drawer Thêm vai trò

### TC_PQ_028 - Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa mô tả vai trò"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Vai trò Kiểm thử 01"
  4. Click "Chỉnh sửa"
  5. Quan sát trường Mô tả vai trò
  6. Click "Hủy"
- **Kết quả mong muốn:**
  1. Màn Chi tiết vai trò có nút "Chỉnh sửa"
  2. Ở chế độ chỉnh sửa, trường Mô tả vai trò cho phép nhập

### TC_PQ_029 - Kiểm tra vai trò Super Admin có quyền "Phân quyền cho vai trò"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Vai trò Kiểm thử 01"
  4. Click "Chỉnh sửa"
  5. Tick / bỏ tick 1 checkbox quyền bất kỳ
  6. Click "Hủy"
- **Kết quả mong muốn:**
  1. Ở chế độ chỉnh sửa, các checkbox quyền và checkbox nhóm cho phép tick / bỏ tick

### TC_PQ_030 - Kiểm tra vai trò Super Admin có quyền "Xóa vai trò"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa tại dòng "Vai trò Kiểm thử 01"
  4. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Icon Xóa hiển thị ở dòng vai trò tùy chỉnh
  2. Click icon mở popup "Xóa vai trò"

### TC_PQ_031 - Kiểm tra vai trò Super Admin có quyền "Xem danh sách và chi tiết camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Quan sát Sidebar
  3. Click menu Quản lý camera trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý camera"
  2. Click menu mở màn hình Danh sách camera
  3. Link "Xem tất cả" ở Trang chủ điều hướng tới Danh sách camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_032 - Kiểm tra vai trò Super Admin có quyền "Xem trực tiếp camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test" (đã gán camera đang hiệu lực)
  4. Tại khối Thông tin bé, click "Xem cam"
- **Kết quả mong muốn:**
  1. Link "Xem cam" hiển thị tại trường Camera kết nối
  2. Click "Xem cam" mở popup xem live camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_033 - Kiểm tra vai trò Super Admin có quyền "Thêm camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #18 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý camera trên Sidebar
  3. Quan sát nút "Thêm camera"
- **Kết quả mong muốn:**
  1. Nút "Thêm camera" hiển thị trên màn Danh sách camera
  2. Click nút mở form Thêm camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_034 - Kiểm tra vai trò Super Admin có quyền "Chỉnh sửa thông tin camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #19 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở thao tác Chỉnh sửa của camera "Cam 01 - Baby Room"
  4. Đóng form, không lưu
- **Kết quả mong muốn:**
  1. Thao tác Chỉnh sửa camera hiển thị
  2. Mở form Chỉnh sửa camera, trường Trạng thái chỉ cho chọn Active / Bảo trì
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_035 - Kiểm tra vai trò Super Admin có quyền "Xem sơ đồ camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #20 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở chức năng Sơ đồ camera / Sơ đồ vị trí nôi
- **Kết quả mong muốn:**
  1. Mở được màn Sơ đồ camera hiển thị vị trí các camera / nôi
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_036 - Kiểm tra vai trò Super Admin có quyền "Xem cấu hình gán camera"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #21 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Tại Trang chủ, click icon Gán tài khoản tại cột Tác vụ của camera "Cam 01 - Baby Room"
- **Kết quả mong muốn:**
  1. Icon Gán tài khoản hiển thị tại cột Tác vụ của Danh sách camera
  2. Click icon mở màn cấu hình gán camera, hiển thị TK chính được gán, khung giờ, thời hạn (nếu có)
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_037 - Kiểm tra vai trò Super Admin có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)"

- **Nhóm:** Phân quyền - Super Admin · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #22 (cột Super Admin)
- **Tiền điều kiện:** Cấu hình vai trò Super Admin đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản sa.test01@momora.vn gán duy nhất vai trò Super Admin, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Tại Trang chủ, click icon ⋮ tại cột Tác vụ của camera "Cam 01 - Baby Room" (đã gán)
  3. Quan sát các mục trong menu
  4. Click icon Gán tài khoản của camera chưa gán, quan sát các trường cấu hình
- **Kết quả mong muốn:**
  1. Menu ⋮ có mục "Đổi cam" và "Gỡ cam"
  2. Màn gán camera cho phép chọn TK chính, khung giờ, thời hạn và lưu
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_038 - Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết tài khoản nhân viên"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Tài khoản nhân viên" trong nhóm "Quản lý tài khoản"
  2. Click menu mở màn hình "Danh sách nhân viên" có dữ liệu
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 1.1 chỉ ghi Super Admin

### TC_PQ_039 - Kiểm tra vai trò IT vận hành có quyền "Thêm tài khoản nhân viên"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #2 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click nút "Thêm tài khoản"
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản" hiển thị trên màn Danh sách nhân viên
  2. Click nút mở drawer "Thêm tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 1.2 chỉ ghi Super Admin

### TC_PQ_040 - Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa tài khoản nhân viên"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #3 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng tài khoản nv.hoatdong01@momora.vn
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Icon Chỉnh sửa hiển thị trên các dòng tài khoản
  2. Click icon mở drawer "Chỉnh sửa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 1.3 chỉ ghi Super Admin

### TC_PQ_041 - Kiểm tra vai trò IT vận hành có quyền "Khóa / Mở khóa tài khoản nhân viên"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #4 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng tài khoản nv.hoatdong01@momora.vn (Hoạt động)
  4. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Icon Khóa hiển thị ở dòng Hoạt động, icon Mở khóa hiển thị ở dòng Đã khóa
  2. Click icon Khóa mở popup "Khóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 1.4-1.5 chỉ ghi Super Admin

### TC_PQ_042 - Kiểm tra vai trò IT vận hành có quyền "Xóa tài khoản nhân viên"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #5 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Xóa tại dòng tài khoản nv.khoa01@momora.vn (Đã khóa)
  4. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Icon Xóa hiển thị ở dòng Đã khóa
  2. Click icon mở popup "Xóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 1.6 chỉ ghi Super Admin

### TC_PQ_043 - Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết tài khoản khách hàng"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Tài khoản khách hàng" trong nhóm "Quản lý tài khoản"
  2. Click menu mở màn hình "Danh sách khách hàng" có dữ liệu
  3. Click icon Xem chi tiết mở màn Chi tiết tài khoản khách hàng

### TC_PQ_044 - Kiểm tra vai trò IT vận hành có quyền "Thêm tài khoản khách hàng (chính, người thân)"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản người thân" hiển thị trên màn Danh sách khách hàng
  2. Click nút mở drawer "Thêm tài khoản người thân"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 2.3 chỉ ghi Super Admin, CSKH

### TC_PQ_045 - Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa tài khoản khách hàng"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Chỉnh sửa"
  5. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Chỉnh sửa"
  2. Click "Chỉnh sửa" mở drawer "Chỉnh sửa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 2.4 chỉ ghi Super Admin, CSKH

### TC_PQ_046 - Kiểm tra vai trò IT vận hành có quyền "Khóa / Mở khóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Khóa tài khoản"
  5. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Hoạt động có mục "Khóa tài khoản"
  2. Click mục mở popup "Khóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 2.5-2.6 chỉ ghi Super Admin

### TC_PQ_047 - Kiểm tra vai trò IT vận hành có quyền "Xóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Hoàng Thị Khóa Test" (Đã khóa)
  4. Click "Xóa tài khoản"
  5. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Đã khóa có mục "Xóa tài khoản"
  2. Click mục mở popup "Xóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS QLTK 2.7 chỉ ghi Super Admin

### TC_PQ_048 - Kiểm tra vai trò IT vận hành có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Quan sát Sidebar
  3. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý vai trò"
  2. Click menu mở màn hình "Quản lý vai trò" có danh sách vai trò
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho IT vận hành, SRS Vai trò 1.1 chỉ ghi Super Admin

### TC_PQ_049 - Kiểm tra vai trò IT vận hành không có quyền "Thêm vai trò"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Thêm vai trò" không hiển thị trên màn Quản lý vai trò

### TC_PQ_050 - Kiểm tra vai trò IT vận hành không có quyền "Chỉnh sửa mô tả vai trò"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Không vào được chế độ chỉnh sửa (không có nút "Chỉnh sửa" / icon Sửa), trường Mô tả chỉ hiển thị

### TC_PQ_051 - Kiểm tra vai trò IT vận hành không có quyền "Phân quyền cho vai trò"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Vai trò Kiểm thử 01"
- **Kết quả mong muốn:**
  1. Các checkbox quyền ở trạng thái chỉ đọc, không tick / bỏ tick được

### TC_PQ_052 - Kiểm tra vai trò IT vận hành không có quyền "Xóa vai trò"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Icon / mục "Xóa vai trò" không hiển thị ở danh sách và màn Chi tiết vai trò

### TC_PQ_053 - Kiểm tra vai trò IT vận hành có quyền "Xem danh sách và chi tiết camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Quan sát Sidebar
  3. Click menu Quản lý camera trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý camera"
  2. Click menu mở màn hình Danh sách camera
  3. Link "Xem tất cả" ở Trang chủ điều hướng tới Danh sách camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_054 - Kiểm tra vai trò IT vận hành có quyền "Xem trực tiếp camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test" (đã gán camera đang hiệu lực)
  4. Tại khối Thông tin bé, click "Xem cam"
- **Kết quả mong muốn:**
  1. Link "Xem cam" hiển thị tại trường Camera kết nối
  2. Click "Xem cam" mở popup xem live camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_055 - Kiểm tra vai trò IT vận hành có quyền "Thêm camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #18 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý camera trên Sidebar
  3. Quan sát nút "Thêm camera"
- **Kết quả mong muốn:**
  1. Nút "Thêm camera" hiển thị trên màn Danh sách camera
  2. Click nút mở form Thêm camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_056 - Kiểm tra vai trò IT vận hành có quyền "Chỉnh sửa thông tin camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #19 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở thao tác Chỉnh sửa của camera "Cam 01 - Baby Room"
  4. Đóng form, không lưu
- **Kết quả mong muốn:**
  1. Thao tác Chỉnh sửa camera hiển thị
  2. Mở form Chỉnh sửa camera, trường Trạng thái chỉ cho chọn Active / Bảo trì
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_057 - Kiểm tra vai trò IT vận hành có quyền "Xem sơ đồ camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #20 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở chức năng Sơ đồ camera / Sơ đồ vị trí nôi
- **Kết quả mong muốn:**
  1. Mở được màn Sơ đồ camera hiển thị vị trí các camera / nôi
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_058 - Kiểm tra vai trò IT vận hành có quyền "Xem cấu hình gán camera"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #21 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Tại Trang chủ, click icon Gán tài khoản tại cột Tác vụ của camera "Cam 01 - Baby Room"
- **Kết quả mong muốn:**
  1. Icon Gán tài khoản hiển thị tại cột Tác vụ của Danh sách camera
  2. Click icon mở màn cấu hình gán camera, hiển thị TK chính được gán, khung giờ, thời hạn (nếu có)
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_059 - Kiểm tra vai trò IT vận hành có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)"

- **Nhóm:** Phân quyền - IT vận hành · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #22 (cột IT vận hành)
- **Tiền điều kiện:** Cấu hình vai trò IT vận hành đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản it.test01@momora.vn gán duy nhất vai trò IT vận hành, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Tại Trang chủ, click icon ⋮ tại cột Tác vụ của camera "Cam 01 - Baby Room" (đã gán)
  3. Quan sát các mục trong menu
  4. Click icon Gán tài khoản của camera chưa gán, quan sát các trường cấu hình
- **Kết quả mong muốn:**
  1. Menu ⋮ có mục "Đổi cam" và "Gỡ cam"
  2. Màn gán camera cho phép chọn TK chính, khung giờ, thời hạn và lưu
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_060 - Kiểm tra vai trò CSKH không có quyền "Xem danh sách và chi tiết tài khoản nhân viên"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #1 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu "Tài khoản nhân viên"

### TC_PQ_061 - Kiểm tra vai trò CSKH không thực hiện được "Thêm tài khoản nhân viên" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #2 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API tạo tài khoản nhân viên với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_062 - Kiểm tra vai trò CSKH không thực hiện được "Chỉnh sửa tài khoản nhân viên" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #3 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API cập nhật tài khoản nhân viên với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_063 - Kiểm tra vai trò CSKH không thực hiện được "Khóa / Mở khóa tài khoản nhân viên" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #4 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API khóa tài khoản nhân viên với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_064 - Kiểm tra vai trò CSKH không thực hiện được "Xóa tài khoản nhân viên" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #5 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API xóa tài khoản nhân viên với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_065 - Kiểm tra vai trò CSKH có quyền "Xem danh sách và chi tiết tài khoản khách hàng"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Quan sát nhóm menu Quản lý tài khoản trên Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Tài khoản khách hàng" trong nhóm "Quản lý tài khoản"
  2. Click menu mở màn hình "Danh sách khách hàng" có dữ liệu
  3. Click icon Xem chi tiết mở màn Chi tiết tài khoản khách hàng

### TC_PQ_066 - Kiểm tra vai trò CSKH có quyền "Thêm tài khoản khách hàng (chính, người thân)"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản người thân" hiển thị trên màn Danh sách khách hàng
  2. Click nút mở drawer "Thêm tài khoản người thân"

### TC_PQ_067 - Kiểm tra vai trò CSKH có quyền "Chỉnh sửa tài khoản khách hàng"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Chỉnh sửa"
  5. Click "Hủy" để đóng drawer
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Chỉnh sửa"
  2. Click "Chỉnh sửa" mở drawer "Chỉnh sửa tài khoản"

### TC_PQ_068 - Kiểm tra vai trò CSKH có quyền "Khóa / Mở khóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Trần Thị Mẹ Test" (Hoạt động)
  4. Click "Khóa tài khoản"
  5. Click "Hủy" trên popup
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Hoạt động có mục "Khóa tài khoản"
  2. Click mục mở popup "Khóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp quyền cho CSKH, SRS QLTK 2.5-2.6 chỉ ghi Super Admin

### TC_PQ_069 - Kiểm tra vai trò CSKH không có quyền "Xóa tài khoản khách hàng"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng tại dòng TK chính "Hoàng Thị Khóa Test" (Đã khóa)
- **Kết quả mong muốn:**
  1. Menu Tác vụ của dòng Đã khóa chỉ có "Chỉnh sửa", "Mở khóa tài khoản", không có mục "Xóa tài khoản"

### TC_PQ_070 - Kiểm tra vai trò CSKH không có quyền "Xem danh sách vai trò"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #11 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không hiển thị menu "Quản lý vai trò"

### TC_PQ_071 - Kiểm tra vai trò CSKH không thực hiện được "Thêm vai trò" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API tạo vai trò với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_072 - Kiểm tra vai trò CSKH không thực hiện được "Chỉnh sửa mô tả vai trò" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API cập nhật mô tả vai trò với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_073 - Kiểm tra vai trò CSKH không thực hiện được "Phân quyền cho vai trò" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API cập nhật danh sách quyền của vai trò với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_074 - Kiểm tra vai trò CSKH không thực hiện được "Xóa vai trò" qua API

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Lấy token phiên đăng nhập của CSKH
  3. Gọi trực tiếp API xóa vai trò với dữ liệu hợp lệ
- **Kết quả mong muốn:**
  1. API trả về lỗi không có quyền (HTTP 403 hoặc mã lỗi tương đương)
  2. Dữ liệu trên hệ thống không thay đổi
- **Ghi chú:** Vai trò không có quyền Xem của nhóm nên không vào được màn hình; kiểm tra chặn ở API. Cần tài liệu API từ Dev.

### TC_PQ_075 - Kiểm tra vai trò CSKH có quyền "Xem danh sách và chi tiết camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #16 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Quan sát Sidebar
  3. Click menu Quản lý camera trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu "Quản lý camera"
  2. Click menu mở màn hình Danh sách camera
  3. Link "Xem tất cả" ở Trang chủ điều hướng tới Danh sách camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_076 - Kiểm tra vai trò CSKH có quyền "Xem trực tiếp camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết tại dòng TK chính "Trần Thị Mẹ Test" (đã gán camera đang hiệu lực)
  4. Tại khối Thông tin bé, click "Xem cam"
- **Kết quả mong muốn:**
  1. Link "Xem cam" hiển thị tại trường Camera kết nối
  2. Click "Xem cam" mở popup xem live camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_077 - Kiểm tra vai trò CSKH không có quyền "Thêm camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #18 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý camera trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Thêm camera" không hiển thị trên màn Danh sách camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_078 - Kiểm tra vai trò CSKH có quyền "Chỉnh sửa thông tin camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #19 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở thao tác Chỉnh sửa của camera "Cam 01 - Baby Room"
  4. Đóng form, không lưu
- **Kết quả mong muốn:**
  1. Thao tác Chỉnh sửa camera hiển thị
  2. Mở form Chỉnh sửa camera, trường Trạng thái chỉ cho chọn Active / Bảo trì
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_079 - Kiểm tra vai trò CSKH có quyền "Xem sơ đồ camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #20 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở chức năng Sơ đồ camera / Sơ đồ vị trí nôi
- **Kết quả mong muốn:**
  1. Mở được màn Sơ đồ camera hiển thị vị trí các camera / nôi
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_080 - Kiểm tra vai trò CSKH có quyền "Xem cấu hình gán camera"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #21 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Tại Trang chủ, click icon Gán tài khoản tại cột Tác vụ của camera "Cam 01 - Baby Room"
- **Kết quả mong muốn:**
  1. Icon Gán tài khoản hiển thị tại cột Tác vụ của Danh sách camera
  2. Click icon mở màn cấu hình gán camera, hiển thị TK chính được gán, khung giờ, thời hạn (nếu có)
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_081 - Kiểm tra vai trò CSKH có quyền "Cấu hình xem camera (gán / gỡ camera, khung giờ, thời hạn)"

- **Nhóm:** Phân quyền - CSKH · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #22 (cột CSKH)
- **Tiền điều kiện:** Cấu hình vai trò CSKH đúng dữ liệu khởi tạo theo ma trận (chưa bị chỉnh sửa). Tài khoản cskh.test01@momora.vn gán duy nhất vai trò CSKH, trạng thái Hoạt động. Dữ liệu test: TK NV nv.hoatdong01@momora.vn (Hoạt động), nv.khoa01@momora.vn (Đã khóa); TK chính "Trần Thị Mẹ Test" (Hoạt động, đã gán "Cam 01 - Baby Room"), "Hoàng Thị Khóa Test" (Đã khóa); vai trò tùy chỉnh "Vai trò Kiểm thử 01" chưa gán tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Tại Trang chủ, click icon ⋮ tại cột Tác vụ của camera "Cam 01 - Baby Room" (đã gán)
  3. Quan sát các mục trong menu
  4. Click icon Gán tài khoản của camera chưa gán, quan sát các trường cấu hình
- **Kết quả mong muốn:**
  1. Menu ⋮ có mục "Đổi cam" và "Gỡ cam"
  2. Màn gán camera cho phép chọn TK chính, khung giờ, thời hạn và lưu
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_082 - Kiểm tra cột Số quyền của vai trò Super Admin trên Danh sách vai trò

- **Nhóm:** Phân quyền - Tổng số quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận dòng Tổng số quyền; SRS VT 1.4 #5
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Các vai trò ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Số quyền tại dòng "Super Admin"
- **Kết quả mong muốn:**
  1. Cột Số quyền hiển thị "22 Quyền"
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền", "45 quyền"... khác ma trận.

### TC_PQ_083 - Kiểm tra cột Số quyền của vai trò IT vận hành trên Danh sách vai trò

- **Nhóm:** Phân quyền - Tổng số quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận dòng Tổng số quyền; SRS VT 1.4 #5
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Các vai trò ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Số quyền tại dòng "IT vận hành"
- **Kết quả mong muốn:**
  1. Cột Số quyền hiển thị "18 Quyền"
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền", "45 quyền"... khác ma trận.

### TC_PQ_084 - Kiểm tra cột Số quyền của vai trò CSKH trên Danh sách vai trò

- **Nhóm:** Phân quyền - Tổng số quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận dòng Tổng số quyền; SRS VT 1.4 #5
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Các vai trò ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Số quyền tại dòng "CSKH"
- **Kết quả mong muốn:**
  1. Cột Số quyền hiển thị "10 Quyền"
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền", "45 quyền"... khác ma trận.

### TC_PQ_085 - Kiểm tra cột Số quyền của vai trò Khách hàng (chính) trên Danh sách vai trò

- **Nhóm:** Phân quyền - Tổng số quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận dòng Tổng số quyền; SRS VT 1.4 #5
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Các vai trò ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Số quyền tại dòng "Khách hàng (chính)"
- **Kết quả mong muốn:**
  1. Cột Số quyền hiển thị "7 Quyền"
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền", "45 quyền"... khác ma trận.

### TC_PQ_086 - Kiểm tra cột Số quyền của vai trò Khách hàng (người thân) trên Danh sách vai trò

- **Nhóm:** Phân quyền - Tổng số quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận dòng Tổng số quyền; SRS VT 1.4 #5
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn. Các vai trò ở cấu hình khởi tạo
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Số quyền tại dòng "Khách hàng (người thân)"
- **Kết quả mong muốn:**
  1. Cột Số quyền hiển thị "2 Quyền"
- **Ghi chú:** Chờ xác nhận Q-09: Figma hiển thị "128 quyền", "45 quyền"... khác ma trận.

### TC_PQ_087 - Kiểm tra email đăng nhập nhân viên là duy nhất toàn hệ thống

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #2 ràng buộc; SRS QLTK 1.2.4
- **Tiền điều kiện:** Đăng nhập bằng Super Admin. Tồn tại TK nhân viên nv.hoatdong01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click "Thêm tài khoản"
  4. Nhập Họ và tên "Nguyễn Văn Trùng Email", Email "NV.HoatDong01@momora.vn", SĐT "0901234590", chọn vai trò "Vai trò Kiểm thử 01"
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới Email đăng nhập: "Email đăng nhập đã được sử dụng. Vui lòng chọn email đăng nhập khác."
  2. Không tạo tài khoản mới
- **Ghi chú:** Chi tiết hơn ở file 05. Q-35: chưa rõ có so trùng với email TK khách hàng không.

### TC_PQ_088 - Kiểm tra không tự đổi vai trò của chính mình

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #3 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn; hệ thống có ≥2 Super Admin Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng sa.test01@momora.vn
  4. Quan sát trường Vai trò hệ thống, thử đổi sang "CSKH" và click "Lưu"
- **Kết quả mong muốn:**
  1. Không đổi được vai trò của chính mình (trường Vai trò bị khóa hoặc hệ thống báo lỗi khi Lưu)
  2. Vai trò của sa.test01 vẫn là Super Admin
- **Ghi chú:** Chờ xác nhận Q-03: SRS chưa mô tả cách chặn và câu thông báo.

### TC_PQ_089 - Kiểm tra không đổi vai trò của Super Admin hoạt động cuối cùng

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #3 ràng buộc
- **Tiền điều kiện:** Hệ thống chỉ còn 1 Super Admin Hoạt động là sa.test02@momora.vn (các Super Admin khác đã bị khóa). Người thực hiện: it.test01@momora.vn (IT vận hành)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng sa.test02@momora.vn
  4. Đổi Vai trò hệ thống sang "CSKH"
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống chặn, không đổi vai trò của Super Admin hoạt động cuối cùng
  2. sa.test02 vẫn là Super Admin
- **Ghi chú:** Chờ xác nhận Q-03.

### TC_PQ_090 - Kiểm tra không khóa được chính mình

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #4 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng Super Admin sa.test01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Quan sát dòng sa.test01@momora.vn
  4. Nếu có icon Khóa: click và xác nhận
- **Kết quả mong muốn:**
  1. Không khóa được tài khoản của chính mình (icon Khóa ẩn hoặc hệ thống báo lỗi)
  2. sa.test01 vẫn Hoạt động
- **Ghi chú:** Chờ xác nhận Q-03.

### TC_PQ_091 - Kiểm tra không khóa được Super Admin hoạt động cuối cùng

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #4 ràng buộc
- **Tiền điều kiện:** Hệ thống chỉ còn 1 Super Admin Hoạt động là sa.test02@momora.vn. Người thực hiện it.test01@momora.vn (IT vận hành)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Khóa tại dòng sa.test02@momora.vn
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Hệ thống chặn, không khóa Super Admin hoạt động cuối cùng
  2. sa.test02 vẫn Hoạt động
- **Ghi chú:** Chờ xác nhận Q-03.

### TC_PQ_092 - Kiểm tra chỉ xóa được tài khoản nhân viên Đã khóa

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #5 ràng buộc; SRS QLTK 1.6.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin. nv.hoatdong01@momora.vn Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Quan sát cột Tác vụ tại dòng nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Không có icon Xóa ở dòng tài khoản Hoạt động
- **Ghi chú:** Figma hiển thị icon Xóa mờ thay vì ẩn (Q-24).

### TC_PQ_093 - Kiểm tra thêm tài khoản khách hàng chính phải khớp hồ sơ MySpa theo SĐT

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #7 ràng buộc; SRS QLTK 2.1.2
- **Tiền điều kiện:** Đăng nhập bằng CSKH cskh.test01@momora.vn. Hồ sơ MySpa có mẹ SĐT 0901000050
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Tìm lối thêm tài khoản khách hàng chính trên Web
- **Kết quả mong muốn:**
  1. Theo SRS: Web không có chức năng tạo TK chính (TK chính đồng bộ từ MySpa); chỉ có nút "Thêm tài khoản người thân"
- **Ghi chú:** Chờ xác nhận Q-07: ma trận ghi có quyền thêm TK chính, khớp MySpa theo SĐT.

### TC_PQ_094 - Kiểm tra mỗi TK chính liên kết tối đa 5 người thân

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7, #23 ràng buộc; SRS QLTK 2.3.2
- **Tiền điều kiện:** Đăng nhập bằng CSKH. TK chính "Vũ Thị Đủ Phụ" đã có 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Thứ Sáu", SĐT "0902000060", chọn Liên kết "Vũ Thị Đủ Phụ", Mối quan hệ "Bố"
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Liên kết: "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."
  2. Không tạo tài khoản
- **Ghi chú:** Chi tiết ở file 12.

### TC_PQ_095 - Kiểm tra gỡ liên kết người thân thì tài khoản người thân bị khóa và mất quyền xem camera

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #8 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH. TK chính "Trần Thị Mẹ Test" đã gán "Cam 01 - Baby Room", có TK phụ "Nguyễn Văn Bố Test" Hoạt động chỉ liên kết với TK chính này
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Mở Chỉnh sửa TK chính "Trần Thị Mẹ Test"
  4. Gỡ TK phụ "Nguyễn Văn Bố Test" khỏi danh sách liên kết
  5. Click "Lưu"
  6. Mở rộng dòng / tìm "Nguyễn Văn Bố Test" trong danh sách
- **Kết quả mong muốn:**
  1. TK phụ "Nguyễn Văn Bố Test" chuyển trạng thái Đã khóa
  2. TK phụ không còn quyền xem Cam 01 - Baby Room trên App
- **Ghi chú:** Chờ xác nhận Q-05: SRS không mô tả việc khóa khi gỡ liên kết; TK phụ bắt buộc có ≥1 liên kết.

### TC_PQ_096 - Kiểm tra khóa TK chính thì khóa toàn bộ người thân cùng Mã gia đình

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9 ràng buộc; SRS QLTK 2.5
- **Tiền điều kiện:** Đăng nhập bằng CSKH. TK chính "Trần Thị Mẹ Test" (FAM-TEST-01) có 2 TK phụ Hoạt động cùng Mã gia đình
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Tác vụ tại dòng "Trần Thị Mẹ Test" > "Khóa tài khoản"
  4. Click "Khóa tài khoản" trên popup
  5. Mở rộng dòng TK chính
- **Kết quả mong muốn:**
  1. TK chính chuyển Đã khóa
  2. Cả 2 TK phụ cùng Mã gia đình FAM-TEST-01 chuyển Đã khóa
- **Ghi chú:** Q-06: TK phụ liên kết nhiều TK chính.

### TC_PQ_097 - Kiểm tra chỉ xóa được tài khoản khách hàng Đã khóa

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 ràng buộc; SRS QLTK 2.7.1
- **Tiền điều kiện:** Đăng nhập bằng IT vận hành it.test01@momora.vn. TK chính "Trần Thị Mẹ Test" Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Tác vụ tại dòng TK chính Hoạt động "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Xóa tài khoản"

### TC_PQ_098 - Kiểm tra xóa TK chính Đã khóa còn người thân liên kết

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10 ràng buộc; SRS QLTK 2.7
- **Tiền điều kiện:** Đăng nhập bằng IT vận hành. TK chính "Hoàng Thị Khóa Test" Đã khóa, còn 1 TK phụ liên kết
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Tác vụ tại dòng "Hoàng Thị Khóa Test" > "Xóa tài khoản"
  4. Click "Xóa tài khoản" trên popup
- **Kết quả mong muốn:**
  1. Theo SRS: TK chính bị xóa, TK phụ liên kết bị xóa theo
- **Ghi chú:** Chờ xác nhận Q-02: ma trận chỉ cho xóa TK chính khi không còn người thân liên kết (kết quả sẽ là bị chặn).

### TC_PQ_099 - Kiểm tra tên vai trò mới không trùng tên vai trò hệ thống

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #12 ràng buộc; SRS VT 3.3
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click "Thêm vai trò"
  4. Nhập Tên vai trò "super admin", chọn 1 quyền bất kỳ
  5. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Tên vai trò đã tồn tại."
  2. Không tạo vai trò
- **Ghi chú:** Chi tiết ở file 19.

### TC_PQ_100 - Kiểm tra không đổi được tên vai trò "Super Admin"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Click "Chỉnh sửa"
  5. Quan sát trường Tên vai trò
- **Kết quả mong muốn:**
  1. Trường Tên vai trò ở trạng thái chỉ đọc
  2. Trường Mô tả vai trò cho phép sửa

### TC_PQ_101 - Kiểm tra không đổi được tên vai trò "Khách hàng (chính)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Khách hàng (chính)"
  4. Click "Chỉnh sửa"
  5. Quan sát trường Tên vai trò
- **Kết quả mong muốn:**
  1. Trường Tên vai trò ở trạng thái chỉ đọc
  2. Trường Mô tả vai trò cho phép sửa

### TC_PQ_102 - Kiểm tra không đổi được tên vai trò "Khách hàng (người thân)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #13 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Khách hàng (người thân)"
  4. Click "Chỉnh sửa"
  5. Quan sát trường Tên vai trò
- **Kết quả mong muốn:**
  1. Trường Tên vai trò ở trạng thái chỉ đọc
  2. Trường Mô tả vai trò cho phép sửa

### TC_PQ_103 - Kiểm tra không phân quyền được cho vai trò "Super Admin"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Super Admin"
  4. Click "Chỉnh sửa"
  5. Thử tick / bỏ tick 1 checkbox quyền
- **Kết quả mong muốn:**
  1. Các checkbox quyền ở trạng thái chỉ đọc, không thay đổi được

### TC_PQ_104 - Kiểm tra không phân quyền được cho vai trò "Khách hàng (chính)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Khách hàng (chính)"
  4. Click "Chỉnh sửa"
  5. Thử tick / bỏ tick 1 checkbox quyền
- **Kết quả mong muốn:**
  1. Các checkbox quyền ở trạng thái chỉ đọc, không thay đổi được

### TC_PQ_105 - Kiểm tra phân quyền cho vai trò "Khách hàng (người thân)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 ràng buộc; SRS VT 1.1, 4.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Khách hàng (người thân)"
  4. Click "Chỉnh sửa"
  5. Thử tick / bỏ tick 1 checkbox quyền App Khách hàng
- **Kết quả mong muốn:**
  1. Theo SRS VT 4.1 và ma trận #14: checkbox quyền chỉ đọc
- **Ghi chú:** Chờ xác nhận Q-04: SRS VT 1.1 lại cho phép sửa danh sách quyền của vai trò này.

### TC_PQ_106 - Kiểm tra không phân quyền được cho vai trò của chính mình

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #14 ràng buộc
- **Tiền điều kiện:** Tài khoản sa.vaitro@momora.vn có vai trò tùy chỉnh "Vai trò Quản trị phụ" được cấp quyền #11-#15
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.vaitro@momora.vn (Vai trò Quản trị phụ)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click tên vai trò "Vai trò Quản trị phụ"
  4. Click "Chỉnh sửa"
  5. Thử bỏ tick 1 quyền
- **Kết quả mong muốn:**
  1. Không thay đổi được danh sách quyền của vai trò mình đang được gán
- **Ghi chú:** Chờ xác nhận Q-03: SRS VT không có ràng buộc này.

### TC_PQ_107 - Kiểm tra chỉ xóa được vai trò không gán cho tài khoản nào

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 ràng buộc; SRS VT 5.2
- **Tiền điều kiện:** Đăng nhập bằng Super Admin. "Vai trò Kiểm thử 02" đang gán cho 1 tài khoản
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click icon Xóa tại dòng "Vai trò Kiểm thử 02"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Không thể xóa vai trò Vai trò Kiểm thử 02 vì đang được gán cho 1 tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa."
  2. Vai trò không bị xóa
- **Ghi chú:** Chi tiết ở file 21.

### TC_PQ_108 - Kiểm tra không xóa được vai trò "Super Admin"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 ràng buộc; SRS VT 5.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ tại dòng "Super Admin"
  4. Click tên "Super Admin", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Không có icon / mục Xóa ở danh sách
  2. Màn Chi tiết không có nút Xóa
- **Ghi chú:** Figma hiển thị icon Xóa mờ thay vì ẩn (Q-24).

### TC_PQ_109 - Kiểm tra không xóa được vai trò "Khách hàng (chính)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 ràng buộc; SRS VT 5.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ tại dòng "Khách hàng (chính)"
  4. Click tên "Khách hàng (chính)", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Không có icon / mục Xóa ở danh sách
  2. Màn Chi tiết không có nút Xóa
- **Ghi chú:** Figma hiển thị icon Xóa mờ thay vì ẩn (Q-24).

### TC_PQ_110 - Kiểm tra không xóa được vai trò "Khách hàng (người thân)"

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #15 ràng buộc; SRS VT 5.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Quan sát cột Tác vụ tại dòng "Khách hàng (người thân)"
  4. Click tên "Khách hàng (người thân)", quan sát màn Chi tiết
- **Kết quả mong muốn:**
  1. Không có icon / mục Xóa ở danh sách
  2. Màn Chi tiết không có nút Xóa
- **Ghi chú:** Figma hiển thị icon Xóa mờ thay vì ẩn (Q-24).

### TC_PQ_111 - Kiểm tra nhân viên xem trực tiếp camera không bị giới hạn khung giờ của khách hàng

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH cskh.test01@momora.vn. Camera "Cam 01 - Baby Room" Active, gán cho TK chính có khung giờ 08:00-10:00; thời điểm test ngoài khung giờ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Mở xem trực tiếp camera "Cam 01 - Baby Room" (từ Chi tiết TK khách hàng > "Xem cam")
- **Kết quả mong muốn:**
  1. Popup live hiển thị hình ảnh camera, không bị tạm ngưng theo khung giờ của khách hàng
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_112 - Kiểm tra nhân viên xem trực tiếp camera không bị giới hạn thời hạn của khách hàng

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH. Thời hạn hiệu lực gán của khách hàng đã kết thúc
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Mở xem trực tiếp camera đã hết thời hạn gán của khách hàng
- **Kết quả mong muốn:**
  1. Popup live vẫn hiển thị hình ảnh camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_113 - Kiểm tra tự dừng xem trực tiếp sau 10 phút xem liên tục

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #17 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH. Camera Active
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Mở popup xem trực tiếp camera
  3. Để popup mở liên tục, không thao tác, theo dõi tới phút thứ 9:59 và 10:00
- **Kết quả mong muốn:**
  1. Ở phút 9:59 luồng vẫn phát
  2. Sau đủ 10 phút luồng tự dừng
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma. Chưa có mô tả thông báo / nút xem tiếp khi tự dừng.

### TC_PQ_114 - Kiểm tra Tên camera và Mã thiết bị là duy nhất

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #18 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng IT vận hành. Đã có camera "Cam 01 - Baby Room", mã thiết bị CS-7729-BN
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click menu Quản lý camera trên Sidebar
  3. Thêm camera mới với Tên "cam 01 - baby room" và Mã thiết bị "CS-7729-BN"
  4. Lưu
- **Kết quả mong muốn:**
  1. Hệ thống báo lỗi trùng Tên camera / Mã thiết bị, không tạo camera
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_115 - Kiểm tra chỉnh sửa camera chỉ chọn được trạng thái Active / Bảo trì

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #19 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH. Camera "Cam 01 - Baby Room" Active
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click menu Quản lý camera trên Sidebar
  3. Mở Chỉnh sửa camera "Cam 01 - Baby Room"
  4. Mở dropdown Trạng thái
- **Kết quả mong muốn:**
  1. Dropdown chỉ có Active và Bảo trì, không có Offline
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_116 - Kiểm tra người có quyền Chỉnh sửa camera nhận thông báo camera mất kết nối

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Trung bình · **Tham chiếu:** Ma trận #19 ràng buộc
- **Tiền điều kiện:** Tài khoản cskh.test01 (có quyền #19) và tài khoản vai trò tùy chỉnh không có quyền #19 cùng đăng nhập
- **Bước kiểm thử:**
  1. Đăng nhập Web bằng cskh.test01@momora.vn (trình duyệt A) và nv.pq06@momora.vn không có quyền #19 (trình duyệt B)
  2. Ngắt kết nối camera "Cam 01 - Baby Room" để hệ thống chuyển sang Offline
  3. Quan sát mục Thông báo ở 2 trình duyệt
- **Kết quả mong muốn:**
  1. Trình duyệt A nhận thông báo camera mất kết nối
  2. Trình duyệt B không nhận thông báo
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_117 - Kiểm tra 1 camera chỉ gán cho 1 TK chính trong 1 khoảng thời gian

- **Nhóm:** Phân quyền - Ràng buộc · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #22 ràng buộc
- **Tiền điều kiện:** Đăng nhập bằng CSKH. "Cam 01 - Baby Room" đang gán cho TK chính A từ 01/11/2026 đến 30/11/2026
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Mở màn gán camera "Cam 01 - Baby Room"
  3. Gán cho TK chính B với thời hạn 15/11/2026 - 20/11/2026 (chồng lấn)
  4. Lưu
- **Kết quả mong muốn:**
  1. Hệ thống chặn, báo lỗi camera đã được gán trong khoảng thời gian này
- **Ghi chú:** Chờ SRS Quản lý camera / Gán camera: tên màn, tên nút đang giả định theo ma trận và tên frame Figma.

### TC_PQ_118 - Kiểm tra vai trò chỉ có quyền Xem danh sách tài khoản khách hàng

- **Nhóm:** Phân quyền - Vai trò tùy chỉnh · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6; SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin đã tạo "Vai trò Chỉ Xem KH" chỉ có quyền #6 và gán cho nv.pq06@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq06@momora.vn (Vai trò Chỉ Xem KH)
  2. Quan sát Sidebar
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click Tác vụ tại dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Sidebar chỉ có nhóm "Quản lý tài khoản > Tài khoản khách hàng" (không có Tài khoản nhân viên, Quản lý vai trò, Quản lý camera)
  2. Không có nút "Thêm tài khoản người thân"
  3. Menu Tác vụ không có Chỉnh sửa / Khóa / Xóa

### TC_PQ_119 - Kiểm tra chọn quyền thao tác thì tự chọn quyền Xem danh sách của nhóm

- **Nhóm:** Phân quyền - Vai trò tùy chỉnh · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click "Thêm vai trò"
  4. Tick quyền "Xóa tài khoản khách hàng"
  5. Quan sát quyền "Xem danh sách và chi tiết tài khoản khách hàng"
- **Kết quả mong muốn:**
  1. Quyền "Xem danh sách và chi tiết tài khoản khách hàng" tự động được chọn
  2. Checkbox nhóm "Quản lý TK khách hàng" ở trạng thái chọn một phần
- **Ghi chú:** Chi tiết ở file 19.

### TC_PQ_120 - Kiểm tra bỏ quyền Xem danh sách thì bỏ toàn bộ quyền của nhóm

- **Nhóm:** Phân quyền - Vai trò tùy chỉnh · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.4 #3
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click "Thêm vai trò"
  4. Tick checkbox nhóm "Quản lý TK nhân viên"
  5. Bỏ tick "Xem danh sách và chi tiết tài khoản nhân viên"
- **Kết quả mong muốn:**
  1. Toàn bộ 5 quyền nhóm "Quản lý TK nhân viên" bị bỏ chọn
  2. Checkbox nhóm ở trạng thái không chọn

### TC_PQ_121 - Kiểm tra không cho phân quyền đồng thời nhóm quyền nhân viên và nhóm quyền App Khách hàng

- **Nhóm:** Phân quyền - Vai trò tùy chỉnh · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 3.1
- **Tiền điều kiện:** Đăng nhập bằng Super Admin
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý vai trò trên Sidebar
  3. Click "Thêm vai trò"
  4. Tick quyền "Xem danh sách vai trò"
  5. Tick quyền App Khách hàng "Xem camera"
  6. Nhập tên "Vai trò Trộn Nhóm" và click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không cho lưu vai trò có cả quyền nhân viên và quyền App Khách hàng
- **Ghi chú:** Chờ xác nhận Q-21: chưa rõ chặn bằng disable nhóm còn lại hay báo lỗi.

### TC_PQ_122 - Kiểm tra tài khoản có vai trò chỉ gồm quyền App Khách hàng đăng nhập Web

- **Nhóm:** Phân quyền - Vai trò tùy chỉnh · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS chung - Môi trường; SRS VT 3.1
- **Tiền điều kiện:** Tài khoản nv.app01@momora.vn được gán vai trò tùy chỉnh "Vai trò Kiểm thử App KH" chỉ có quyền App Khách hàng
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora, click "Đăng nhập với Google", chọn nv.app01@momora.vn
- **Kết quả mong muốn:**
  1. Không vào được Web quản trị (chỉ tài khoản nhân viên được đăng nhập Web)
- **Ghi chú:** Chờ xác nhận Q-53, Q-30: chưa rõ có được tạo vai trò như vậy và câu thông báo.

### TC_PQ_123 - Kiểm tra quyền của tài khoản có nhiều vai trò là hợp các quyền

- **Nhóm:** Phân quyền - Nhiều vai trò · **Ưu tiên:** Cao · **Tham chiếu:** Figma drawer Sửa NV (vai trò multi-select)
- **Tiền điều kiện:** nv.pq10@momora.vn được gán 2 vai trò: "CSKH" và "Vai trò Kiểm thử 01" (chỉ có quyền #1)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq10@momora.vn (CSKH + Vai trò Kiểm thử 01)
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị cả "Tài khoản nhân viên" (từ Vai trò Kiểm thử 01) và "Tài khoản khách hàng", "Quản lý camera" (từ CSKH)
- **Ghi chú:** Chờ xác nhận Q-23: giả định quyền = hợp các vai trò.

### TC_PQ_124 - Kiểm tra bỏ 1 vai trò khỏi tài khoản nhiều vai trò

- **Nhóm:** Phân quyền - Nhiều vai trò · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 1.3
- **Tiền điều kiện:** nv.pq10@momora.vn được gán 2 vai trò "CSKH" và "Vai trò Kiểm thử 01"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Click icon Chỉnh sửa tại dòng nv.pq10@momora.vn
  4. Bỏ vai trò "Vai trò Kiểm thử 01", click "Lưu"
  5. Đăng nhập lại bằng nv.pq10@momora.vn, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không còn "Tài khoản nhân viên"
  2. Vẫn còn "Tài khoản khách hàng", "Quản lý camera"
- **Ghi chú:** Chờ xác nhận Q-23.

### TC_PQ_125 - Kiểm tra bỏ quyền có hiệu lực khi tải lại trang

- **Nhóm:** Phân quyền - Hiệu lực thay đổi · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1 điều kiện đầu ra
- **Tiền điều kiện:** nv.pq11@momora.vn có vai trò "Vai trò Kiểm thử 03" gồm quyền #6, #7; đang mở màn Danh sách khách hàng ở trình duyệt B
- **Bước kiểm thử:**
  1. Trình duyệt A: đăng nhập Super Admin, Chỉnh sửa "Vai trò Kiểm thử 03" bỏ quyền #7, click "Lưu"
  2. Trình duyệt B: quan sát nút "Thêm tài khoản người thân" trước khi tải lại
  3. Trình duyệt B: nhấn F5
- **Kết quả mong muốn:**
  1. Sau khi F5: nút "Thêm tài khoản người thân" không còn hiển thị

### TC_PQ_126 - Kiểm tra thêm quyền có hiệu lực khi chuyển màn hình kế tiếp

- **Nhóm:** Phân quyền - Hiệu lực thay đổi · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1 điều kiện đầu ra
- **Tiền điều kiện:** nv.pq11@momora.vn có vai trò "Vai trò Kiểm thử 03" gồm quyền #6; đang ở Trang chủ ở trình duyệt B
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin thêm quyền #11 cho "Vai trò Kiểm thử 03", click "Lưu"
  2. Trình duyệt B: click menu Tài khoản khách hàng (chuyển màn)
  3. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị thêm menu "Quản lý vai trò"

### TC_PQ_127 - Kiểm tra thao tác khi quyền bị thu hồi trong lúc đang mở chức năng

- **Nhóm:** Phân quyền - Hiệu lực thay đổi · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1
- **Tiền điều kiện:** nv.pq11@momora.vn đang mở drawer "Thêm tài khoản người thân"; Super Admin vừa bỏ quyền #7 của vai trò
- **Bước kiểm thử:**
  1. Trình duyệt B: nhập dữ liệu hợp lệ trong drawer đang mở
  2. Click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống không tạo tài khoản, báo không có quyền thực hiện
- **Ghi chú:** Chờ xác nhận Q-56: chưa có câu thông báo.

### TC_PQ_128 - Kiểm tra đổi vai trò của tài khoản có hiệu lực khi tải lại trang

- **Nhóm:** Phân quyền - Hiệu lực thay đổi · **Ưu tiên:** Cao · **Tham chiếu:** SRS VT 4.1; SRS QLTK 1.3
- **Tiền điều kiện:** nv.pq12@momora.vn có vai trò "CSKH", đang đăng nhập
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin sửa tài khoản nv.pq12 đổi vai trò từ "CSKH" sang "IT vận hành", click "Lưu"
  2. Trình duyệt B: nhấn F5
  3. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị thêm "Tài khoản nhân viên", "Quản lý vai trò" theo quyền của IT vận hành

### TC_PQ_129 - Kiểm tra tài khoản chưa có vai trò được gán vai trò

- **Nhóm:** Phân quyền - Hiệu lực thay đổi · **Ưu tiên:** Cao · **Tham chiếu:** SRS ĐN 1.1.2
- **Tiền điều kiện:** Tài khoản tự tạo nv.moi01@momora.vn chưa có vai trò, đang ở Trang chủ
- **Bước kiểm thử:**
  1. Trình duyệt A: Super Admin gán vai trò "CSKH" cho nv.moi01
  2. Trình duyệt B: nhấn F5
- **Kết quả mong muốn:**
  1. Không còn thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."
  2. Sidebar hiển thị menu theo quyền CSKH

### TC_PQ_130 - Kiểm tra tài khoản Super Admin vào được Trang chủ

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #2
- **Tiền điều kiện:** Tài khoản sa.test01@momora.vn (Super Admin) Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
- **Kết quả mong muốn:**
  1. Hệ thống chuyển vào Trang chủ, header hiển thị "Xin chào, [Họ và tên]!"

### TC_PQ_131 - Kiểm tra tài khoản Super Admin đăng xuất được

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #5
- **Tiền điều kiện:** Tài khoản sa.test01@momora.vn (Super Admin) đang đăng nhập
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn (Super Admin)
  2. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Kết thúc phiên, chuyển về màn Đăng nhập

### TC_PQ_132 - Kiểm tra tài khoản IT vận hành vào được Trang chủ

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #2
- **Tiền điều kiện:** Tài khoản it.test01@momora.vn (IT vận hành) Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
- **Kết quả mong muốn:**
  1. Hệ thống chuyển vào Trang chủ, header hiển thị "Xin chào, [Họ và tên]!"

### TC_PQ_133 - Kiểm tra tài khoản IT vận hành đăng xuất được

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #5
- **Tiền điều kiện:** Tài khoản it.test01@momora.vn (IT vận hành) đang đăng nhập
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test01@momora.vn (IT vận hành)
  2. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Kết thúc phiên, chuyển về màn Đăng nhập

### TC_PQ_134 - Kiểm tra tài khoản CSKH vào được Trang chủ

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #2
- **Tiền điều kiện:** Tài khoản cskh.test01@momora.vn (CSKH) Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
- **Kết quả mong muốn:**
  1. Hệ thống chuyển vào Trang chủ, header hiển thị "Xin chào, [Họ và tên]!"

### TC_PQ_135 - Kiểm tra tài khoản CSKH đăng xuất được

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #5
- **Tiền điều kiện:** Tài khoản cskh.test01@momora.vn (CSKH) đang đăng nhập
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Kết thúc phiên, chuyển về màn Đăng nhập

### TC_PQ_136 - Kiểm tra tài khoản chưa có vai trò vào được Trang chủ

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #2
- **Tiền điều kiện:** Tài khoản nv.moi02@momora.vn (chưa có vai trò) Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn (chưa có vai trò)
- **Kết quả mong muốn:**
  1. Hệ thống chuyển vào Trang chủ, header hiển thị "Xin chào, [Họ và tên]!"

### TC_PQ_137 - Kiểm tra tài khoản chưa có vai trò đăng xuất được

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định #5
- **Tiền điều kiện:** Tài khoản nv.moi02@momora.vn (chưa có vai trò) đang đăng nhập
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn (chưa có vai trò)
  2. Click icon "Đăng xuất" trên Sidebar
- **Kết quả mong muốn:**
  1. Kết thúc phiên, chuyển về màn Đăng nhập

### TC_PQ_138 - Kiểm tra chức năng mặc định "Tài khoản của tôi" trên Web quản trị

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Thấp · **Tham chiếu:** Ma trận - Chức năng mặc định
- **Tiền điều kiện:** Tài khoản CSKH cskh.test01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Tìm lối vào "Tài khoản của tôi"
- **Kết quả mong muốn:**
  1. Ghi nhận "Tài khoản của tôi" có / không có trên Web và đối chiếu với câu trả lời Q-22
- **Ghi chú:** Chờ xác nhận Q-22: Web đăng nhập Google SSO nên có thể chức năng này chỉ áp dụng cho App.

### TC_PQ_139 - Kiểm tra chức năng mặc định "Đổi mật khẩu" trên Web quản trị

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Thấp · **Tham chiếu:** Ma trận - Chức năng mặc định
- **Tiền điều kiện:** Tài khoản CSKH cskh.test01@momora.vn
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test01@momora.vn (CSKH)
  2. Tìm lối vào "Đổi mật khẩu"
- **Kết quả mong muốn:**
  1. Ghi nhận "Đổi mật khẩu" có / không có trên Web và đối chiếu với câu trả lời Q-22
- **Ghi chú:** Chờ xác nhận Q-22: Web đăng nhập Google SSO nên có thể chức năng này chỉ áp dụng cho App.

### TC_PQ_140 - Kiểm tra chức năng mặc định "Quên mật khẩu" trên Web quản trị

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Thấp · **Tham chiếu:** Ma trận - Chức năng mặc định
- **Tiền điều kiện:** Tài khoản CSKH cskh.test01@momora.vn
- **Bước kiểm thử:**
  1. Truy cập màn Đăng nhập Web quản trị Momora
  2. Tìm lối vào "Quên mật khẩu"
- **Kết quả mong muốn:**
  1. Ghi nhận "Quên mật khẩu" có / không có trên Web và đối chiếu với câu trả lời Q-22
- **Ghi chú:** Chờ xác nhận Q-22: Web đăng nhập Google SSO nên có thể chức năng này chỉ áp dụng cho App.

### TC_PQ_141 - Kiểm tra tài khoản Khách hàng (chính) không đăng nhập được Web quản trị

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định (KH thao tác trên App); SRS chung - Môi trường
- **Tiền điều kiện:** Tồn tại tài khoản Khách hàng (chính) Hoạt động có email Google kh.chinh.test@gmail.com
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora
  2. Click "Đăng nhập với Google", chọn kh.chinh.test@gmail.com
- **Kết quả mong muốn:**
  1. Hiển thị thông báo "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Không vào được Web quản trị
- **Ghi chú:** Q-30: trường hợp email KH thuộc tổ chức Momora chưa có câu thông báo.

### TC_PQ_142 - Kiểm tra tài khoản Khách hàng (người thân) không đăng nhập được Web quản trị

- **Nhóm:** Phân quyền - Chức năng mặc định · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận - Chức năng mặc định (KH thao tác trên App); SRS chung - Môi trường
- **Tiền điều kiện:** Tồn tại tài khoản Khách hàng (người thân) Hoạt động có email Google kh.phu.test@gmail.com
- **Bước kiểm thử:**
  1. Truy cập Web quản trị Momora
  2. Click "Đăng nhập với Google", chọn kh.phu.test@gmail.com
- **Kết quả mong muốn:**
  1. Hiển thị thông báo "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Không vào được Web quản trị
- **Ghi chú:** Q-30: trường hợp email KH thuộc tổ chức Momora chưa có câu thông báo.
