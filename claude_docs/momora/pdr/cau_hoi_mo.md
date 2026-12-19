# Câu hỏi mở và điểm vênh tài liệu - Web quản trị Momora

> Tổng hợp ngày 26/10/2026 từ SRS (Đăng nhập v1.2, Quản lý TK v1, Vai trò v1), ma trận phân quyền v1 và Figma.
> Trạng thái: **Mở** = chưa hỏi · **Đã hỏi** = chờ BA trả lời · **Đã chốt** = ghi câu trả lời + ngày + người chốt.
> Khi có câu trả lời: cập nhật cột Trạng thái và sửa file SRS tương ứng.

| ID | Nhóm | Nội dung | Nguồn mâu thuẫn | Ảnh hưởng test | Trạng thái |
|---|---|---|---|---|---|
| Q-01 | Phân quyền | Tác nhân lệch giữa SRS và ma trận: TK NV (SRS chỉ Super Admin, ma trận thêm IT); Khóa/Mở khóa TK KH (SRS Super Admin, ma trận thêm IT, CSKH); Thêm/Sửa TK KH (ma trận thêm IT); Xóa TK KH (ma trận thêm IT); Xem danh sách vai trò (ma trận thêm IT) | SRS QLTK, SRS Vai trò ↔ ma trận | Kết quả mong đợi của toàn bộ bộ test phân quyền | Mở |
| Q-02 | TK khách hàng | Xóa TK chính: SRS = xóa luôn TK phụ; ma trận = chỉ xóa khi không còn người thân liên kết | SRS QLTK 2.2, 2.7 ↔ ma trận #10 | Ngược kết quả | Mở |
| Q-03 | Phân quyền | Ma trận có các ràng buộc SRS không có: không tự đổi vai trò / tự khóa chính mình; không đổi vai trò / khóa Super Admin hoạt động cuối cùng; không phân quyền cho vai trò của chính mình. Chưa có thông báo, chưa rõ UI (ẩn nút hay báo lỗi) | ma trận #3, #4, #14 | Thiếu kết quả mong đợi | Mở |
| Q-04 | Vai trò | KH (người thân): mục 1.1 cho sửa danh sách quyền; mục 4.1 nói quyền 3 vai trò mặc định là read-only; ma trận nói phân quyền không áp dụng cho "Khách hàng" | SRS Vai trò 1.1 ↔ 4.1 ↔ ma trận #14 | | Mở |
| Q-05 | TK khách hàng | Gỡ liên kết người thân thì TK người thân bị khóa (ma trận) - SRS không nhắc. Gỡ khi TK phụ còn liên kết TK chính khác thì sao? Gỡ liên kết cuối cùng từ phía TK chính có được không (TK phụ bắt buộc ≥1 liên kết)? | ma trận #8 ↔ SRS QLTK 2.4 | | Mở |
| Q-06 | TK khách hàng | TK phụ liên kết nhiều TK chính: khóa/mở/xóa 1 TK chính thì TK phụ bị ảnh hưởng thế nào? TK phụ đã bị khóa riêng trước đó có được mở theo khi mở khóa TK chính không? | SRS QLTK 2.5-2.7 | Hiệu ứng lan truyền | Mở |
| Q-07 | TK khách hàng | Ma trận: "Thêm TK KH (chính, người thân)", TK chính phải khớp MySpa theo SĐT. SRS: TK chính chỉ đồng bộ từ MySpa, không tạo trên Web | ma trận #7 ↔ SRS QLTK 2.1 | | Mở |
| Q-08 | Vai trò | Thêm vai trò là drawer, màn riêng hay popup? (1.2: drawer; 3.2: chuyển sang màn; bước 4: đóng popup). Figma có cả 2 phương án | SRS Vai trò + Figma | Bước test | Mở |
| Q-09 | Vai trò | Danh sách quyền trên Figma (Giám sát và camera, PTZ, Playback, Zalo OA…; "128 quyền") khác ma trận (22 quyền). Danh sách quyền thật là gì? | Figma ↔ ma trận | Dữ liệu test phân quyền | Mở |
| Q-10 | Trang chủ | Phân trang danh sách camera trên Trang chủ: SRS mặc định 10 (10/20/50) ↔ quy tắc chung 20 (10/20/50/100) ↔ Figma 20/trang | SRS Đăng nhập 2.4 ↔ SRS chung ↔ Figma | | Mở |
| Q-11 | Trang chủ / UI | Tên card "Tài khoản khách hàng" (SRS) ↔ "Tài khoản mẹ" (Figma). Sidebar Figma không có "Trang chủ", có thêm "Thông báo", "Cấu hình" | SRS ↔ Figma | Test giao diện | Mở |
| Q-12 | Đăng nhập | TK tự tạo (chưa có vai trò) hiển thị thế nào trong Danh sách NV (cột vai trò, bộ lọc)? Có khóa/xóa được không? Có tính vào [N] khi xóa vai trò không? Ai là Người tạo trong audit log? | SRS Đăng nhập 1.1.2 | | Mở |
| Q-13 | TK nhân viên | Chọn hàng loạt chỉ cho TK Hoạt động nhưng thao tác nhanh có "Xóa" (Xóa chỉ dành cho TK Đã khóa) | SRS QLTK 1.1.4 | | Mở |
| Q-14 | Validate | Nút Lưu "enable khi đủ trường bắt buộc và hợp lệ" (TK NV) thì lỗi "Vui lòng nhập…" không bao giờ hiện. Tương tự "Lưu enable khi có ≥1 thay đổi" (TK KH) | SRS QLTK 1.2.4, 2.3.4 | Kỹ thuật test validate | Mở |
| Q-15 | Chung | Hai câu thông báo rỗng: "Không tìm thấy kết quả." ↔ "Không có dữ liệu thỏa mãn điều kiện tìm kiếm." Câu báo lỗi bắt buộc không thống nhất: "Vui lòng nhập [field]." (TK NV) ↔ "… không được để trống." (TK KH, vai trò) | SRS chung, QLTK | | Mở |
| Q-16 | TK nhân viên | Thiếu: câu lỗi email sai định dạng; độ dài tối đa Họ tên / Email / Mã NV; Mã NV có duy nhất không; email có bắt buộc domain Momora không; SĐT NV có kiểm tra trùng không | SRS QLTK 1.2 | Thiếu dữ liệu test biên | Mở |
| Q-17 | TK nhân viên | Nội dung popup Xóa TK NV đang chép nhầm câu của popup Khóa | SRS QLTK 1.6.4 | | Mở |
| Q-18 | TK khách hàng | Tên nút "Thêm khách hàng" ↔ "Thêm tài khoản người thân" (Figma dùng tên sau) | SRS QLTK 2.1 | | Mở |
| Q-19 | TK khách hàng | Drawer Thêm TK phụ: trường "Mối quan hệ" có trong luồng nhưng không có trong bảng trường (bắt buộc? giá trị mặc định? câu lỗi khi chưa chọn?). Họ tên chứa số / ký tự đặc biệt / emoji thì báo lỗi gì? | SRS QLTK 2.3 | TC giả định Mối quan hệ bắt buộc | Mở |
| Q-20 | TK khách hàng | Khóa hàng loạt lẫn cả TK chính và TK phụ thì hiện popup nào? | SRS QLTK 2.5.4 | | Mở |
| Q-21 | Vai trò | "Một vai trò chỉ chọn quyền nhân viên HOẶC quyền App KH": UI chặn thế nào (disable nhóm còn lại hay báo lỗi khi Lưu)? | SRS Vai trò 3.1 | | Mở |
| Q-22 | Chung | "Quên mật khẩu", "Đổi mật khẩu", "Tài khoản của tôi" là chức năng mặc định nhưng Web đăng nhập bằng Google. Trên Web có không? | ma trận phần 2 | Phạm vi | Mở |
| Q-23 | TK nhân viên | Figma: Vai trò là multi-select → 1 NV có nhiều vai trò? Quyền cộng gộp? Ràng buộc "chỉ quyền NV hoặc App KH" áp dụng thế nào? | Figma ↔ SRS QLTK 1.2.4 ("chọn ít nhất 1") | Test phân quyền | Mở |
| Q-24 | UI | Figma Danh sách NV không có nút "Thêm tài khoản"; icon Xóa hiện mờ thay vì ẩn; popup dùng "Discard / Mở khoá" thay vì "Hủy / Mở khóa tài khoản"; search NV thiếu Email; badge "04" ↔ 5 vai trò; SĐT "+84" ở Chi tiết KH; tab "Camera" ở Chi tiết KH chưa có SRS | Figma ↔ SRS | Test giao diện | Mở |
| Q-25 | Tên vai trò | Ma trận và Figma vẫn dùng "Lễ tân", "Nhân viên IT"; SRS v1.2 đã đổi sang "CSKH", "IT vận hành" | ma trận, Figma ↔ SRS v1.2 | | Mở |

