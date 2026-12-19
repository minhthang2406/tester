# EP2 - Epic 2: Trang chủ - cập nhật thời gian thực, trạng thái camera, card thống kê, bảng camera

> Module: **Epic 2 - Trang chủ** · Tổng: **148** testcase · File Excel: `epic_2_trang_chu.xlsx` · Sinh từ `_source/epic_2_trang_chu.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/testcases_from_ai_team/epic-2-test-cases.md; SRS Đăng nhập v1.2 mục 2 (Trang chủ); Figma node 398:10672, 401:28970

**Tóm tắt:** Trang chủ Web quản trị Momora hiển thị 3 card thống kê (Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động) và bảng Danh sách camera (Tên camera, Trạng thái) có sắp xếp, phân trang, tự cập nhật thời gian thực khi camera đổi trạng thái hoặc quyền thay đổi. Bộ test gồm nhóm K của Epic 2 đã chuẩn hóa sang ngôn ngữ người dùng, tách nhỏ, cộng các test case bổ sung từ bộ chức năng.

**Giả định:**

1. Epic 2 chỉ kiểm trên giao diện Web. Các thao tác không có màn ở giai đoạn này (làm camera mất kết nối / kết nối lại, chuyển chế độ Bảo trì, thêm/xóa camera, thêm TK khách hàng chính, gán/gỡ quyền, khóa tài khoản) do Dev hoặc tester giả lập; ghi chú trong từng TC.
2. Bộ dữ liệu chuẩn: 25 camera "Camera Thử 01"…"Camera Thử 25", mã thiết bị stream-test-NN hiển thị ở dòng phụ; 18 Hoạt động, 4 Không hoạt động (02, 09, 17, 24), 3 Bảo trì (03, 04, 12). Camera Thử 03 và 12 trực tuyến, Camera Thử 04 ngoại tuyến (cùng chế độ Bảo trì).
3. Thứ tự bảng mong đợi ở 10 dòng/trang: Trang 1: 02, 09, 17, 24, 01, 03, 04, 05, 06, 07; Trang 2: 08, 10, 11, 12, 13, 14, 15, 16, 18, 19; Trang 3: 20, 21, 22, 23, 25 (đều là Camera Thử NN).
4. Bộ sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính (stream-sx-14, KHĐ), Đồi Thông (sx-13, KHĐ), an khang (sx-12), Ăng Ten (sx-11), Ấm Áp (sx-10), bình minh (sx-08), Bình Minh (sx-09), Cầu Thang (sx-16, Bảo trì), Dương Liễu (sx-07), Đông Hà (sx-06), Em Bé (sx-05), Êm Đềm (sx-04), Ốc Đảo (sx-03), yên bình (sx-02), ZEN (sx-01). Thứ tự mong đợi: đúng như liệt kê.
5. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào.
6. TK khách hàng: Khách Thử 01, 02, 03 (TK chính Hoạt động), Khách Thử 04 (TK chính Đã khóa), Khách Thử 05, 06 (TK phụ liên kết Khách Thử 01). Card Tài khoản khách hàng mong đợi: 03.
7. Tài khoản nhân viên (domain @momora.vn theo bộ chức năng): sa.test01 (Super Admin), nv.cam (chỉ quyền Xem camera), nv.kh (chỉ quyền Xem TK khách hàng), nv.chuaquyen (chưa có vai trò), nv.tam (chỉ quyền Xem camera, dùng cho test khóa / gỡ quyền).
8. Trạng thái camera hiển thị theo hai trục (kết nối, chế độ vận hành): Bảo trì được ưu tiên hiển thị; camera Bảo trì không tính vào hai card camera (trả lời Q-26).
9. Kết quả mong muốn viết theo Epic; chỗ khác SRS/Figma ghi trong cột Ghi chú "Chờ xác nhận M.. / Q-.." (xem pdr/review_testcases_ai_team.md).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-10; Q-11; Q-26; Q-27; Q-28; Q-32; Q-62; Q-63; Q-64; Q-65; Q-67

**Test case của file gốc không đưa vào (nhóm X, B theo review):**

- DB / migration / ràng buộc dữ liệu (nhóm X): TC-2.2-01, 02, 04
- Đọc code / mã nguồn (nhóm X): TC-2.1-01; TC-2.2-06, 18; TC-2.3-05; TC-2.4-18, 27
- CI / lint / nhánh thử của Dev (nhóm X): TC-2.2-07; TC-2.3-24
- Cấu hình / dữ liệu seed (nhóm X): TC-2.1-23, 25; TC-2.3-25
- Luồng sự kiện thời gian thực, kết nối lại, làm mới dự phòng (nhóm B): TC-2.1-02, 03, 04, 05, 06, 07, 08, 09, 10, 14, 15, 16, 17, 19, 20, 21, 22, 24
- Webhook Ant Media, trạng thái camera, thứ tự sự kiện, phát sự kiện thêm/xóa camera (nhóm B): TC-2.2-03, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31
- Kiểm số liệu và quyền ở mức dữ liệu trả về (nhóm B): TC-2.3-02, 04, 09; TC-2.4-03, 04 (phần giao diện của TC-2.3-02, 2.4-03, 2.4-04 đã được viết lại ở mức người dùng trong các TC bổ sung)

**Thống kê:** Cao 39 · Trung bình 61 · Thấp 48

## Danh sách

| Mã TC | Nhóm | Mô tả | Các bước thực hiện | Kết quả mong muốn | Ưu tiên |
|---|---|---|---|---|---|
| TC_EP2_001 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra dữ liệu Trang chủ tự cập nhật, không bị tải lại trang và giữ nguyên trang đang xem khi camera mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 10 dòng/trang, click nút > để sang trang 2 của bảng Danh sách camera<br>3. Cuộn trang xuống cuối rồi cuộn lên vị trí giữa trang<br>4. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>5. Không thao tác, quan sát Trang chủ | 1. Dữ liệu card và bảng tự cập nhật, không phải bấm F5<br>2. Trình duyệt không tải lại trang (không có hiện tượng trang nháy trắng)<br>3. Bảng vẫn ở trang 2 và vị trí cuộn trang được giữ nguyên | Cao |
| TC_EP2_002 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra card Camera hoạt động và Camera không hoạt động tự đổi số khi camera mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát 2 card camera trên Trang chủ | 1. Card Camera hoạt động tự đổi từ "18" thành "17"<br>2. Card Camera không hoạt động tự đổi từ "04" thành "05"<br>3. Không phải tải lại trang | Cao |
| TC_EP2_003 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra badge của Camera Thử 01 trong bảng tự đổi khi camera mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang ở ô số bản ghi/trang<br>3. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>4. Không thao tác, quan sát dòng Camera Thử 01 trong bảng | 1. Badge của Camera Thử 01 tự đổi từ "Hoạt động" thành "Không hoạt động"<br>2. Không phải tải lại trang | Cao |
| TC_EP2_004 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra thông báo chưa phân quyền tự biến mất khi tài khoản đang mở Trang chủ được cấp vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)<br>3. Không thao tác ở trình duyệt A, quan sát Trang chủ | 1. Thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." tự biến mất<br>2. Trang không bị tải lại | Cao |
| TC_EP2_005 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra Sidebar tự hiện menu khi tài khoản đang mở Trang chủ được cấp vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)<br>3. Không thao tác ở trình duyệt A, quan sát Sidebar | 1. Sidebar tự hiện thêm menu "Quản lý tài khoản", "Quản lý vai trò", "Quản lý camera"<br>2. Trang không bị tải lại | Cao |
| TC_EP2_006 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra Trang chủ tự hiện 3 card và khu Danh sách camera khi tài khoản đang mở Trang chủ được cấp vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)<br>3. Không thao tác ở trình duyệt A, quan sát Trang chủ | 1. Trang chủ tự hiện 3 card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động<br>2. Trang chủ tự hiện khu Danh sách camera<br>3. Trang không bị tải lại | Cao |
| TC_EP2_007 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra cả 2 tab tự chuyển về màn Đăng nhập khi tài khoản đang đăng nhập bị khóa | 1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ ở 2 tab<br>2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)<br>3. Không thao tác, quan sát cả 2 tab | 1. Cả 2 tab tự chuyển về màn Đăng nhập<br>2. Không hiện dữ liệu Trang chủ sau khi chuyển | Cao |
| TC_EP2_008 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra mở lại Trang chủ sau khi tài khoản bị khóa thì về màn Đăng nhập | 1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ ở 2 tab<br>2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)<br>3. Ở một tab, mở lại đường dẫn Trang chủ của Web quản trị | 1. Hệ thống chuyển về màn Đăng nhập<br>2. Không hiện dữ liệu Trang chủ dù thoáng qua | Cao |
| TC_EP2_009 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra thông báo khi tài khoản bị khóa đăng nhập lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ<br>2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)<br>3. Click nút "Đăng nhập với Google", chọn tài khoản nv.tam@momora.vn | 1. Ở lại màn Đăng nhập<br>2. Hiển thị thông báo inline dưới nút: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP2_010 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra card và badge tự cập nhật khi camera mất kết nối rồi kết nối lại trên Mozilla Firefox (bản 105 trở lên) | 1. Mở Web quản trị Momora trên Mozilla Firefox (bản 105 trở lên), đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Quan sát card và badge Camera Thử 01<br>4. Kết nối lại Camera Thử 01 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>5. Quan sát card và badge Camera Thử 01 | 1. Sau khi mất kết nối: badge Camera Thử 01 là "Không hoạt động", card Camera hoạt động là "17", card Camera không hoạt động là "05"<br>2. Sau khi kết nối lại: badge Camera Thử 01 là "Hoạt động", card trở về "18" và "04"<br>3. Cả hai lần đổi không cần tải lại trang | Thấp |
| TC_EP2_011 | Story 2.1 - Cập nhật thời gian thực | Kiểm tra card và badge tự cập nhật khi camera mất kết nối rồi kết nối lại trên Safari (bản 15 trở lên) | 1. Mở Web quản trị Momora trên Safari (bản 15 trở lên), đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Quan sát card và badge Camera Thử 01<br>4. Kết nối lại Camera Thử 01 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>5. Quan sát card và badge Camera Thử 01 | 1. Sau khi mất kết nối: badge Camera Thử 01 là "Không hoạt động", card Camera hoạt động là "17", card Camera không hoạt động là "05"<br>2. Sau khi kết nối lại: badge Camera Thử 01 là "Hoạt động", card trở về "18" và "04"<br>3. Cả hai lần đổi không cần tải lại trang | Thấp |
| TC_EP2_012 | Story 2.2 - Trạng thái camera | Kiểm tra badge của Camera Thử 01 (camera trực tuyến, chế độ bình thường) hiển thị "Hoạt động" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang ở ô số bản ghi/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 01 | 1. Badge trạng thái của Camera Thử 01 hiển thị "Hoạt động" | Cao |
| TC_EP2_013 | Story 2.2 - Trạng thái camera | Kiểm tra badge của Camera Thử 02 (camera ngoại tuyến, chế độ bình thường) hiển thị "Không hoạt động" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang ở ô số bản ghi/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 02 | 1. Badge trạng thái của Camera Thử 02 hiển thị "Không hoạt động" | Cao |
| TC_EP2_014 | Story 2.2 - Trạng thái camera | Kiểm tra badge của Camera Thử 03 (camera trực tuyến, chế độ Bảo trì) hiển thị "Bảo trì" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang ở ô số bản ghi/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 03 | 1. Badge trạng thái của Camera Thử 03 hiển thị "Bảo trì" | Cao |
| TC_EP2_015 | Story 2.2 - Trạng thái camera | Kiểm tra badge của Camera Thử 04 (camera ngoại tuyến, chế độ Bảo trì) hiển thị "Bảo trì" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang ở ô số bản ghi/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 04 | 1. Badge trạng thái của Camera Thử 04 hiển thị "Bảo trì" | Cao |
| TC_EP2_016 | Story 2.3 - Ba card thống kê | Kiểm tra số liệu card Tài khoản khách hàng bằng số TK chính Hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng hiển thị "03" (Khách Thử 01, 02, 03) | Cao |
| TC_EP2_017 | Story 2.3 - Ba card thống kê | Kiểm tra số liệu card Camera hoạt động bằng số camera Hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera hoạt động | 1. Card Camera hoạt động hiển thị "18"<br>2. 3 camera Bảo trì không nằm trong số này | Cao |
| TC_EP2_018 | Story 2.3 - Ba card thống kê | Kiểm tra số liệu card Camera không hoạt động bằng số camera Không hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "04"<br>2. 3 camera Bảo trì không nằm trong số này | Cao |
| TC_EP2_019 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động không tính camera vừa chuyển sang Bảo trì | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chuyển Camera Thử 01 và Camera Thử 02 sang chế độ Bảo trì (nhờ Dev thực hiện khi chưa có màn chỉnh sửa camera)<br>3. Tải lại Trang chủ<br>4. Quan sát card Camera hoạt động | 1. Card Camera hoạt động hiển thị "17" | Trung bình |
| TC_EP2_020 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động không tính camera vừa chuyển sang Bảo trì | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chuyển Camera Thử 01 và Camera Thử 02 sang chế độ Bảo trì (nhờ Dev thực hiện khi chưa có màn chỉnh sửa camera)<br>3. Tải lại Trang chủ<br>4. Quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "03"<br>2. Tổng hai card camera là 20, ít hơn 25 camera đúng bằng 5 camera Bảo trì | Trung bình |
| TC_EP2_021 | Story 2.3 - Ba card thống kê | Kiểm tra tài khoản chỉ có quyền Xem camera thấy hai card camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)<br>2. Quan sát hàng card trên Trang chủ | 1. Trang chủ hiển thị card Camera hoạt động và card Camera không hoạt động | Cao |
| TC_EP2_022 | Story 2.3 - Ba card thống kê | Kiểm tra tài khoản chỉ có quyền Xem camera không thấy card Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)<br>2. Quan sát hàng card trên Trang chủ | 1. Trang chủ không hiển thị card Tài khoản khách hàng | Cao |
| TC_EP2_023 | Story 2.3 - Ba card thống kê | Kiểm tra tài khoản chỉ có quyền Xem tài khoản khách hàng thấy card Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)<br>2. Quan sát hàng card trên Trang chủ | 1. Trang chủ hiển thị card Tài khoản khách hàng với số "03" | Cao |
| TC_EP2_024 | Story 2.3 - Ba card thống kê | Kiểm tra tài khoản chỉ có quyền Xem tài khoản khách hàng không thấy hai card camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)<br>2. Quan sát hàng card trên Trang chủ | 1. Trang chủ không hiển thị card Camera hoạt động và card Camera không hoạt động | Cao |
| TC_EP2_025 | Story 2.3 - Ba card thống kê | Kiểm tra thông báo chưa phân quyền trên Trang chủ của tài khoản chưa có vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Quan sát Trang chủ | 1. Trang chủ hiển thị lời chào và thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP2_026 | Story 2.3 - Ba card thống kê | Kiểm tra Trang chủ của tài khoản chưa có vai trò không hiển thị card nào | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Quan sát Trang chủ | 1. Trang chủ không hiển thị card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động | Cao |
| TC_EP2_027 | Story 2.3 - Ba card thống kê | Kiểm tra hai card camera biến mất sau khi tài khoản bị gỡ quyền Xem camera và tải lại trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, quan sát Trang chủ<br>2. Nhờ Dev gỡ quyền Xem danh sách và chi tiết camera khỏi vai trò của nv.tam@momora.vn<br>3. Tải lại trang (F5) | 1. Trang chủ không còn hai card Camera hoạt động và Camera không hoạt động | Cao |
| TC_EP2_028 | Story 2.3 - Ba card thống kê | Kiểm tra ba card nằm trên một hàng ở cửa sổ 1440px | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Đặt cửa sổ trình duyệt rộng 1440px<br>3. Quan sát hàng card trên Trang chủ | 1. Ba card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động nằm trên cùng một hàng | Thấp |
| TC_EP2_029 | Story 2.3 - Ba card thống kê | Kiểm tra ba card có độ rộng bằng nhau | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Đặt cửa sổ trình duyệt rộng 1440px<br>3. Quan sát độ rộng ba card | 1. Ba card có độ rộng bằng nhau | Thấp |
| TC_EP2_030 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng có tiêu đề, số lớn và hình minh họa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng hiển thị tiêu đề<br>2. Card hiển thị số lớn<br>3. Card hiển thị hình minh họa | Thấp |
| TC_EP2_031 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động có tiêu đề, số lớn và hình minh họa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera hoạt động | 1. Card Camera hoạt động hiển thị tiêu đề<br>2. Card hiển thị số lớn<br>3. Card hiển thị hình minh họa | Thấp |
| TC_EP2_032 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động có tiêu đề, số lớn và hình minh họa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị tiêu đề<br>2. Card hiển thị số lớn<br>3. Card hiển thị hình minh họa | Thấp |
| TC_EP2_033 | Story 2.3 - Ba card thống kê | Kiểm tra số 3 trên card Tài khoản khách hàng hiển thị "03" có số 0 đứng đầu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát số trên card Tài khoản khách hàng | 1. Card hiển thị "03" | Thấp |
| TC_EP2_034 | Story 2.3 - Ba card thống kê | Kiểm tra số 4 trên card Camera không hoạt động hiển thị "04" có số 0 đứng đầu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát số trên card Camera không hoạt động | 1. Card hiển thị "04" | Thấp |
| TC_EP2_035 | Story 2.3 - Ba card thống kê | Kiểm tra số 18 trên card Camera hoạt động hiển thị "18" không thêm số 0 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát số trên card Camera hoạt động | 1. Card hiển thị "18" (không thêm số 0 đứng đầu) | Thấp |
| TC_EP2_036 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động hiển thị "05" khi có 5 camera Không hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 05 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "05"<br>2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang | Thấp |
| TC_EP2_037 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động hiển thị "09" khi có 9 camera Không hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 05, 06, 07, 08, 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "09"<br>2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang | Thấp |
| TC_EP2_038 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động hiển thị "10" khi có 10 camera Không hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 05, 06, 07, 08, 10, 11 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "10"<br>2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang | Thấp |
| TC_EP2_039 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng hiển thị "00" khi không có dữ liệu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng hiển thị "00" | Trung bình |
| TC_EP2_040 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động hiển thị "00" khi không có dữ liệu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera hoạt động | 1. Card Camera hoạt động hiển thị "00" | Trung bình |
| TC_EP2_041 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động hiển thị "00" khi không có dữ liệu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera không hoạt động | 1. Card Camera không hoạt động hiển thị "00" | Trung bình |
| TC_EP2_042 | Story 2.3 - Ba card thống kê | Kiểm tra nền card Camera không hoạt động nổi bật hơn hai card còn lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. So màu nền card Camera không hoạt động với hai card còn lại trên Trang chủ | 1. Nền card Camera không hoạt động đậm hơn, nổi bật hơn nền hai card Tài khoản khách hàng và Camera hoạt động | Thấp |
| TC_EP2_043 | Story 2.3 - Ba card thống kê | Kiểm tra nền hai card Tài khoản khách hàng và Camera hoạt động đúng màu theo thiết kế Figma | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Mở Figma node 398:10672 và Trang chủ cạnh nhau<br>3. So màu nền card Tài khoản khách hàng và card Camera hoạt động với thiết kế | 1. Nền hai card trùng màu kem trong thiết kế Figma | Thấp |
| TC_EP2_044 | Story 2.3 - Ba card thống kê | Kiểm tra màu nền card Camera không hoạt động đúng thiết kế (da cam/đào, không phải đỏ) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Mở Figma node 398:10672 và Trang chủ cạnh nhau<br>3. So màu nền card Camera không hoạt động với thiết kế | 1. Nền card Camera không hoạt động trùng màu da cam/đào nhấn mạnh trong thiết kế Figma, không phải màu đỏ | Thấp |
| TC_EP2_045 | Story 2.3 - Ba card thống kê | Kiểm tra tooltip icon (i) hiện khi rê chuột lên card Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Rê chuột lên icon (i) cạnh tên card Tài khoản khách hàng | 1. Hiển thị tooltip "Tài khoản đang hoạt động" | Thấp |
| TC_EP2_046 | Story 2.3 - Ba card thống kê | Kiểm tra tooltip icon (i) hiện khi dùng phím Tab đưa focus tới icon | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Rê chuột ra khỏi icon (i), dùng phím Tab đưa focus tới icon (i) của card Tài khoản khách hàng | 1. Hiển thị tooltip "Tài khoản đang hoạt động" | Thấp |
| TC_EP2_047 | Story 2.3 - Ba card thống kê | Kiểm tra tooltip icon (i) đóng khi nhấn Esc | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng phím Tab đưa focus tới icon (i) khi tooltip đang hiển thị<br>3. Nhấn phím Esc | 1. Tooltip đóng | Thấp |
| TC_EP2_048 | Story 2.3 - Ba card thống kê | Kiểm tra tooltip "Xem tất cả" khi rê chuột lên mũi tên của card Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Rê chuột lên mũi tên của card Tài khoản khách hàng | 1. Hiển thị tooltip "Xem tất cả" | Thấp |
| TC_EP2_049 | Story 2.3 - Ba card thống kê | Kiểm tra bấm mũi tên của card Tài khoản khách hàng mở trang "Chức năng đang phát triển" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click mũi tên của card Tài khoản khách hàng | 1. Hệ thống mở trang "Chức năng đang phát triển" | Thấp |
| TC_EP2_050 | Story 2.3 - Ba card thống kê | Kiểm tra dùng phím Tab và Enter trên mũi tên của card Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng phím Tab đưa focus tới mũi tên của card Tài khoản khách hàng<br>3. Nhấn phím Enter | 1. Hệ thống mở trang "Chức năng đang phát triển" | Thấp |
| TC_EP2_051 | Story 2.3 - Ba card thống kê | Kiểm tra hai card camera không có mũi tên | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Camera hoạt động và card Camera không hoạt động | 1. Hai card camera không có mũi tên | Thấp |
| TC_EP2_052 | Story 2.3 - Ba card thống kê | Kiểm tra hai card camera không bấm được | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click vào card Camera hoạt động<br>3. Click vào card Camera không hoạt động | 1. Không chuyển trang, không có phản hồi khi click | Thấp |
| TC_EP2_053 | Story 2.3 - Ba card thống kê | Kiểm tra ba card hiện skeleton khi mạng chậm | 1. Giả lập mạng chậm bằng công cụ của trình duyệt<br>2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>3. Tải lại Trang chủ, quan sát 3 card trước khi có số liệu | 1. Ba card hiện skeleton (khung chờ tải) | Thấp |
| TC_EP2_054 | Story 2.3 - Ba card thống kê | Kiểm tra card không hiện số tạm "00" trước khi có dữ liệu khi mạng chậm | 1. Giả lập mạng chậm bằng công cụ của trình duyệt<br>2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>3. Tải lại Trang chủ, quan sát 3 card trước khi có số liệu | 1. Không card nào hiện số tạm "00" khi chưa có dữ liệu | Thấp |
| TC_EP2_055 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động giảm khi camera Hoạt động mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát card Camera hoạt động | 1. Card Camera hoạt động tự đổi từ "18" thành "17" mà không cần tải lại trang | Cao |
| TC_EP2_056 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động tăng khi camera Hoạt động mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát card Camera không hoạt động | 1. Card Camera không hoạt động tự đổi từ "04" thành "05" mà không cần tải lại trang | Cao |
| TC_EP2_057 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động tăng khi camera Không hoạt động kết nối lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>3. Không thao tác, quan sát card Camera hoạt động | 1. Card Camera hoạt động tự đổi từ "18" thành "19" mà không cần tải lại trang | Cao |
| TC_EP2_058 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera không hoạt động giảm khi camera Không hoạt động kết nối lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>3. Không thao tác, quan sát card Camera không hoạt động | 1. Card Camera không hoạt động tự đổi từ "04" thành "03" mà không cần tải lại trang | Cao |
| TC_EP2_059 | Story 2.3 - Ba card thống kê | Kiểm tra hai card camera không đổi khi camera Bảo trì mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 03 (đang ở chế độ Bảo trì) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát hai card camera | 1. Card Camera hoạt động giữ "18"<br>2. Card Camera không hoạt động giữ "04" | Trung bình |
| TC_EP2_060 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng tự tăng khi có thêm TK chính Hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev thêm TK khách hàng chính Hoạt động "Khách Thử 08" (giai đoạn này chưa có màn thêm TK chính)<br>3. Không thao tác, quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng tự đổi từ "03" thành "04" mà không cần tải lại trang | Cao |
| TC_EP2_061 | Story 2.3 - Ba card thống kê | Kiểm tra tài khoản chỉ có quyền Xem khách hàng không bị ảnh hưởng khi camera mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát Trang chủ | 1. Card Tài khoản khách hàng giữ "03"<br>2. Hai card camera không xuất hiện | Trung bình |
| TC_EP2_062 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng không tính TK chính Đã khóa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát card Tài khoản khách hàng<br>3. Đối chiếu với danh sách: Khách Thử 04 là TK chính Đã khóa | 1. Card hiển thị "03", không tính Khách Thử 04 (TK chính Đã khóa) | Cao |
| TC_EP2_063 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng không tính TK chính đã xóa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev xóa TK chính "Khách Thử 03" (Khách Thử 03 phải ở trạng thái Đã khóa trước khi xóa)<br>3. Tải lại Trang chủ<br>4. Quan sát card Tài khoản khách hàng | 1. Card hiển thị "02" (không tính TK chính đã xóa) | Trung bình |
| TC_EP2_064 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng không tính TK phụ (người thân) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev thêm TK phụ Hoạt động "Khách Thử 07" liên kết Khách Thử 02<br>3. Tải lại Trang chủ<br>4. Quan sát card Tài khoản khách hàng | 1. Card vẫn hiển thị "03" (TK phụ Khách Thử 05, 06, 07 không được tính) | Cao |
| TC_EP2_065 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng tự giảm khi khóa 1 TK chính | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev khóa TK chính Hoạt động "Khách Thử 02" (hoặc khóa trên màn Danh sách khách hàng nếu đã có)<br>3. Không thao tác, quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng tự đổi từ "03" thành "02" mà không cần tải lại trang | Cao |
| TC_EP2_066 | Story 2.3 - Ba card thống kê | Kiểm tra card Tài khoản khách hàng tự tăng khi mở khóa 1 TK chính | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev mở khóa TK chính "Khách Thử 04" (hoặc mở khóa trên màn Danh sách khách hàng nếu đã có)<br>3. Không thao tác, quan sát card Tài khoản khách hàng | 1. Card Tài khoản khách hàng tự đổi từ "03" thành "04" mà không cần tải lại trang | Trung bình |
| TC_EP2_067 | Story 2.3 - Ba card thống kê | Kiểm tra card Camera hoạt động hiển thị "100" khi có 100 camera Hoạt động | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev chuẩn bị 100 camera Hoạt động (bộ dữ liệu lớn)<br>3. Tải lại Trang chủ<br>4. Quan sát card Camera hoạt động | 1. Card Camera hoạt động hiển thị "100", không bị cắt hay xuống dòng | Trung bình |
| TC_EP2_068 | Story 2.3 - Ba card thống kê | Kiểm tra thông báo lỗi khi mất kết nối mạng lúc tải Trang chủ | 1. Ngắt kết nối mạng của máy kiểm thử<br>2. Mở Trang chủ (đăng nhập sẵn trước khi ngắt mạng rồi tải lại trang)<br>3. Quan sát Trang chủ | 1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." ở góc trên bên phải, tự đóng sau 3 giây<br>2. Không hiện số liệu sai | Trung bình |
| TC_EP2_069 | Story 2.3 - Ba card thống kê | Kiểm tra card khi máy chủ lỗi lúc tải số liệu thống kê | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev giả lập máy chủ lỗi khi tải số liệu thống kê<br>3. Tải lại Trang chủ<br>4. Quan sát 3 card | 1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."<br>2. Card không hiển thị số liệu sai | Trung bình |
| TC_EP2_070 | Story 2.4 - Bảng camera | Kiểm tra khu Danh sách camera nằm dưới hàng card | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát vị trí khu Danh sách camera so với hàng card | 1. Khu Danh sách camera nằm bên dưới hàng ba card | Trung bình |
| TC_EP2_071 | Story 2.4 - Bảng camera | Kiểm tra tiêu đề khu Danh sách camera nằm bên trái | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát tiêu đề khu Danh sách camera | 1. Tiêu đề "Danh sách camera" hiển thị ở bên trái | Thấp |
| TC_EP2_072 | Story 2.4 - Bảng camera | Kiểm tra liên kết "Xem tất cả" nằm bên phải khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát liên kết "Xem tất cả" ở khu Danh sách camera | 1. Liên kết "Xem tất cả" hiển thị ở bên phải | Thấp |
| TC_EP2_073 | Story 2.4 - Bảng camera | Kiểm tra liên kết "Xem tất cả" có màu thương hiệu và gạch chân | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát màu và kiểu chữ của liên kết "Xem tất cả" | 1. Liên kết "Xem tất cả" có màu thương hiệu và có gạch chân | Thấp |
| TC_EP2_074 | Story 2.4 - Bảng camera | Kiểm tra tài khoản chỉ có quyền Xem camera thấy khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)<br>2. Quan sát Trang chủ | 1. Khu Danh sách camera hiển thị bên dưới hàng card<br>2. Có liên kết "Xem tất cả" | Cao |
| TC_EP2_075 | Story 2.4 - Bảng camera | Kiểm tra bấm "Xem tất cả" chuyển tới màn Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click liên kết "Xem tất cả" ở khu Danh sách camera | 1. Hệ thống chuyển tới màn Danh sách camera | Trung bình |
| TC_EP2_076 | Story 2.4 - Bảng camera | Kiểm tra dùng phím Tab và Enter trên liên kết "Xem tất cả" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng phím Tab đưa focus tới liên kết "Xem tất cả"<br>3. Nhấn phím Enter | 1. Hệ thống chuyển tới màn Danh sách camera | Thấp |
| TC_EP2_077 | Story 2.4 - Bảng camera | Kiểm tra tài khoản không có quyền Xem camera không thấy khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)<br>2. Quan sát Trang chủ | 1. Không hiển thị khu Danh sách camera<br>2. Không hiển thị liên kết "Xem tất cả" | Cao |
| TC_EP2_078 | Story 2.4 - Bảng camera | Kiểm tra tài khoản chưa có vai trò không thấy khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)<br>2. Quan sát Trang chủ | 1. Không hiển thị khu Danh sách camera | Cao |
| TC_EP2_079 | Story 2.4 - Bảng camera | Kiểm tra bảng Danh sách camera chỉ có hai cột Tên camera và Trạng thái | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát tiêu đề các cột của bảng | 1. Bảng chỉ có hai cột: "Tên camera", "Trạng thái" | Trung bình |
| TC_EP2_080 | Story 2.4 - Bảng camera | Kiểm tra ô Tên camera hiển thị tên camera ở dòng chính | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát ô Tên camera của dòng Camera Thử 01 | 1. Dòng chính của ô hiển thị "Camera Thử 01" | Trung bình |
| TC_EP2_081 | Story 2.4 - Bảng camera | Kiểm tra ô Tên camera hiển thị mã thiết bị ở dòng phụ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát ô Tên camera của dòng Camera Thử 01 | 1. Dòng phụ của ô hiển thị mã thiết bị "stream-test-01" | Trung bình |
| TC_EP2_082 | Story 2.4 - Bảng camera | Kiểm tra Tên camera là chữ thường: không gạch chân, con trỏ không đổi | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Rê chuột lên Tên camera của dòng Camera Thử 01 | 1. Tên camera không có gạch chân<br>2. Con trỏ chuột không đổi thành hình bàn tay | Thấp |
| TC_EP2_083 | Story 2.4 - Bảng camera | Kiểm tra bấm vào Tên camera không chuyển trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click vào Tên camera của dòng Camera Thử 01 | 1. Không chuyển trang, vẫn ở Trang chủ | Thấp |
| TC_EP2_084 | Story 2.4 - Bảng camera | Kiểm tra phím Tab không dừng ở Tên camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng phím Tab đi qua các phần tử của bảng | 1. Focus không dừng ở Tên camera | Thấp |
| TC_EP2_085 | Story 2.4 - Bảng camera | Kiểm tra bảng không có các cột Nôi - Phòng, Thông tin mẹ, Bé được gán, Tài khoản người thân, Tác vụ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát tiêu đề cột của bảng, cuộn ngang bảng nếu có thanh cuộn | 1. Bảng không có cột Nôi - Phòng<br>2. Bảng không có cột Thông tin mẹ<br>3. Bảng không có cột Bé được gán<br>4. Bảng không có cột Tài khoản người thân<br>5. Bảng không có cột Tác vụ | Trung bình |
| TC_EP2_086 | Story 2.4 - Bảng camera | Kiểm tra bảng không có cột trống thay thế cho các cột đã tách | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát toàn bộ bề ngang bảng | 1. Bảng không có cột trống nào | Thấp |
| TC_EP2_087 | Story 2.4 - Bảng camera | Kiểm tra badge "Hoạt động" của Camera Thử 01 có màu xanh lá | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 01 | 1. Badge hiển thị nhãn chữ "Hoạt động"<br>2. Badge có màu xanh lá | Trung bình |
| TC_EP2_088 | Story 2.4 - Bảng camera | Kiểm tra badge "Không hoạt động" của Camera Thử 02 có màu đỏ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 02 | 1. Badge hiển thị nhãn chữ "Không hoạt động"<br>2. Badge có màu đỏ | Trung bình |
| TC_EP2_089 | Story 2.4 - Bảng camera | Kiểm tra badge "Bảo trì" của Camera Thử 03 có màu cam | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 50 dòng/trang<br>3. Quan sát badge trạng thái của dòng Camera Thử 03 | 1. Badge hiển thị nhãn chữ "Bảo trì"<br>2. Badge có màu cam | Trung bình |
| TC_EP2_090 | Story 2.4 - Bảng camera | Kiểm tra thứ tự camera ở trang 1 (Không hoạt động trước, rồi tên A→Z) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Đọc thứ tự 10 camera ở trang 1 của bảng | 1. Thứ tự: Camera Thử 02, 09, 17, 24, 01, 03, 04, 05, 06, 07 | Cao |
| TC_EP2_091 | Story 2.4 - Bảng camera | Kiểm tra thứ tự camera ở trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Đọc thứ tự camera ở trang 2 | 1. Thứ tự: Camera Thử 08, 10, 11, 12, 13, 14, 15, 16, 18, 19 | Trung bình |
| TC_EP2_092 | Story 2.4 - Bảng camera | Kiểm tra thứ tự camera ở trang 3 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > hai lần để sang trang 3<br>3. Đọc thứ tự camera ở trang 3 | 1. Thứ tự: Camera Thử 20, 21, 22, 23, 25 | Trung bình |
| TC_EP2_093 | Story 2.4 - Bảng camera | Kiểm tra camera vừa mất kết nối chuyển lên nhóm Không hoạt động ở trang 1 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 05 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát trang 1 của bảng | 1. Không tải lại trang<br>2. Trang 1 thành: Camera Thử 02, 05, 09, 17, 24, 01, 03, 04, 06, 07 | Cao |
| TC_EP2_094 | Story 2.4 - Bảng camera | Kiểm tra thứ tự 15 camera của bộ sắp xếp khi chọn 20 dòng/trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang ở ô số bản ghi/trang<br>3. Đọc thứ tự 15 camera | 1. Thứ tự: Cổng Chính, Đồi Thông, an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Cầu Thang, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN | Cao |
| TC_EP2_095 | Story 2.4 - Bảng camera | Kiểm tra chữ thường không bị xếp sau chữ hoa: an khang đứng trước Ăng Ten | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "an khang" và "Ăng Ten" | 1. "an khang" đứng đầu nhóm Hoạt động, trước "Ăng Ten" | Trung bình |
| TC_EP2_096 | Story 2.4 - Bảng camera | Kiểm tra chữ thường không bị xếp sau chữ hoa: yên bình đứng trước ZEN | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "yên bình" và "ZEN" | 1. "yên bình" đứng trước "ZEN" | Trung bình |
| TC_EP2_097 | Story 2.4 - Bảng camera | Kiểm tra thứ tự chữ có dấu: Ă trước Â (Ăng Ten và Ấm Áp) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "Ăng Ten" và "Ấm Áp" | 1. "Ăng Ten" đứng trước "Ấm Áp"<br>2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN" | Trung bình |
| TC_EP2_098 | Story 2.4 - Bảng camera | Kiểm tra thứ tự chữ có dấu: D trước Đ (Dương Liễu và Đông Hà) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "Dương Liễu" và "Đông Hà" | 1. "Dương Liễu" đứng trước "Đông Hà"<br>2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN" | Trung bình |
| TC_EP2_099 | Story 2.4 - Bảng camera | Kiểm tra thứ tự chữ có dấu: E trước Ê (Em Bé và Êm Đềm) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "Em Bé" và "Êm Đềm" | 1. "Em Bé" đứng trước "Êm Đềm"<br>2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN" | Trung bình |
| TC_EP2_100 | Story 2.4 - Bảng camera | Kiểm tra thứ tự chữ có dấu: Ô sau Ê và trước Y, Z (Ốc Đảo và ZEN) | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. So vị trí "Ốc Đảo" và "ZEN" | 1. "Ốc Đảo" đứng sau "Êm Đềm" và trước "ZEN"<br>2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN" | Trung bình |
| TC_EP2_101 | Story 2.4 - Bảng camera | Kiểm tra tên trùng khi không phân biệt hoa thường thì xếp theo mã thiết bị | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. Xem hai dòng "bình minh" (stream-sx-08) và "Bình Minh" (stream-sx-09) | 1. "bình minh" (stream-sx-08) đứng trước "Bình Minh" (stream-sx-09) | Trung bình |
| TC_EP2_102 | Story 2.4 - Bảng camera | Kiểm tra nhóm Không hoạt động khi camera Ấm Áp mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. Làm camera "Ấm Áp" (stream-sx-10) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>4. Quan sát nhóm Không hoạt động ở đầu bảng | 1. Nhóm Không hoạt động thành: Ấm Áp, Cổng Chính, Đồi Thông | Trung bình |
| TC_EP2_103 | Story 2.4 - Bảng camera | Kiểm tra nhóm Không hoạt động khi hai camera Ấm Áp và Bình Minh mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. Làm camera "Ấm Áp" (stream-sx-10) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>4. Làm camera "Bình Minh" (stream-sx-09) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>5. Quan sát nhóm Không hoạt động ở đầu bảng và dòng "bình minh" | 1. Nhóm Không hoạt động thành: Ấm Áp, Bình Minh, Cổng Chính, Đồi Thông<br>2. "bình minh" (stream-sx-08) vẫn ở nhóm Hoạt động | Trung bình |
| TC_EP2_104 | Story 2.4 - Bảng camera | Kiểm tra trang 1 kết thúc ở Đông Hà khi chọn 10 dòng/trang với bộ sắp xếp | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, quan sát trang 1 | 1. Trang 1 kết thúc ở "Đông Hà" | Trung bình |
| TC_EP2_105 | Story 2.4 - Bảng camera | Kiểm tra thứ tự liên tục qua ranh giới trang khi sang trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > để sang trang 2 | 1. Trang 2: Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN | Trung bình |
| TC_EP2_106 | Story 2.4 - Bảng camera | Kiểm tra bảng có 10 dòng mỗi trang mặc định | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát số dòng của bảng trên Trang chủ | 1. Bảng hiển thị 10 dòng | Trung bình |
| TC_EP2_107 | Story 2.4 - Bảng camera | Kiểm tra vùng phân trang nằm giữa, dưới bảng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát vị trí vùng phân trang | 1. Vùng phân trang nằm ở giữa, ngay dưới bảng | Thấp |
| TC_EP2_108 | Story 2.4 - Bảng camera | Kiểm tra ô số bản ghi/trang mặc định là 10 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát ô số bản ghi/trang | 1. Ô số bản ghi/trang đang chọn 10 | Trung bình |
| TC_EP2_109 | Story 2.4 - Bảng camera | Kiểm tra các lựa chọn số bản ghi/trang gồm 10, 20, 50 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click ô số bản ghi/trang để mở danh sách lựa chọn | 1. Danh sách lựa chọn gồm đúng 10, 20, 50 | Trung bình |
| TC_EP2_110 | Story 2.4 - Bảng camera | Kiểm tra hiển thị trang hiện tại là 1 ở trang đầu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát chỉ số trang ở vùng phân trang | 1. Hiển thị trang hiện tại là 1 | Thấp |
| TC_EP2_111 | Story 2.4 - Bảng camera | Kiểm tra hiển thị tổng số trang là 3 với 25 camera và 10 dòng/trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát chỉ số trang ở vùng phân trang | 1. Hiển thị tổng số trang là 3 | Thấp |
| TC_EP2_112 | Story 2.4 - Bảng camera | Kiểm tra nút < bị tắt ở trang đầu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát nút < ở trang 1 | 1. Nút < bị tắt (không bấm được) | Trung bình |
| TC_EP2_113 | Story 2.4 - Bảng camera | Kiểm tra nút > bấm được ở trang đầu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát nút > ở trang 1 | 1. Nút > bấm được | Trung bình |
| TC_EP2_114 | Story 2.4 - Bảng camera | Kiểm tra nhãn của hai nút phân trang là "Trang trước" và "Trang sau" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng trình đọc màn hình (hoặc công cụ kiểm tra khả năng truy cập của trình duyệt) đọc nhãn nút < và nút > | 1. Nhãn nút < là "Trang trước"<br>2. Nhãn nút > là "Trang sau" | Thấp |
| TC_EP2_115 | Story 2.4 - Bảng camera | Kiểm tra hiển thị trang 2 trên tổng 3 và hai nút bấm được ở trang giữa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2 | 1. Hiển thị trang 2 trên tổng 3<br>2. Cả nút < và nút > đều bấm được | Trung bình |
| TC_EP2_116 | Story 2.4 - Bảng camera | Kiểm tra trang cuối có 5 dòng và nút > bị tắt | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > hai lần để sang trang 3 | 1. Trang 3 có 5 dòng<br>2. Hiển thị trang 3 trên tổng 3<br>3. Nút > bị tắt<br>4. Nút < bấm được | Trung bình |
| TC_EP2_117 | Story 2.4 - Bảng camera | Kiểm tra đổi sang 20 dòng/trang ở trang 2 thì về trang 1 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Chọn 20 ở ô số bản ghi/trang | 1. Bảng về trang 1<br>2. Bảng có 20 dòng | Trung bình |
| TC_EP2_118 | Story 2.4 - Bảng camera | Kiểm tra tổng số trang và nút < khi chọn 20 dòng/trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Chọn 20 ở ô số bản ghi/trang | 1. Hiển thị trang 1 trên tổng 2<br>2. Nút < bị tắt | Trung bình |
| TC_EP2_119 | Story 2.4 - Bảng camera | Kiểm tra đổi sang 50 dòng/trang ở trang 3 thì về trang 1 và hiện đủ 25 camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > hai lần để sang trang 3<br>3. Chọn 50 ở ô số bản ghi/trang | 1. Bảng về trang 1<br>2. Bảng có đủ 25 camera | Trung bình |
| TC_EP2_120 | Story 2.4 - Bảng camera | Kiểm tra tổng số trang và hai nút phân trang khi chọn 50 dòng/trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > hai lần để sang trang 3<br>3. Chọn 50 ở ô số bản ghi/trang | 1. Hiển thị trang 1 trên tổng 1<br>2. Cả nút < và nút > bị tắt | Trung bình |
| TC_EP2_121 | Story 2.4 - Bảng camera | Kiểm tra dùng phím Tab và Enter trên nút > để sang trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Dùng phím Tab đưa focus tới nút ><br>3. Nhấn phím Enter | 1. Bảng sang trang 2<br>2. Số trang hiện tại thành 2 | Thấp |
| TC_EP2_122 | Story 2.4 - Bảng camera | Kiểm tra dùng phím Tab và Space trên nút < để về trang 1 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Dùng phím Tab đưa focus tới nút <<br>4. Nhấn phím Space | 1. Bảng về trang 1 | Thấp |
| TC_EP2_123 | Story 2.4 - Bảng camera | Kiểm tra chuyển trang bằng cách bấm số trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click số trang 2 ở vùng phân trang | 1. Bảng sang trang 2<br>2. Số trang hiện tại thành 2 | Trung bình |
| TC_EP2_124 | Story 2.4 - Bảng camera | Kiểm tra bảng hiện skeleton khi mạng chậm | 1. Giả lập mạng chậm bằng công cụ của trình duyệt<br>2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>3. Tải lại Trang chủ, quan sát bảng trước khi có dữ liệu | 1. Bảng hiện skeleton cho các hàng | Thấp |
| TC_EP2_125 | Story 2.4 - Bảng camera | Kiểm tra chữ hiển thị trong khu Danh sách camera khi không có camera nào | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát khu Danh sách camera | 1. Khu Danh sách camera hiển thị trạng thái rỗng với dòng chữ "Không có dữ liệu thỏa mãn điều kiện tìm kiếm." | Trung bình |
| TC_EP2_126 | Story 2.4 - Bảng camera | Kiểm tra hình minh họa trạng thái rỗng của khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát khu Danh sách camera | 1. Hiển thị hình minh họa trạng thái rỗng theo thiết kế | Thấp |
| TC_EP2_127 | Story 2.4 - Bảng camera | Kiểm tra khu Danh sách camera rỗng không có dòng trống và không báo lỗi | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát khu Danh sách camera | 1. Không có dòng trống nào trong bảng<br>2. Không hiển thị thông báo lỗi | Trung bình |
| TC_EP2_128 | Story 2.4 - Bảng camera | Kiểm tra trạng thái rỗng biến mất khi có camera đầu tiên được thêm | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev thêm camera "Camera Thử 26" (hoặc thêm ở màn Thêm camera nếu đã có)<br>3. Không thao tác, quan sát khu Danh sách camera | 1. Trạng thái rỗng biến mất<br>2. Không cần tải lại trang | Trung bình |
| TC_EP2_129 | Story 2.4 - Bảng camera | Kiểm tra camera đầu tiên mới thêm hiển thị trong bảng với badge "Không hoạt động" | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhờ Dev thêm camera "Camera Thử 26" (hoặc thêm ở màn Thêm camera nếu đã có)<br>3. Không thao tác, quan sát bảng | 1. Bảng có một dòng Camera Thử 26<br>2. Badge trạng thái là "Không hoạt động" | Trung bình |
| TC_EP2_130 | Story 2.4 - Bảng camera | Kiểm tra badge của Camera Thử 01 đổi sau khi mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát dòng Camera Thử 01 | 1. Không tải lại trang<br>2. Badge Camera Thử 01 đổi thành "Không hoạt động" | Cao |
| TC_EP2_131 | Story 2.4 - Bảng camera | Kiểm tra Camera Thử 01 chuyển lên nhóm Không hoạt động ở đầu bảng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát đầu bảng | 1. Camera Thử 01 chuyển vào nhóm Không hoạt động ở đầu bảng | Cao |
| TC_EP2_132 | Story 2.4 - Bảng camera | Kiểm tra bảng giữ trang 2 và làm mới nội dung khi camera ở trang 1 mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Làm Camera Thử 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>4. Không thao tác, quan sát bảng | 1. Không tải lại trang<br>2. Bảng vẫn ở trang 2<br>3. Nội dung trang 2: Camera Thử 07, 08, 11, 12, 13, 14, 15, 16, 18, 19 | Trung bình |
| TC_EP2_133 | Story 2.4 - Bảng camera | Kiểm tra camera mất kết nối không còn ở trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Click nút > để sang trang 2<br>3. Làm Camera Thử 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>4. Không thao tác, quan sát bảng | 1. Camera Thử 10 không còn ở trang 2 | Trung bình |
| TC_EP2_134 | Story 2.4 - Bảng camera | Kiểm tra bảng vẫn 20 dòng/trang khi camera kết nối lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>4. Không thao tác, quan sát bảng | 1. Không tải lại trang<br>2. Bảng vẫn 20 dòng mỗi trang | Trung bình |
| TC_EP2_135 | Story 2.4 - Bảng camera | Kiểm tra badge Camera Thử 02 đổi và rời nhóm Không hoạt động khi kết nối lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Chọn 20 dòng/trang<br>3. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)<br>4. Không thao tác, quan sát dòng Camera Thử 02 | 1. Badge Camera Thử 02 đổi thành "Hoạt động"<br>2. Camera Thử 02 rời nhóm Không hoạt động | Trung bình |
| TC_EP2_136 | Story 2.4 - Bảng camera | Kiểm tra badge Camera Bảo trì giữ nguyên khi camera mất kết nối | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Làm Camera Thử 12 (đang ở chế độ Bảo trì, trực tuyến) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)<br>3. Không thao tác, quan sát dòng Camera Thử 12 | 1. Badge Camera Thử 12 giữ "Bảo trì" | Trung bình |
| TC_EP2_137 | Story 2.4 - Bảng camera | Kiểm tra bảng tự lùi về trang 2 khi trang 3 hết dòng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3 (chỉ có Camera Thử 20, hiển thị trang 3 trên tổng 3)<br>3. Nhờ Dev xóa Camera Thử 05 (giai đoạn này chưa có màn xóa camera)<br>4. Không thao tác, quan sát bảng | 1. Không tải lại trang<br>2. Bảng tự lùi về trang 2<br>3. Nội dung trang 2: Camera Thử 10, 11, 12, 13, 14, 15, 16, 18, 19, 20 | Trung bình |
| TC_EP2_138 | Story 2.4 - Bảng camera | Kiểm tra tổng số trang và nút > sau khi bảng lùi về trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3<br>3. Nhờ Dev xóa Camera Thử 05<br>4. Không thao tác, quan sát vùng phân trang | 1. Hiển thị trang 2 trên tổng 2<br>2. Nút > bị tắt | Trung bình |
| TC_EP2_139 | Story 2.4 - Bảng camera | Kiểm tra không hiện trạng thái rỗng khi bảng lùi về trang 2 | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3<br>3. Nhờ Dev xóa Camera Thử 05<br>4. Không thao tác, quan sát bảng | 1. Không hiển thị trạng thái rỗng | Trung bình |
| TC_EP2_140 | Story 2.4 - Bảng camera | Kiểm tra bảng vẫn ở trang 2 khi trang 2 còn dòng sau khi xóa camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > để sang trang 2<br>3. Nhờ Dev xóa Camera Thử 05<br>4. Không thao tác, quan sát bảng | 1. Bảng vẫn ở trang 2<br>2. Nội dung trang 2: Camera Thử 10, 11, 12, 13, 14, 15, 16, 18, 19, 20 | Trung bình |
| TC_EP2_141 | Story 2.4 - Bảng camera | Kiểm tra tổng số trang thành 2 sau khi xóa camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Giữ 10 dòng/trang, click nút > để sang trang 2<br>3. Nhờ Dev xóa Camera Thử 05<br>4. Không thao tác, quan sát vùng phân trang | 1. Tổng số trang thành 2 | Trung bình |
| TC_EP2_142 | Story 2.4 - Bảng camera | Kiểm tra thứ tự focus bằng phím Tab trên Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Đưa focus tới nút Đăng xuất của Sidebar<br>3. Nhấn phím Tab liên tục tới hết trang, ghi thứ tự phần tử nhận focus | 1. Thứ tự: icon (i) và mũi tên của card Tài khoản khách hàng, "Xem tất cả", các phần tử trong bảng (nếu có), ô số dòng/trang, nút < (nếu bấm được), nút > | Thấp |
| TC_EP2_143 | Story 2.4 - Bảng camera | Kiểm tra vòng focus luôn thấy rõ ở mọi bước khi dùng phím Tab | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Nhấn phím Tab liên tục tới hết trang, quan sát vòng focus ở mỗi bước | 1. Vòng focus thấy rõ ở mọi phần tử nhận focus | Thấp |
| TC_EP2_144 | Story 2.4 - Bảng camera | Kiểm tra ba trạng thái camera vẫn phân biệt được nhờ nhãn chữ khi không có màu | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Bật chế độ xem thang xám hoặc mô phỏng mù màu của trình duyệt<br>3. Chọn 50 dòng/trang, xem badge của Camera Thử 01, 02, 03 | 1. Ba trạng thái vẫn phân biệt được nhờ nhãn chữ "Hoạt động", "Không hoạt động", "Bảo trì" | Thấp |
| TC_EP2_145 | Story 2.4 - Bảng camera | Kiểm tra tên camera rất dài bị cắt gọn và hiển thị đầy đủ khi rê chuột | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát ô Tên camera của camera có tên dài<br>3. Rê chuột lên tên camera đó | 1. Tên camera bị cắt gọn bằng dấu "…", không làm vỡ bố cục bảng<br>2. Rê chuột hiển thị tên đầy đủ | Thấp |
| TC_EP2_146 | Story 2.4 - Bảng camera | Kiểm tra tên camera chứa HTML hoặc script không bị thực thi | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Quan sát ô Tên camera của camera có tên chứa HTML/script | 1. Tên camera hiển thị nguyên văn dạng chữ "<b>Test</b><script>alert(1)</script>"<br>2. Không có chữ in đậm, không có hộp thoại nào bật lên | Trung bình |
| TC_EP2_147 | Story 2.4 - Bảng camera | Kiểm tra hiển thị Trang chủ trên Microsoft Edge | 1. Mở Web quản trị Momora trên Microsoft Edge, đăng nhập bằng tài khoản Super Admin sa.test01@momora.vn<br>2. Quan sát 3 card, bảng và phân trang | 1. Ba card, bảng Danh sách camera và phân trang hiển thị đúng bố cục<br>2. Dữ liệu tự cập nhật khi camera mất kết nối | Thấp |
| TC_EP2_148 | Story 2.4 - Bảng camera | Kiểm tra bố cục Trang chủ ở độ phân giải 1920px | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)<br>2. Đặt cửa sổ trình duyệt rộng 1920px<br>3. Quan sát 3 card, bảng và phân trang | 1. Bố cục hiển thị đầy đủ, không vỡ, không có thanh cuộn ngang | Thấp |

## Chi tiết

### TC_EP2_001 - Kiểm tra dữ liệu Trang chủ tự cập nhật, không bị tải lại trang và giữ nguyên trang đang xem khi camera mất kết nối

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-11 (AC5); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 10 dòng/trang, click nút > để sang trang 2 của bảng Danh sách camera
  3. Cuộn trang xuống cuối rồi cuộn lên vị trí giữa trang
  4. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  5. Không thao tác, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Dữ liệu card và bảng tự cập nhật, không phải bấm F5
  2. Trình duyệt không tải lại trang (không có hiện tượng trang nháy trắng)
  3. Bảng vẫn ở trang 2 và vị trí cuộn trang được giữ nguyên

### TC_EP2_002 - Kiểm tra card Camera hoạt động và Camera không hoạt động tự đổi số khi camera mất kết nối

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-11 (AC5); SRS ĐN 2.2
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ, thấy 3 card và bảng Danh sách camera. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát 2 card camera trên Trang chủ
- **Kết quả mong muốn:**
  1. Card Camera hoạt động tự đổi từ "18" thành "17"
  2. Card Camera không hoạt động tự đổi từ "04" thành "05"
  3. Không phải tải lại trang

### TC_EP2_003 - Kiểm tra badge của Camera Thử 01 trong bảng tự đổi khi camera mất kết nối

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-11 (AC5); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang ở ô số bản ghi/trang
  3. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  4. Không thao tác, quan sát dòng Camera Thử 01 trong bảng
- **Kết quả mong muốn:**
  1. Badge của Camera Thử 01 tự đổi từ "Hoạt động" thành "Không hoạt động"
  2. Không phải tải lại trang

### TC_EP2_004 - Kiểm tra thông báo chưa phân quyền tự biến mất khi tài khoản đang mở Trang chủ được cấp vai trò

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-12 (AC5); SRS ĐN 1.1.2
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn đang ở Trang chủ ở trình duyệt A (chưa có vai trò: chỉ có lời chào và thông báo chưa phân quyền; Sidebar chỉ có logo, thông tin người dùng, Đăng xuất). Super Admin sa.test01@momora.vn sẵn sàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)
  3. Không thao tác ở trình duyệt A, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." tự biến mất
  2. Trang không bị tải lại
- **Ghi chú:** Quyền mới có hiệu lực ngay (Epic); SRS Vai trò 4.1 ghi có hiệu lực khi tải lại trang hoặc chuyển màn kế tiếp.

### TC_EP2_005 - Kiểm tra Sidebar tự hiện menu khi tài khoản đang mở Trang chủ được cấp vai trò

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-12 (AC5)
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn đang ở Trang chủ ở trình duyệt A (chưa có vai trò: chỉ có lời chào và thông báo chưa phân quyền; Sidebar chỉ có logo, thông tin người dùng, Đăng xuất). Super Admin sa.test01@momora.vn sẵn sàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)
  3. Không thao tác ở trình duyệt A, quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar tự hiện thêm menu "Quản lý tài khoản", "Quản lý vai trò", "Quản lý camera"
  2. Trang không bị tải lại

### TC_EP2_006 - Kiểm tra Trang chủ tự hiện 3 card và khu Danh sách camera khi tài khoản đang mở Trang chủ được cấp vai trò

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-12 (AC5)
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn đang ở Trang chủ ở trình duyệt A (chưa có vai trò: chỉ có lời chào và thông báo chưa phân quyền; Sidebar chỉ có logo, thông tin người dùng, Đăng xuất). Super Admin sa.test01@momora.vn sẵn sàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Nhờ Dev cấp vai trò Super Admin cho nv.chuaquyen@momora.vn (giai đoạn này chưa có màn gán vai trò)
  3. Không thao tác ở trình duyệt A, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ tự hiện 3 card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động
  2. Trang chủ tự hiện khu Danh sách camera
  3. Trang không bị tải lại

### TC_EP2_007 - Kiểm tra cả 2 tab tự chuyển về màn Đăng nhập khi tài khoản đang đăng nhập bị khóa

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-13 (AC5); SRS QLTK 1.4.2
- **Tiền điều kiện:** Tài khoản nhân viên nv.tam@momora.vn (chỉ có quyền Xem danh sách và chi tiết camera) đang mở Trang chủ ở 2 tab cùng trình duyệt. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ ở 2 tab
  2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)
  3. Không thao tác, quan sát cả 2 tab
- **Kết quả mong muốn:**
  1. Cả 2 tab tự chuyển về màn Đăng nhập
  2. Không hiện dữ liệu Trang chủ sau khi chuyển
- **Ghi chú:** Chờ xác nhận M8: SRS Quản lý TK ghi phiên bị hủy ở lần thao tác kế tiếp; Epic 2 chuyển về Đăng nhập ngay.

### TC_EP2_008 - Kiểm tra mở lại Trang chủ sau khi tài khoản bị khóa thì về màn Đăng nhập

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-13 (AC5); SRS QLTK 1.4.2
- **Tiền điều kiện:** Tài khoản nhân viên nv.tam@momora.vn (chỉ có quyền Xem danh sách và chi tiết camera) đang mở Trang chủ ở 2 tab cùng trình duyệt. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ ở 2 tab
  2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)
  3. Ở một tab, mở lại đường dẫn Trang chủ của Web quản trị
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập
  2. Không hiện dữ liệu Trang chủ dù thoáng qua
- **Ghi chú:** Chờ xác nhận M8: SRS Quản lý TK ghi phiên bị hủy ở lần thao tác kế tiếp; Epic 2 chuyển về Đăng nhập ngay.

### TC_EP2_009 - Kiểm tra thông báo khi tài khoản bị khóa đăng nhập lại

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.1-13 (AC5); SRS ĐN 1.1.4
- **Tiền điều kiện:** Tài khoản nhân viên nv.tam@momora.vn (chỉ có quyền Xem danh sách và chi tiết camera) đang mở Trang chủ ở 2 tab cùng trình duyệt. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, mở Trang chủ
  2. Nhờ Dev khóa tài khoản nv.tam@momora.vn (giai đoạn này chưa có màn khóa tài khoản nhân viên)
  3. Click nút "Đăng nhập với Google", chọn tài khoản nv.tam@momora.vn
- **Kết quả mong muốn:**
  1. Ở lại màn Đăng nhập
  2. Hiển thị thông báo inline dưới nút: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."
- **Ghi chú:** Chờ xác nhận M8: SRS Quản lý TK ghi phiên bị hủy ở lần thao tác kế tiếp; Epic 2 chuyển về Đăng nhập ngay.

### TC_EP2_010 - Kiểm tra card và badge tự cập nhật khi camera mất kết nối rồi kết nối lại trên Mozilla Firefox (bản 105 trở lên)

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.1-18 (AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên Mozilla Firefox (bản 105 trở lên), đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Quan sát card và badge Camera Thử 01
  4. Kết nối lại Camera Thử 01 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  5. Quan sát card và badge Camera Thử 01
- **Kết quả mong muốn:**
  1. Sau khi mất kết nối: badge Camera Thử 01 là "Không hoạt động", card Camera hoạt động là "17", card Camera không hoạt động là "05"
  2. Sau khi kết nối lại: badge Camera Thử 01 là "Hoạt động", card trở về "18" và "04"
  3. Cả hai lần đổi không cần tải lại trang

### TC_EP2_011 - Kiểm tra card và badge tự cập nhật khi camera mất kết nối rồi kết nối lại trên Safari (bản 15 trở lên)

- **Nhóm:** Story 2.1 - Cập nhật thời gian thực · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.1-18 (AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên Safari (bản 15 trở lên), đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Quan sát card và badge Camera Thử 01
  4. Kết nối lại Camera Thử 01 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  5. Quan sát card và badge Camera Thử 01
- **Kết quả mong muốn:**
  1. Sau khi mất kết nối: badge Camera Thử 01 là "Không hoạt động", card Camera hoạt động là "17", card Camera không hoạt động là "05"
  2. Sau khi kết nối lại: badge Camera Thử 01 là "Hoạt động", card trở về "18" và "04"
  3. Cả hai lần đổi không cần tải lại trang

### TC_EP2_012 - Kiểm tra badge của Camera Thử 01 (camera trực tuyến, chế độ bình thường) hiển thị "Hoạt động"

- **Nhóm:** Story 2.2 - Trạng thái camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.2-05 (AC2); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang ở ô số bản ghi/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Badge trạng thái của Camera Thử 01 hiển thị "Hoạt động"

### TC_EP2_013 - Kiểm tra badge của Camera Thử 02 (camera ngoại tuyến, chế độ bình thường) hiển thị "Không hoạt động"

- **Nhóm:** Story 2.2 - Trạng thái camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.2-05 (AC2); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang ở ô số bản ghi/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 02
- **Kết quả mong muốn:**
  1. Badge trạng thái của Camera Thử 02 hiển thị "Không hoạt động"

### TC_EP2_014 - Kiểm tra badge của Camera Thử 03 (camera trực tuyến, chế độ Bảo trì) hiển thị "Bảo trì"

- **Nhóm:** Story 2.2 - Trạng thái camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.2-05 (AC2); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang ở ô số bản ghi/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 03
- **Kết quả mong muốn:**
  1. Badge trạng thái của Camera Thử 03 hiển thị "Bảo trì"

### TC_EP2_015 - Kiểm tra badge của Camera Thử 04 (camera ngoại tuyến, chế độ Bảo trì) hiển thị "Bảo trì"

- **Nhóm:** Story 2.2 - Trạng thái camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.2-05 (AC2); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang ở ô số bản ghi/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 04
- **Kết quả mong muốn:**
  1. Badge trạng thái của Camera Thử 04 hiển thị "Bảo trì"

### TC_EP2_016 - Kiểm tra số liệu card Tài khoản khách hàng bằng số TK chính Hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-01 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng hiển thị "03" (Khách Thử 01, 02, 03)
- **Ghi chú:** Chờ xác nhận Q-11: Figma đặt tên card đầu là "Tài khoản mẹ", SRS và Epic là "Tài khoản khách hàng".

### TC_EP2_017 - Kiểm tra số liệu card Camera hoạt động bằng số camera Hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-01 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động hiển thị "18"
  2. 3 camera Bảo trì không nằm trong số này
- **Ghi chú:** Trả lời Q-26: camera Bảo trì không tính vào 2 card camera.

### TC_EP2_018 - Kiểm tra số liệu card Camera không hoạt động bằng số camera Không hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-01 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "04"
  2. 3 camera Bảo trì không nằm trong số này
- **Ghi chú:** Trả lời Q-26.

### TC_EP2_019 - Kiểm tra card Camera hoạt động không tính camera vừa chuyển sang Bảo trì

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-03 (AC1)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chuyển Camera Thử 01 và Camera Thử 02 sang chế độ Bảo trì (nhờ Dev thực hiện khi chưa có màn chỉnh sửa camera)
  3. Tải lại Trang chủ
  4. Quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động hiển thị "17"
- **Ghi chú:** Chuyển chế độ Bảo trì tạm nhờ Dev thực hiện vì chưa có màn chỉnh sửa camera (Q-65).

### TC_EP2_020 - Kiểm tra card Camera không hoạt động không tính camera vừa chuyển sang Bảo trì

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-03 (AC1)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chuyển Camera Thử 01 và Camera Thử 02 sang chế độ Bảo trì (nhờ Dev thực hiện khi chưa có màn chỉnh sửa camera)
  3. Tải lại Trang chủ
  4. Quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "03"
  2. Tổng hai card camera là 20, ít hơn 25 camera đúng bằng 5 camera Bảo trì

### TC_EP2_021 - Kiểm tra tài khoản chỉ có quyền Xem camera thấy hai card camera

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-06 (AC2); Ma trận #16
- **Tiền điều kiện:** Tài khoản nhân viên nv.cam@momora.vn chỉ có quyền Xem danh sách và chi tiết camera. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)
  2. Quan sát hàng card trên Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị card Camera hoạt động và card Camera không hoạt động

### TC_EP2_022 - Kiểm tra tài khoản chỉ có quyền Xem camera không thấy card Tài khoản khách hàng

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-06 (AC2); Ma trận #6
- **Tiền điều kiện:** Tài khoản nhân viên nv.cam@momora.vn chỉ có quyền Xem danh sách và chi tiết camera. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)
  2. Quan sát hàng card trên Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ không hiển thị card Tài khoản khách hàng

### TC_EP2_023 - Kiểm tra tài khoản chỉ có quyền Xem tài khoản khách hàng thấy card Tài khoản khách hàng

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-07 (AC2); Ma trận #6
- **Tiền điều kiện:** Tài khoản nhân viên nv.kh@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)
  2. Quan sát hàng card trên Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị card Tài khoản khách hàng với số "03"

### TC_EP2_024 - Kiểm tra tài khoản chỉ có quyền Xem tài khoản khách hàng không thấy hai card camera

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-07 (AC2); Ma trận #16
- **Tiền điều kiện:** Tài khoản nhân viên nv.kh@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)
  2. Quan sát hàng card trên Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ không hiển thị card Camera hoạt động và card Camera không hoạt động

### TC_EP2_025 - Kiểm tra thông báo chưa phân quyền trên Trang chủ của tài khoản chưa có vai trò

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-08 (AC2); SRS ĐN 1.1.2
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn chưa có vai trò. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị lời chào và thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_EP2_026 - Kiểm tra Trang chủ của tài khoản chưa có vai trò không hiển thị card nào

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-08 (AC2)
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn chưa có vai trò. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ không hiển thị card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động

### TC_EP2_027 - Kiểm tra hai card camera biến mất sau khi tài khoản bị gỡ quyền Xem camera và tải lại trang

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-10 (AC2)
- **Tiền điều kiện:** Tài khoản nhân viên nv.tam@momora.vn chỉ có quyền Xem danh sách và chi tiết camera, đang mở Trang chủ và thấy hai card camera. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản nv.tam@momora.vn, quan sát Trang chủ
  2. Nhờ Dev gỡ quyền Xem danh sách và chi tiết camera khỏi vai trò của nv.tam@momora.vn
  3. Tải lại trang (F5)
- **Kết quả mong muốn:**
  1. Trang chủ không còn hai card Camera hoạt động và Camera không hoạt động

### TC_EP2_028 - Kiểm tra ba card nằm trên một hàng ở cửa sổ 1440px

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-11 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Đặt cửa sổ trình duyệt rộng 1440px
  3. Quan sát hàng card trên Trang chủ
- **Kết quả mong muốn:**
  1. Ba card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động nằm trên cùng một hàng

### TC_EP2_029 - Kiểm tra ba card có độ rộng bằng nhau

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-11 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Đặt cửa sổ trình duyệt rộng 1440px
  3. Quan sát độ rộng ba card
- **Kết quả mong muốn:**
  1. Ba card có độ rộng bằng nhau

### TC_EP2_030 - Kiểm tra card Tài khoản khách hàng có tiêu đề, số lớn và hình minh họa

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-11 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng hiển thị tiêu đề
  2. Card hiển thị số lớn
  3. Card hiển thị hình minh họa
- **Ghi chú:** Chờ xác nhận Q-11: Figma đặt tên card đầu là "Tài khoản mẹ".

### TC_EP2_031 - Kiểm tra card Camera hoạt động có tiêu đề, số lớn và hình minh họa

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-11 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động hiển thị tiêu đề
  2. Card hiển thị số lớn
  3. Card hiển thị hình minh họa

### TC_EP2_032 - Kiểm tra card Camera không hoạt động có tiêu đề, số lớn và hình minh họa

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-11 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị tiêu đề
  2. Card hiển thị số lớn
  3. Card hiển thị hình minh họa

### TC_EP2_033 - Kiểm tra số 3 trên card Tài khoản khách hàng hiển thị "03" có số 0 đứng đầu

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-12 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát số trên card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card hiển thị "03"
- **Ghi chú:** Trả lời Q-27: số luôn hiển thị 2 chữ số (Figma "02", "10").

### TC_EP2_034 - Kiểm tra số 4 trên card Camera không hoạt động hiển thị "04" có số 0 đứng đầu

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-12 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát số trên card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card hiển thị "04"
- **Ghi chú:** Trả lời Q-27.

### TC_EP2_035 - Kiểm tra số 18 trên card Camera hoạt động hiển thị "18" không thêm số 0

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-12 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát số trên card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card hiển thị "18" (không thêm số 0 đứng đầu)

### TC_EP2_036 - Kiểm tra card Camera không hoạt động hiển thị "05" khi có 5 camera Không hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-13 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 05 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "05"
  2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang

### TC_EP2_037 - Kiểm tra card Camera không hoạt động hiển thị "09" khi có 9 camera Không hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-13 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 05, 06, 07, 08, 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "09"
  2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang

### TC_EP2_038 - Kiểm tra card Camera không hoạt động hiển thị "10" khi có 10 camera Không hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-13 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 05, 06, 07, 08, 10, 11 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "10"
  2. Số hiển thị đúng 2 chữ số, tự cập nhật không cần tải lại trang

### TC_EP2_039 - Kiểm tra card Tài khoản khách hàng hiển thị "00" khi không có dữ liệu

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-14 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng hiển thị "00"

### TC_EP2_040 - Kiểm tra card Camera hoạt động hiển thị "00" khi không có dữ liệu

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-14 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động hiển thị "00"

### TC_EP2_041 - Kiểm tra card Camera không hoạt động hiển thị "00" khi không có dữ liệu

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-14 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động hiển thị "00"

### TC_EP2_042 - Kiểm tra nền card Camera không hoạt động nổi bật hơn hai card còn lại

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-15 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. So màu nền card Camera không hoạt động với hai card còn lại trên Trang chủ
- **Kết quả mong muốn:**
  1. Nền card Camera không hoạt động đậm hơn, nổi bật hơn nền hai card Tài khoản khách hàng và Camera hoạt động
- **Ghi chú:** Chờ xác nhận M10 / Q-63: SRS ghi màu đỏ để cảnh báo, Figma 398:10672 là màu da cam/đào.

### TC_EP2_043 - Kiểm tra nền hai card Tài khoản khách hàng và Camera hoạt động đúng màu theo thiết kế Figma

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-15 (AC3); Figma 398:10672
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Mở Figma node 398:10672 và Trang chủ cạnh nhau
  3. So màu nền card Tài khoản khách hàng và card Camera hoạt động với thiết kế
- **Kết quả mong muốn:**
  1. Nền hai card trùng màu kem trong thiết kế Figma

### TC_EP2_044 - Kiểm tra màu nền card Camera không hoạt động đúng thiết kế (da cam/đào, không phải đỏ)

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - Figma 398:10672; bộ chức năng TC_TCHU_016
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Mở Figma node 398:10672 và Trang chủ cạnh nhau
  3. So màu nền card Camera không hoạt động với thiết kế
- **Kết quả mong muốn:**
  1. Nền card Camera không hoạt động trùng màu da cam/đào nhấn mạnh trong thiết kế Figma, không phải màu đỏ
- **Ghi chú:** Chờ xác nhận M10 / Q-63: SRS ghi "màu đỏ để cảnh báo".

### TC_EP2_045 - Kiểm tra tooltip icon (i) hiện khi rê chuột lên card Tài khoản khách hàng

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-16 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Rê chuột lên icon (i) cạnh tên card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Tài khoản đang hoạt động"
- **Ghi chú:** Tooltip có trên Figma, SRS chưa mô tả (Q-32).

### TC_EP2_046 - Kiểm tra tooltip icon (i) hiện khi dùng phím Tab đưa focus tới icon

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-16 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Rê chuột ra khỏi icon (i), dùng phím Tab đưa focus tới icon (i) của card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Tài khoản đang hoạt động"

### TC_EP2_047 - Kiểm tra tooltip icon (i) đóng khi nhấn Esc

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-16 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng phím Tab đưa focus tới icon (i) khi tooltip đang hiển thị
  3. Nhấn phím Esc
- **Kết quả mong muốn:**
  1. Tooltip đóng

### TC_EP2_048 - Kiểm tra tooltip "Xem tất cả" khi rê chuột lên mũi tên của card Tài khoản khách hàng

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-17 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Rê chuột lên mũi tên của card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hiển thị tooltip "Xem tất cả"
- **Ghi chú:** Tooltip có trên Figma, SRS chưa mô tả (Q-32).

### TC_EP2_049 - Kiểm tra bấm mũi tên của card Tài khoản khách hàng mở trang "Chức năng đang phát triển"

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-17 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click mũi tên của card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Hệ thống mở trang "Chức năng đang phát triển"
- **Ghi chú:** Tạm thời, bỏ khi có màn thật (M6): sau này mũi tên mở màn Danh sách khách hàng.

### TC_EP2_050 - Kiểm tra dùng phím Tab và Enter trên mũi tên của card Tài khoản khách hàng

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-17 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng phím Tab đưa focus tới mũi tên của card Tài khoản khách hàng
  3. Nhấn phím Enter
- **Kết quả mong muốn:**
  1. Hệ thống mở trang "Chức năng đang phát triển"
- **Ghi chú:** Tạm thời, bỏ khi có màn thật (M6).

### TC_EP2_051 - Kiểm tra hai card camera không có mũi tên

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-17 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Camera hoạt động và card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Hai card camera không có mũi tên

### TC_EP2_052 - Kiểm tra hai card camera không bấm được

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-17 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click vào card Camera hoạt động
  3. Click vào card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Không chuyển trang, không có phản hồi khi click

### TC_EP2_053 - Kiểm tra ba card hiện skeleton khi mạng chậm

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-18 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Giả lập mạng chậm bằng công cụ của trình duyệt
  2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Tải lại Trang chủ, quan sát 3 card trước khi có số liệu
- **Kết quả mong muốn:**
  1. Ba card hiện skeleton (khung chờ tải)

### TC_EP2_054 - Kiểm tra card không hiện số tạm "00" trước khi có dữ liệu khi mạng chậm

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.3-18 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Giả lập mạng chậm bằng công cụ của trình duyệt
  2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Tải lại Trang chủ, quan sát 3 card trước khi có số liệu
- **Kết quả mong muốn:**
  1. Không card nào hiện số tạm "00" khi chưa có dữ liệu

### TC_EP2_055 - Kiểm tra card Camera hoạt động giảm khi camera Hoạt động mất kết nối

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-19 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động tự đổi từ "18" thành "17" mà không cần tải lại trang

### TC_EP2_056 - Kiểm tra card Camera không hoạt động tăng khi camera Hoạt động mất kết nối

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-19 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động tự đổi từ "04" thành "05" mà không cần tải lại trang

### TC_EP2_057 - Kiểm tra card Camera hoạt động tăng khi camera Không hoạt động kết nối lại

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-20 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  3. Không thao tác, quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động tự đổi từ "18" thành "19" mà không cần tải lại trang

### TC_EP2_058 - Kiểm tra card Camera không hoạt động giảm khi camera Không hoạt động kết nối lại

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-20 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  3. Không thao tác, quan sát card Camera không hoạt động
- **Kết quả mong muốn:**
  1. Card Camera không hoạt động tự đổi từ "04" thành "03" mà không cần tải lại trang

### TC_EP2_059 - Kiểm tra hai card camera không đổi khi camera Bảo trì mất kết nối

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-21 (AC4, AC1)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 03 (đang ở chế độ Bảo trì) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát hai card camera
- **Kết quả mong muốn:**
  1. Card Camera hoạt động giữ "18"
  2. Card Camera không hoạt động giữ "04"

### TC_EP2_060 - Kiểm tra card Tài khoản khách hàng tự tăng khi có thêm TK chính Hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.3-22 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev thêm TK khách hàng chính Hoạt động "Khách Thử 08" (giai đoạn này chưa có màn thêm TK chính)
  3. Không thao tác, quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng tự đổi từ "03" thành "04" mà không cần tải lại trang
- **Ghi chú:** TK chính đồng bộ từ MySpa, không tạo được trên Web (SRS QLTK).

### TC_EP2_061 - Kiểm tra tài khoản chỉ có quyền Xem khách hàng không bị ảnh hưởng khi camera mất kết nối

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.3-23 (AC4, AC2)
- **Tiền điều kiện:** Tài khoản nhân viên nv.kh@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng, đang mở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng giữ "03"
  2. Hai card camera không xuất hiện

### TC_EP2_062 - Kiểm tra card Tài khoản khách hàng không tính TK chính Đã khóa

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_047; SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát card Tài khoản khách hàng
  3. Đối chiếu với danh sách: Khách Thử 04 là TK chính Đã khóa
- **Kết quả mong muốn:**
  1. Card hiển thị "03", không tính Khách Thử 04 (TK chính Đã khóa)

### TC_EP2_063 - Kiểm tra card Tài khoản khách hàng không tính TK chính đã xóa

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_049; SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev xóa TK chính "Khách Thử 03" (Khách Thử 03 phải ở trạng thái Đã khóa trước khi xóa)
  3. Tải lại Trang chủ
  4. Quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card hiển thị "02" (không tính TK chính đã xóa)

### TC_EP2_064 - Kiểm tra card Tài khoản khách hàng không tính TK phụ (người thân)

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_048; Epic 2 TC-2.3-02 (AC1)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev thêm TK phụ Hoạt động "Khách Thử 07" liên kết Khách Thử 02
  3. Tải lại Trang chủ
  4. Quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card vẫn hiển thị "03" (TK phụ Khách Thử 05, 06, 07 không được tính)

### TC_EP2_065 - Kiểm tra card Tài khoản khách hàng tự giảm khi khóa 1 TK chính

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_066; SRS QLTK 2.5
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev khóa TK chính Hoạt động "Khách Thử 02" (hoặc khóa trên màn Danh sách khách hàng nếu đã có)
  3. Không thao tác, quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng tự đổi từ "03" thành "02" mà không cần tải lại trang

### TC_EP2_066 - Kiểm tra card Tài khoản khách hàng tự tăng khi mở khóa 1 TK chính

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_067; SRS QLTK 2.6
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev mở khóa TK chính "Khách Thử 04" (hoặc mở khóa trên màn Danh sách khách hàng nếu đã có)
  3. Không thao tác, quan sát card Tài khoản khách hàng
- **Kết quả mong muốn:**
  1. Card Tài khoản khách hàng tự đổi từ "03" thành "04" mà không cần tải lại trang

### TC_EP2_067 - Kiểm tra card Camera hoạt động hiển thị "100" khi có 100 camera Hoạt động

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - G7; Epic 2 TC-2.3-12 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev chuẩn bị 100 camera Hoạt động (bộ dữ liệu lớn)
  3. Tải lại Trang chủ
  4. Quan sát card Camera hoạt động
- **Kết quả mong muốn:**
  1. Card Camera hoạt động hiển thị "100", không bị cắt hay xuống dòng

### TC_EP2_068 - Kiểm tra thông báo lỗi khi mất kết nối mạng lúc tải Trang chủ

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_070; SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Ngắt kết nối mạng của máy kiểm thử
  2. Mở Trang chủ (đăng nhập sẵn trước khi ngắt mạng rồi tải lại trang)
  3. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." ở góc trên bên phải, tự đóng sau 3 giây
  2. Không hiện số liệu sai
- **Ghi chú:** Chờ xác nhận: SRS chưa mô tả hiển thị của card và bảng khi lỗi tải (Epic chỉ có skeleton và trạng thái rỗng).

### TC_EP2_069 - Kiểm tra card khi máy chủ lỗi lúc tải số liệu thống kê

- **Nhóm:** Story 2.3 - Ba card thống kê · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_071; SRS chung - Thông báo hệ thống
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev giả lập máy chủ lỗi khi tải số liệu thống kê
  3. Tải lại Trang chủ
  4. Quan sát 3 card
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Card không hiển thị số liệu sai
- **Ghi chú:** Chờ xác nhận: trạng thái của card khi lỗi tải chưa có trong SRS và Figma.

### TC_EP2_070 - Kiểm tra khu Danh sách camera nằm dưới hàng card

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-01 (AC1); Figma 398:10672
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát vị trí khu Danh sách camera so với hàng card
- **Kết quả mong muốn:**
  1. Khu Danh sách camera nằm bên dưới hàng ba card

### TC_EP2_071 - Kiểm tra tiêu đề khu Danh sách camera nằm bên trái

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-01 (AC1); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát tiêu đề khu Danh sách camera
- **Kết quả mong muốn:**
  1. Tiêu đề "Danh sách camera" hiển thị ở bên trái

### TC_EP2_072 - Kiểm tra liên kết "Xem tất cả" nằm bên phải khu Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-01 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát liên kết "Xem tất cả" ở khu Danh sách camera
- **Kết quả mong muốn:**
  1. Liên kết "Xem tất cả" hiển thị ở bên phải

### TC_EP2_073 - Kiểm tra liên kết "Xem tất cả" có màu thương hiệu và gạch chân

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-01 (AC1); Figma 398:10672
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát màu và kiểu chữ của liên kết "Xem tất cả"
- **Kết quả mong muốn:**
  1. Liên kết "Xem tất cả" có màu thương hiệu và có gạch chân

### TC_EP2_074 - Kiểm tra tài khoản chỉ có quyền Xem camera thấy khu Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-01 (AC1); Ma trận #16
- **Tiền điều kiện:** Tài khoản nhân viên nv.cam@momora.vn chỉ có quyền Xem danh sách và chi tiết camera. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết camera (nv.cam@momora.vn)
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Khu Danh sách camera hiển thị bên dưới hàng card
  2. Có liên kết "Xem tất cả"

### TC_EP2_075 - Kiểm tra bấm "Xem tất cả" chuyển tới màn Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-02 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click liên kết "Xem tất cả" ở khu Danh sách camera
- **Kết quả mong muốn:**
  1. Hệ thống chuyển tới màn Danh sách camera
- **Ghi chú:** Màn Danh sách camera chưa có SRS (Q-65).

### TC_EP2_076 - Kiểm tra dùng phím Tab và Enter trên liên kết "Xem tất cả"

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-02 (AC1); SRS ĐN 2.2
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng phím Tab đưa focus tới liên kết "Xem tất cả"
  3. Nhấn phím Enter
- **Kết quả mong muốn:**
  1. Hệ thống chuyển tới màn Danh sách camera
- **Ghi chú:** Màn Danh sách camera chưa có SRS (Q-65).

### TC_EP2_077 - Kiểm tra tài khoản không có quyền Xem camera không thấy khu Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_087; Epic 2 TC-2.4-03 (AC2)
- **Tiền điều kiện:** Tài khoản nhân viên nv.kh@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng (nv.kh@momora.vn)
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị khu Danh sách camera
  2. Không hiển thị liên kết "Xem tất cả"
- **Ghi chú:** Trả lời Q-28: không có quyền xem camera thì ẩn cả khu Danh sách camera.

### TC_EP2_078 - Kiểm tra tài khoản chưa có vai trò không thấy khu Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_088; Epic 2 TC-2.4-04 (AC2)
- **Tiền điều kiện:** Tài khoản nhân viên nv.chuaquyen@momora.vn chưa có vai trò. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của tài khoản nhân viên chưa có vai trò (nv.chuaquyen@momora.vn)
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị khu Danh sách camera

### TC_EP2_079 - Kiểm tra bảng Danh sách camera chỉ có hai cột Tên camera và Trạng thái

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-05 (AC3); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát tiêu đề các cột của bảng
- **Kết quả mong muốn:**
  1. Bảng chỉ có hai cột: "Tên camera", "Trạng thái"
- **Ghi chú:** Giai đoạn đầu (M11): bảng Trang chủ chỉ có 2 cột (Tên camera, Trạng thái); SRS và Figma có 8 cột.

### TC_EP2_080 - Kiểm tra ô Tên camera hiển thị tên camera ở dòng chính

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-05 (AC3); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát ô Tên camera của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Dòng chính của ô hiển thị "Camera Thử 01"
- **Ghi chú:** Giai đoạn đầu (M11): bảng Trang chủ chỉ có 2 cột (Tên camera, Trạng thái); SRS và Figma có 8 cột.

### TC_EP2_081 - Kiểm tra ô Tên camera hiển thị mã thiết bị ở dòng phụ

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-05 (AC3); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát ô Tên camera của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Dòng phụ của ô hiển thị mã thiết bị "stream-test-01"
- **Ghi chú:** Giai đoạn đầu (M11): bảng Trang chủ chỉ có 2 cột (Tên camera, Trạng thái); SRS và Figma có 8 cột.

### TC_EP2_082 - Kiểm tra Tên camera là chữ thường: không gạch chân, con trỏ không đổi

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-06 (AC3); SRS ĐN 2.4
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Rê chuột lên Tên camera của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Tên camera không có gạch chân
  2. Con trỏ chuột không đổi thành hình bàn tay
- **Ghi chú:** Giai đoạn đầu (M11): SRS ghi Tên camera là hyperlink, Epic để chữ thường vì chưa có màn chi tiết camera.

### TC_EP2_083 - Kiểm tra bấm vào Tên camera không chuyển trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-06 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click vào Tên camera của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Không chuyển trang, vẫn ở Trang chủ
- **Ghi chú:** Giai đoạn đầu (M11).

### TC_EP2_084 - Kiểm tra phím Tab không dừng ở Tên camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-06 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng phím Tab đi qua các phần tử của bảng
- **Kết quả mong muốn:**
  1. Focus không dừng ở Tên camera
- **Ghi chú:** Giai đoạn đầu (M11).

### TC_EP2_085 - Kiểm tra bảng không có các cột Nôi - Phòng, Thông tin mẹ, Bé được gán, Tài khoản người thân, Tác vụ

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-07 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát tiêu đề cột của bảng, cuộn ngang bảng nếu có thanh cuộn
- **Kết quả mong muốn:**
  1. Bảng không có cột Nôi - Phòng
  2. Bảng không có cột Thông tin mẹ
  3. Bảng không có cột Bé được gán
  4. Bảng không có cột Tài khoản người thân
  5. Bảng không có cột Tác vụ
- **Ghi chú:** Giai đoạn đầu (M11): bảng Trang chủ chỉ có 2 cột (Tên camera, Trạng thái); SRS và Figma có 8 cột.

### TC_EP2_086 - Kiểm tra bảng không có cột trống thay thế cho các cột đã tách

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-07 (AC3)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát toàn bộ bề ngang bảng
- **Kết quả mong muốn:**
  1. Bảng không có cột trống nào
- **Ghi chú:** Giai đoạn đầu (M11): bảng Trang chủ chỉ có 2 cột (Tên camera, Trạng thái); SRS và Figma có 8 cột.

### TC_EP2_087 - Kiểm tra badge "Hoạt động" của Camera Thử 01 có màu xanh lá

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-08 (AC3); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Badge hiển thị nhãn chữ "Hoạt động"
  2. Badge có màu xanh lá
- **Ghi chú:** Màu theo SRS (Hoạt động xanh lá, Không hoạt động đỏ, Bảo trì cam).

### TC_EP2_088 - Kiểm tra badge "Không hoạt động" của Camera Thử 02 có màu đỏ

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-08 (AC3); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 02
- **Kết quả mong muốn:**
  1. Badge hiển thị nhãn chữ "Không hoạt động"
  2. Badge có màu đỏ
- **Ghi chú:** Màu theo SRS (Hoạt động xanh lá, Không hoạt động đỏ, Bảo trì cam).

### TC_EP2_089 - Kiểm tra badge "Bảo trì" của Camera Thử 03 có màu cam

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-08 (AC3); SRS ĐN 2.4 (Trạng thái)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 50 dòng/trang
  3. Quan sát badge trạng thái của dòng Camera Thử 03
- **Kết quả mong muốn:**
  1. Badge hiển thị nhãn chữ "Bảo trì"
  2. Badge có màu cam
- **Ghi chú:** Màu theo SRS (Hoạt động xanh lá, Không hoạt động đỏ, Bảo trì cam).

### TC_EP2_090 - Kiểm tra thứ tự camera ở trang 1 (Không hoạt động trước, rồi tên A→Z)

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-09 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Đọc thứ tự 10 camera ở trang 1 của bảng
- **Kết quả mong muốn:**
  1. Thứ tự: Camera Thử 02, 09, 17, 24, 01, 03, 04, 05, 06, 07
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_091 - Kiểm tra thứ tự camera ở trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-10 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Đọc thứ tự camera ở trang 2
- **Kết quả mong muốn:**
  1. Thứ tự: Camera Thử 08, 10, 11, 12, 13, 14, 15, 16, 18, 19
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_092 - Kiểm tra thứ tự camera ở trang 3

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-10 (AC4)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > hai lần để sang trang 3
  3. Đọc thứ tự camera ở trang 3
- **Kết quả mong muốn:**
  1. Thứ tự: Camera Thử 20, 21, 22, 23, 25
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_093 - Kiểm tra camera vừa mất kết nối chuyển lên nhóm Không hoạt động ở trang 1

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-11 (AC4, AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 05 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát trang 1 của bảng
- **Kết quả mong muốn:**
  1. Không tải lại trang
  2. Trang 1 thành: Camera Thử 02, 05, 09, 17, 24, 01, 03, 04, 06, 07
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_094 - Kiểm tra thứ tự 15 camera của bộ sắp xếp khi chọn 20 dòng/trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-12 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang ở ô số bản ghi/trang
  3. Đọc thứ tự 15 camera
- **Kết quả mong muốn:**
  1. Thứ tự: Cổng Chính, Đồi Thông, an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Cầu Thang, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_095 - Kiểm tra chữ thường không bị xếp sau chữ hoa: an khang đứng trước Ăng Ten

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-13 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "an khang" và "Ăng Ten"
- **Kết quả mong muốn:**
  1. "an khang" đứng đầu nhóm Hoạt động, trước "Ăng Ten"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_096 - Kiểm tra chữ thường không bị xếp sau chữ hoa: yên bình đứng trước ZEN

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-13 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "yên bình" và "ZEN"
- **Kết quả mong muốn:**
  1. "yên bình" đứng trước "ZEN"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_097 - Kiểm tra thứ tự chữ có dấu: Ă trước Â (Ăng Ten và Ấm Áp)

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-14 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "Ăng Ten" và "Ấm Áp"
- **Kết quả mong muốn:**
  1. "Ăng Ten" đứng trước "Ấm Áp"
  2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_098 - Kiểm tra thứ tự chữ có dấu: D trước Đ (Dương Liễu và Đông Hà)

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-14 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "Dương Liễu" và "Đông Hà"
- **Kết quả mong muốn:**
  1. "Dương Liễu" đứng trước "Đông Hà"
  2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_099 - Kiểm tra thứ tự chữ có dấu: E trước Ê (Em Bé và Êm Đềm)

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-14 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "Em Bé" và "Êm Đềm"
- **Kết quả mong muốn:**
  1. "Em Bé" đứng trước "Êm Đềm"
  2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_100 - Kiểm tra thứ tự chữ có dấu: Ô sau Ê và trước Y, Z (Ốc Đảo và ZEN)

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-14 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. So vị trí "Ốc Đảo" và "ZEN"
- **Kết quả mong muốn:**
  1. "Ốc Đảo" đứng sau "Êm Đềm" và trước "ZEN"
  2. Không camera có tên có dấu nào bị dồn xuống cuối bảng sau "ZEN"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_101 - Kiểm tra tên trùng khi không phân biệt hoa thường thì xếp theo mã thiết bị

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-15 (AC4)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. Xem hai dòng "bình minh" (stream-sx-08) và "Bình Minh" (stream-sx-09)
- **Kết quả mong muốn:**
  1. "bình minh" (stream-sx-08) đứng trước "Bình Minh" (stream-sx-09)
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_102 - Kiểm tra nhóm Không hoạt động khi camera Ấm Áp mất kết nối

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-16 (AC4, AC7)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. Làm camera "Ấm Áp" (stream-sx-10) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  4. Quan sát nhóm Không hoạt động ở đầu bảng
- **Kết quả mong muốn:**
  1. Nhóm Không hoạt động thành: Ấm Áp, Cổng Chính, Đồi Thông
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_103 - Kiểm tra nhóm Không hoạt động khi hai camera Ấm Áp và Bình Minh mất kết nối

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-16 (AC4, AC7)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. Làm camera "Ấm Áp" (stream-sx-10) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  4. Làm camera "Bình Minh" (stream-sx-09) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  5. Quan sát nhóm Không hoạt động ở đầu bảng và dòng "bình minh"
- **Kết quả mong muốn:**
  1. Nhóm Không hoạt động thành: Ấm Áp, Bình Minh, Cổng Chính, Đồi Thông
  2. "bình minh" (stream-sx-08) vẫn ở nhóm Hoạt động
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_104 - Kiểm tra trang 1 kết thúc ở Đông Hà khi chọn 10 dòng/trang với bộ sắp xếp

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-17 (AC4, AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, quan sát trang 1
- **Kết quả mong muốn:**
  1. Trang 1 kết thúc ở "Đông Hà"
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_105 - Kiểm tra thứ tự liên tục qua ranh giới trang khi sang trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-17 (AC4, AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn. Bộ dữ liệu sắp xếp 15 camera (thay bộ chuẩn): Cổng Chính, Đồi Thông (Không hoạt động); an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN (Hoạt động); Cầu Thang (Bảo trì). Mã thiết bị dạng stream-sx-NN hiển thị ở dòng phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > để sang trang 2
- **Kết quả mong muốn:**
  1. Trang 2: Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_106 - Kiểm tra bảng có 10 dòng mỗi trang mặc định

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát số dòng của bảng trên Trang chủ
- **Kết quả mong muốn:**
  1. Bảng hiển thị 10 dòng
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_107 - Kiểm tra vùng phân trang nằm giữa, dưới bảng

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát vị trí vùng phân trang
- **Kết quả mong muốn:**
  1. Vùng phân trang nằm ở giữa, ngay dưới bảng
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_108 - Kiểm tra ô số bản ghi/trang mặc định là 10

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Ô số bản ghi/trang đang chọn 10
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_109 - Kiểm tra các lựa chọn số bản ghi/trang gồm 10, 20, 50

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5); SRS ĐN 2.4
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click ô số bản ghi/trang để mở danh sách lựa chọn
- **Kết quả mong muốn:**
  1. Danh sách lựa chọn gồm đúng 10, 20, 50
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_110 - Kiểm tra hiển thị trang hiện tại là 1 ở trang đầu

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát chỉ số trang ở vùng phân trang
- **Kết quả mong muốn:**
  1. Hiển thị trang hiện tại là 1
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_111 - Kiểm tra hiển thị tổng số trang là 3 với 25 camera và 10 dòng/trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-19 (AC5)
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát chỉ số trang ở vùng phân trang
- **Kết quả mong muốn:**
  1. Hiển thị tổng số trang là 3
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_112 - Kiểm tra nút < bị tắt ở trang đầu

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-20 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát nút < ở trang 1
- **Kết quả mong muốn:**
  1. Nút < bị tắt (không bấm được)

### TC_EP2_113 - Kiểm tra nút > bấm được ở trang đầu

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-20 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát nút > ở trang 1
- **Kết quả mong muốn:**
  1. Nút > bấm được

### TC_EP2_114 - Kiểm tra nhãn của hai nút phân trang là "Trang trước" và "Trang sau"

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-20 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng trình đọc màn hình (hoặc công cụ kiểm tra khả năng truy cập của trình duyệt) đọc nhãn nút < và nút >
- **Kết quả mong muốn:**
  1. Nhãn nút < là "Trang trước"
  2. Nhãn nút > là "Trang sau"

### TC_EP2_115 - Kiểm tra hiển thị trang 2 trên tổng 3 và hai nút bấm được ở trang giữa

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-21 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
- **Kết quả mong muốn:**
  1. Hiển thị trang 2 trên tổng 3
  2. Cả nút < và nút > đều bấm được
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_116 - Kiểm tra trang cuối có 5 dòng và nút > bị tắt

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-21 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > hai lần để sang trang 3
- **Kết quả mong muốn:**
  1. Trang 3 có 5 dòng
  2. Hiển thị trang 3 trên tổng 3
  3. Nút > bị tắt
  4. Nút < bấm được
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_117 - Kiểm tra đổi sang 20 dòng/trang ở trang 2 thì về trang 1

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-22 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Chọn 20 ở ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Bảng về trang 1
  2. Bảng có 20 dòng
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_118 - Kiểm tra tổng số trang và nút < khi chọn 20 dòng/trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-22 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Chọn 20 ở ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 1 trên tổng 2
  2. Nút < bị tắt
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_119 - Kiểm tra đổi sang 50 dòng/trang ở trang 3 thì về trang 1 và hiện đủ 25 camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-23 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > hai lần để sang trang 3
  3. Chọn 50 ở ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Bảng về trang 1
  2. Bảng có đủ 25 camera
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_120 - Kiểm tra tổng số trang và hai nút phân trang khi chọn 50 dòng/trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-23 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > hai lần để sang trang 3
  3. Chọn 50 ở ô số bản ghi/trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 1 trên tổng 1
  2. Cả nút < và nút > bị tắt
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_121 - Kiểm tra dùng phím Tab và Enter trên nút > để sang trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-24 (AC5, AC8)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Dùng phím Tab đưa focus tới nút >
  3. Nhấn phím Enter
- **Kết quả mong muốn:**
  1. Bảng sang trang 2
  2. Số trang hiện tại thành 2
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_122 - Kiểm tra dùng phím Tab và Space trên nút < để về trang 1

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-24 (AC5, AC8)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Dùng phím Tab đưa focus tới nút <
  4. Nhấn phím Space
- **Kết quả mong muốn:**
  1. Bảng về trang 1
- **Ghi chú:** Chờ xác nhận M13 / Q-10, Q-64: Epic mặc định 10 dòng/trang (10, 20, 50) hiển thị "trang hiện tại / tổng số trang"; SRS chung 20 dòng (10, 20, 50, 100); Figma 20/trang với nút số trang.

### TC_EP2_123 - Kiểm tra chuyển trang bằng cách bấm số trang

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_058; Figma Homepage
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click số trang 2 ở vùng phân trang
- **Kết quả mong muốn:**
  1. Bảng sang trang 2
  2. Số trang hiện tại thành 2
- **Ghi chú:** Chờ xác nhận M13 / Q-64: Epic chỉ mô tả nút < >, Figma có nút số trang.

### TC_EP2_124 - Kiểm tra bảng hiện skeleton khi mạng chậm

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-25 (AC6)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Giả lập mạng chậm bằng công cụ của trình duyệt
  2. Đăng nhập bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  3. Tải lại Trang chủ, quan sát bảng trước khi có dữ liệu
- **Kết quả mong muốn:**
  1. Bảng hiện skeleton cho các hàng

### TC_EP2_125 - Kiểm tra chữ hiển thị trong khu Danh sách camera khi không có camera nào

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-26 (AC6); SRS chung - Danh sách
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát khu Danh sách camera
- **Kết quả mong muốn:**
  1. Khu Danh sách camera hiển thị trạng thái rỗng với dòng chữ "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
- **Ghi chú:** Chờ xác nhận M17 / Q-67: Epic dẫn Figma 401:28970, thực tế đó là màn Quản lý camera khi tìm không ra (chữ "Không tìm thấy camera nào"); Trang chủ chưa có thiết kế trạng thái rỗng. Kết quả tạm theo SRS chung.

### TC_EP2_126 - Kiểm tra hình minh họa trạng thái rỗng của khu Danh sách camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-26 (AC6)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát khu Danh sách camera
- **Kết quả mong muốn:**
  1. Hiển thị hình minh họa trạng thái rỗng theo thiết kế
- **Ghi chú:** Chờ xác nhận M17 / Q-67: chưa có thiết kế hình minh họa cho Trang chủ.

### TC_EP2_127 - Kiểm tra khu Danh sách camera rỗng không có dòng trống và không báo lỗi

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-26 (AC6)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát khu Danh sách camera
- **Kết quả mong muốn:**
  1. Không có dòng trống nào trong bảng
  2. Không hiển thị thông báo lỗi
- **Ghi chú:** Chờ xác nhận M17 / Q-67.

### TC_EP2_128 - Kiểm tra trạng thái rỗng biến mất khi có camera đầu tiên được thêm

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-28 (AC6, AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev thêm camera "Camera Thử 26" (hoặc thêm ở màn Thêm camera nếu đã có)
  3. Không thao tác, quan sát khu Danh sách camera
- **Kết quả mong muốn:**
  1. Trạng thái rỗng biến mất
  2. Không cần tải lại trang
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_129 - Kiểm tra camera đầu tiên mới thêm hiển thị trong bảng với badge "Không hoạt động"

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-28 (AC6, AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Bộ dữ liệu rỗng: môi trường không có camera nào và không có TK khách hàng chính Hoạt động nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhờ Dev thêm camera "Camera Thử 26" (hoặc thêm ở màn Thêm camera nếu đã có)
  3. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Bảng có một dòng Camera Thử 26
  2. Badge trạng thái là "Không hoạt động"
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_130 - Kiểm tra badge của Camera Thử 01 đổi sau khi mất kết nối

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-29 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát dòng Camera Thử 01
- **Kết quả mong muốn:**
  1. Không tải lại trang
  2. Badge Camera Thử 01 đổi thành "Không hoạt động"

### TC_EP2_131 - Kiểm tra Camera Thử 01 chuyển lên nhóm Không hoạt động ở đầu bảng

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Cao · **Tham chiếu:** Epic 2 - TC-2.4-29 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 01 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát đầu bảng
- **Kết quả mong muốn:**
  1. Camera Thử 01 chuyển vào nhóm Không hoạt động ở đầu bảng
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_132 - Kiểm tra bảng giữ trang 2 và làm mới nội dung khi camera ở trang 1 mất kết nối

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-30 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Làm Camera Thử 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Không tải lại trang
  2. Bảng vẫn ở trang 2
  3. Nội dung trang 2: Camera Thử 07, 08, 11, 12, 13, 14, 15, 16, 18, 19
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_133 - Kiểm tra camera mất kết nối không còn ở trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-30 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Click nút > để sang trang 2
  3. Làm Camera Thử 10 mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Camera Thử 10 không còn ở trang 2

### TC_EP2_134 - Kiểm tra bảng vẫn 20 dòng/trang khi camera kết nối lại

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-31 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Không tải lại trang
  2. Bảng vẫn 20 dòng mỗi trang

### TC_EP2_135 - Kiểm tra badge Camera Thử 02 đổi và rời nhóm Không hoạt động khi kết nối lại

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-31 (AC7)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Chọn 20 dòng/trang
  3. Kết nối lại Camera Thử 02 (bật lại camera hoặc nhờ Dev giả lập camera kết nối lại)
  4. Không thao tác, quan sát dòng Camera Thử 02
- **Kết quả mong muốn:**
  1. Badge Camera Thử 02 đổi thành "Hoạt động"
  2. Camera Thử 02 rời nhóm Không hoạt động
- **Ghi chú:** Chờ xác nhận M12 / Q-62: thứ tự sắp xếp (Không hoạt động trước, rồi tên A→Z) chưa có trong SRS; SRS chung ghi mặc định theo Thời gian tạo giảm dần.

### TC_EP2_136 - Kiểm tra badge Camera Bảo trì giữ nguyên khi camera mất kết nối

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-32 (AC7); SRS ĐN 2.4
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Làm Camera Thử 12 (đang ở chế độ Bảo trì, trực tuyến) mất kết nối (ngắt camera hoặc nhờ Dev giả lập camera mất kết nối)
  3. Không thao tác, quan sát dòng Camera Thử 12
- **Kết quả mong muốn:**
  1. Badge Camera Thử 12 giữ "Bảo trì"

### TC_EP2_137 - Kiểm tra bảng tự lùi về trang 2 khi trang 3 hết dòng

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-33 (AC7)
- **Tiền điều kiện:** Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01). Nhờ Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3 (chỉ có Camera Thử 20, hiển thị trang 3 trên tổng 3)
  3. Nhờ Dev xóa Camera Thử 05 (giai đoạn này chưa có màn xóa camera)
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Không tải lại trang
  2. Bảng tự lùi về trang 2
  3. Nội dung trang 2: Camera Thử 10, 11, 12, 13, 14, 15, 16, 18, 19, 20
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_138 - Kiểm tra tổng số trang và nút > sau khi bảng lùi về trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-33 (AC7)
- **Tiền điều kiện:** Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01). Nhờ Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3
  3. Nhờ Dev xóa Camera Thử 05
  4. Không thao tác, quan sát vùng phân trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 2 trên tổng 2
  2. Nút > bị tắt
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_139 - Kiểm tra không hiện trạng thái rỗng khi bảng lùi về trang 2

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-33 (AC7)
- **Tiền điều kiện:** Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01). Nhờ Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > hai lần để sang trang 3
  3. Nhờ Dev xóa Camera Thử 05
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Không hiển thị trạng thái rỗng
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_140 - Kiểm tra bảng vẫn ở trang 2 khi trang 2 còn dòng sau khi xóa camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-34 (AC7)
- **Tiền điều kiện:** Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01). Nhờ Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > để sang trang 2
  3. Nhờ Dev xóa Camera Thử 05
  4. Không thao tác, quan sát bảng
- **Kết quả mong muốn:**
  1. Bảng vẫn ở trang 2
  2. Nội dung trang 2: Camera Thử 10, 11, 12, 13, 14, 15, 16, 18, 19, 20
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_141 - Kiểm tra tổng số trang thành 2 sau khi xóa camera

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 2 - TC-2.4-34 (AC7)
- **Tiền điều kiện:** Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01). Nhờ Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Giữ 10 dòng/trang, click nút > để sang trang 2
  3. Nhờ Dev xóa Camera Thử 05
  4. Không thao tác, quan sát vùng phân trang
- **Kết quả mong muốn:**
  1. Tổng số trang thành 2
- **Ghi chú:** Chờ xác nhận M15 / Q-65: thao tác thêm/xóa camera cần màn chưa có SRS, tạm nhờ Dev thực hiện.

### TC_EP2_142 - Kiểm tra thứ tự focus bằng phím Tab trên Trang chủ

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-35 (AC8)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Đưa focus tới nút Đăng xuất của Sidebar
  3. Nhấn phím Tab liên tục tới hết trang, ghi thứ tự phần tử nhận focus
- **Kết quả mong muốn:**
  1. Thứ tự: icon (i) và mũi tên của card Tài khoản khách hàng, "Xem tất cả", các phần tử trong bảng (nếu có), ô số dòng/trang, nút < (nếu bấm được), nút >

### TC_EP2_143 - Kiểm tra vòng focus luôn thấy rõ ở mọi bước khi dùng phím Tab

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-35 (AC8)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Nhấn phím Tab liên tục tới hết trang, quan sát vòng focus ở mỗi bước
- **Kết quả mong muốn:**
  1. Vòng focus thấy rõ ở mọi phần tử nhận focus

### TC_EP2_144 - Kiểm tra ba trạng thái camera vẫn phân biệt được nhờ nhãn chữ khi không có màu

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 2 - TC-2.4-36 (AC8)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Bật chế độ xem thang xám hoặc mô phỏng mù màu của trình duyệt
  3. Chọn 50 dòng/trang, xem badge của Camera Thử 01, 02, 03
- **Kết quả mong muốn:**
  1. Ba trạng thái vẫn phân biệt được nhờ nhãn chữ "Hoạt động", "Không hoạt động", "Bảo trì"

### TC_EP2_145 - Kiểm tra tên camera rất dài bị cắt gọn và hiển thị đầy đủ khi rê chuột

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - G7
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Có camera "Camera Thử Có Tên Rất Dài ..." (tên dài 100 ký tự). Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát ô Tên camera của camera có tên dài
  3. Rê chuột lên tên camera đó
- **Kết quả mong muốn:**
  1. Tên camera bị cắt gọn bằng dấu "…", không làm vỡ bố cục bảng
  2. Rê chuột hiển thị tên đầy đủ
- **Ghi chú:** Chờ xác nhận: SRS và Epic chưa mô tả cách hiển thị tên camera dài và tooltip.

### TC_EP2_146 - Kiểm tra tên camera chứa HTML hoặc script không bị thực thi

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - G7
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã có tài khoản. Có camera tên "<b>Test</b><script>alert(1)</script>". Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Quan sát ô Tên camera của camera có tên chứa HTML/script
- **Kết quả mong muốn:**
  1. Tên camera hiển thị nguyên văn dạng chữ "<b>Test</b><script>alert(1)</script>"
  2. Không có chữ in đậm, không có hộp thoại nào bật lên
- **Ghi chú:** Tên camera nhập từ màn Thêm camera hoặc do Dev chuẩn bị.

### TC_EP2_147 - Kiểm tra hiển thị Trang chủ trên Microsoft Edge

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_096
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Mở Web quản trị Momora trên Microsoft Edge, đăng nhập bằng tài khoản Super Admin sa.test01@momora.vn
  2. Quan sát 3 card, bảng và phân trang
- **Kết quả mong muốn:**
  1. Ba card, bảng Danh sách camera và phân trang hiển thị đúng bố cục
  2. Dữ liệu tự cập nhật khi camera mất kết nối

### TC_EP2_148 - Kiểm tra bố cục Trang chủ ở độ phân giải 1920px

- **Nhóm:** Story 2.4 - Bảng camera · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_100
- **Tiền điều kiện:** Đã có tài khoản Super Admin sa.test01@momora.vn trạng thái Hoạt động. Dữ liệu chuẩn Epic 2 đã nạp: 25 camera "Camera Thử 01"…"Camera Thử 25" (18 Hoạt động; 4 Không hoạt động là Camera Thử 02, 09, 17, 24; 3 Bảo trì là Camera Thử 03, 04, 12); 3 TK khách hàng chính Hoạt động (Khách Thử 01, 02, 03), 1 TK chính Đã khóa (Khách Thử 04), 2 TK phụ (Khách Thử 05, 06 liên kết Khách Thử 01)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test01@momora.vn)
  2. Đặt cửa sổ trình duyệt rộng 1920px
  3. Quan sát 3 card, bảng và phân trang
- **Kết quả mong muốn:**
  1. Bố cục hiển thị đầy đủ, không vỡ, không có thanh cuộn ngang
