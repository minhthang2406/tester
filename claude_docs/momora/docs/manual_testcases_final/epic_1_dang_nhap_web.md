# EP1 - Epic 1: Đăng nhập, phiên làm việc, Sidebar, Đăng xuất

> Module: **Epic 1 - Đăng nhập Web quản trị** · Tổng: **127** testcase · File Excel: `epic_1_dang_nhap_web.xlsx` · Sinh từ `_source/epic_1_dang_nhap_web.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/testcases_from_ai_team/epic-1-test-cases.md (nhóm K sau review, đã chuẩn hóa); pdr/review_testcases_ai_team.md; SRS Đăng nhập v1.2 (mục 1.1, 1.2, 2); SRS Quản lý TK mục 1.4, 1.5; Figma 367-550 (màn Đăng nhập); Bộ testcase chức năng docs/testcases/ (file 01, 02, 03) cho phần bổ sung

**Tóm tắt:** Kiểm tra từ góc nhìn người dùng việc nhân viên đăng nhập Web quản trị bằng tài khoản Google (các kết quả đăng nhập, tự tạo tài khoản, phiên làm việc), Trang chủ tối thiểu, Sidebar theo quyền và Đăng xuất. Đã lược bỏ test case kỹ thuật (DB, đọc code, CI, gọi API, CLI) của file gốc; viết theo thiết kế Epic, ghi chú chỗ khác SRS / Figma.

**Giả định:**

1. Kết quả mong muốn viết theo Epic 1 (thiết kế sắp triển khai); chỗ khác SRS / Figma có ghi chú "Chờ xác nhận M<số> / Q-<số>" theo pdr/review_testcases_ai_team.md.
2. Tên miền tổ chức giả định là momora.vn; tài khoản test: sa.test01 (Super Admin, họ tên Quản Trị Thử), nv.moi02 (chưa có vai trò, họ tên Nhân Viên A), nv.hoatdong01, nv.khoa01 (Đã khóa), nv.daxoa01 (đã xóa), nv.tam01 (dùng cho test khóa / mở khóa), nv.pq01 (chỉ quyền xem nhân viên), nv.pq06 (chỉ quyền xem khách hàng), nv.xemvt (chỉ quyền xem vai trò), nv.pq16 (chỉ quyền xem camera).
3. Các bước cần khóa / mở khóa / kết thúc phiên tài khoản được làm qua màn Quản lý tài khoản nếu đã có, nếu chưa có thì nhờ Dev / Vận hành thực hiện.
4. Các TC dùng tài khoản Google khác danh tính nhưng cùng email, email chưa xác minh, tài khoản thuộc tổ chức Google khác chỉ làm được trên môi trường Google giả lập (M16), không làm được với Google thật.
5. TC cần cấu hình riêng (thời gian phiên ngắn hạn, thời hạn nghỉ 5 phút, đặt thời gian phiên quá 24 giờ) cần Dev cấu hình môi trường trước khi chạy.
6. Đường dẫn màn Quản lý camera dùng làm ví dụ màn nội bộ; màn Quản lý camera chưa có SRS nên chỉ dùng để kiểm điều hướng / chuyển hướng.

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-11; Q-12; Q-29; Q-30; Q-31; Q-59; Q-60; Q-61

**Test case của file gốc không đưa vào (nhóm X, B theo review):**

- DB / migration / ràng buộc dữ liệu (X): TC-1.1-01, 02, 03, 04; TC-1.2-01
- Đọc code / mã nguồn (X): TC-1.1-13; TC-1.4-21, 30
- CI / lint / nhánh thử của Dev (X): TC-1.2-06; TC-1.3-45; TC-1.6-23; TC-1.8-06, 07, 10
- Tài liệu / cấu hình / OpenAPI / dữ liệu seed (X): TC-1.1-14, 15; TC-1.3-36, 37, 46; TC-1.8-03
- CLI vận hành (B): TC-1.1-05, 06, 07, 08, 09, 10, 11; TC-1.7-01, 02, 06, 09, 10, 11, 12
- API / token / phiên / quyền theo request (B): TC-1.1-12; TC-1.2-02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15; TC-1.3-38, 39, 40, 41, 42, 43, 44; TC-1.4-03, 19, 20; TC-1.5-01, 02, 03, 05; TC-1.6-01, 02, 19, 22
- OAuth / OIDC / cookie / chuyển hướng (B): TC-1.3-01, 02, 03, 04, 05, 06, 09, 11, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35
- Giới hạn tần suất, header bảo mật, không lộ thông tin, log (B): TC-1.5-17, 18, 19; TC-1.8-01, 02, 04, 05, 08, 09, 11, 12
- Chuyển từ nhóm K sang kỹ thuật vì chỉ kiểm được bằng công cụ gọi API / trợ năng: TC-1.5-10 (gửi request kèm header nền); TC-1.6-18 (dùng lại phiên cũ bằng công cụ gọi API); TC-1.6-25 (tên truy cập của nút icon bằng công cụ trợ năng)
- Gộp trùng với TC khác trong file: TC-1.4-04, 1.4-17, 1.4-23 (quay về màn đang mở dở), TC-1.4-10, 1.7-05 (thông báo bị khóa), TC-1.4-11, 1.7-08 (thông báo đã xóa), TC-1.4-15 (hủy đăng nhập), TC-1.4-18 (đăng xuất nhiều tab), TC-1.4-24 phần menu (Sidebar chưa có vai trò), TC-1.4-25 (tự tạo tài khoản)

**Thống kê:** Cao 44 · Trung bình 39 · Thấp 44

## Danh sách

| Mã TC | Nhóm | Mô tả | Các bước thực hiện | Kết quả mong muốn | Ưu tiên |
|---|---|---|---|---|---|
| TC_EP1_001 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra quay về đúng màn hình đang mở dở sau khi đăng nhập thành công | 1. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ<br>2. Quan sát màn hình hiển thị<br>3. Click nút "Đăng nhập với Google"<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Bước 2: hệ thống chuyển về màn Đăng nhập<br>2. Sau khi đăng nhập thành công hệ thống mở đúng màn Quản lý camera đã nhập ở bước 1, không phải Trang chủ | Cao |
| TC_EP1_002 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra giữ nguyên số trang khi quay về màn hình đang mở dở sau đăng nhập | 1. Nhập trực tiếp đường dẫn màn Quản lý camera, trang số 2 vào thanh địa chỉ<br>2. Click nút "Đăng nhập với Google" tại màn Đăng nhập<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Sau khi đăng nhập hệ thống mở đúng màn Quản lý camera ở trang số 2 (giữ nguyên số trang đã nhập) | Trung bình |
| TC_EP1_003 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google ngoài tổ chức có email trùng với tài khoản nhân viên đã có | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google ngoài tổ chức có email nv.hoatdong01@momora.vn | 1. Vẫn ở màn Đăng nhập, không chuyển màn hình<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."<br>3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." | Cao |
| TC_EP1_004 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản có đuôi email @momora.vn nhưng thuộc tổ chức Google khác | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.z@momora.vn (thuộc tổ chức khác) | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."<br>3. Hệ thống không tạo tài khoản nhân viên nv.z@momora.vn | Cao |
| TC_EP1_005 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra hệ thống không tạo tài khoản nhân viên khi đăng nhập bằng tài khoản Google ngoài tổ chức | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản ngoai.test@gmail.com<br>4. Mở tab khác, đăng nhập Web quản trị Momora bằng tài khoản Super Admin sa.test01@momora.vn<br>5. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar<br>6. Tìm kiếm email "ngoai.test@gmail.com" | 1. Bước 1: ở lại màn Đăng nhập, hiển thị "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."<br>2. Danh sách nhân viên không có tài khoản nào với email ngoai.test@gmail.com | Trung bình |
| TC_EP1_006 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google đúng tổ chức nhưng email chưa được xác minh | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.d@momora.vn (email chưa xác minh) | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."<br>3. Hệ thống không tạo tài khoản nv.d@momora.vn | Trung bình |
| TC_EP1_007 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra họ tên được cập nhật theo tài khoản Google khi đăng nhập lại | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn<br>4. Quan sát lời chào ở Trang chủ | 1. Đăng nhập thành công, hệ thống vào Trang chủ<br>2. Lời chào hiển thị "Xin chào, Nhân Viên A Mới!" | Trung bình |
| TC_EP1_008 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra đăng nhập vẫn vào đúng tài khoản cũ khi email của tài khoản Google được đổi | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.e2@momora.vn (email mới của cùng tài khoản Google)<br>4. Quan sát Trang chủ<br>5. Mở tab khác, đăng nhập Super Admin, vào Danh sách nhân viên và tìm "nv.e" | 1. Đăng nhập thành công, vào Trang chủ<br>2. Danh sách nhân viên chỉ có 1 tài khoản (email hiển thị nv.e2@momora.vn), không có tài khoản mới được tạo | Thấp |
| TC_EP1_009 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản được Super Admin tạo trước đăng nhập lần đầu trong thời hạn cho phép | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google, nhập email viết khác hoa thường: NV.Truoc01@momora.vn<br>2. Quan sát Trang chủ và Sidebar | 1. Đăng nhập thành công, vào Trang chủ<br>2. Sidebar hiển thị đủ menu theo vai trò Super Admin<br>3. Không có tài khoản mới nào được tạo thêm cho email này | Cao |
| TC_EP1_010 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản được tạo trước nhưng quá thời hạn cho phép đăng nhập lần đầu | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.truoc02@momora.vn | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."<br>3. Không có tài khoản mới nào được tạo cho email này | Cao |
| TC_EP1_011 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tự tạo tài khoản nhân viên và vào Trang chủ khi đăng nhập lần đầu bằng email đúng tổ chức | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi03@momora.vn<br>4. Quan sát Trang chủ | 1. Đăng nhập thành công, hệ thống vào Trang chủ<br>2. Lời chào hiển thị "Xin chào, Nhân Viên B!"<br>3. Hiển thị thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP1_012 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản tự tạo xuất hiện trong Danh sách nhân viên với trạng thái Hoạt động và chưa có vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar<br>3. Tìm kiếm email "nv.moi03@momora.vn" | 1. Danh sách nhân viên có đúng 1 tài khoản email nv.moi03@momora.vn<br>2. Họ và tên hiển thị "Nhân Viên B"<br>3. Trạng thái hiển thị "Hoạt động"<br>4. Cột Vai trò hệ thống để trống (chưa có vai trò) | Trung bình |
| TC_EP1_013 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra 2 trình duyệt đăng nhập lần đầu cùng lúc bằng cùng một email chưa có tài khoản | 1. Ở cả 2 trình duyệt, truy cập Web quản trị Momora và click nút "Đăng nhập với Google", dừng ở cửa sổ chọn tài khoản<br>2. Ở cả 2 trình duyệt chọn tài khoản nv.moi04@momora.vn gần như cùng lúc<br>3. Mở trình duyệt thứ 3, đăng nhập Super Admin sa.test01@momora.vn, vào Danh sách nhân viên và tìm "nv.moi04" | 1. Cả 2 trình duyệt đều đăng nhập thành công và vào Trang chủ<br>2. Danh sách nhân viên chỉ có đúng 1 tài khoản email nv.moi04@momora.vn | Trung bình |
| TC_EP1_014 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google khác nhưng trùng email với tài khoản nhân viên đã đăng nhập trước đó | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.hoatdong01@momora.vn | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."<br>3. Tài khoản nhân viên gốc vẫn đăng nhập được bình thường bằng tài khoản Google cũ | Cao |
| TC_EP1_015 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị khóa | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa01@momora.vn | 1. Vẫn ở màn Đăng nhập, không vào được Trang chủ<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP1_016 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị xóa | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.daxoa01@momora.vn | 1. Vẫn ở màn Đăng nhập, không vào được Trang chủ<br>2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."<br>3. Hệ thống không tự tạo lại tài khoản cho email này | Cao |
| TC_EP1_017 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản đã xóa đăng nhập bằng tài khoản Google khác cùng email vẫn báo tài khoản không tồn tại | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.daxoa01@momora.vn | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút hiển thị: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."<br>3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." | Trung bình |
| TC_EP1_018 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản bị khóa đăng nhập bằng tài khoản Google khác cùng email vẫn báo bị khóa | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.khoa01@momora.vn | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút hiển thị: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."<br>3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." | Trung bình |
| TC_EP1_019 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra bấm Hủy trên cửa sổ chọn tài khoản Google | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, bấm Hủy (hoặc nút quay lại) | 1. Hệ thống về màn Đăng nhập<br>2. Không hiển thị thông báo lỗi nào dưới nút "Đăng nhập với Google"<br>3. Nút "Đăng nhập với Google" vẫn bấm được | Trung bình |
| TC_EP1_020 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra tài khoản có vai trò Khách hàng không đăng nhập được Web quản trị | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kh.chinh01@momora.vn | 1. Không vào được Web quản trị Momora (không chuyển vào Trang chủ)<br>2. Màn hình vẫn là màn Đăng nhập | Cao |
| TC_EP1_021 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra đóng cửa sổ chọn tài khoản Google mà không chọn tài khoản | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Đóng cửa sổ chọn tài khoản Google bằng nút đóng cửa sổ (không chọn tài khoản nào)<br>4. Quan sát màn Đăng nhập | 1. Màn Đăng nhập vẫn hiển thị bình thường, không có thông báo lỗi<br>2. Click lại nút "Đăng nhập với Google" mở lại được cửa sổ chọn tài khoản | Trung bình |
| TC_EP1_022 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra thông báo khi mất kết nối mạng trong lúc đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Ngắt kết nối mạng của máy kiểm thử<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn<br>5. Bật lại mạng, click lại nút "Đăng nhập với Google" và chọn sa.test01@momora.vn | 1. Khi mất mạng: không vào được Trang chủ, màn hình không bị treo; hiển thị thông báo lỗi hoặc thông báo đăng nhập không thành công<br>2. Sau khi bật lại mạng: đăng nhập thành công, vào Trang chủ | Trung bình |
| TC_EP1_023 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra đăng nhập lần thứ hai bằng tài khoản tự tạo không sinh thêm tài khoản trùng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi03@momora.vn<br>2. Đăng xuất<br>3. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi03@momora.vn<br>4. Mở tab khác, đăng nhập Super Admin, vào Danh sách nhân viên và tìm "nv.moi03" | 1. Cả 2 lần đăng nhập đều thành công, vào Trang chủ<br>2. Danh sách nhân viên chỉ có đúng 1 tài khoản email nv.moi03@momora.vn | Trung bình |
| TC_EP1_024 | Story 1.3 - Đăng nhập bằng Google | Kiểm tra đăng nhập không phân biệt chữ hoa, chữ thường của email | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản có email viết hoa một phần: NV.HoatDong01@momora.vn | 1. Đăng nhập thành công, vào đúng tài khoản nv.hoatdong01@momora.vn<br>2. Hệ thống không tạo thêm tài khoản mới | Trung bình |
| TC_EP1_025 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị ảnh minh họa ở nửa trái màn hình Đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát nửa trái màn hình Đăng nhập (cửa sổ trình duyệt rộng 1440px) | 1. Nửa trái màn hình hiển thị ảnh minh họa | Thấp |
| TC_EP1_026 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị khẩu hiệu trên ảnh minh họa màn Đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát khẩu hiệu trên ảnh minh họa | 1. Hiển thị khẩu hiệu "Secure Monitoring, Peace of Mind" | Thấp |
| TC_EP1_027 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị logo Momora ở nửa phải màn Đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát phía trên nút "Đăng nhập với Google" | 1. Hiển thị logo Momora phía trên nút "Đăng nhập với Google" | Thấp |
| TC_EP1_028 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị tiêu đề "Momora" cạnh logo | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát tiêu đề cạnh logo | 1. Hiển thị tiêu đề "Momora" cạnh logo | Thấp |
| TC_EP1_029 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị text chào mừng ở màn Đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát text chào mừng | 1. Hiển thị text "Chào mừng bạn quay lại!" nằm dưới logo, phía trên nút "Đăng nhập với Google" | Thấp |
| TC_EP1_030 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị nút "Đăng nhập với Google" | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát nút đăng nhập | 1. Hiển thị nút "Đăng nhập với Google" kèm logo Google<br>2. Nút ở trạng thái bấm được | Trung bình |
| TC_EP1_031 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra không hiển thị thông báo lỗi khi mới mở màn Đăng nhập | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Quan sát khu vực dưới nút "Đăng nhập với Google" | 1. Không hiển thị thông báo lỗi nào | Thấp |
| TC_EP1_032 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra màn Đăng nhập không có ô nhập email, mật khẩu hoặc nút đăng nhập khác | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Tìm trên màn hình mọi ô nhập, nút và liên kết dùng để đăng nhập | 1. Không có ô nhập email, ô nhập mật khẩu hay nút đăng nhập nào khác<br>2. Chỉ có nút "Đăng nhập với Google" | Trung bình |
| TC_EP1_033 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra mở màn Đăng nhập không có đường dẫn quay lại thì sau đăng nhập vào Trang chủ | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Đăng nhập thành công, hệ thống vào Trang chủ | Cao |
| TC_EP1_034 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra hiển thị trạng thái đang xử lý khi bấm "Đăng nhập với Google" trên mạng chậm | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Quan sát nút trong lúc chờ | 1. Logo Google trên nút được thay bằng biểu tượng đang xử lý<br>2. Nhãn "Đăng nhập với Google" giữ nguyên | Thấp |
| TC_EP1_035 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bấm liên tiếp nút "Đăng nhập với Google" khi mạng chậm chỉ mở một lần chọn tài khoản | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Trong lúc chờ, bấm thêm nút "Đăng nhập với Google" 3 lần<br>4. Quan sát số cửa sổ chọn tài khoản Google | 1. Nút không nhận thêm thao tác bấm trong lúc đang xử lý<br>2. Chỉ có một cửa sổ chọn tài khoản Google được mở | Trung bình |
| TC_EP1_036 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra thông báo lỗi cũ biến mất khi bấm lại nút "Đăng nhập với Google" | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com để màn Đăng nhập hiện thông báo lỗi<br>4. Click lại nút "Đăng nhập với Google" | 1. Bước 2: hiển thị thông báo lỗi dưới nút<br>2. Bước 3: thông báo lỗi cũ biến mất ngay khi bấm nút | Trung bình |
| TC_EP1_037 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra không chuyển tới trang ngoài Web Momora khi đường dẫn quay lại là địa chỉ bên ngoài | 1. Nhập vào thanh địa chỉ màn Đăng nhập kèm tham số quay lại trỏ tới trang ngoài (ví dụ https://evil.test)<br>2. Click nút "Đăng nhập với Google" và chọn tài khoản sa.test01@momora.vn | 1. Sau khi đăng nhập hệ thống vào Trang chủ của Web Momora<br>2. Không chuyển tới trang evil.test | Cao |
| TC_EP1_038 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra thông báo khi đăng nhập bằng tài khoản Google ngoài tổ chức | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản ngoai.test@gmail.com | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút "Đăng nhập với Google" hiển thị đúng câu "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora." | Cao |
| TC_EP1_039 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra thông báo lỗi hiển thị dưới nút Đăng nhập với chữ màu đỏ | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com<br>4. Quan sát vị trí và màu chữ của thông báo | 1. Thông báo hiển thị ngay bên dưới nút "Đăng nhập với Google"<br>2. Chữ thông báo màu đỏ | Thấp |
| TC_EP1_040 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra chỉ còn một thông báo lỗi khi đăng nhập liên tiếp bằng 2 tài khoản bị từ chối khác nhau | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com<br>4. Click lại nút "Đăng nhập với Google" và chọn tài khoản đã bị khóa nv.khoa01@momora.vn | 1. Sau bước 3 dưới nút chỉ có một thông báo: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."<br>2. Thông báo "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora." không còn hiển thị | Thấp |
| TC_EP1_041 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bấm lại nút "Đăng nhập với Google" sau khi nhận thông báo lỗi chung | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Chọn tài khoản Google khác có email nv.hoatdong01@momora.vn<br>4. Click lại nút "Đăng nhập với Google" | 1. Bước 3: hiển thị "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."<br>2. Bước 4: nút bấm được và mở lại cửa sổ chọn tài khoản Google | Trung bình |
| TC_EP1_042 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra thông báo lỗi chung khi quá trình đăng nhập bị gián đoạn | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Để cửa sổ chọn tài khoản Google mở quá lâu không thao tác (hoặc nhờ Dev giả lập lỗi đăng nhập)<br>4. Chọn tài khoản sa.test01@momora.vn | 1. Vẫn ở màn Đăng nhập<br>2. Dưới nút hiển thị "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."<br>3. Nút "Đăng nhập với Google" bấm lại được | Trung bình |
| TC_EP1_043 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra chuyển về màn Đăng nhập khi mở thẳng đường dẫn nội bộ lúc chưa đăng nhập | 1. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ<br>2. Quan sát màn hình ngay khi trang mở | 1. Hệ thống chuyển về màn Đăng nhập<br>2. Không thấy nội dung hay khung của màn Quản lý camera, kể cả thoáng qua | Cao |
| TC_EP1_044 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra chuyển về màn Đăng nhập khi mở thẳng Trang chủ lúc chưa đăng nhập | 1. Nhập trực tiếp đường dẫn Trang chủ vào thanh địa chỉ<br>2. Click "Đăng nhập với Google" và chọn tài khoản sa.test01@momora.vn | 1. Bước 1: hệ thống chuyển về màn Đăng nhập, không hiện dữ liệu Trang chủ<br>2. Sau đăng nhập hệ thống vào Trang chủ | Cao |
| TC_EP1_045 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra lời chào ở Trang chủ của tài khoản chưa có vai trò | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn<br>4. Quan sát header Trang chủ | 1. Hiển thị lời chào "Xin chào, Nhân Viên A!" | Cao |
| TC_EP1_046 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ không có breadcrumb và ô tìm kiếm | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn<br>4. Quan sát header Trang chủ | 1. Header không có breadcrumb<br>2. Header không có ô tìm kiếm | Thấp |
| TC_EP1_047 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra thông báo chưa được phân quyền trên Trang chủ | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Click nút "Đăng nhập với Google"<br>3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn<br>4. Quan sát nội dung Trang chủ | 1. Trang chủ hiển thị câu "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP1_048 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ của tài khoản chưa có vai trò không có card thống kê | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn<br>2. Quan sát Trang chủ | 1. Không hiển thị card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động | Cao |
| TC_EP1_049 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ của tài khoản chưa có vai trò không có khu Danh sách camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn<br>2. Quan sát Trang chủ | 1. Không hiển thị khu Danh sách camera và link "Xem tất cả" | Cao |
| TC_EP1_050 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra lời chào ở Trang chủ của Super Admin | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát header Trang chủ | 1. Hiển thị lời chào "Xin chào, Quản Trị Thử!" | Cao |
| TC_EP1_051 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ của Super Admin không hiển thị câu chưa được phân quyền | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát Trang chủ | 1. Không hiển thị câu "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." | Cao |
| TC_EP1_052 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra màn Đăng nhập khi cửa sổ trình duyệt rộng 1280px | 1. Đặt độ rộng cửa sổ trình duyệt 1280px<br>2. Truy cập đường dẫn Web quản trị Momora | 1. Bố cục desktop giữ nguyên, các phần tử không xếp chồng lên nhau<br>2. Hiển thị thanh cuộn ngang | Thấp |
| TC_EP1_053 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ khi cửa sổ trình duyệt rộng 1280px | 1. Đặt độ rộng cửa sổ trình duyệt 1280px<br>2. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>3. Quan sát Trang chủ | 1. Bố cục desktop giữ nguyên, các phần tử không xếp chồng lên nhau<br>2. Hiển thị thanh cuộn ngang | Thấp |
| TC_EP1_054 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra Trang chủ khi cửa sổ trình duyệt rộng 1440px | 1. Đặt độ rộng cửa sổ trình duyệt 1440px<br>2. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>3. Quan sát Trang chủ | 1. Hiển thị đủ bố cục Trang chủ<br>2. Không có thanh cuộn ngang | Trung bình |
| TC_EP1_055 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra vòng focus thấy rõ trên nút "Đăng nhập với Google" khi dùng phím Tab | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Chỉ dùng phím Tab để đưa focus tới nút "Đăng nhập với Google" | 1. Nút nhận focus<br>2. Vòng focus quanh nút thấy rõ | Thấp |
| TC_EP1_056 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bắt đầu đăng nhập bằng phím Enter khi nút "Đăng nhập với Google" đang có focus | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Dùng phím Tab đưa focus tới nút "Đăng nhập với Google"<br>3. Nhấn phím Enter | 1. Mở cửa sổ chọn tài khoản Google | Thấp |
| TC_EP1_057 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bắt đầu đăng nhập bằng phím Space khi nút "Đăng nhập với Google" đang có focus | 1. Truy cập đường dẫn Web quản trị Momora<br>2. Dùng phím Tab đưa focus tới nút "Đăng nhập với Google"<br>3. Nhấn phím Space | 1. Mở cửa sổ chọn tài khoản Google | Thấp |
| TC_EP1_058 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra dùng bàn phím đi qua mọi nút và liên kết trên Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Dùng phím Tab đi qua mọi nút và liên kết trên Trang chủ<br>3. Dùng phím Enter kích hoạt từng nút / liên kết nhận được focus | 1. Mọi nút và liên kết nhận focus theo thứ tự từ trên xuống dưới<br>2. Vòng focus luôn thấy rõ<br>3. Kích hoạt được bằng phím Enter | Thấp |
| TC_EP1_059 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra lời chào khi Họ và tên người dùng rất dài | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google tài khoản có họ tên 100 ký tự<br>2. Quan sát header Trang chủ | 1. Lời chào hiển thị không làm vỡ bố cục header<br>2. Không có thanh cuộn ngang xuất hiện do lời chào | Thấp |
| TC_EP1_060 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra lời chào không thực thi mã script có trong Họ và tên | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google tài khoản có họ tên chứa <script>alert(1)</script><br>2. Quan sát header Trang chủ | 1. Không hiện hộp thoại cảnh báo<br>2. Lời chào hiển thị nguyên chuỗi <script>alert(1)</script> như chữ thường | Trung bình |
| TC_EP1_061 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra lời chào khi Họ và tên của tài khoản trống | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.truoc01@momora.vn<br>2. Quan sát header Trang chủ | 1. Trang chủ hiển thị bình thường, không báo lỗi<br>2. Lời chào không hiển thị chữ "undefined" hoặc "null" | Thấp |
| TC_EP1_062 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bấm Back của trình duyệt ngay sau khi đăng nhập thành công | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút Back của trình duyệt | 1. Hệ thống không hiển thị lại màn Đăng nhập cho người dùng đã đăng nhập (ở lại Trang chủ hoặc về trang trước đó)<br>2. Không báo lỗi | Trung bình |
| TC_EP1_063 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra đăng nhập trên trình duyệt Microsoft Edge | 1. Mở trình duyệt Microsoft Edge<br>2. Truy cập đường dẫn Web quản trị Momora<br>3. Click nút "Đăng nhập với Google"<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Màn Đăng nhập hiển thị đầy đủ các thành phần<br>2. Đăng nhập thành công, vào Trang chủ | Thấp |
| TC_EP1_064 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra đăng nhập trên trình duyệt Mozilla Firefox | 1. Mở trình duyệt Mozilla Firefox<br>2. Truy cập đường dẫn Web quản trị Momora<br>3. Click nút "Đăng nhập với Google"<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Màn Đăng nhập hiển thị đầy đủ các thành phần<br>2. Đăng nhập thành công, vào Trang chủ | Thấp |
| TC_EP1_065 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra đăng nhập trên trình duyệt Safari (macOS) | 1. Mở trình duyệt Safari (macOS)<br>2. Truy cập đường dẫn Web quản trị Momora<br>3. Click nút "Đăng nhập với Google"<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn | 1. Màn Đăng nhập hiển thị đầy đủ các thành phần<br>2. Đăng nhập thành công, vào Trang chủ | Thấp |
| TC_EP1_066 | Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu | Kiểm tra bố cục màn Đăng nhập ở độ phân giải 1920px | 1. Đặt độ phân giải / độ rộng cửa sổ trình duyệt 1920px<br>2. Truy cập đường dẫn Web quản trị Momora | 1. Bố cục màn Đăng nhập hiển thị đầy đủ, hai nửa trái - phải cân đối<br>2. Không có thanh cuộn ngang | Thấp |
| TC_EP1_067 | Story 1.5 - Phiên làm việc | Kiểm tra mở lại đường dẫn Web quản trị khi phiên đăng nhập còn hạn vào thẳng Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Mở tab mới, nhập đường dẫn Web quản trị Momora | 1. Hệ thống vào thẳng Trang chủ<br>2. Không hiển thị màn Đăng nhập | Trung bình |
| TC_EP1_068 | Story 1.5 - Phiên làm việc | Kiểm tra phiên đăng nhập kết thúc sau 24 giờ kể từ lúc đăng nhập | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Chờ đủ 24 giờ (hoặc nhờ Dev đưa thời gian của phiên vượt quá 24 giờ)<br>3. Click một liên kết bất kỳ trên Web<br>4. Click "Đăng nhập với Google" tại màn Đăng nhập | 1. Bước 3: hệ thống chuyển về màn Đăng nhập<br>2. Bước 4: phải qua cửa sổ chọn tài khoản Google mới đăng nhập lại được, không tự đăng nhập | Trung bình |
| TC_EP1_069 | Story 1.5 - Phiên làm việc | Kiểm tra phiên vẫn được giữ khi không thao tác 30 phút với cấu hình thời hạn nghỉ mặc định | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Không thao tác trên Web trong 30 phút<br>3. Click một liên kết bất kỳ | 1. Hệ thống không chuyển về màn Đăng nhập<br>2. Màn hình mở bình thường | Thấp |
| TC_EP1_070 | Story 1.5 - Phiên làm việc | Kiểm tra phiên kết thúc khi không thao tác quá thời hạn nghỉ cấu hình 5 phút | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Không thao tác trên Web quá 5 phút<br>3. Click một liên kết bất kỳ | 1. Hệ thống chuyển về màn Đăng nhập | Thấp |
| TC_EP1_071 | Story 1.5 - Phiên làm việc | Kiểm tra phiên vẫn giữ khi thao tác đều đặn trong khoảng thời hạn nghỉ cấu hình 5 phút | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Cứ khoảng 3 phút click một liên kết trên Web, thực hiện liên tục trong 15 phút | 1. Phiên vẫn còn sau 15 phút<br>2. Hệ thống không chuyển về màn Đăng nhập | Thấp |
| TC_EP1_072 | Story 1.5 - Phiên làm việc | Kiểm tra để Web mở không thao tác thì phiên vẫn hết hạn theo thời hạn nghỉ cấu hình 5 phút | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Để tab Web mở, không thao tác quá 5 phút<br>3. Click một liên kết bất kỳ | 1. Hệ thống chuyển về màn Đăng nhập (việc Web tự làm mới ngầm không được tính là thao tác của người dùng) | Thấp |
| TC_EP1_073 | Story 1.5 - Phiên làm việc | Kiểm tra thao tác sau khi phiên làm việc ngắn hạn hết hạn không bị gián đoạn | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý camera trên Sidebar<br>3. Chờ quá 1 phút không thao tác<br>4. Click một thao tác bất kỳ trên màn Quản lý camera | 1. Thao tác thực hiện thành công<br>2. Không chuyển về màn Đăng nhập<br>3. Người dùng không thấy thông báo lỗi hay màn hình bị gián đoạn | Cao |
| TC_EP1_074 | Story 1.5 - Phiên làm việc | Kiểm tra 2 tab cùng mở Web vẫn làm việc bình thường khi phiên làm việc ngắn hạn hết hạn | 1. Chờ quá thời gian phiên làm việc ngắn hạn<br>2. Gần như cùng lúc, click một liên kết ở tab 1 và một liên kết ở tab 2 | 1. Cả 2 tab đều thực hiện được thao tác<br>2. Không tab nào bị chuyển về màn Đăng nhập | Trung bình |
| TC_EP1_075 | Story 1.5 - Phiên làm việc | Kiểm tra tải lại cùng lúc 3 tab sau khi phiên làm việc ngắn hạn hết hạn | 1. Chờ quá thời gian phiên làm việc ngắn hạn<br>2. Tải lại (F5) cả 3 tab gần như cùng lúc | 1. Cả 3 tab vẫn ở trạng thái đã đăng nhập<br>2. Không tab nào chuyển về màn Đăng nhập | Trung bình |
| TC_EP1_076 | Story 1.5 - Phiên làm việc | Kiểm tra bị chuyển về màn Đăng nhập khi phiên đăng nhập đã bị kết thúc | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn<br>2. Nhập đường dẫn màn Quản lý camera trang số 2<br>3. Nhờ Dev kết thúc phiên đăng nhập của tài khoản nv.tam01@momora.vn (hoặc khóa tài khoản)<br>4. Click một thao tác bất kỳ trên màn hình | 1. Hệ thống chuyển về màn Đăng nhập<br>2. Không hiển thị dữ liệu của màn Quản lý camera | Cao |
| TC_EP1_077 | Story 1.5 - Phiên làm việc | Kiểm tra đăng nhập lại sau khi phiên bị kết thúc quay về đúng màn hình đang mở dở | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn<br>2. Nhập đường dẫn màn Quản lý camera trang số 2<br>3. Nhờ Dev kết thúc phiên đăng nhập, click một thao tác bất kỳ để bị chuyển về màn Đăng nhập<br>4. Đăng nhập lại bằng tài khoản nv.tam01@momora.vn | 1. Sau khi đăng nhập lại, hệ thống mở đúng màn Quản lý camera, trang số 2 | Trung bình |
| TC_EP1_078 | Story 1.5 - Phiên làm việc | Kiểm tra bị thu hồi quyền xem camera khi đang ở màn Quản lý camera thì không bị đẩy ra màn Đăng nhập | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn<br>2. Click menu Quản lý camera trên Sidebar<br>3. Nhờ Dev (hoặc Super Admin) gỡ vai trò xem camera của tài khoản nv.pq16@momora.vn<br>4. Click một thao tác bất kỳ trên màn Quản lý camera<br>5. Quan sát Sidebar | 1. Hệ thống không cho thực hiện thao tác của màn Quản lý camera<br>2. Người dùng ở lại màn hiện tại, không bị chuyển về màn Đăng nhập<br>3. Sidebar không còn menu Quản lý camera | Cao |
| TC_EP1_079 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra hiển thị logo MOMORA trên Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát đầu Sidebar | 1. Hiển thị logo MOMORA ở đầu Sidebar | Thấp |
| TC_EP1_080 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra hiển thị nút thu gọn Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát đầu Sidebar | 1. Hiển thị nút thu gọn Sidebar cạnh logo | Thấp |
| TC_EP1_081 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra chiều rộng Sidebar khi mở rộng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Đo chiều rộng Sidebar | 1. Sidebar rộng 296px | Thấp |
| TC_EP1_082 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra bấm logo MOMORA trên Sidebar quay về Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý camera trên Sidebar<br>3. Click logo MOMORA trên Sidebar | 1. Hệ thống quay về Trang chủ | Trung bình |
| TC_EP1_083 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Super Admin thấy menu Quản lý tài khoản với 2 menu con | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nhóm menu Quản lý tài khoản trên Sidebar | 1. Nhóm Quản lý tài khoản hiển thị 2 menu con: Tài khoản nhân viên, Tài khoản khách hàng | Cao |
| TC_EP1_084 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Super Admin thấy menu Quản lý vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar hiển thị menu Quản lý vai trò | Cao |
| TC_EP1_085 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Super Admin thấy menu Quản lý camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar hiển thị menu Quản lý camera | Cao |
| TC_EP1_086 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem camera thấy menu Quản lý camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar hiển thị menu Quản lý camera | Cao |
| TC_EP1_087 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem camera không thấy menu Quản lý tài khoản và Quản lý vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar không có nhóm menu Quản lý tài khoản<br>2. Sidebar không có menu Quản lý vai trò | Cao |
| TC_EP1_088 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem nhân viên thấy menu Tài khoản nhân viên | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn<br>2. Click nhóm menu Quản lý tài khoản trên Sidebar | 1. Nhóm Quản lý tài khoản chỉ có menu con Tài khoản nhân viên<br>2. Không có menu con Tài khoản khách hàng | Cao |
| TC_EP1_089 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem nhân viên không thấy menu Quản lý vai trò và Quản lý camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar không có menu Quản lý vai trò<br>2. Sidebar không có menu Quản lý camera | Cao |
| TC_EP1_090 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra bấm menu Tài khoản nhân viên khi chưa có màn hình | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar | 1. Hệ thống mở trang chung "Chức năng đang phát triển" | Thấp |
| TC_EP1_091 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra bấm menu Tài khoản khách hàng khi chưa có màn hình | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar | 1. Hệ thống mở trang chung "Chức năng đang phát triển" | Thấp |
| TC_EP1_092 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra bấm menu Quản lý vai trò khi chưa có màn hình | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý vai trò trên Sidebar | 1. Hệ thống mở trang chung "Chức năng đang phát triển" | Thấp |
| TC_EP1_093 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra thu gọn Sidebar chỉ còn icon | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Quan sát và đo chiều rộng Sidebar | 1. Sidebar rộng 73px<br>2. Sidebar chỉ còn icon, không hiện tên menu | Trung bình |
| TC_EP1_094 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tooltip tên menu khi rê chuột lên icon menu ở Sidebar thu gọn | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Rê chuột lên một icon menu trên Sidebar thu gọn | 1. Hiển thị tooltip tên menu tương ứng | Trung bình |
| TC_EP1_095 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tooltip tên menu khi dùng phím Tab đưa focus vào icon menu và đóng bằng phím Esc | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Dùng phím Tab đưa focus vào một icon menu<br>3. Nhấn phím Esc | 1. Bước 2: hiển thị tooltip tên menu<br>2. Bước 3: tooltip đóng | Thấp |
| TC_EP1_096 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra khối người dùng chỉ còn avatar khi Sidebar thu gọn | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát cuối Sidebar | 1. Khối người dùng chỉ còn avatar, không hiện họ tên và email | Thấp |
| TC_EP1_097 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Sidebar giữ trạng thái thu gọn sau khi chuyển màn hình | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Click menu Quản lý camera trên Sidebar | 1. Sidebar vẫn ở trạng thái thu gọn sau khi sang màn Quản lý camera | Trung bình |
| TC_EP1_098 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Sidebar giữ trạng thái thu gọn sau khi tải lại trang | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Tải lại trang (F5) | 1. Sidebar vẫn ở trạng thái thu gọn | Trung bình |
| TC_EP1_099 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Sidebar giữ trạng thái thu gọn khi mở Web ở tab mới | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Mở Web quản trị Momora ở tab mới | 1. Sidebar ở tab mới vẫn ở trạng thái thu gọn | Trung bình |
| TC_EP1_100 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Sidebar mở rộng lại khi xóa dữ liệu đã lưu của trình duyệt | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Xóa dữ liệu duyệt web của trang (Clear site data) nhưng giữ phiên đăng nhập<br>4. Tải lại trang (F5) | 1. Trang không báo lỗi<br>2. Sidebar hiển thị ở trạng thái mở rộng (rộng 296px) | Thấp |
| TC_EP1_101 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra Sidebar của tài khoản chưa có vai trò không có menu chức năng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar chỉ có logo, khối người dùng và icon Đăng xuất<br>2. Không có mục menu chức năng nào | Cao |
| TC_EP1_102 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra avatar người dùng ở cuối Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát khối người dùng ở cuối Sidebar | 1. Avatar tròn, có chấm xanh lá<br>2. Chữ trong avatar là chữ cái đầu của họ tên | Thấp |
| TC_EP1_103 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra hiển thị họ tên người dùng ở cuối Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát khối người dùng ở cuối Sidebar | 1. Hiển thị họ tên "Quản Trị Thử" | Thấp |
| TC_EP1_104 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra hiển thị email người dùng ở cuối Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát khối người dùng ở cuối Sidebar | 1. Hiển thị email "sa.test01@momora.vn" | Thấp |
| TC_EP1_105 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra hiển thị icon Đăng xuất ở cuối Sidebar | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Quan sát khối người dùng ở cuối Sidebar | 1. Hiển thị icon Đăng xuất bên cạnh thông tin người dùng | Trung bình |
| TC_EP1_106 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng xuất không hiển thị hộp xác nhận | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click icon Đăng xuất trên Sidebar | 1. Không hiển thị hộp xác nhận đăng xuất<br>2. Hệ thống đăng xuất ngay | Trung bình |
| TC_EP1_107 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng xuất thành công về màn Đăng nhập không có thông báo lỗi | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click icon Đăng xuất trên Sidebar<br>3. Quan sát màn hình | 1. Hệ thống về màn Đăng nhập<br>2. Không hiển thị thông báo lỗi | Cao |
| TC_EP1_108 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng xuất khi đang ở màn Quản lý camera | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý camera trên Sidebar<br>3. Click icon Đăng xuất trên Sidebar | 1. Hệ thống về màn Đăng nhập, không có thông báo lỗi | Trung bình |
| TC_EP1_109 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng xuất ở một tab thì tab còn lại tự về màn Đăng nhập | 1. Ở tab A, click icon Đăng xuất trên Sidebar<br>2. Chuyển sang tab B, không thao tác<br>3. Click một thao tác bất kỳ ở tab B | 1. Tab B tự về màn Đăng nhập (hoặc về ngay khi thao tác)<br>2. Tab B không còn hiển thị dữ liệu của phiên cũ | Cao |
| TC_EP1_110 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra bấm Back của trình duyệt sau khi đăng xuất không xem lại được màn đã dùng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click menu Quản lý camera trên Sidebar<br>3. Click icon Đăng xuất trên Sidebar<br>4. Click nút Back của trình duyệt 2 lần | 1. Không quay lại được Trang chủ hay màn Quản lý camera<br>2. Không thấy dữ liệu của màn trước<br>3. Vẫn ở màn Đăng nhập | Cao |
| TC_EP1_111 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra mở lại đường dẫn nội bộ đã chép sau khi đăng xuất phải đăng nhập lại | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Chép đường dẫn màn Quản lý camera<br>3. Click icon Đăng xuất trên Sidebar<br>4. Dán đường dẫn đã chép vào thanh địa chỉ | 1. Hệ thống chuyển về màn Đăng nhập<br>2. Phải đăng nhập lại mới vào được màn Quản lý camera | Cao |
| TC_EP1_112 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chưa có vai trò gõ thẳng đường dẫn Quản lý camera bị chuyển về Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn<br>2. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ | 1. Hệ thống chuyển về Trang chủ<br>2. Không hiển thị màn chặn hay thông báo lỗi | Cao |
| TC_EP1_113 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản không có quyền xem camera gõ thẳng đường dẫn Quản lý camera bị chuyển về Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn<br>2. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ | 1. Hệ thống chuyển về Trang chủ<br>2. Không hiển thị màn chặn hay thông báo lỗi | Cao |
| TC_EP1_114 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản không có quyền xem camera gõ thẳng đường dẫn con của Quản lý camera bị chuyển về Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn<br>2. Nhập trực tiếp một đường dẫn con của màn Quản lý camera (ví dụ màn chi tiết camera) vào thanh địa chỉ | 1. Hệ thống chuyển về Trang chủ<br>2. Không hiển thị màn chặn hay thông báo lỗi | Trung bình |
| TC_EP1_115 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra thứ tự dùng phím Tab qua các phần tử Sidebar và Trang chủ | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Từ đầu trang, nhấn phím Tab liên tục và ghi thứ tự phần tử nhận focus | 1. Thứ tự focus: logo, nút thu gọn, các mục menu, icon Đăng xuất, rồi nội dung Trang chủ<br>2. Vòng focus luôn thấy rõ | Thấp |
| TC_EP1_116 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra icon Đăng xuất khi Sidebar thu gọn | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click nút thu gọn Sidebar<br>3. Quan sát cuối Sidebar | 1. Icon Đăng xuất vẫn hiển thị khi Sidebar thu gọn | Thấp |
| TC_EP1_117 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng nhập bằng tài khoản khác sau khi đăng xuất | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click icon Đăng xuất trên Sidebar<br>3. Click nút "Đăng nhập với Google"<br>4. Chọn tài khoản nv.moi02@momora.vn tại cửa sổ chọn tài khoản Google | 1. Cửa sổ chọn tài khoản Google hiển thị để chọn tài khoản (không tự đăng nhập lại tài khoản cũ)<br>2. Đăng nhập thành công bằng nv.moi02@momora.vn, lời chào đúng họ tên của tài khoản mới | Trung bình |
| TC_EP1_118 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra double click icon Đăng xuất | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Double click nhanh icon Đăng xuất trên Sidebar | 1. Hệ thống đăng xuất bình thường, về màn Đăng nhập<br>2. Không báo lỗi | Thấp |
| TC_EP1_119 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra đăng xuất khi mất kết nối mạng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Ngắt kết nối mạng của máy kiểm thử<br>3. Click icon Đăng xuất trên Sidebar<br>4. Bật lại mạng và tải lại trang | 1. Bước 3: hiển thị thông báo lỗi hoặc không đăng xuất được, màn hình không bị treo<br>2. Bước 4: Web phản hồi đúng (về màn Đăng nhập hoặc vẫn đăng nhập tùy việc đăng xuất đã thực hiện được hay chưa) | Thấp |
| TC_EP1_120 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tải lại trang (F5) sau khi đăng xuất | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn<br>2. Click icon Đăng xuất trên Sidebar<br>3. Tải lại trang (F5) | 1. Màn Đăng nhập vẫn hiển thị<br>2. Không tự đăng nhập lại | Thấp |
| TC_EP1_121 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem khách hàng thấy menu Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq06@momora.vn<br>2. Click nhóm menu Quản lý tài khoản trên Sidebar | 1. Nhóm Quản lý tài khoản chỉ có menu con Tài khoản khách hàng<br>2. Không có menu con Tài khoản nhân viên | Cao |
| TC_EP1_122 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản không có quyền xem khách hàng không thấy menu Tài khoản khách hàng | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn<br>2. Click nhóm menu Quản lý tài khoản trên Sidebar | 1. Nhóm Quản lý tài khoản không có menu con Tài khoản khách hàng | Cao |
| TC_EP1_123 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản chỉ có quyền xem vai trò thấy menu Quản lý vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.xemvt@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar hiển thị menu Quản lý vai trò<br>2. Sidebar không có nhóm Quản lý tài khoản và menu Quản lý camera | Cao |
| TC_EP1_124 | Story 1.6 - Sidebar theo quyền và Đăng xuất | Kiểm tra tài khoản không có quyền xem vai trò không thấy menu Quản lý vai trò | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn<br>2. Quan sát Sidebar | 1. Sidebar không có menu Quản lý vai trò | Cao |
| TC_EP1_125 | Story 1.7 - Khóa, mở khóa tài khoản nhân viên | Kiểm tra tài khoản đang đăng nhập bị khóa thì bị chuyển về màn Đăng nhập ở lần thao tác kế tiếp | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn<br>2. Nhờ Dev / Vận hành khóa tài khoản nv.tam01@momora.vn (hoặc Super Admin khóa nếu đã có màn Quản lý tài khoản)<br>3. Ở trình duyệt đang đăng nhập, click một liên kết bất kỳ trên Web | 1. Hệ thống chuyển về màn Đăng nhập, không mở màn vừa bấm<br>2. Tài khoản không thao tác tiếp được cho tới khi được mở khóa | Cao |
| TC_EP1_126 | Story 1.7 - Khóa, mở khóa tài khoản nhân viên | Kiểm tra đăng nhập lại thành công sau khi tài khoản được mở khóa | 1. Nhờ Dev / Vận hành mở khóa tài khoản nv.tam01@momora.vn<br>2. Truy cập đường dẫn Web quản trị Momora<br>3. Click nút "Đăng nhập với Google"<br>4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.tam01@momora.vn | 1. Đăng nhập thành công, vào Trang chủ | Cao |
| TC_EP1_127 | Story 1.7 - Khóa, mở khóa tài khoản nhân viên | Kiểm tra phiên đăng nhập cũ không tự sống lại sau khi tài khoản được mở khóa | 1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn ở tab A<br>2. Nhờ Dev / Vận hành khóa tài khoản rồi mở khóa lại<br>3. Ở tab A (chưa đăng nhập lại), click một liên kết bất kỳ | 1. Tab A chuyển về màn Đăng nhập<br>2. Phải đăng nhập lại bằng Google mới vào được Trang chủ | Trung bình |

## Chi tiết

### TC_EP1_001 - Kiểm tra quay về đúng màn hình đang mở dở sau khi đăng nhập thành công

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-07 (AC1, AC13), TC-1.4-04, TC-1.4-23 (gộp trùng)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn (Super Admin) Hoạt động.
- **Bước kiểm thử:**
  1. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ
  2. Quan sát màn hình hiển thị
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Bước 2: hệ thống chuyển về màn Đăng nhập
  2. Sau khi đăng nhập thành công hệ thống mở đúng màn Quản lý camera đã nhập ở bước 1, không phải Trang chủ
- **Ghi chú:** Chờ xác nhận M3 / Q-61: SRS Đăng nhập 1.1.1 ghi đăng nhập thành công chuyển vào Trang chủ.

### TC_EP1_002 - Kiểm tra giữ nguyên số trang khi quay về màn hình đang mở dở sau đăng nhập

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-07 (AC1, AC13), TC-1.4-17
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn (Super Admin) Hoạt động.
- **Bước kiểm thử:**
  1. Nhập trực tiếp đường dẫn màn Quản lý camera, trang số 2 vào thanh địa chỉ
  2. Click nút "Đăng nhập với Google" tại màn Đăng nhập
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Sau khi đăng nhập hệ thống mở đúng màn Quản lý camera ở trang số 2 (giữ nguyên số trang đã nhập)
- **Ghi chú:** Chờ xác nhận M3 / Q-61.

### TC_EP1_003 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google ngoài tổ chức có email trùng với tài khoản nhân viên đã có

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-08 (AC2, AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tồn tại tài khoản nhân viên nv.hoatdong01@momora.vn. Có tài khoản Google ngoài tổ chức mang cùng email nv.hoatdong01@momora.vn (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google ngoài tổ chức có email nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập, không chuyển màn hình
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."

### TC_EP1_004 - Kiểm tra thông báo khi đăng nhập bằng tài khoản có đuôi email @momora.vn nhưng thuộc tổ chức Google khác

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-10 (AC2, AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Có tài khoản Google nv.z@momora.vn thuộc tổ chức Google khác Momora (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.z@momora.vn (thuộc tổ chức khác)
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  3. Hệ thống không tạo tài khoản nhân viên nv.z@momora.vn

### TC_EP1_005 - Kiểm tra hệ thống không tạo tài khoản nhân viên khi đăng nhập bằng tài khoản Google ngoài tổ chức

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-12 (AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Chưa có tài khoản nhân viên nào với email ngoai.test@gmail.com. Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản ngoai.test@gmail.com
  4. Mở tab khác, đăng nhập Web quản trị Momora bằng tài khoản Super Admin sa.test01@momora.vn
  5. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  6. Tìm kiếm email "ngoai.test@gmail.com"
- **Kết quả mong muốn:**
  1. Bước 1: ở lại màn Đăng nhập, hiển thị "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  2. Danh sách nhân viên không có tài khoản nào với email ngoai.test@gmail.com
- **Ghi chú:** Cần màn Danh sách nhân viên; nếu chưa có màn, nhờ Dev xác nhận không có tài khoản mới.

### TC_EP1_006 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google đúng tổ chức nhưng email chưa được xác minh

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-13 (AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Có tài khoản Google nv.d@momora.vn thuộc tổ chức Momora nhưng email chưa xác minh (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.d@momora.vn (email chưa xác minh)
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."
  3. Hệ thống không tạo tài khoản nv.d@momora.vn

### TC_EP1_007 - Kiểm tra họ tên được cập nhật theo tài khoản Google khi đăng nhập lại

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-14 (AC5)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tồn tại tài khoản nhân viên nv.moi02@momora.vn (Hoạt động, chưa có vai trò) với họ tên "Nhân Viên A". Họ tên của tài khoản Google nv.moi02@momora.vn đã đổi thành "Nhân Viên A Mới".
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn
  4. Quan sát lời chào ở Trang chủ
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, hệ thống vào Trang chủ
  2. Lời chào hiển thị "Xin chào, Nhân Viên A Mới!"

### TC_EP1_008 - Kiểm tra đăng nhập vẫn vào đúng tài khoản cũ khi email của tài khoản Google được đổi

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.3-15 (AC5)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tồn tại tài khoản nhân viên nv.e@momora.vn (Hoạt động). Email của tài khoản Google này được đổi thành nv.e2@momora.vn (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.e2@momora.vn (email mới của cùng tài khoản Google)
  4. Quan sát Trang chủ
  5. Mở tab khác, đăng nhập Super Admin, vào Danh sách nhân viên và tìm "nv.e"
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, vào Trang chủ
  2. Danh sách nhân viên chỉ có 1 tài khoản (email hiển thị nv.e2@momora.vn), không có tài khoản mới được tạo
- **Ghi chú:** Cần màn Danh sách nhân viên để kiểm bước cuối.

### TC_EP1_009 - Kiểm tra tài khoản được Super Admin tạo trước đăng nhập lần đầu trong thời hạn cho phép

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-16 (AC6)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nv.truoc01@momora.vn (vai trò Super Admin, Hoạt động) được tạo trước đây 1 ngày, chưa đăng nhập lần nào.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google, nhập email viết khác hoa thường: NV.Truoc01@momora.vn
  2. Quan sát Trang chủ và Sidebar
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, vào Trang chủ
  2. Sidebar hiển thị đủ menu theo vai trò Super Admin
  3. Không có tài khoản mới nào được tạo thêm cho email này
- **Ghi chú:** Chờ xác nhận M1 / Q-59: SRS không giới hạn thời gian; Epic giới hạn 7 ngày kể từ lúc tạo.

### TC_EP1_010 - Kiểm tra tài khoản được tạo trước nhưng quá thời hạn cho phép đăng nhập lần đầu

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-20 (AC8)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nv.truoc02@momora.vn (Hoạt động) được tạo trước đây 8 ngày, chưa đăng nhập lần nào.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.truoc02@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."
  3. Không có tài khoản mới nào được tạo cho email này
- **Ghi chú:** Chờ xác nhận M1 / Q-59: SRS 1.1.2 ghi email đã có tài khoản Hoạt động thì vào Trang chủ, không giới hạn 7 ngày. Câu thông báo chờ Q-60.

### TC_EP1_011 - Kiểm tra tự tạo tài khoản nhân viên và vào Trang chủ khi đăng nhập lần đầu bằng email đúng tổ chức

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-17 (AC7), TC-1.4-25 (gộp trùng); SRS ĐN 1.1.2
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Email nv.moi03@momora.vn thuộc tổ chức Momora, chưa có tài khoản trên Web. Họ tên trên tài khoản Google: "Nhân Viên B".
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi03@momora.vn
  4. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, hệ thống vào Trang chủ
  2. Lời chào hiển thị "Xin chào, Nhân Viên B!"
  3. Hiển thị thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_EP1_012 - Kiểm tra tài khoản tự tạo xuất hiện trong Danh sách nhân viên với trạng thái Hoạt động và chưa có vai trò

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-17 (AC7); SRS ĐN 1.1.2 quy tắc bổ sung
- **Tiền điều kiện:** Đã chạy xong TC đăng nhập lần đầu bằng nv.moi03@momora.vn (tài khoản tự tạo). Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
  3. Tìm kiếm email "nv.moi03@momora.vn"
- **Kết quả mong muốn:**
  1. Danh sách nhân viên có đúng 1 tài khoản email nv.moi03@momora.vn
  2. Họ và tên hiển thị "Nhân Viên B"
  3. Trạng thái hiển thị "Hoạt động"
  4. Cột Vai trò hệ thống để trống (chưa có vai trò)
- **Ghi chú:** Cần màn Danh sách nhân viên. Chờ xác nhận Q-12: cột Vai trò hiển thị thế nào với tài khoản chưa có vai trò.

### TC_EP1_013 - Kiểm tra 2 trình duyệt đăng nhập lần đầu cùng lúc bằng cùng một email chưa có tài khoản

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-18 (AC7)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Email nv.moi04@momora.vn thuộc tổ chức Momora, chưa có tài khoản trên Web. Có 2 trình duyệt khác nhau (hoặc 2 cửa sổ ẩn danh).
- **Bước kiểm thử:**
  1. Ở cả 2 trình duyệt, truy cập Web quản trị Momora và click nút "Đăng nhập với Google", dừng ở cửa sổ chọn tài khoản
  2. Ở cả 2 trình duyệt chọn tài khoản nv.moi04@momora.vn gần như cùng lúc
  3. Mở trình duyệt thứ 3, đăng nhập Super Admin sa.test01@momora.vn, vào Danh sách nhân viên và tìm "nv.moi04"
- **Kết quả mong muốn:**
  1. Cả 2 trình duyệt đều đăng nhập thành công và vào Trang chủ
  2. Danh sách nhân viên chỉ có đúng 1 tài khoản email nv.moi04@momora.vn

### TC_EP1_014 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google khác nhưng trùng email với tài khoản nhân viên đã đăng nhập trước đó

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-19 (AC4, AC8)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.hoatdong01@momora.vn (Hoạt động) đã đăng nhập bằng một tài khoản Google. Có một tài khoản Google khác mang cùng email nhưng khác danh tính (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.hoatdong01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."
  3. Tài khoản nhân viên gốc vẫn đăng nhập được bình thường bằng tài khoản Google cũ
- **Ghi chú:** Chờ xác nhận M2 / Q-60: câu thông báo chung chưa có trong SRS.

### TC_EP1_015 - Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị khóa

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-21 (AC9), TC-1.4-10, TC-1.7-05 (gộp trùng); SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.khoa01@momora.vn đang ở trạng thái Đã khóa.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập, không vào được Trang chủ
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."

### TC_EP1_016 - Kiểm tra thông báo khi đăng nhập bằng tài khoản nhân viên đã bị xóa

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.3-22 (AC10), TC-1.4-11, TC-1.7-08 (gộp trùng); SRS ĐN 1.1.2, 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.daxoa01@momora.vn đã bị xóa.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.daxoa01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập, không vào được Trang chủ
  2. Dưới nút "Đăng nhập với Google" hiển thị: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."
  3. Hệ thống không tự tạo lại tài khoản cho email này

### TC_EP1_017 - Kiểm tra tài khoản đã xóa đăng nhập bằng tài khoản Google khác cùng email vẫn báo tài khoản không tồn tại

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-23 (AC4, AC10)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.daxoa01@momora.vn đã bị xóa. Có tài khoản Google khác danh tính nhưng cùng email nv.daxoa01@momora.vn (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.daxoa01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút hiển thị: "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên."
  3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."

### TC_EP1_018 - Kiểm tra tài khoản bị khóa đăng nhập bằng tài khoản Google khác cùng email vẫn báo bị khóa

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-24 (AC4, AC9)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.khoa01@momora.vn đang ở trạng thái Đã khóa. Có tài khoản Google khác danh tính nhưng cùng email nv.khoa01@momora.vn (chỉ giả lập được trên môi trường Google giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản Google khác có email nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút hiển thị: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."
  3. Không hiển thị thông báo "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."

### TC_EP1_019 - Kiểm tra bấm Hủy trên cửa sổ chọn tài khoản Google

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.3-25 (AC11), TC-1.4-15 (gộp trùng)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, bấm Hủy (hoặc nút quay lại)
- **Kết quả mong muốn:**
  1. Hệ thống về màn Đăng nhập
  2. Không hiển thị thông báo lỗi nào dưới nút "Đăng nhập với Google"
  3. Nút "Đăng nhập với Google" vẫn bấm được
- **Ghi chú:** Chờ xác nhận Q-60: SRS chưa mô tả trường hợp người dùng hủy đăng nhập.

### TC_EP1_020 - Kiểm tra tài khoản có vai trò Khách hàng không đăng nhập được Web quản trị

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_050; SRS chung - Môi trường
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tồn tại tài khoản khách hàng (vai trò Khách hàng (chính)) Hoạt động dùng email Google thuộc tổ chức Momora: kh.chinh01@momora.vn.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản kh.chinh01@momora.vn
- **Kết quả mong muốn:**
  1. Không vào được Web quản trị Momora (không chuyển vào Trang chủ)
  2. Màn hình vẫn là màn Đăng nhập
- **Ghi chú:** Chờ xác nhận Q-30: SRS chỉ cho tài khoản nhân viên vào Web nhưng chưa có câu thông báo cho trường hợp này.

### TC_EP1_021 - Kiểm tra đóng cửa sổ chọn tài khoản Google mà không chọn tài khoản

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_035
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Đóng cửa sổ chọn tài khoản Google bằng nút đóng cửa sổ (không chọn tài khoản nào)
  4. Quan sát màn Đăng nhập
- **Kết quả mong muốn:**
  1. Màn Đăng nhập vẫn hiển thị bình thường, không có thông báo lỗi
  2. Click lại nút "Đăng nhập với Google" mở lại được cửa sổ chọn tài khoản
- **Ghi chú:** Chờ xác nhận Q-60.

### TC_EP1_022 - Kiểm tra thông báo khi mất kết nối mạng trong lúc đăng nhập

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_047
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Ngắt kết nối mạng của máy kiểm thử
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
  5. Bật lại mạng, click lại nút "Đăng nhập với Google" và chọn sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Khi mất mạng: không vào được Trang chủ, màn hình không bị treo; hiển thị thông báo lỗi hoặc thông báo đăng nhập không thành công
  2. Sau khi bật lại mạng: đăng nhập thành công, vào Trang chủ
- **Ghi chú:** Chờ xác nhận Q-31: chưa có câu thông báo cho trường hợp mất kết nối.

### TC_EP1_023 - Kiểm tra đăng nhập lần thứ hai bằng tài khoản tự tạo không sinh thêm tài khoản trùng

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_030
- **Tiền điều kiện:** Tài khoản nv.moi03@momora.vn đã được tự tạo ở lần đăng nhập đầu và đã đăng xuất.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi03@momora.vn
  2. Đăng xuất
  3. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi03@momora.vn
  4. Mở tab khác, đăng nhập Super Admin, vào Danh sách nhân viên và tìm "nv.moi03"
- **Kết quả mong muốn:**
  1. Cả 2 lần đăng nhập đều thành công, vào Trang chủ
  2. Danh sách nhân viên chỉ có đúng 1 tài khoản email nv.moi03@momora.vn
- **Ghi chú:** Cần màn Danh sách nhân viên để kiểm bước cuối.

### TC_EP1_024 - Kiểm tra đăng nhập không phân biệt chữ hoa, chữ thường của email

- **Nhóm:** Story 1.3 - Đăng nhập bằng Google · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_031
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản nhân viên nv.hoatdong01@momora.vn Hoạt động, email Google viết thường.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản có email viết hoa một phần: NV.HoatDong01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, vào đúng tài khoản nv.hoatdong01@momora.vn
  2. Hệ thống không tạo thêm tài khoản mới

### TC_EP1_025 - Kiểm tra hiển thị ảnh minh họa ở nửa trái màn hình Đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát nửa trái màn hình Đăng nhập (cửa sổ trình duyệt rộng 1440px)
- **Kết quả mong muốn:**
  1. Nửa trái màn hình hiển thị ảnh minh họa

### TC_EP1_026 - Kiểm tra hiển thị khẩu hiệu trên ảnh minh họa màn Đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát khẩu hiệu trên ảnh minh họa
- **Kết quả mong muốn:**
  1. Hiển thị khẩu hiệu "Secure Monitoring, Peace of Mind"
- **Ghi chú:** Khẩu hiệu theo Figma 367-550, SRS chỉ ghi "ảnh minh họa và mô tả giới thiệu".

### TC_EP1_027 - Kiểm tra hiển thị logo Momora ở nửa phải màn Đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát phía trên nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Hiển thị logo Momora phía trên nút "Đăng nhập với Google"

### TC_EP1_028 - Kiểm tra hiển thị tiêu đề "Momora" cạnh logo

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát tiêu đề cạnh logo
- **Kết quả mong muốn:**
  1. Hiển thị tiêu đề "Momora" cạnh logo

### TC_EP1_029 - Kiểm tra hiển thị text chào mừng ở màn Đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát text chào mừng
- **Kết quả mong muốn:**
  1. Hiển thị text "Chào mừng bạn quay lại!" nằm dưới logo, phía trên nút "Đăng nhập với Google"

### TC_EP1_030 - Kiểm tra hiển thị nút "Đăng nhập với Google"

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát nút đăng nhập
- **Kết quả mong muốn:**
  1. Hiển thị nút "Đăng nhập với Google" kèm logo Google
  2. Nút ở trạng thái bấm được

### TC_EP1_031 - Kiểm tra không hiển thị thông báo lỗi khi mới mở màn Đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-01 (AC1); Figma 367-550; SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Quan sát khu vực dưới nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Không hiển thị thông báo lỗi nào

### TC_EP1_032 - Kiểm tra màn Đăng nhập không có ô nhập email, mật khẩu hoặc nút đăng nhập khác

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-02 (AC1); SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Tìm trên màn hình mọi ô nhập, nút và liên kết dùng để đăng nhập
- **Kết quả mong muốn:**
  1. Không có ô nhập email, ô nhập mật khẩu hay nút đăng nhập nào khác
  2. Chỉ có nút "Đăng nhập với Google"

### TC_EP1_033 - Kiểm tra mở màn Đăng nhập không có đường dẫn quay lại thì sau đăng nhập vào Trang chủ

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-05 (AC2); SRS ĐN 1.1.1
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, hệ thống vào Trang chủ

### TC_EP1_034 - Kiểm tra hiển thị trạng thái đang xử lý khi bấm "Đăng nhập với Google" trên mạng chậm

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-06 (AC2)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Giả lập mạng chậm trên trình duyệt.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Quan sát nút trong lúc chờ
- **Kết quả mong muốn:**
  1. Logo Google trên nút được thay bằng biểu tượng đang xử lý
  2. Nhãn "Đăng nhập với Google" giữ nguyên

### TC_EP1_035 - Kiểm tra bấm liên tiếp nút "Đăng nhập với Google" khi mạng chậm chỉ mở một lần chọn tài khoản

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-06 (AC2); Bổ sung - bộ chức năng TC_DN_039
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Giả lập mạng chậm trên trình duyệt.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Trong lúc chờ, bấm thêm nút "Đăng nhập với Google" 3 lần
  4. Quan sát số cửa sổ chọn tài khoản Google
- **Kết quả mong muốn:**
  1. Nút không nhận thêm thao tác bấm trong lúc đang xử lý
  2. Chỉ có một cửa sổ chọn tài khoản Google được mở

### TC_EP1_036 - Kiểm tra thông báo lỗi cũ biến mất khi bấm lại nút "Đăng nhập với Google"

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-07 (AC2)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com để màn Đăng nhập hiện thông báo lỗi
  4. Click lại nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Bước 2: hiển thị thông báo lỗi dưới nút
  2. Bước 3: thông báo lỗi cũ biến mất ngay khi bấm nút

### TC_EP1_037 - Kiểm tra không chuyển tới trang ngoài Web Momora khi đường dẫn quay lại là địa chỉ bên ngoài

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-08 (AC2, AC6); TC-1.3-03
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Nhập vào thanh địa chỉ màn Đăng nhập kèm tham số quay lại trỏ tới trang ngoài (ví dụ https://evil.test)
  2. Click nút "Đăng nhập với Google" và chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Sau khi đăng nhập hệ thống vào Trang chủ của Web Momora
  2. Không chuyển tới trang evil.test
- **Ghi chú:** Kiểm tra bảo mật chuyển hướng: tester nhập địa chỉ trên thanh địa chỉ.

### TC_EP1_038 - Kiểm tra thông báo khi đăng nhập bằng tài khoản Google ngoài tổ chức

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-09 (AC3); SRS ĐN 1.1.4
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản ngoai.test@gmail.com
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút "Đăng nhập với Google" hiển thị đúng câu "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora."

### TC_EP1_039 - Kiểm tra thông báo lỗi hiển thị dưới nút Đăng nhập với chữ màu đỏ

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-12 (AC3); SRS ĐN 1.1.4 (hiển thị inline)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com
  4. Quan sát vị trí và màu chữ của thông báo
- **Kết quả mong muốn:**
  1. Thông báo hiển thị ngay bên dưới nút "Đăng nhập với Google"
  2. Chữ thông báo màu đỏ

### TC_EP1_040 - Kiểm tra chỉ còn một thông báo lỗi khi đăng nhập liên tiếp bằng 2 tài khoản bị từ chối khác nhau

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-12 (AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Chọn tài khoản Google ngoài tổ chức ngoai.test@gmail.com
  4. Click lại nút "Đăng nhập với Google" và chọn tài khoản đã bị khóa nv.khoa01@momora.vn
- **Kết quả mong muốn:**
  1. Sau bước 3 dưới nút chỉ có một thông báo: "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên."
  2. Thông báo "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora." không còn hiển thị

### TC_EP1_041 - Kiểm tra bấm lại nút "Đăng nhập với Google" sau khi nhận thông báo lỗi chung

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-13 (AC3)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Có tài khoản Google khác danh tính nhưng cùng email nv.hoatdong01@momora.vn (giả lập - M16).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Chọn tài khoản Google khác có email nv.hoatdong01@momora.vn
  4. Click lại nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Bước 3: hiển thị "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."
  2. Bước 4: nút bấm được và mở lại cửa sổ chọn tài khoản Google
- **Ghi chú:** Chờ xác nhận M2 / Q-60.

### TC_EP1_042 - Kiểm tra thông báo lỗi chung khi quá trình đăng nhập bị gián đoạn

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-14 (AC3); TC-1.3-27, TC-1.3-28
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Để cửa sổ chọn tài khoản Google mở quá lâu không thao tác (hoặc nhờ Dev giả lập lỗi đăng nhập)
  4. Chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Vẫn ở màn Đăng nhập
  2. Dưới nút hiển thị "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên."
  3. Nút "Đăng nhập với Google" bấm lại được
- **Ghi chú:** Chờ xác nhận M2 / Q-60.

### TC_EP1_043 - Kiểm tra chuyển về màn Đăng nhập khi mở thẳng đường dẫn nội bộ lúc chưa đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-16 (AC4); Bổ sung - bộ chức năng TC_DN_051
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ
  2. Quan sát màn hình ngay khi trang mở
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập
  2. Không thấy nội dung hay khung của màn Quản lý camera, kể cả thoáng qua

### TC_EP1_044 - Kiểm tra chuyển về màn Đăng nhập khi mở thẳng Trang chủ lúc chưa đăng nhập

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-17 (AC4); Bổ sung - bộ chức năng TC_TCHU_093
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Nhập trực tiếp đường dẫn Trang chủ vào thanh địa chỉ
  2. Click "Đăng nhập với Google" và chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Bước 1: hệ thống chuyển về màn Đăng nhập, không hiện dữ liệu Trang chủ
  2. Sau đăng nhập hệ thống vào Trang chủ

### TC_EP1_045 - Kiểm tra lời chào ở Trang chủ của tài khoản chưa có vai trò

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-22 (AC6); SRS ĐN 2.4
- **Tiền điều kiện:** Chưa đăng nhập. Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò) họ tên "Nhân Viên A".
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn
  4. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị lời chào "Xin chào, Nhân Viên A!"

### TC_EP1_046 - Kiểm tra Trang chủ không có breadcrumb và ô tìm kiếm

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-22 (AC6)
- **Tiền điều kiện:** Chưa đăng nhập. Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn
  4. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Header không có breadcrumb
  2. Header không có ô tìm kiếm

### TC_EP1_047 - Kiểm tra thông báo chưa được phân quyền trên Trang chủ

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-24 (AC7); SRS ĐN 1.1.2
- **Tiền điều kiện:** Chưa đăng nhập. Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Click nút "Đăng nhập với Google"
  3. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.moi02@momora.vn
  4. Quan sát nội dung Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị câu "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_EP1_048 - Kiểm tra Trang chủ của tài khoản chưa có vai trò không có card thống kê

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-24 (AC7)
- **Tiền điều kiện:** Chưa đăng nhập. Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị card Tài khoản khách hàng, Camera hoạt động, Camera không hoạt động

### TC_EP1_049 - Kiểm tra Trang chủ của tài khoản chưa có vai trò không có khu Danh sách camera

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-24 (AC7)
- **Tiền điều kiện:** Chưa đăng nhập. Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị khu Danh sách camera và link "Xem tất cả"

### TC_EP1_050 - Kiểm tra lời chào ở Trang chủ của Super Admin

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-26 (AC8)
- **Tiền điều kiện:** Chưa đăng nhập. Super Admin sa.test01@momora.vn họ tên "Quản Trị Thử".
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị lời chào "Xin chào, Quản Trị Thử!"

### TC_EP1_051 - Kiểm tra Trang chủ của Super Admin không hiển thị câu chưa được phân quyền

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.4-26 (AC8)
- **Tiền điều kiện:** Chưa đăng nhập. Super Admin sa.test01@momora.vn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Không hiển thị câu "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_EP1_052 - Kiểm tra màn Đăng nhập khi cửa sổ trình duyệt rộng 1280px

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-27 (AC9); SRS chung - Môi trường (tối thiểu 1440px)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Đặt độ rộng cửa sổ trình duyệt 1280px
  2. Truy cập đường dẫn Web quản trị Momora
- **Kết quả mong muốn:**
  1. Bố cục desktop giữ nguyên, các phần tử không xếp chồng lên nhau
  2. Hiển thị thanh cuộn ngang

### TC_EP1_053 - Kiểm tra Trang chủ khi cửa sổ trình duyệt rộng 1280px

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-27 (AC9)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Đặt độ rộng cửa sổ trình duyệt 1280px
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  3. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Bố cục desktop giữ nguyên, các phần tử không xếp chồng lên nhau
  2. Hiển thị thanh cuộn ngang

### TC_EP1_054 - Kiểm tra Trang chủ khi cửa sổ trình duyệt rộng 1440px

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.4-27 (AC9); SRS chung - Môi trường
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Đặt độ rộng cửa sổ trình duyệt 1440px
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  3. Quan sát Trang chủ
- **Kết quả mong muốn:**
  1. Hiển thị đủ bố cục Trang chủ
  2. Không có thanh cuộn ngang

### TC_EP1_055 - Kiểm tra vòng focus thấy rõ trên nút "Đăng nhập với Google" khi dùng phím Tab

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-28 (AC10)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Chỉ dùng phím Tab để đưa focus tới nút "Đăng nhập với Google"
- **Kết quả mong muốn:**
  1. Nút nhận focus
  2. Vòng focus quanh nút thấy rõ

### TC_EP1_056 - Kiểm tra bắt đầu đăng nhập bằng phím Enter khi nút "Đăng nhập với Google" đang có focus

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-28 (AC10)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Dùng phím Tab đưa focus tới nút "Đăng nhập với Google"
  3. Nhấn phím Enter
- **Kết quả mong muốn:**
  1. Mở cửa sổ chọn tài khoản Google

### TC_EP1_057 - Kiểm tra bắt đầu đăng nhập bằng phím Space khi nút "Đăng nhập với Google" đang có focus

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-28 (AC10)
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Truy cập đường dẫn Web quản trị Momora
  2. Dùng phím Tab đưa focus tới nút "Đăng nhập với Google"
  3. Nhấn phím Space
- **Kết quả mong muốn:**
  1. Mở cửa sổ chọn tài khoản Google

### TC_EP1_058 - Kiểm tra dùng bàn phím đi qua mọi nút và liên kết trên Trang chủ

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.4-29 (AC10)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Dùng phím Tab đi qua mọi nút và liên kết trên Trang chủ
  3. Dùng phím Enter kích hoạt từng nút / liên kết nhận được focus
- **Kết quả mong muốn:**
  1. Mọi nút và liên kết nhận focus theo thứ tự từ trên xuống dưới
  2. Vòng focus luôn thấy rõ
  3. Kích hoạt được bằng phím Enter

### TC_EP1_059 - Kiểm tra lời chào khi Họ và tên người dùng rất dài

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_044
- **Tiền điều kiện:** Tài khoản nhân viên Hoạt động có Họ và tên dài 100 ký tự, ví dụ lặp lại cụm "Nguyễn Văn Kiểm Thử " cho đủ 100 ký tự.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google tài khoản có họ tên 100 ký tự
  2. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Lời chào hiển thị không làm vỡ bố cục header
  2. Không có thanh cuộn ngang xuất hiện do lời chào

### TC_EP1_060 - Kiểm tra lời chào không thực thi mã script có trong Họ và tên

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_094
- **Tiền điều kiện:** Tài khoản nhân viên Hoạt động có Họ và tên chứa chuỗi <script>alert(1)</script>.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google tài khoản có họ tên chứa <script>alert(1)</script>
  2. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Không hiện hộp thoại cảnh báo
  2. Lời chào hiển thị nguyên chuỗi <script>alert(1)</script> như chữ thường

### TC_EP1_061 - Kiểm tra lời chào khi Họ và tên của tài khoản trống

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - lời chào khi họ tên trống (G5); SRS ĐN 2.4
- **Tiền điều kiện:** Tài khoản nhân viên nv.truoc01@momora.vn Hoạt động, Họ và tên để trống (tài khoản tạo trước, chưa có họ tên).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.truoc01@momora.vn
  2. Quan sát header Trang chủ
- **Kết quả mong muốn:**
  1. Trang chủ hiển thị bình thường, không báo lỗi
  2. Lời chào không hiển thị chữ "undefined" hoặc "null"
- **Ghi chú:** Chờ xác nhận: SRS chưa nêu lời chào khi Họ và tên trống.

### TC_EP1_062 - Kiểm tra bấm Back của trình duyệt ngay sau khi đăng nhập thành công

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_038
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Hệ thống không hiển thị lại màn Đăng nhập cho người dùng đã đăng nhập (ở lại Trang chủ hoặc về trang trước đó)
  2. Không báo lỗi
- **Ghi chú:** Chờ xác nhận: SRS chưa nêu kết quả khi bấm Back sau đăng nhập.

### TC_EP1_063 - Kiểm tra đăng nhập trên trình duyệt Microsoft Edge

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_056
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Mở trình duyệt Microsoft Edge
  2. Truy cập đường dẫn Web quản trị Momora
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Màn Đăng nhập hiển thị đầy đủ các thành phần
  2. Đăng nhập thành công, vào Trang chủ

### TC_EP1_064 - Kiểm tra đăng nhập trên trình duyệt Mozilla Firefox

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_057
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Mở trình duyệt Mozilla Firefox
  2. Truy cập đường dẫn Web quản trị Momora
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Màn Đăng nhập hiển thị đầy đủ các thành phần
  2. Đăng nhập thành công, vào Trang chủ

### TC_EP1_065 - Kiểm tra đăng nhập trên trình duyệt Safari (macOS)

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_058
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập). Tài khoản sa.test01@momora.vn Hoạt động.
- **Bước kiểm thử:**
  1. Mở trình duyệt Safari (macOS)
  2. Truy cập đường dẫn Web quản trị Momora
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản sa.test01@momora.vn
- **Kết quả mong muốn:**
  1. Màn Đăng nhập hiển thị đầy đủ các thành phần
  2. Đăng nhập thành công, vào Trang chủ

### TC_EP1_066 - Kiểm tra bố cục màn Đăng nhập ở độ phân giải 1920px

- **Nhóm:** Story 1.4 - Màn Đăng nhập và Trang chủ tối thiểu · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_060
- **Tiền điều kiện:** Chưa đăng nhập Web quản trị Momora (trình duyệt chưa có phiên đăng nhập).
- **Bước kiểm thử:**
  1. Đặt độ phân giải / độ rộng cửa sổ trình duyệt 1920px
  2. Truy cập đường dẫn Web quản trị Momora
- **Kết quả mong muốn:**
  1. Bố cục màn Đăng nhập hiển thị đầy đủ, hai nửa trái - phải cân đối
  2. Không có thanh cuộn ngang

### TC_EP1_067 - Kiểm tra mở lại đường dẫn Web quản trị khi phiên đăng nhập còn hạn vào thẳng Trang chủ

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DN_003
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, phiên còn hạn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Mở tab mới, nhập đường dẫn Web quản trị Momora
- **Kết quả mong muốn:**
  1. Hệ thống vào thẳng Trang chủ
  2. Không hiển thị màn Đăng nhập

### TC_EP1_068 - Kiểm tra phiên đăng nhập kết thúc sau 24 giờ kể từ lúc đăng nhập

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.5-04 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn vừa đăng nhập, đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Chờ đủ 24 giờ (hoặc nhờ Dev đưa thời gian của phiên vượt quá 24 giờ)
  3. Click một liên kết bất kỳ trên Web
  4. Click "Đăng nhập với Google" tại màn Đăng nhập
- **Kết quả mong muốn:**
  1. Bước 3: hệ thống chuyển về màn Đăng nhập
  2. Bước 4: phải qua cửa sổ chọn tài khoản Google mới đăng nhập lại được, không tự đăng nhập
- **Ghi chú:** Chờ xác nhận M4 / Q-61: SRS không nêu thời hạn phiên.

### TC_EP1_069 - Kiểm tra phiên vẫn được giữ khi không thao tác 30 phút với cấu hình thời hạn nghỉ mặc định

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.5-06 (AC4)
- **Tiền điều kiện:** Môi trường dùng cấu hình mặc định (không giới hạn thời gian nghỉ). Super Admin sa.test01@momora.vn đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Không thao tác trên Web trong 30 phút
  3. Click một liên kết bất kỳ
- **Kết quả mong muốn:**
  1. Hệ thống không chuyển về màn Đăng nhập
  2. Màn hình mở bình thường
- **Ghi chú:** Chờ 30 phút, chạy khi cần. Chờ xác nhận M4 / Q-61.

### TC_EP1_070 - Kiểm tra phiên kết thúc khi không thao tác quá thời hạn nghỉ cấu hình 5 phút

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.5-07 (AC4)
- **Tiền điều kiện:** Môi trường đặt riêng thời hạn nghỉ 5 phút (nhờ Dev cấu hình). Super Admin sa.test01@momora.vn đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Không thao tác trên Web quá 5 phút
  3. Click một liên kết bất kỳ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập
- **Ghi chú:** Chỉ áp dụng khi cấu hình thời hạn nghỉ 5 phút. Chờ xác nhận M4 / Q-61.

### TC_EP1_071 - Kiểm tra phiên vẫn giữ khi thao tác đều đặn trong khoảng thời hạn nghỉ cấu hình 5 phút

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.5-08 (AC4)
- **Tiền điều kiện:** Môi trường đặt riêng thời hạn nghỉ 5 phút. Super Admin sa.test01@momora.vn đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Cứ khoảng 3 phút click một liên kết trên Web, thực hiện liên tục trong 15 phút
- **Kết quả mong muốn:**
  1. Phiên vẫn còn sau 15 phút
  2. Hệ thống không chuyển về màn Đăng nhập
- **Ghi chú:** Chỉ áp dụng khi cấu hình thời hạn nghỉ 5 phút. Chờ xác nhận M4 / Q-61.

### TC_EP1_072 - Kiểm tra để Web mở không thao tác thì phiên vẫn hết hạn theo thời hạn nghỉ cấu hình 5 phút

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.5-09 (AC4)
- **Tiền điều kiện:** Môi trường đặt riêng thời hạn nghỉ 5 phút. Super Admin sa.test01@momora.vn đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Để tab Web mở, không thao tác quá 5 phút
  3. Click một liên kết bất kỳ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập (việc Web tự làm mới ngầm không được tính là thao tác của người dùng)
- **Ghi chú:** Chỉ áp dụng khi cấu hình thời hạn nghỉ 5 phút. Chờ xác nhận M4 / Q-61.

### TC_EP1_073 - Kiểm tra thao tác sau khi phiên làm việc ngắn hạn hết hạn không bị gián đoạn

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.5-11 (AC5)
- **Tiền điều kiện:** Môi trường đặt thời gian phiên làm việc ngắn hạn thấp (ví dụ 1 phút, nhờ Dev cấu hình). Super Admin sa.test01@momora.vn đang ở màn Quản lý camera.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý camera trên Sidebar
  3. Chờ quá 1 phút không thao tác
  4. Click một thao tác bất kỳ trên màn Quản lý camera
- **Kết quả mong muốn:**
  1. Thao tác thực hiện thành công
  2. Không chuyển về màn Đăng nhập
  3. Người dùng không thấy thông báo lỗi hay màn hình bị gián đoạn

### TC_EP1_074 - Kiểm tra 2 tab cùng mở Web vẫn làm việc bình thường khi phiên làm việc ngắn hạn hết hạn

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.5-12 (AC5)
- **Tiền điều kiện:** Môi trường đặt thời gian phiên làm việc ngắn hạn thấp. Super Admin sa.test01@momora.vn đã đăng nhập, mở 2 tab cùng Web.
- **Bước kiểm thử:**
  1. Chờ quá thời gian phiên làm việc ngắn hạn
  2. Gần như cùng lúc, click một liên kết ở tab 1 và một liên kết ở tab 2
- **Kết quả mong muốn:**
  1. Cả 2 tab đều thực hiện được thao tác
  2. Không tab nào bị chuyển về màn Đăng nhập

### TC_EP1_075 - Kiểm tra tải lại cùng lúc 3 tab sau khi phiên làm việc ngắn hạn hết hạn

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.5-13 (AC5)
- **Tiền điều kiện:** Môi trường đặt thời gian phiên làm việc ngắn hạn thấp. Super Admin sa.test01@momora.vn đã đăng nhập, mở 3 tab cùng Web.
- **Bước kiểm thử:**
  1. Chờ quá thời gian phiên làm việc ngắn hạn
  2. Tải lại (F5) cả 3 tab gần như cùng lúc
- **Kết quả mong muốn:**
  1. Cả 3 tab vẫn ở trạng thái đã đăng nhập
  2. Không tab nào chuyển về màn Đăng nhập

### TC_EP1_076 - Kiểm tra bị chuyển về màn Đăng nhập khi phiên đăng nhập đã bị kết thúc

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.5-14 (AC6)
- **Tiền điều kiện:** Tài khoản nv.tam01@momora.vn (Hoạt động) đang ở màn Quản lý camera, trang số 2.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn
  2. Nhập đường dẫn màn Quản lý camera trang số 2
  3. Nhờ Dev kết thúc phiên đăng nhập của tài khoản nv.tam01@momora.vn (hoặc khóa tài khoản)
  4. Click một thao tác bất kỳ trên màn hình
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập
  2. Không hiển thị dữ liệu của màn Quản lý camera

### TC_EP1_077 - Kiểm tra đăng nhập lại sau khi phiên bị kết thúc quay về đúng màn hình đang mở dở

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.5-15 (AC6)
- **Tiền điều kiện:** Tài khoản nv.tam01@momora.vn (Hoạt động, đã được mở khóa nếu bị khóa) đang ở màn Quản lý camera, trang số 2.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn
  2. Nhập đường dẫn màn Quản lý camera trang số 2
  3. Nhờ Dev kết thúc phiên đăng nhập, click một thao tác bất kỳ để bị chuyển về màn Đăng nhập
  4. Đăng nhập lại bằng tài khoản nv.tam01@momora.vn
- **Kết quả mong muốn:**
  1. Sau khi đăng nhập lại, hệ thống mở đúng màn Quản lý camera, trang số 2
- **Ghi chú:** Chờ xác nhận M3 / Q-61.

### TC_EP1_078 - Kiểm tra bị thu hồi quyền xem camera khi đang ở màn Quản lý camera thì không bị đẩy ra màn Đăng nhập

- **Nhóm:** Story 1.5 - Phiên làm việc · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.5-16 (AC7)
- **Tiền điều kiện:** Tài khoản nv.pq16@momora.vn có vai trò chỉ có quyền xem camera. Super Admin có thể gỡ vai trò này (nhờ Dev nếu chưa có màn Quản lý vai trò).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn
  2. Click menu Quản lý camera trên Sidebar
  3. Nhờ Dev (hoặc Super Admin) gỡ vai trò xem camera của tài khoản nv.pq16@momora.vn
  4. Click một thao tác bất kỳ trên màn Quản lý camera
  5. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống không cho thực hiện thao tác của màn Quản lý camera
  2. Người dùng ở lại màn hiện tại, không bị chuyển về màn Đăng nhập
  3. Sidebar không còn menu Quản lý camera

### TC_EP1_079 - Kiểm tra hiển thị logo MOMORA trên Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-03 (AC2); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, cửa sổ rộng 1440px.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát đầu Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị logo MOMORA ở đầu Sidebar

### TC_EP1_080 - Kiểm tra hiển thị nút thu gọn Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-03 (AC2); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang mở rộng.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát đầu Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút thu gọn Sidebar cạnh logo

### TC_EP1_081 - Kiểm tra chiều rộng Sidebar khi mở rộng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-03 (AC2); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang mở rộng.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Đo chiều rộng Sidebar
- **Kết quả mong muốn:**
  1. Sidebar rộng 296px
- **Ghi chú:** Chiều rộng theo yêu cầu thiết kế của Epic; SRS chỉ nêu 2 trạng thái.

### TC_EP1_082 - Kiểm tra bấm logo MOMORA trên Sidebar quay về Trang chủ

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-03 (AC2); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý camera trên Sidebar
  3. Click logo MOMORA trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống quay về Trang chủ
- **Ghi chú:** Chờ xác nhận M5 / Q-11: SRS có mục "Trang chủ" trong Sidebar, Epic dùng logo thay cho mục này.

### TC_EP1_083 - Kiểm tra Super Admin thấy menu Quản lý tài khoản với 2 menu con

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-04 (AC2); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nhóm menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Nhóm Quản lý tài khoản hiển thị 2 menu con: Tài khoản nhân viên, Tài khoản khách hàng

### TC_EP1_084 - Kiểm tra Super Admin thấy menu Quản lý vai trò

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-04 (AC2)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý vai trò

### TC_EP1_085 - Kiểm tra Super Admin thấy menu Quản lý camera

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-04 (AC2)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý camera

### TC_EP1_086 - Kiểm tra tài khoản chỉ có quyền xem camera thấy menu Quản lý camera

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-05 (AC2); Ma trận #16
- **Tiền điều kiện:** Tài khoản nv.pq16@momora.vn có vai trò chỉ có quyền xem camera.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý camera

### TC_EP1_087 - Kiểm tra tài khoản chỉ có quyền xem camera không thấy menu Quản lý tài khoản và Quản lý vai trò

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-05 (AC2)
- **Tiền điều kiện:** Tài khoản nv.pq16@momora.vn có vai trò chỉ có quyền xem camera.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không có nhóm menu Quản lý tài khoản
  2. Sidebar không có menu Quản lý vai trò

### TC_EP1_088 - Kiểm tra tài khoản chỉ có quyền xem nhân viên thấy menu Tài khoản nhân viên

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-06 (AC2); Ma trận #1
- **Tiền điều kiện:** Tài khoản nv.pq01@momora.vn có vai trò chỉ có quyền Xem danh sách và chi tiết tài khoản nhân viên.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Click nhóm menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Nhóm Quản lý tài khoản chỉ có menu con Tài khoản nhân viên
  2. Không có menu con Tài khoản khách hàng

### TC_EP1_089 - Kiểm tra tài khoản chỉ có quyền xem nhân viên không thấy menu Quản lý vai trò và Quản lý camera

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-06 (AC2)
- **Tiền điều kiện:** Tài khoản nv.pq01@momora.vn có vai trò chỉ có quyền Xem danh sách và chi tiết tài khoản nhân viên.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không có menu Quản lý vai trò
  2. Sidebar không có menu Quản lý camera

### TC_EP1_090 - Kiểm tra bấm menu Tài khoản nhân viên khi chưa có màn hình

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-07 (AC2)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập. Màn hình của menu này chưa được phát triển.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản nhân viên trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống mở trang chung "Chức năng đang phát triển"
- **Ghi chú:** Tạm thời, bỏ khi có màn thật (M6).

### TC_EP1_091 - Kiểm tra bấm menu Tài khoản khách hàng khi chưa có màn hình

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-07 (AC2)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập. Màn hình của menu này chưa được phát triển.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống mở trang chung "Chức năng đang phát triển"
- **Ghi chú:** Tạm thời, bỏ khi có màn thật (M6).

### TC_EP1_092 - Kiểm tra bấm menu Quản lý vai trò khi chưa có màn hình

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-07 (AC2)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập. Màn hình của menu này chưa được phát triển.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý vai trò trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống mở trang chung "Chức năng đang phát triển"
- **Ghi chú:** Tạm thời, bỏ khi có màn thật (M6).

### TC_EP1_093 - Kiểm tra thu gọn Sidebar chỉ còn icon

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-08 (AC3); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang mở rộng.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Quan sát và đo chiều rộng Sidebar
- **Kết quả mong muốn:**
  1. Sidebar rộng 73px
  2. Sidebar chỉ còn icon, không hiện tên menu

### TC_EP1_094 - Kiểm tra tooltip tên menu khi rê chuột lên icon menu ở Sidebar thu gọn

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-08 (AC3); SRS chung - Bố cục
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Rê chuột lên một icon menu trên Sidebar thu gọn
- **Kết quả mong muốn:**
  1. Hiển thị tooltip tên menu tương ứng

### TC_EP1_095 - Kiểm tra tooltip tên menu khi dùng phím Tab đưa focus vào icon menu và đóng bằng phím Esc

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-08 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Dùng phím Tab đưa focus vào một icon menu
  3. Nhấn phím Esc
- **Kết quả mong muốn:**
  1. Bước 2: hiển thị tooltip tên menu
  2. Bước 3: tooltip đóng

### TC_EP1_096 - Kiểm tra khối người dùng chỉ còn avatar khi Sidebar thu gọn

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-08 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đang thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát cuối Sidebar
- **Kết quả mong muốn:**
  1. Khối người dùng chỉ còn avatar, không hiện họ tên và email

### TC_EP1_097 - Kiểm tra Sidebar giữ trạng thái thu gọn sau khi chuyển màn hình

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-09 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đã thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Click menu Quản lý camera trên Sidebar
- **Kết quả mong muốn:**
  1. Sidebar vẫn ở trạng thái thu gọn sau khi sang màn Quản lý camera
- **Ghi chú:** Chờ xác nhận M5 / Q-61: SRS chưa nêu việc nhớ trạng thái thu gọn.

### TC_EP1_098 - Kiểm tra Sidebar giữ trạng thái thu gọn sau khi tải lại trang

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-09 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đã thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Tải lại trang (F5)
- **Kết quả mong muốn:**
  1. Sidebar vẫn ở trạng thái thu gọn
- **Ghi chú:** Chờ xác nhận M5 / Q-61.

### TC_EP1_099 - Kiểm tra Sidebar giữ trạng thái thu gọn khi mở Web ở tab mới

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-09 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đã thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Mở Web quản trị Momora ở tab mới
- **Kết quả mong muốn:**
  1. Sidebar ở tab mới vẫn ở trạng thái thu gọn
- **Ghi chú:** Chờ xác nhận M5 / Q-61.

### TC_EP1_100 - Kiểm tra Sidebar mở rộng lại khi xóa dữ liệu đã lưu của trình duyệt

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-10 (AC3)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar đã thu gọn.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Xóa dữ liệu duyệt web của trang (Clear site data) nhưng giữ phiên đăng nhập
  4. Tải lại trang (F5)
- **Kết quả mong muốn:**
  1. Trang không báo lỗi
  2. Sidebar hiển thị ở trạng thái mở rộng (rộng 296px)
- **Ghi chú:** Chờ xác nhận M5 / Q-61.

### TC_EP1_101 - Kiểm tra Sidebar của tài khoản chưa có vai trò không có menu chức năng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-11 (AC4), TC-1.4-24 (gộp trùng); SRS ĐN 1.1.2
- **Tiền điều kiện:** Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar chỉ có logo, khối người dùng và icon Đăng xuất
  2. Không có mục menu chức năng nào

### TC_EP1_102 - Kiểm tra avatar người dùng ở cuối Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-12 (AC5); Figma Sidebar
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn họ tên "Quản Trị Thử".
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát khối người dùng ở cuối Sidebar
- **Kết quả mong muốn:**
  1. Avatar tròn, có chấm xanh lá
  2. Chữ trong avatar là chữ cái đầu của họ tên

### TC_EP1_103 - Kiểm tra hiển thị họ tên người dùng ở cuối Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-12 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn họ tên "Quản Trị Thử".
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát khối người dùng ở cuối Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị họ tên "Quản Trị Thử"

### TC_EP1_104 - Kiểm tra hiển thị email người dùng ở cuối Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-12 (AC5)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn họ tên "Quản Trị Thử".
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát khối người dùng ở cuối Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị email "sa.test01@momora.vn"

### TC_EP1_105 - Kiểm tra hiển thị icon Đăng xuất ở cuối Sidebar

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-12 (AC5); SRS ĐN 1.2.3
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Quan sát khối người dùng ở cuối Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị icon Đăng xuất bên cạnh thông tin người dùng

### TC_EP1_106 - Kiểm tra đăng xuất không hiển thị hộp xác nhận

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-13 (AC6); SRS ĐN 1.2.2
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click icon Đăng xuất trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị hộp xác nhận đăng xuất
  2. Hệ thống đăng xuất ngay

### TC_EP1_107 - Kiểm tra đăng xuất thành công về màn Đăng nhập không có thông báo lỗi

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-13 (AC6); SRS ĐN 1.2.1
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click icon Đăng xuất trên Sidebar
  3. Quan sát màn hình
- **Kết quả mong muốn:**
  1. Hệ thống về màn Đăng nhập
  2. Không hiển thị thông báo lỗi

### TC_EP1_108 - Kiểm tra đăng xuất khi đang ở màn Quản lý camera

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-14 (AC6)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý camera trên Sidebar
  3. Click icon Đăng xuất trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống về màn Đăng nhập, không có thông báo lỗi

### TC_EP1_109 - Kiểm tra đăng xuất ở một tab thì tab còn lại tự về màn Đăng nhập

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-15 (AC6), TC-1.4-18 (gộp trùng); Bổ sung - bộ chức năng TC_DX_020
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, mở 2 tab: tab A ở Trang chủ, tab B ở màn Quản lý camera.
- **Bước kiểm thử:**
  1. Ở tab A, click icon Đăng xuất trên Sidebar
  2. Chuyển sang tab B, không thao tác
  3. Click một thao tác bất kỳ ở tab B
- **Kết quả mong muốn:**
  1. Tab B tự về màn Đăng nhập (hoặc về ngay khi thao tác)
  2. Tab B không còn hiển thị dữ liệu của phiên cũ

### TC_EP1_110 - Kiểm tra bấm Back của trình duyệt sau khi đăng xuất không xem lại được màn đã dùng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-16 (AC6); Bổ sung - bộ chức năng TC_DX_017
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đã đi từ Trang chủ sang màn Quản lý camera.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click menu Quản lý camera trên Sidebar
  3. Click icon Đăng xuất trên Sidebar
  4. Click nút Back của trình duyệt 2 lần
- **Kết quả mong muốn:**
  1. Không quay lại được Trang chủ hay màn Quản lý camera
  2. Không thấy dữ liệu của màn trước
  3. Vẫn ở màn Đăng nhập

### TC_EP1_111 - Kiểm tra mở lại đường dẫn nội bộ đã chép sau khi đăng xuất phải đăng nhập lại

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-17 (AC6); Bổ sung - bộ chức năng TC_DX_018
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, đã chép đường dẫn màn Quản lý camera, sau đó đăng xuất.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Chép đường dẫn màn Quản lý camera
  3. Click icon Đăng xuất trên Sidebar
  4. Dán đường dẫn đã chép vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập
  2. Phải đăng nhập lại mới vào được màn Quản lý camera

### TC_EP1_112 - Kiểm tra tài khoản chưa có vai trò gõ thẳng đường dẫn Quản lý camera bị chuyển về Trang chủ

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-20 (AC7); Ma trận #16
- **Tiền điều kiện:** Tài khoản nv.moi02@momora.vn (Hoạt động, chưa có vai trò).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi02@momora.vn
  2. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về Trang chủ
  2. Không hiển thị màn chặn hay thông báo lỗi
- **Ghi chú:** Chờ xác nhận M7 / Q-29: SRS chưa mô tả; Epic: chuyển về Trang chủ không báo gì.

### TC_EP1_113 - Kiểm tra tài khoản không có quyền xem camera gõ thẳng đường dẫn Quản lý camera bị chuyển về Trang chủ

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.6-21 (AC7); Ma trận #16
- **Tiền điều kiện:** Tài khoản nv.pq01@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản nhân viên (không có quyền xem camera).
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Nhập trực tiếp đường dẫn màn Quản lý camera vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về Trang chủ
  2. Không hiển thị màn chặn hay thông báo lỗi
- **Ghi chú:** Chờ xác nhận M7 / Q-29.

### TC_EP1_114 - Kiểm tra tài khoản không có quyền xem camera gõ thẳng đường dẫn con của Quản lý camera bị chuyển về Trang chủ

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.6-21 (AC7)
- **Tiền điều kiện:** Tài khoản nv.pq01@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản nhân viên.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Nhập trực tiếp một đường dẫn con của màn Quản lý camera (ví dụ màn chi tiết camera) vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về Trang chủ
  2. Không hiển thị màn chặn hay thông báo lỗi
- **Ghi chú:** Chờ xác nhận M7 / Q-29.

### TC_EP1_115 - Kiểm tra thứ tự dùng phím Tab qua các phần tử Sidebar và Trang chủ

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Epic 1 - TC-1.6-24 (AC9)
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, Sidebar mở rộng, ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Từ đầu trang, nhấn phím Tab liên tục và ghi thứ tự phần tử nhận focus
- **Kết quả mong muốn:**
  1. Thứ tự focus: logo, nút thu gọn, các mục menu, icon Đăng xuất, rồi nội dung Trang chủ
  2. Vòng focus luôn thấy rõ

### TC_EP1_116 - Kiểm tra icon Đăng xuất khi Sidebar thu gọn

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DX_002
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click nút thu gọn Sidebar
  3. Quan sát cuối Sidebar
- **Kết quả mong muốn:**
  1. Icon Đăng xuất vẫn hiển thị khi Sidebar thu gọn

### TC_EP1_117 - Kiểm tra đăng nhập bằng tài khoản khác sau khi đăng xuất

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Trung bình · **Tham chiếu:** Bổ sung - bộ chức năng TC_DX_010
- **Tiền điều kiện:** Tài khoản sa.test01@momora.vn và nv.moi02@momora.vn đều Hoạt động.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click icon Đăng xuất trên Sidebar
  3. Click nút "Đăng nhập với Google"
  4. Chọn tài khoản nv.moi02@momora.vn tại cửa sổ chọn tài khoản Google
- **Kết quả mong muốn:**
  1. Cửa sổ chọn tài khoản Google hiển thị để chọn tài khoản (không tự đăng nhập lại tài khoản cũ)
  2. Đăng nhập thành công bằng nv.moi02@momora.vn, lời chào đúng họ tên của tài khoản mới

### TC_EP1_118 - Kiểm tra double click icon Đăng xuất

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DX_011
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Double click nhanh icon Đăng xuất trên Sidebar
- **Kết quả mong muốn:**
  1. Hệ thống đăng xuất bình thường, về màn Đăng nhập
  2. Không báo lỗi

### TC_EP1_119 - Kiểm tra đăng xuất khi mất kết nối mạng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DX_012
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Ngắt kết nối mạng của máy kiểm thử
  3. Click icon Đăng xuất trên Sidebar
  4. Bật lại mạng và tải lại trang
- **Kết quả mong muốn:**
  1. Bước 3: hiển thị thông báo lỗi hoặc không đăng xuất được, màn hình không bị treo
  2. Bước 4: Web phản hồi đúng (về màn Đăng nhập hoặc vẫn đăng nhập tùy việc đăng xuất đã thực hiện được hay chưa)
- **Ghi chú:** Chờ xác nhận Q-31: chưa có câu thông báo khi mất kết nối.

### TC_EP1_120 - Kiểm tra tải lại trang (F5) sau khi đăng xuất

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Thấp · **Tham chiếu:** Bổ sung - bộ chức năng TC_DX_019
- **Tiền điều kiện:** Super Admin sa.test01@momora.vn đã đăng nhập, vừa đăng xuất.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google sa.test01@momora.vn
  2. Click icon Đăng xuất trên Sidebar
  3. Tải lại trang (F5)
- **Kết quả mong muốn:**
  1. Màn Đăng nhập vẫn hiển thị
  2. Không tự đăng nhập lại

### TC_EP1_121 - Kiểm tra tài khoản chỉ có quyền xem khách hàng thấy menu Tài khoản khách hàng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_076; Ma trận #6
- **Tiền điều kiện:** Tài khoản nv.pq06@momora.vn có vai trò chỉ có quyền Xem danh sách và chi tiết tài khoản khách hàng.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq06@momora.vn
  2. Click nhóm menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Nhóm Quản lý tài khoản chỉ có menu con Tài khoản khách hàng
  2. Không có menu con Tài khoản nhân viên

### TC_EP1_122 - Kiểm tra tài khoản không có quyền xem khách hàng không thấy menu Tài khoản khách hàng

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_077; Ma trận #6
- **Tiền điều kiện:** Tài khoản nv.pq01@momora.vn chỉ có quyền Xem danh sách và chi tiết tài khoản nhân viên.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq01@momora.vn
  2. Click nhóm menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Nhóm Quản lý tài khoản không có menu con Tài khoản khách hàng

### TC_EP1_123 - Kiểm tra tài khoản chỉ có quyền xem vai trò thấy menu Quản lý vai trò

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_079; Ma trận #11
- **Tiền điều kiện:** Tài khoản nv.xemvt@momora.vn có vai trò chỉ có quyền Xem danh sách vai trò.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.xemvt@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar hiển thị menu Quản lý vai trò
  2. Sidebar không có nhóm Quản lý tài khoản và menu Quản lý camera

### TC_EP1_124 - Kiểm tra tài khoản không có quyền xem vai trò không thấy menu Quản lý vai trò

- **Nhóm:** Story 1.6 - Sidebar theo quyền và Đăng xuất · **Ưu tiên:** Cao · **Tham chiếu:** Bổ sung - bộ chức năng TC_TCHU_080; Ma trận #11
- **Tiền điều kiện:** Tài khoản nv.pq16@momora.vn chỉ có quyền xem camera.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.pq16@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Sidebar không có menu Quản lý vai trò

### TC_EP1_125 - Kiểm tra tài khoản đang đăng nhập bị khóa thì bị chuyển về màn Đăng nhập ở lần thao tác kế tiếp

- **Nhóm:** Story 1.7 - Khóa, mở khóa tài khoản nhân viên · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.7-03, TC-1.7-04 (AC2); SRS QLTK 1.4.2
- **Tiền điều kiện:** Tài khoản nv.tam01@momora.vn (Hoạt động) đang đăng nhập, đang ở Trang chủ.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn
  2. Nhờ Dev / Vận hành khóa tài khoản nv.tam01@momora.vn (hoặc Super Admin khóa nếu đã có màn Quản lý tài khoản)
  3. Ở trình duyệt đang đăng nhập, click một liên kết bất kỳ trên Web
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn Đăng nhập, không mở màn vừa bấm
  2. Tài khoản không thao tác tiếp được cho tới khi được mở khóa
- **Ghi chú:** Epic 2 (Story 2.1) chuyển về màn Đăng nhập ngay không cần thao tác - xem file Epic 2. Chờ xác nhận M8.

### TC_EP1_126 - Kiểm tra đăng nhập lại thành công sau khi tài khoản được mở khóa

- **Nhóm:** Story 1.7 - Khóa, mở khóa tài khoản nhân viên · **Ưu tiên:** Cao · **Tham chiếu:** Epic 1 - TC-1.7-07 (AC3); Bổ sung - bộ chức năng TC_DN_044; SRS QLTK 1.5
- **Tiền điều kiện:** Tài khoản nv.tam01@momora.vn đang ở trạng thái Đã khóa.
- **Bước kiểm thử:**
  1. Nhờ Dev / Vận hành mở khóa tài khoản nv.tam01@momora.vn
  2. Truy cập đường dẫn Web quản trị Momora
  3. Click nút "Đăng nhập với Google"
  4. Tại cửa sổ chọn tài khoản Google, chọn tài khoản nv.tam01@momora.vn
- **Kết quả mong muốn:**
  1. Đăng nhập thành công, vào Trang chủ

### TC_EP1_127 - Kiểm tra phiên đăng nhập cũ không tự sống lại sau khi tài khoản được mở khóa

- **Nhóm:** Story 1.7 - Khóa, mở khóa tài khoản nhân viên · **Ưu tiên:** Trung bình · **Tham chiếu:** Epic 1 - TC-1.7-07 (AC3)
- **Tiền điều kiện:** Tài khoản nv.tam01@momora.vn đã đăng nhập ở tab A (Trang chủ), sau đó bị khóa và bị chuyển về màn Đăng nhập khi thao tác.
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.tam01@momora.vn ở tab A
  2. Nhờ Dev / Vận hành khóa tài khoản rồi mở khóa lại
  3. Ở tab A (chưa đăng nhập lại), click một liên kết bất kỳ
- **Kết quả mong muốn:**
  1. Tab A chuyển về màn Đăng nhập
  2. Phải đăng nhập lại bằng Google mới vào được Trang chủ