## Bổ sung 26/10/2026 - phát hiện khi viết testcase (docs/testcases)

> Các TC liên quan đã viết theo giả định ghi trong cột "Ghi chu" / sheet "Thông tin" của từng file testcase.

| ID | Nhóm | Nội dung | File TC liên quan | Trạng thái |
|---|---|---|---|---|
| Q-26 | Trang chủ | Camera trạng thái Bảo trì được tính vào card "Camera hoạt động", "Camera không hoạt động" hay không tính card nào? | 03 | Mở |
| Q-27 | Trang chủ | Số trên card có hiển thị dạng 2 chữ số như Figma ("02") không? | 03 | Mở |
| Q-28 | Trang chủ | Vai trò không có quyền Xem camera: ẩn cả khu vực Danh sách camera và các card camera, hay chỉ ẩn dữ liệu? | 03 | Mở |
| Q-29 | Phân quyền | Truy cập trực tiếp URL của chức năng không có quyền thì hiển thị màn hình / thông báo gì (403, chuyển về Trang chủ, toast)? | 03, 04-21 | Mở |
| Q-30 | Đăng nhập | Email Google thuộc tổ chức Momora nhưng trùng tài khoản vai trò Khách hàng thì đăng nhập Web báo gì? | 01 | Mở |
| Q-31 | Đăng nhập | Mất mạng / Google SSO không phản hồi khi đăng nhập, đăng xuất thì hiển thị thông báo gì? | 01, 02 | Mở |
| Q-32 | Trang chủ | Thành phần chỉ có trên Figma, SRS chưa mô tả: mũi tên → trên card Tài khoản mẹ (tooltip "Xem tất cả"), tooltip icon (i) "Tài khoản đang hoạt động", tooltip "Vị trí nôi", tooltip icon gán "Gắn tài khoản" (SRS dùng "Gán"), menu ⋮ (Xem chi tiết / Đổi cam / Gỡ cam) | 03 | Mở |
| Q-33 | Trang chủ | Figma cột Tài khoản người thân hiển thị 5 avatar + "+5", trong khi 1 TK chính tối đa 5 TK phụ | 03 | Mở |
| Q-34 | TK nhân viên | Super Admin có được tạo thủ công lại tài khoản với email đã bị xóa không? (SRS Đăng nhập chỉ cấm hệ thống tự tạo lại) | 05, 09 | Mở |
| Q-35 | Chung | Phạm vi duy nhất: email NV có so trùng với email TK khách hàng không? Email TK khách hàng có cần duy nhất không? SĐT TK phụ có so trùng với SĐT nhân viên không? SĐT / email của tài khoản đã xóa có được dùng lại không? | 05, 12, 16 | Mở |
| Q-36 | Ngoại lệ | Bản ghi bị người khác xóa / đổi trạng thái trong lúc đang thao tác (sửa, khóa, mở khóa, xóa TK NV; xóa TK KH vừa được mở khóa; lưu liên kết với TK vừa bị khóa; xóa vai trò đã bị xóa): thông báo gì? SRS chỉ có "Tài khoản không còn tồn tại." (sửa TK KH) và "Vai trò không còn tồn tại." (sửa vai trò) | 06-09, 13-16, 21 | Mở |
| Q-37 | Ngoại lệ | Hai người cùng sửa một bản ghi (TK NV, TK KH, vai trò): lần lưu sau ghi đè hay báo xung đột? Vượt giới hạn 5 TK phụ / 3 TK chính do thao tác đồng thời thì báo lỗi gì (SRS chỉ có câu dạng tooltip)? | 06, 13, 20 | Mở |
| Q-38 | TK nhân viên | Vai trò đang chọn trong drawer Thêm/Sửa nhân viên bị xóa trước khi Lưu thì báo gì? | 05, 06 | Mở |
| Q-39 | Khóa | Chọn hàng loạt nhưng chỉ chọn 1 tài khoản rồi Khóa: popup dùng câu 1 tài khoản (kèm email / họ tên) hay câu "[số lượng] tài khoản"? | 07, 14 | Mở |
| Q-40 | Thông báo | Chưa có nội dung toast thành công cho Thêm / Sửa TK nhân viên, Khóa / Mở khóa / Xóa TK nhân viên và TK khách hàng (TC đang giả định có toast) | 05-09, 14-16 | Mở |
| Q-41 | TK khách hàng | Cột Họ tên của TK phụ ghi là Hyperlink nhưng Chi tiết chỉ áp dụng TK chính: click tên TK phụ thì đi đâu? | 10 | Mở |
| Q-42 | TK khách hàng | Lọc Vai trò = Khách hàng (phụ) hoặc lọc Đã khóa có TK phụ khớp: TK phụ hiển thị độc lập hay dưới TK chính ở trạng thái mở rộng? | 10 | Mở |
| Q-43 | TK khách hàng | Badge số lượng cạnh tiêu đề (Figma) đếm gì (TK chính hay tổng TK)? Nhãn lọc "Khách hàng (phụ)" ↔ "Khách hàng phụ" ↔ "Khách hàng (người thân)" | 04, 10, 17 | Mở |
| Q-44 | TK khách hàng | Thêm TK phụ "hiển thị ở đầu danh sách": TK chính của nó được đẩy lên đầu? | 12 | Mở |
| Q-45 | TK khách hàng | Thêm mới TK phụ chọn 1 hay nhiều TK chính (bảng trường: "Chọn 1 giá trị"; luồng: "từng dòng tài khoản chính đã chọn")? TK chính đã đủ 5 TK phụ có còn trong gợi ý không? Từ phía TK chính, thêm TK phụ đã đủ 3 TK chính thì chặn thế nào? | 12, 13 | Mở |
| Q-46 | TK khách hàng | Toggle Trạng thái ở màn Chi tiết chỉ hiển thị hay thao tác được (mở popup Khóa / Mở khóa)? SRS có 2 nút Chỉnh sửa (header và khối Thông tin), Figma chỉ có 1 | 11 | Mở |
| Q-47 | TK khách hàng | Phụ đề drawer Chỉnh sửa TK KH có 3 phiên bản: "([SĐT])" (SRS 2.4.2), "([Tên đăng nhập]) – Mã gia đình" (SRS 2.4.4), "(ID: …)" (Figma) | 13 | Mở |
| Q-48 | TK khách hàng | TK phụ liên kết nhiều TK chính (thêm liên kết, không phải chuyển) mang Mã gia đình nào? Có xem camera của tất cả TK chính không? (R7 chỉ mô tả chuyển liên kết) | 13 | Mở |
| Q-49 | TK khách hàng | Có cho mở khóa riêng TK phụ khi TK chính đang bị khóa không? | 15 | Mở |
| Q-50 | Điều hướng | Sau khi xóa từ màn Chi tiết (TK KH, vai trò) thì chuyển về màn nào? Mở lại URL Chi tiết của bản ghi đã xóa hiển thị gì? | 11, 16, 18, 21 | Mở |
| Q-51 | Câu chữ | Popup khóa 1 TK chính trong SRS thiếu khoảng trắng: "…vào hệ thống.Tài khoản liên kết…" | 11, 14 | Mở |
| Q-52 | Vai trò | Icon Sửa ở danh sách vai trò mở màn Chi tiết (SRS 1.2) hay vào thẳng chế độ Chỉnh sửa (SRS 4.2)? | 17, 20 | Mở |
| Q-53 | Vai trò | Có được tạo vai trò mới chỉ gồm quyền App Khách hàng không (mục 3.1 nói "vai trò nhân viên")? Nếu có, vai trò đó có xuất hiện trong dropdown vai trò của nhân viên không? | 19 | Mở |
| Q-54 | Vai trò | Màn Thêm vai trò có popup "Dữ liệu chưa được lưu…" khi rời màn như Chỉnh sửa không? | 19 | Mở |
| Q-55 | Vai trò | TK đã xóa / TK tự tạo chưa có vai trò có tính vào [N] khi chặn xóa vai trò không? (TC giả định: TK Đã khóa tính, TK đã xóa không tính) | 21 | Mở |
| Q-56 | Phân quyền | Người dùng đang đứng trên màn hình vừa bị mất quyền (vai trò bị sửa) thì hệ thống xử lý thế nào khi tải lại / thao tác tiếp? | 20 | Mở |
| Q-57 | Vai trò | Quyền #13 (sửa mô tả) và #14 (phân quyền) tách nhau trên UI thế nào (chỉ có #13 thì checkbox quyền bị khóa?) | 20 | Mở |
| Q-58 | Vai trò | Tooltip avatar khi vai trò có >10 tài khoản có thêm "và N người khác" không? Vai trò không có mô tả hiển thị trống hay "-"? | 17 | Mở |

## Bổ sung 26/10/2026 - phát hiện khi review testcase Epic 1, Epic 2 (nguồn: `review_testcases_ai_team.md`)

| ID | Nhóm | Nội dung | File TC liên quan | Trạng thái |
|---|---|---|---|---|
| Q-59 | Đăng nhập | Quy tắc 7 ngày gắn tài khoản Google với tài khoản tạo trước: có áp dụng cho tài khoản Super Admin thêm trên Web không? Quá 7 ngày đăng nhập thì xử lý thế nào (Epic: báo lỗi xung đột email)? **Cần trả lời sớm** | epic_1 (Story 1.3) | Mở |
| Q-60 | Đăng nhập | Câu lỗi chung "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." và việc hủy đăng nhập không báo gì chưa có trong SRS | epic_1 | Mở |
| Q-61 | Đăng nhập / Sidebar | Cập nhật SRS: quay về URL đang mở dở sau đăng nhập (`returnTo`), phiên hết hạn tuyệt đối 24 giờ, thời hạn nghỉ cấu hình, Sidebar nhớ trạng thái thu gọn | epic_1 | Mở |
| Q-62 | Trang chủ | Thứ tự bảng camera: Không hoạt động trước, rồi tên A→Z; có thay quy tắc "Thời gian tạo giảm dần" của SRS chung? | epic_2 | Mở |
| Q-63 | Trang chủ | Màu card "Camera không hoạt động": SRS ghi đỏ, Figma 398:10672 là da cam/đào | epic_2 | Mở |
| Q-64 | Trang chủ | Hiển thị phân trang: nút số trang (Figma) hay "trang hiện tại / tổng số trang" (Epic)? | epic_2 | Mở |
| Q-65 | Camera | Màn Thêm camera `_staff/cameras/new` đã có để test chưa? (Epic dùng làm tiền đề nhưng chưa có SRS Camera) | epic_2 | Mở |
| Q-66 | Môi trường | Có nhà cung cấp đăng nhập Google giả lập ở môi trường kiểm thử không (cần cho các TC giả mạo tài khoản Google, email chưa xác minh)? | epic_1 | Mở |
| Q-67 | Trang chủ | Trạng thái rỗng bảng camera Trang chủ: chữ và hình minh họa. Epic dẫn nhầm Figma 401:28970 (đó là màn Quản lý camera khi tìm không ra: "Không tìm thấy camera nào") | epic_2 | Mở |
