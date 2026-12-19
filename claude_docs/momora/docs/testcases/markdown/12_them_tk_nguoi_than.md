# KH_THEM - Thêm tài khoản người thân (TK phụ)

> Module: **Quản lý tài khoản khách hàng** · Tổng: **126** testcase · File Excel: `../12_them_tk_nguoi_than.xlsx` · Sinh từ `_source/12_them_tk_nguoi_than.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.3; pdr/srs_tai_khoan_khach_hang.md mục 0 (R1-R12), mục 3; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md quyền #7; Figma section 413-51020, frame 413-51205 (drawer TK người thân)

**Tóm tắt:** Người dùng có quyền Thêm tạo TK App cho người thân (vai trò Khách hàng (người thân)), liên kết với 1 TK chính Hoạt động (tối đa 5 TK phụ/TK chính); TK mới ở trạng thái Hoạt động, nhận Mã gia đình và kế thừa camera, khung giờ, thời hạn đang gán cho TK chính.

**Giả định:**

1. Bộ dữ liệu test (giả, không dùng dữ liệu khách thật): KH-A = TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'; KH-B = TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ; KH-C = TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa); KH-D = TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ; KH-E = TK chính 'Vũ Thị Đủ Phụ' (SĐT 0901000005, Mã gia đình FAM-TEST-05, Hoạt động) đã có 5 TK phụ. Mỗi TC nhắc lại dữ liệu cần dùng ở cột Tiền điều kiện.
2. Domain email tổ chức Momora giả định là momora.vn (theo dữ liệu mẫu trên Figma).
3. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
4. Trường Mối quan hệ (Bố, Bà ngoại, Ông ngoại, Bà nội, Ông nội) là bắt buộc, chọn trên dòng TK chính đã chọn (Q-19).
5. Họ và tên chứa số/ký tự đặc biệt/emoji bị chặn bằng lỗi inline (SRS chưa có câu lỗi - Q-19).
6. SĐT của TK đã xóa được phép dùng lại; SĐT chỉ kiểm tra trùng với tài khoản khách hàng, không với tài khoản nhân viên.
7. Email không kiểm tra trùng; email thiếu đuôi tên miền (vd nguoithan@gmail) là không hợp lệ.
8. Drawer Thêm chưa có frame riêng trên Figma; bố cục giả định giống drawer Chỉnh sửa TK người thân (413-51205).
9. Việc kiểm tra kế thừa camera/khung giờ/thời hạn thực hiện qua màn Gán camera, API hoặc App (chưa có SRS).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-14; Q-15; Q-18; Q-19

**Thống kê:** Cao 34 · Trung bình 66 · Thấp 26

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_THEM_001 | Điều hướng | Kiểm tra mở drawer Thêm tài khoản người thân | Cao |
| TC_KH_THEM_002 | Điều hướng | Kiểm tra đóng drawer bằng nút Hủy khi chưa nhập dữ liệu | Trung bình |
| TC_KH_THEM_003 | Điều hướng | Kiểm tra đóng drawer bằng icon X | Trung bình |
| TC_KH_THEM_004 | Điều hướng | Kiểm tra click Hủy sau khi đã nhập dữ liệu không tạo tài khoản | Cao |
| TC_KH_THEM_005 | Điều hướng | Kiểm tra click icon X sau khi đã nhập dữ liệu không tạo tài khoản | Trung bình |
| TC_KH_THEM_006 | Điều hướng | Kiểm tra mở lại drawer sau khi Hủy không còn giữ dữ liệu cũ | Trung bình |
| TC_KH_THEM_007 | Giao diện | Kiểm tra tiêu đề drawer | Thấp |
| TC_KH_THEM_008 | Giao diện | Kiểm tra giá trị mặc định của trường Vai trò hệ thống | Trung bình |
| TC_KH_THEM_009 | Giao diện | Kiểm tra trường Vai trò hệ thống không cho chỉnh sửa | Trung bình |
| TC_KH_THEM_010 | Giao diện | Kiểm tra nhãn trường Vai trò hệ thống có dấu * bắt buộc | Thấp |
| TC_KH_THEM_011 | Giao diện | Kiểm tra nhãn trường Họ và tên có dấu * bắt buộc | Thấp |
| TC_KH_THEM_012 | Giao diện | Kiểm tra placeholder trường Họ và tên | Thấp |
| TC_KH_THEM_013 | Giao diện | Kiểm tra nhãn trường Số điện thoại có dấu * bắt buộc | Thấp |
| TC_KH_THEM_014 | Giao diện | Kiểm tra placeholder trường Số điện thoại | Thấp |
| TC_KH_THEM_015 | Giao diện | Kiểm tra nhãn trường Email không có dấu * bắt buộc | Thấp |
| TC_KH_THEM_016 | Giao diện | Kiểm tra placeholder trường Email | Thấp |
| TC_KH_THEM_017 | Giao diện | Kiểm tra nhãn trường Liên kết với tài khoản chính có dấu * bắt buộc | Thấp |
| TC_KH_THEM_018 | Giao diện | Kiểm tra placeholder trường Liên kết với tài khoản chính | Thấp |
| TC_KH_THEM_019 | Giao diện | Kiểm tra hiển thị nút Hủy và nút Lưu | Thấp |
| TC_KH_THEM_020 | Giao diện | Kiểm tra trạng thái nút Lưu khi vừa mở drawer | Trung bình |
| TC_KH_THEM_021 | Giao diện | Kiểm tra nút Lưu enable khi nhập 1 trường | Trung bình |
| TC_KH_THEM_022 | Giao diện | Kiểm tra lỗi inline hiển thị chữ đỏ ngay dưới trường | Trung bình |
| TC_KH_THEM_023 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra để trống Họ và tên | Trung bình |
| TC_KH_THEM_024 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chỉ gồm khoảng trắng | Trung bình |
| TC_KH_THEM_025 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 1 ký tự (biên dưới) | Thấp |
| TC_KH_THEM_026 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 99 ký tự (max-1) | Trung bình |
| TC_KH_THEM_027 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 100 ký tự (biên max) | Trung bình |
| TC_KH_THEM_028 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 101 ký tự (vượt max) | Trung bình |
| TC_KH_THEM_029 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên 100 ký tự kèm khoảng trắng đầu và cuối | Thấp |
| TC_KH_THEM_030 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên tiếng Việt có dấu hợp lệ | Cao |
| TC_KH_THEM_031 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chứa chữ số | Trung bình |
| TC_KH_THEM_032 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chứa ký tự đặc biệt | Trung bình |
| TC_KH_THEM_033 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên chứa emoji | Thấp |
| TC_KH_THEM_034 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu | Trung bình |
| TC_KH_THEM_035 | Kiểm tra dữ liệu - Họ và tên | Kiểm tra lỗi Họ và tên tự xóa khi người dùng sửa giá trị | Trung bình |
| TC_KH_THEM_036 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra để trống Số điện thoại | Trung bình |
| TC_KH_THEM_037 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại 9 chữ số (thiếu 1) | Trung bình |
| TC_KH_THEM_038 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại 10 chữ số bắt đầu bằng 0 (hợp lệ) | Cao |
| TC_KH_THEM_039 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại 11 chữ số (thừa 1) | Trung bình |
| TC_KH_THEM_040 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại 10 chữ số không bắt đầu bằng 0 | Trung bình |
| TC_KH_THEM_041 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại chứa chữ cái | Trung bình |
| TC_KH_THEM_042 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại chứa ký tự đặc biệt | Trung bình |
| TC_KH_THEM_043 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại dạng đầu số quốc tế +84 | Thấp |
| TC_KH_THEM_044 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại có khoảng trắng ở giữa được tự loại bỏ | Trung bình |
| TC_KH_THEM_045 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại có khoảng trắng đầu và cuối | Thấp |
| TC_KH_THEM_046 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với SĐT của một TK chính | Cao |
| TC_KH_THEM_047 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với SĐT của một TK phụ khác | Cao |
| TC_KH_THEM_048 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với SĐT của TK đang Đã khóa | Trung bình |
| TC_KH_THEM_049 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra phát hiện trùng SĐT khi nhập kèm khoảng trắng | Trung bình |
| TC_KH_THEM_050 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với SĐT của TK đã bị xóa | Trung bình |
| TC_KH_THEM_051 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra Số điện thoại trùng với SĐT của một tài khoản nhân viên | Thấp |
| TC_KH_THEM_052 | Kiểm tra dữ liệu - Số điện thoại | Kiểm tra lỗi Số điện thoại tự xóa khi người dùng sửa giá trị | Thấp |
| TC_KH_THEM_053 | Kiểm tra dữ liệu - Email | Kiểm tra để trống Email (trường không bắt buộc) | Trung bình |
| TC_KH_THEM_054 | Kiểm tra dữ liệu - Email | Kiểm tra Email đúng định dạng | Trung bình |
| TC_KH_THEM_055 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: thiếu ký tự @ | Trung bình |
| TC_KH_THEM_056 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: thiếu tên miền | Trung bình |
| TC_KH_THEM_057 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: thiếu phần tên trước @ | Trung bình |
| TC_KH_THEM_058 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: có khoảng trắng ở giữa | Trung bình |
| TC_KH_THEM_059 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: có 2 ký tự @ | Trung bình |
| TC_KH_THEM_060 | Kiểm tra dữ liệu - Email | Kiểm tra Email sai định dạng: thiếu phần đuôi tên miền | Trung bình |
| TC_KH_THEM_061 | Kiểm tra dữ liệu - Email | Kiểm tra Email trùng với email của tài khoản khác | Thấp |
| TC_KH_THEM_062 | Kiểm tra dữ liệu - Email | Kiểm tra Email có khoảng trắng đầu và cuối được loại bỏ | Thấp |
| TC_KH_THEM_063 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra nhập 1 ký tự chưa hiển thị gợi ý (dưới ngưỡng) | Trung bình |
| TC_KH_THEM_064 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra nhập 2 ký tự hiển thị gợi ý (đúng ngưỡng) | Trung bình |
| TC_KH_THEM_065 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra gợi ý theo Họ và tên TK chính | Cao |
| TC_KH_THEM_066 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra gợi ý theo SĐT TK chính | Cao |
| TC_KH_THEM_067 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra gợi ý theo Mã gia đình | Cao |
| TC_KH_THEM_068 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra gợi ý không phân biệt dấu và hoa thường | Trung bình |
| TC_KH_THEM_069 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra mỗi dòng gợi ý gồm Họ và tên và SĐT | Thấp |
| TC_KH_THEM_070 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra danh sách gợi ý tối đa 10 kết quả | Trung bình |
| TC_KH_THEM_071 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra TK chính Đã khóa không xuất hiện trong gợi ý | Cao |
| TC_KH_THEM_072 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra TK phụ không xuất hiện trong gợi ý | Cao |
| TC_KH_THEM_073 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra TK chính đã xóa không xuất hiện trong gợi ý | Trung bình |
| TC_KH_THEM_074 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra từ khóa không khớp TK chính nào | Thấp |
| TC_KH_THEM_075 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra chọn 1 TK chính từ gợi ý | Cao |
| TC_KH_THEM_076 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra chỉ chọn được 1 TK chính khi thêm mới | Trung bình |
| TC_KH_THEM_077 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra không chọn TK chính khi Lưu | Trung bình |
| TC_KH_THEM_078 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra chỉ nhập từ khóa nhưng không chọn gợi ý khi Lưu | Trung bình |
| TC_KH_THEM_079 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra liên kết với TK chính đã đủ 5 TK phụ (vượt biên) | Cao |
| TC_KH_THEM_080 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra liên kết với TK chính đang có 4 TK phụ (biên max-1) | Cao |
| TC_KH_THEM_081 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra liên kết với TK chính chưa có TK phụ nào (biên dưới) | Cao |
| TC_KH_THEM_082 | Kiểm tra dữ liệu - Liên kết với tài khoản chính | Kiểm tra gỡ TK chính đã chọn khỏi bảng liên kết | Thấp |
| TC_KH_THEM_083 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra danh sách giá trị của dropdown Mối quan hệ | Trung bình |
| TC_KH_THEM_084 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra lưu Mối quan hệ "Bố" | Cao |
| TC_KH_THEM_085 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra lưu Mối quan hệ "Bà ngoại" | Trung bình |
| TC_KH_THEM_086 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra lưu Mối quan hệ "Ông ngoại" | Trung bình |
| TC_KH_THEM_087 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra lưu Mối quan hệ "Bà nội" | Trung bình |
| TC_KH_THEM_088 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra lưu Mối quan hệ "Ông nội" | Trung bình |
| TC_KH_THEM_089 | Kiểm tra dữ liệu - Mối quan hệ | Kiểm tra không chọn Mối quan hệ khi Lưu | Trung bình |
| TC_KH_THEM_090 | Chức năng | Kiểm tra thêm tài khoản người thân thành công với đầy đủ thông tin | Cao |
| TC_KH_THEM_091 | Chức năng | Kiểm tra vị trí và thời gian tự đóng của toast thành công | Thấp |
| TC_KH_THEM_092 | Chức năng | Kiểm tra trạng thái mặc định của TK phụ vừa tạo | Cao |
| TC_KH_THEM_093 | Chức năng | Kiểm tra vai trò của TK phụ vừa tạo | Trung bình |
| TC_KH_THEM_094 | Chức năng | Kiểm tra TK phụ vừa tạo được gắn Mã gia đình của TK chính | Cao |
| TC_KH_THEM_095 | Chức năng | Kiểm tra vị trí hiển thị tài khoản mới trong danh sách | Trung bình |
| TC_KH_THEM_096 | Chức năng | Kiểm tra dữ liệu TK phụ được lưu đúng như đã nhập | Cao |
| TC_KH_THEM_097 | Chức năng | Kiểm tra ghi nhận Người tạo và Thời gian tạo | Trung bình |
| TC_KH_THEM_098 | Chức năng | Kiểm tra drawer không đóng và giữ dữ liệu khi có lỗi | Trung bình |
| TC_KH_THEM_099 | Chức năng | Kiểm tra hiển thị đồng thời nhiều lỗi khi nhiều trường không hợp lệ | Trung bình |
| TC_KH_THEM_100 | Luồng nghiệp vụ | Kiểm tra TK phụ mới kế thừa camera đang gán cho TK chính | Cao |
| TC_KH_THEM_101 | Luồng nghiệp vụ | Kiểm tra TK phụ mới kế thừa khung giờ xem của TK chính | Cao |
| TC_KH_THEM_102 | Luồng nghiệp vụ | Kiểm tra TK phụ mới kế thừa thời hạn hiệu lực của TK chính | Cao |
| TC_KH_THEM_103 | Luồng nghiệp vụ | Kiểm tra TK phụ kế thừa toàn bộ camera khi TK chính được gán nhiều camera | Cao |
| TC_KH_THEM_104 | Luồng nghiệp vụ | Kiểm tra thêm TK phụ khi TK chính chưa được gán camera | Trung bình |
| TC_KH_THEM_105 | Luồng nghiệp vụ | Kiểm tra TK phụ mới hiển thị trong khối Tài khoản liên kết ở Chi tiết TK chính | Trung bình |
| TC_KH_THEM_106 | Luồng nghiệp vụ | Kiểm tra TK phụ mới đăng nhập được App Momora và xem được camera | Cao |
| TC_KH_THEM_107 | Luồng nghiệp vụ | Kiểm tra card Tài khoản khách hàng ở Trang chủ không tăng khi thêm TK phụ | Trung bình |
| TC_KH_THEM_108 | Luồng nghiệp vụ | Kiểm tra đồng bộ MySpa không ghi đè hoặc xóa TK phụ tạo trên Web | Trung bình |
| TC_KH_THEM_109 | Ngoại lệ | Kiểm tra double click nút Lưu chỉ tạo 1 tài khoản | Trung bình |
| TC_KH_THEM_110 | Ngoại lệ | Kiểm tra thông báo khi máy chủ lỗi lúc Lưu | Trung bình |
| TC_KH_THEM_111 | Ngoại lệ | Kiểm tra thông báo khi mất mạng lúc Lưu | Trung bình |
| TC_KH_THEM_112 | Ngoại lệ | Kiểm tra Lưu khi TK chính đã chọn bị người khác khóa trước đó | Trung bình |
| TC_KH_THEM_113 | Ngoại lệ | Kiểm tra 2 người cùng thêm TK phụ vào TK chính đang có 4 TK phụ | Trung bình |
| TC_KH_THEM_114 | Ngoại lệ | Kiểm tra 2 người cùng thêm TK phụ với cùng một SĐT | Trung bình |
| TC_KH_THEM_115 | Ngoại lệ | Kiểm tra nhấn F5 khi đang nhập dữ liệu trên drawer | Thấp |
| TC_KH_THEM_116 | Ngoại lệ | Kiểm tra nhấn Back trình duyệt khi drawer đang mở | Thấp |
| TC_KH_THEM_117 | Phân quyền | Kiểm tra vai trò có quyền Thêm tạo được TK người thân | Cao |
| TC_KH_THEM_118 | Phân quyền | Kiểm tra nút Thêm tài khoản người thân bị ẩn khi không có quyền Thêm | Cao |
| TC_KH_THEM_119 | Phân quyền | Kiểm tra chặn gọi trực tiếp API thêm TK người thân khi không có quyền Thêm | Cao |
| TC_KH_THEM_120 | Phân quyền | Kiểm tra vai trò CSKH mặc định thêm được TK người thân | Cao |
| TC_KH_THEM_121 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định với chức năng Thêm TK người thân | Cao |
| TC_KH_THEM_122 | Phân quyền | Kiểm tra thu hồi quyền Thêm trong khi người dùng đang mở drawer | Trung bình |
| TC_KH_THEM_123 | Bảo mật | Kiểm tra nhập mã script vào trường Họ và tên | Cao |
| TC_KH_THEM_124 | Bảo mật | Kiểm tra nhập mã script vào trường Email | Cao |
| TC_KH_THEM_125 | Bảo mật | Kiểm tra nhập mã script vào ô tìm kiếm Liên kết với tài khoản chính | Cao |
| TC_KH_THEM_126 | Bảo mật | Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm Liên kết với tài khoản chính | Cao |

## Chi tiết

### TC_KH_THEM_001 - Kiểm tra mở drawer Thêm tài khoản người thân

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Thêm tài khoản người thân" bên phải màn hình
  2. Màn Danh sách khách hàng phía sau bị làm mờ

### TC_KH_THEM_002 - Kiểm tra đóng drawer bằng nút Hủy khi chưa nhập dữ liệu

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Drawer đóng lại
  2. Quay về màn Danh sách khách hàng

### TC_KH_THEM_003 - Kiểm tra đóng drawer bằng icon X

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click icon X ở góc drawer
- **Kết quả mong muốn:**
  1. Drawer đóng lại
  2. Quay về màn Danh sách khách hàng

### TC_KH_THEM_004 - Kiểm tra click Hủy sau khi đã nhập dữ liệu không tạo tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Hủy"
- **Kết quả mong muốn:**
  1. Drawer đóng lại
  2. Không có TK "Nguyễn Văn Người Thân" trong danh sách
  3. Mở rộng "Phạm Thị Không Phụ" vẫn không có TK phụ nào

### TC_KH_THEM_005 - Kiểm tra click icon X sau khi đã nhập dữ liệu không tạo tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click icon X
- **Kết quả mong muốn:**
  1. Drawer đóng lại
  2. Không có TK "Nguyễn Văn Người Thân" trong danh sách

### TC_KH_THEM_006 - Kiểm tra mở lại drawer sau khi Hủy không còn giữ dữ liệu cũ

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000001"
  6. Click nút "Hủy"
  7. Click lại nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Các trường Họ và tên, Số điện thoại, Email, Liên kết trống
  2. Vai trò hệ thống vẫn là "Khách hàng (người thân)"
- **Ghi chú:** Giả định drawer reset dữ liệu khi mở lại

### TC_KH_THEM_007 - Kiểm tra tiêu đề drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Tiêu đề drawer hiển thị "Thêm tài khoản người thân"

### TC_KH_THEM_008 - Kiểm tra giá trị mặc định của trường Vai trò hệ thống

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #2; SRS QLTK 2.3.2 bước 1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Trường Vai trò hệ thống hiển thị sẵn "Khách hàng (người thân)"

### TC_KH_THEM_009 - Kiểm tra trường Vai trò hệ thống không cho chỉnh sửa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Click vào trường Vai trò hệ thống
- **Kết quả mong muốn:**
  1. Trường ở trạng thái disable (nền xám)
  2. Không mở danh sách lựa chọn, giá trị giữ "Khách hàng (người thân)"

### TC_KH_THEM_010 - Kiểm tra nhãn trường Vai trò hệ thống có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nhãn "Vai trò hệ thống" có dấu * màu đỏ

### TC_KH_THEM_011 - Kiểm tra nhãn trường Họ và tên có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nhãn "Họ và tên" có dấu * màu đỏ

### TC_KH_THEM_012 - Kiểm tra placeholder trường Họ và tên

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Trường Họ và tên hiển thị placeholder "Nhập họ và tên người thân"

### TC_KH_THEM_013 - Kiểm tra nhãn trường Số điện thoại có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nhãn "Số điện thoại" có dấu * màu đỏ

### TC_KH_THEM_014 - Kiểm tra placeholder trường Số điện thoại

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Trường Số điện thoại hiển thị placeholder "XXXX XXX XXX"

### TC_KH_THEM_015 - Kiểm tra nhãn trường Email không có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nhãn "Email" không có dấu *

### TC_KH_THEM_016 - Kiểm tra placeholder trường Email

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Trường Email hiển thị placeholder "Nhập email"

### TC_KH_THEM_017 - Kiểm tra nhãn trường Liên kết với tài khoản chính có dấu * bắt buộc

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nhãn trường Liên kết với tài khoản chính có dấu * màu đỏ

### TC_KH_THEM_018 - Kiểm tra placeholder trường Liên kết với tài khoản chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Trường hiển thị placeholder "Tìm tên khách hàng, SĐT hoặc mã gia đình"

### TC_KH_THEM_019 - Kiểm tra hiển thị nút Hủy và nút Lưu

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #7, #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Cuối drawer hiển thị nút "Hủy" và nút "Lưu"

### TC_KH_THEM_020 - Kiểm tra trạng thái nút Lưu khi vừa mở drawer

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #8 (Enable khi có ít nhất 1 thay đổi)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Nút "Lưu" ở trạng thái disable

### TC_KH_THEM_021 - Kiểm tra nút Lưu enable khi nhập 1 trường

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn"
- **Kết quả mong muốn:**
  1. Nút "Lưu" chuyển sang trạng thái enable
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_022 - Kiểm tra lỗi inline hiển thị chữ đỏ ngay dưới trường

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Để trống Họ và tên
  5. Nhập Số điện thoại "0903000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Thông báo "Họ và tên không được để trống." hiển thị chữ đỏ ngay dưới trường Họ và tên
  2. Drawer không đóng
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_023 - Kiểm tra để trống Họ và tên

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Để trống Họ và tên
  5. Nhập Số điện thoại "0903000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Họ và tên không được để trống." dưới trường Họ và tên
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_024 - Kiểm tra Họ và tên chỉ gồm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3; srs_chung - trim
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên gồm 5 khoảng trắng
  5. Nhập Số điện thoại "0903000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Họ và tên không được để trống."
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_025 - Kiểm tra Họ và tên 1 ký tự (biên dưới)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "A"
  5. Nhập Số điện thoại "0903000100"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công, toast "Thêm tài khoản thành công."
  2. Họ và tên lưu là "A"

### TC_KH_THEM_026 - Kiểm tra Họ và tên 99 ký tự (max-1)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3 (Max 100)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên là chuỗi chữ cái có dấu và khoảng trắng dài 99 ký tự
  5. Nhập Số điện thoại "0903000002"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Họ và tên lưu đủ 99 ký tự

### TC_KH_THEM_027 - Kiểm tra Họ và tên 100 ký tự (biên max)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên là chuỗi chữ cái có dấu và khoảng trắng dài 100 ký tự
  5. Nhập Số điện thoại "0903000003"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Họ và tên lưu đủ 100 ký tự

### TC_KH_THEM_028 - Kiểm tra Họ và tên 101 ký tự (vượt max)

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên là chuỗi chữ cái dài 101 ký tự
  5. Nhập Số điện thoại "0903000004"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Họ và tên không được vượt quá 100 ký tự." dưới trường Họ và tên
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_029 - Kiểm tra Họ và tên 100 ký tự kèm khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - trim; SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên gồm 1 khoảng trắng + chuỗi 100 ký tự chữ cái + 1 khoảng trắng (102 ký tự)
  5. Nhập Số điện thoại "0903000005"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công (hệ thống loại bỏ khoảng trắng đầu/cuối trước khi kiểm tra)
  2. Họ và tên lưu 100 ký tự, không có khoảng trắng đầu/cuối

### TC_KH_THEM_030 - Kiểm tra Họ và tên tiếng Việt có dấu hợp lệ

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Thị Ánh Tuyết Ưng"
  5. Nhập Số điện thoại "0903000006"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Họ và tên hiển thị đúng "Nguyễn Thị Ánh Tuyết Ưng"

### TC_KH_THEM_031 - Kiểm tra Họ và tên chứa chữ số

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3 (chỉ chữ cái và khoảng trắng)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn 2"
  5. Nhập Số điện thoại "0903000007"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-19: SRS chưa có câu lỗi cho ký tự không hợp lệ

### TC_KH_THEM_032 - Kiểm tra Họ và tên chứa ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn @#$"
  5. Nhập Số điện thoại "0903000008"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-19

### TC_KH_THEM_033 - Kiểm tra Họ và tên chứa emoji

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn 😀"
  5. Nhập Số điện thoại "0903000009"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới trường Họ và tên
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-19

### TC_KH_THEM_034 - Kiểm tra Họ và tên có khoảng trắng đầu và cuối được loại bỏ khi lưu

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - trim
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "   Nguyễn Văn Trim   "
  5. Nhập Số điện thoại "0903000010"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Họ và tên hiển thị trong danh sách là "Nguyễn Văn Trim"

### TC_KH_THEM_035 - Kiểm tra lỗi Họ và tên tự xóa khi người dùng sửa giá trị

- **Nhóm:** Kiểm tra dữ liệu - Họ và tên · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Để trống Họ và tên
  5. Nhập Số điện thoại "0903000011"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Nhập Họ và tên "Nguyễn Văn Sửa"
- **Kết quả mong muốn:**
  1. Thông báo "Họ và tên không được để trống." biến mất ngay khi nhập
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_036 - Kiểm tra để trống Số điện thoại

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Để trống Số điện thoại
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không được để trống." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_037 - Kiểm tra Số điện thoại 9 chữ số (thiếu 1)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "090300001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_038 - Kiểm tra Số điện thoại 10 chữ số bắt đầu bằng 0 (hợp lệ)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000012"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. SĐT hiển thị "0903000012"

### TC_KH_THEM_039 - Kiểm tra Số điện thoại 11 chữ số (thừa 1)

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "09030000123"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_040 - Kiểm tra Số điện thoại 10 chữ số không bắt đầu bằng 0

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "9030000123"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_041 - Kiểm tra Số điện thoại chứa chữ cái

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "09030a0012"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_042 - Kiểm tra Số điện thoại chứa ký tự đặc biệt

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903-000-012"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_043 - Kiểm tra Số điện thoại dạng đầu số quốc tế +84

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "+84903000012"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." dưới trường Số điện thoại
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_044 - Kiểm tra Số điện thoại có khoảng trắng ở giữa được tự loại bỏ

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Định dạng SĐT
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903 000 013"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. SĐT lưu và hiển thị là "0903000013" (không có khoảng trắng)

### TC_KH_THEM_045 - Kiểm tra Số điện thoại có khoảng trắng đầu và cuối

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Định dạng SĐT
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "  0903000014  "
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. SĐT lưu là "0903000014"

### TC_KH_THEM_046 - Kiểm tra Số điện thoại trùng với SĐT của một TK chính

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0901000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác." dưới trường Số điện thoại
  2. Không tạo tài khoản

### TC_KH_THEM_047 - Kiểm tra Số điện thoại trùng với SĐT của một TK phụ khác

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK phụ "Nguyễn Văn Bố Test" (0902000001, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0902000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác."
  2. Không tạo tài khoản

### TC_KH_THEM_048 - Kiểm tra Số điện thoại trùng với SĐT của TK đang Đã khóa

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK phụ "Lê Thị Bà Test" (0902000002, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0902000002"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác."
  2. Không tạo tài khoản

### TC_KH_THEM_049 - Kiểm tra phát hiện trùng SĐT khi nhập kèm khoảng trắng

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Định dạng SĐT; SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0901 000 001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác." (so sánh sau khi loại bỏ khoảng trắng)
  2. Không tạo tài khoản

### TC_KH_THEM_050 - Kiểm tra Số điện thoại trùng với SĐT của TK đã bị xóa

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. TK phụ "Trịnh Văn Đã Xóa" (0903000099) đã bị xóa khỏi hệ thống
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000099"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công (TK đã xóa không còn tồn tại trên hệ thống)
- **Ghi chú:** Giả định SĐT của TK đã xóa được dùng lại - cần BA xác nhận

### TC_KH_THEM_051 - Kiểm tra Số điện thoại trùng với SĐT của một tài khoản nhân viên

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK nhân viên có SĐT 0904000001
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0904000001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công (chỉ kiểm tra trùng với tài khoản khách khác)
- **Ghi chú:** Giả định theo câu chữ SRS "tài khoản khách khác" - cần BA xác nhận

### TC_KH_THEM_052 - Kiểm tra lỗi Số điện thoại tự xóa khi người dùng sửa giá trị

- **Nhóm:** Kiểm tra dữ liệu - Số điện thoại · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "090300001"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Sửa Số điện thoại thành "0903000015"
- **Kết quả mong muốn:**
  1. Thông báo lỗi dưới trường Số điện thoại biến mất
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_053 - Kiểm tra để trống Email (trường không bắt buộc)

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000016"
  6. Để trống Email
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công, toast "Thêm tài khoản thành công."

### TC_KH_THEM_054 - Kiểm tra Email đúng định dạng

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000017"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Email lưu là "nguoithan.test@gmail.com"

### TC_KH_THEM_055 - Kiểm tra Email sai định dạng: thiếu ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "nguoithan.gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_056 - Kiểm tra Email sai định dạng: thiếu tên miền

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "nguoithan@"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_057 - Kiểm tra Email sai định dạng: thiếu phần tên trước @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_058 - Kiểm tra Email sai định dạng: có khoảng trắng ở giữa

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "nguoi than@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_059 - Kiểm tra Email sai định dạng: có 2 ký tự @

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "nguoithan@@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_060 - Kiểm tra Email sai định dạng: thiếu phần đuôi tên miền

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000018"
  6. Nhập Email "nguoithan@gmail"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ." dưới trường Email
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu; giả định email không có đuôi tên miền là không hợp lệ

### TC_KH_THEM_061 - Kiểm tra Email trùng với email của tài khoản khác

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.4 #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK khác có email "trung.email@gmail.com"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000019"
  6. Nhập Email "trung.email@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công (SRS không yêu cầu email duy nhất)
- **Ghi chú:** Giả định không kiểm tra trùng email - cần BA xác nhận

### TC_KH_THEM_062 - Kiểm tra Email có khoảng trắng đầu và cuối được loại bỏ

- **Nhóm:** Kiểm tra dữ liệu - Email · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - trim
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000020"
  6. Nhập Email "  trim.email@gmail.com  "
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Email lưu là "trim.email@gmail.com"

### TC_KH_THEM_063 - Kiểm tra nhập 1 ký tự chưa hiển thị gợi ý (dưới ngưỡng)

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6 (gợi ý sau tối thiểu 2 ký tự)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "P" vào trường Liên kết với tài khoản chính
- **Kết quả mong muốn:**
  1. Không hiển thị danh sách gợi ý

### TC_KH_THEM_064 - Kiểm tra nhập 2 ký tự hiển thị gợi ý (đúng ngưỡng)

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Ph" vào trường Liên kết với tài khoản chính
- **Kết quả mong muốn:**
  1. Hiển thị danh sách gợi ý TK chính có Họ tên/SĐT/Mã gia đình chứa "Ph", gồm "Phạm Thị Không Phụ"

### TC_KH_THEM_065 - Kiểm tra gợi ý theo Họ và tên TK chính

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Không Phụ" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Gợi ý hiển thị "Phạm Thị Không Phụ"

### TC_KH_THEM_066 - Kiểm tra gợi ý theo SĐT TK chính

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "0901000002" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Gợi ý hiển thị "Phạm Thị Không Phụ"

### TC_KH_THEM_067 - Kiểm tra gợi ý theo Mã gia đình

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "FAM-TEST-02" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Gợi ý hiển thị "Phạm Thị Không Phụ"

### TC_KH_THEM_068 - Kiểm tra gợi ý không phân biệt dấu và hoa thường

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "PHAM THI KHONG" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Gợi ý hiển thị "Phạm Thị Không Phụ"

### TC_KH_THEM_069 - Kiểm tra mỗi dòng gợi ý gồm Họ và tên và SĐT

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Phạm Thị" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Dòng gợi ý hiển thị Họ và tên "Phạm Thị Không Phụ" và SĐT "0901000002"

### TC_KH_THEM_070 - Kiểm tra danh sách gợi ý tối đa 10 kết quả

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Có 12 TK chính Hoạt động có Họ và tên chứa "Gợi Ý"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Gợi Ý" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Danh sách gợi ý hiển thị đúng 10 kết quả

### TC_KH_THEM_071 - Kiểm tra TK chính Đã khóa không xuất hiện trong gợi ý

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #6 (chỉ TK chính Đang hoạt động)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Hoàng Thị Khóa" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Không có "Hoàng Thị Khóa Test" trong danh sách gợi ý

### TC_KH_THEM_072 - Kiểm tra TK phụ không xuất hiện trong gợi ý

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Nguyễn Văn Bố" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Không có "Nguyễn Văn Bố Test" trong danh sách gợi ý

### TC_KH_THEM_073 - Kiểm tra TK chính đã xóa không xuất hiện trong gợi ý

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. TK chính "Đinh Thị Đã Xóa" đã bị xóa
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Đinh Thị Đã Xóa" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Không có "Đinh Thị Đã Xóa" trong danh sách gợi ý

### TC_KH_THEM_074 - Kiểm tra từ khóa không khớp TK chính nào

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "XYZ Không Tồn Tại" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Hiển thị "Không tìm thấy kết quả."
- **Ghi chú:** Chờ xác nhận Q-15

### TC_KH_THEM_075 - Kiểm tra chọn 1 TK chính từ gợi ý

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 2; Figma 413-51205
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Phạm Thị" vào trường Liên kết
  5. Chọn "Phạm Thị Không Phụ - 0901000002"
- **Kết quả mong muốn:**
  1. TK "Phạm Thị Không Phụ" hiển thị ở bảng liên kết bên dưới (Họ và tên, Mã gia đình FAM-TEST-02)
  2. Dòng có dropdown Mối quan hệ

### TC_KH_THEM_076 - Kiểm tra chỉ chọn được 1 TK chính khi thêm mới

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6 (Chọn 1 giá trị)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  5. Nhập "Trần Thị Mẹ" vào trường Liên kết, chọn "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Bảng liên kết chỉ có 1 TK chính
  2. TK chính vừa chọn sau thay thế TK chọn trước (hoặc ô tìm kiếm bị khóa sau khi đã chọn 1 TK)
- **Ghi chú:** SRS bước 2 lại ghi "Tại từng dòng tài khoản chính đã chọn" - cần BA xác nhận số TK chính được chọn khi thêm mới

### TC_KH_THEM_077 - Kiểm tra không chọn TK chính khi Lưu

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000021"
  6. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Vui lòng chọn tài khoản chính để liên kết." dưới trường Liên kết
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_078 - Kiểm tra chỉ nhập từ khóa nhưng không chọn gợi ý khi Lưu

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000022"
  6. Nhập "Phạm Thị" vào trường Liên kết, không chọn gợi ý
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Vui lòng chọn tài khoản chính để liên kết."
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_079 - Kiểm tra liên kết với TK chính đã đủ 5 TK phụ (vượt biên)

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 3; SRS QLTK 2.3.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Vũ Thị Đủ Phụ' (SĐT 0901000005, Mã gia đình FAM-TEST-05, Hoạt động) đã có 5 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000023"
  6. Nhập "Vũ Thị Đủ" vào trường Liên kết, chọn "Vũ Thị Đủ Phụ"
  7. Chọn Mối quan hệ "Ông nội"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân." dưới trường Liên kết
  2. Không tạo tài khoản
  3. "Vũ Thị Đủ Phụ" vẫn có 5 TK phụ
- **Ghi chú:** SRS chưa rõ TK chính đã đủ 5 có còn xuất hiện trong gợi ý không ("thỏa mãn điều kiện")

### TC_KH_THEM_080 - Kiểm tra liên kết với TK chính đang có 4 TK phụ (biên max-1)

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Thứ Năm"
  5. Nhập Số điện thoại "0903000024"
  6. Nhập "Đỗ Thị Nhiều" vào trường Liên kết, chọn "Đỗ Thị Nhiều Bé"
  7. Chọn Mối quan hệ "Ông ngoại"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. "Đỗ Thị Nhiều Bé" có 5 TK phụ, trong đó có "Nguyễn Văn Thứ Năm"

### TC_KH_THEM_081 - Kiểm tra liên kết với TK chính chưa có TK phụ nào (biên dưới)

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Đầu Tiên"
  5. Nhập Số điện thoại "0903000025"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. "Phạm Thị Không Phụ" có 1 TK phụ "Nguyễn Văn Đầu Tiên"
  3. Dòng "Phạm Thị Không Phụ" xuất hiện icon mở rộng (+)

### TC_KH_THEM_082 - Kiểm tra gỡ TK chính đã chọn khỏi bảng liên kết

- **Nhóm:** Kiểm tra dữ liệu - Liên kết với tài khoản chính · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-51205
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  5. Click icon gỡ (thùng rác) trên dòng "Phạm Thị Không Phụ"
- **Kết quả mong muốn:**
  1. Dòng "Phạm Thị Không Phụ" bị xóa khỏi bảng liên kết
  2. Ô tìm kiếm Liên kết cho phép chọn lại
- **Ghi chú:** Theo thiết kế drawer Chỉnh sửa TK phụ (có icon gỡ); drawer Thêm chưa có frame Figma

### TC_KH_THEM_083 - Kiểm tra danh sách giá trị của dropdown Mối quan hệ

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5; SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  5. Click dropdown Mối quan hệ
- **Kết quả mong muốn:**
  1. Dropdown hiển thị đúng 5 giá trị: "Bố", "Bà ngoại", "Ông ngoại", "Bà nội", "Ông nội"
- **Ghi chú:** Chờ xác nhận Q-19: bảng trường Thêm TK phụ chưa liệt kê trường Mối quan hệ

### TC_KH_THEM_084 - Kiểm tra lưu Mối quan hệ "Bố"

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Người Thân Bố"
  5. Nhập Số điện thoại "0903000026"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Chọn Mối quan hệ "Bố"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mở rộng "Phạm Thị Không Phụ", dòng TK phụ mới hiển thị Mối quan hệ "Bố"

### TC_KH_THEM_085 - Kiểm tra lưu Mối quan hệ "Bà ngoại"

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Người Thân Bà Ngoại"
  5. Nhập Số điện thoại "0903000027"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Chọn Mối quan hệ "Bà ngoại"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mở rộng "Phạm Thị Không Phụ", dòng TK phụ mới hiển thị Mối quan hệ "Bà ngoại"

### TC_KH_THEM_086 - Kiểm tra lưu Mối quan hệ "Ông ngoại"

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Người Thân Ông Ngoại"
  5. Nhập Số điện thoại "0903000028"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Chọn Mối quan hệ "Ông ngoại"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mở rộng "Phạm Thị Không Phụ", dòng TK phụ mới hiển thị Mối quan hệ "Ông ngoại"

### TC_KH_THEM_087 - Kiểm tra lưu Mối quan hệ "Bà nội"

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Người Thân Bà Nội"
  5. Nhập Số điện thoại "0903000029"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Chọn Mối quan hệ "Bà nội"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mở rộng "Phạm Thị Không Phụ", dòng TK phụ mới hiển thị Mối quan hệ "Bà nội"

### TC_KH_THEM_088 - Kiểm tra lưu Mối quan hệ "Ông nội"

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 bảng TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Người Thân Ông Nội"
  5. Nhập Số điện thoại "0903000030"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Chọn Mối quan hệ "Ông nội"
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Mở rộng "Phạm Thị Không Phụ", dòng TK phụ mới hiển thị Mối quan hệ "Ông nội"

### TC_KH_THEM_089 - Kiểm tra không chọn Mối quan hệ khi Lưu

- **Nhóm:** Kiểm tra dữ liệu - Mối quan hệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.2 bước 2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000031"
  6. Nhập "Phạm Thị", chọn "Phạm Thị Không Phụ"
  7. Không chọn Mối quan hệ
  8. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline yêu cầu chọn Mối quan hệ
  2. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-19: chưa rõ Mối quan hệ có bắt buộc, giá trị mặc định và câu lỗi

### TC_KH_THEM_090 - Kiểm tra thêm tài khoản người thân thành công với đầy đủ thông tin

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000032"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Thêm tài khoản thành công."
  2. Drawer đóng lại
  3. Màn Danh sách khách hàng được tải lại

### TC_KH_THEM_091 - Kiểm tra vị trí và thời gian tự đóng của toast thành công

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000033"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Toast "Thêm tài khoản thành công." hiển thị ở góc trên bên phải màn hình
  2. Toast tự đóng sau 3 giây

### TC_KH_THEM_092 - Kiểm tra trạng thái mặc định của TK phụ vừa tạo

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Trạng Thái"
  5. Nhập Số điện thoại "0903000034"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
  11. Click icon (+) trên dòng "Phạm Thị Không Phụ"
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Trạng Thái" hiển thị trạng thái "Hoạt động" (chấm xanh lá)

### TC_KH_THEM_093 - Kiểm tra vai trò của TK phụ vừa tạo

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Vai Trò"
  5. Nhập Số điện thoại "0903000035"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
  11. Chọn Vai trò = "Khách hàng phụ", click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. "Nguyễn Văn Vai Trò" xuất hiện trong kết quả lọc Khách hàng phụ

### TC_KH_THEM_094 - Kiểm tra TK phụ vừa tạo được gắn Mã gia đình của TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Mã GĐ"
  5. Nhập Số điện thoại "0903000036"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
  11. Nhập "FAM-TEST-02" vào ô tìm kiếm, click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả hiển thị "Phạm Thị Không Phụ" ở trạng thái mở rộng
  2. TK phụ "Nguyễn Văn Mã GĐ" hiển thị bên dưới (cùng Mã gia đình FAM-TEST-02)

### TC_KH_THEM_095 - Kiểm tra vị trí hiển thị tài khoản mới trong danh sách

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đầu ra
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Hệ thống có nhiều TK chính tạo sau KH-B
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Đầu Trang"
  5. Nhập Số điện thoại "0903000037"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. TK mới hiển thị ở đầu Danh sách khách hàng (theo SRS: "hiển thị ở đầu Danh sách khách hàng")
- **Ghi chú:** Cần BA xác nhận: danh sách nhóm theo TK chính nên TK phụ mới hiển thị dưới TK chính - TK chính "Phạm Thị Không Phụ" có được đưa lên đầu danh sách không?

### TC_KH_THEM_096 - Kiểm tra dữ liệu TK phụ được lưu đúng như đã nhập

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Lưu Đúng"
  5. Nhập Số điện thoại "0903000038"
  6. Nhập Email "luudung.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
  11. Click icon (+) trên dòng "Phạm Thị Không Phụ"
  12. Click icon Chỉnh sửa trên dòng "Nguyễn Văn Lưu Đúng"
- **Kết quả mong muốn:**
  1. Drawer Chỉnh sửa hiển thị Họ và tên "Nguyễn Văn Lưu Đúng", SĐT "0903000038", Email "luudung.test@gmail.com"
  2. Liên kết TK chính "Phạm Thị Không Phụ" với Mối quan hệ "Bố"

### TC_KH_THEM_097 - Kiểm tra ghi nhận Người tạo và Thời gian tạo

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.2 bước 4; srs_chung - Audit Log
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Audit"
  5. Nhập Số điện thoại "0903000039"
  6. Nhập Email "nguoithan.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Bản ghi TK "Nguyễn Văn Audit" lưu Người tạo = sa.test@momora.vn
  2. Thời gian tạo = thời điểm Lưu theo giờ server GMT+7
- **Ghi chú:** Kiểm tra qua DB/API vì UI chưa hiển thị trường audit

### TC_KH_THEM_098 - Kiểm tra drawer không đóng và giữ dữ liệu khi có lỗi

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.2 bước 3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Giữ Dữ Liệu"
  5. Nhập Số điện thoại "0901000001" (trùng)
  6. Nhập Email "giu.test@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi trùng SĐT
  2. Drawer không đóng
  3. Họ và tên, Email, TK chính đã chọn vẫn giữ nguyên giá trị đã nhập

### TC_KH_THEM_099 - Kiểm tra hiển thị đồng thời nhiều lỗi khi nhiều trường không hợp lệ

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.2 bước 3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Để trống Họ và tên
  5. Nhập Số điện thoại "123"
  6. Nhập Email "abc"
  7. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Dưới Họ và tên: "Họ và tên không được để trống."
  2. Dưới Số điện thoại: "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0."
  3. Dưới Email: "Email không hợp lệ."
  4. Dưới Liên kết: "Vui lòng chọn tài khoản chính để liên kết."
- **Ghi chú:** Chờ xác nhận Q-14: nếu nút Lưu bị disable khi dữ liệu chưa hợp lệ thì thông báo lỗi không hiển thị khi click Lưu

### TC_KH_THEM_100 - Kiểm tra TK phụ mới kế thừa camera đang gán cho TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đầu ra; SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ đang được gán camera 'CAM-TEST-02', khung giờ xem 08:00-20:00, thời hạn 01/11/2026-30/11/2026
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Kế Thừa"
  5. Nhập Số điện thoại "0903000040"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Mở cấu hình gán camera của "Nguyễn Văn Kế Thừa" (hoặc kiểm tra qua API quyền xem)
- **Kết quả mong muốn:**
  1. TK "Nguyễn Văn Kế Thừa" có quyền xem camera "CAM-TEST-02"
- **Ghi chú:** Cách kiểm tra phụ thuộc chức năng Gán camera (chưa có SRS) hoặc App

### TC_KH_THEM_101 - Kiểm tra TK phụ mới kế thừa khung giờ xem của TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ đang được gán camera 'CAM-TEST-02', khung giờ xem 08:00-20:00, thời hạn 01/11/2026-30/11/2026
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Khung Giờ"
  5. Nhập Số điện thoại "0903000041"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Quyền xem camera của TK phụ có khung giờ 08:00-20:00 giống TK chính
- **Ghi chú:** Kiểm tra qua cấu hình gán camera/API/App

### TC_KH_THEM_102 - Kiểm tra TK phụ mới kế thừa thời hạn hiệu lực của TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ đang được gán camera 'CAM-TEST-02', khung giờ xem 08:00-20:00, thời hạn 01/11/2026-30/11/2026
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Thời Hạn"
  5. Nhập Số điện thoại "0903000042"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Quyền xem camera của TK phụ có thời hạn 01/11/2026-30/11/2026 giống TK chính
- **Ghi chú:** Kiểm tra qua cấu hình gán camera/API/App

### TC_KH_THEM_103 - Kiểm tra TK phụ kế thừa toàn bộ camera khi TK chính được gán nhiều camera

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.2 bước 4 (kế thừa toàn bộ camera)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ đang được gán 2 camera 'CAM-TEST-02' và 'CAM-TEST-03'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Hai Cam"
  5. Nhập Số điện thoại "0903000043"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. TK phụ có quyền xem cả "CAM-TEST-02" và "CAM-TEST-03"

### TC_KH_THEM_104 - Kiểm tra thêm TK phụ khi TK chính chưa được gán camera

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đầu ra (nếu có)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ; TK chính chưa được gán camera nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Chưa Cam"
  5. Nhập Số điện thoại "0903000044"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. TK phụ không có quyền xem camera nào

### TC_KH_THEM_105 - Kiểm tra TK phụ mới hiển thị trong khối Tài khoản liên kết ở Chi tiết TK chính

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.2.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Liên Kết"
  5. Nhập Số điện thoại "0903000045"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Click Họ và tên "Phạm Thị Không Phụ"
- **Kết quả mong muốn:**
  1. Khối Tài khoản liên kết hiển thị "Nguyễn Văn Liên Kết", SĐT "0903000045", Mối quan hệ "Bố"
  2. Không còn dòng "Chưa có tài khoản liên kết."

### TC_KH_THEM_106 - Kiểm tra TK phụ mới đăng nhập được App Momora và xem được camera

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đầu ra; Ma trận #29
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ đang được gán camera 'CAM-TEST-02', khung giờ xem 08:00-20:00, thời hạn 01/11/2026-30/11/2026. Có App Momora bản test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn App"
  5. Nhập Số điện thoại "0903000046"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Mở App Momora, đăng nhập bằng SĐT "0903000046" (OTP)
  11. Mở danh sách camera trong khung giờ 08:00-20:00
- **Kết quả mong muốn:**
  1. Đăng nhập App thành công
  2. Xem được camera "CAM-TEST-02"
- **Ghi chú:** Cần App Momora; cách đăng nhập App theo kickoff (SĐT + OTP) - chưa có SRS App

### TC_KH_THEM_107 - Kiểm tra card Tài khoản khách hàng ở Trang chủ không tăng khi thêm TK phụ

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Đăng nhập 2.2 (card đếm TK chính)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Ghi nhận giá trị card "Tài khoản khách hàng" ở Trang chủ
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click nút "Thêm tài khoản người thân"
  5. Nhập Họ và tên "Nguyễn Văn Đếm"
  6. Nhập Số điện thoại "0903000047"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
  11. Click Trang chủ
- **Kết quả mong muốn:**
  1. Giá trị card không thay đổi (card chỉ đếm TK chính đang Hoạt động)

### TC_KH_THEM_108 - Kiểm tra đồng bộ MySpa không ghi đè hoặc xóa TK phụ tạo trên Web

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Đồng bộ dữ liệu
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Môi trường có MySpa test
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Đồng Bộ"
  5. Nhập Số điện thoại "0903000048"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
  10. Trên MySpa cập nhật thông tin hồ sơ của "Phạm Thị Không Phụ"
  11. Chờ đồng bộ
  12. Mở lại Danh sách khách hàng, mở rộng "Phạm Thị Không Phụ"
- **Kết quả mong muốn:**
  1. TK phụ "Nguyễn Văn Đồng Bộ" vẫn tồn tại, giữ nguyên Họ tên, SĐT, Mối quan hệ
- **Ghi chú:** Cần môi trường MySpa test

### TC_KH_THEM_109 - Kiểm tra double click nút Lưu chỉ tạo 1 tài khoản

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** huong-dan mục 3 (submit 2 lần)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Hai Lần"
  5. Nhập Số điện thoại "0903000049"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Double click nhanh nút "Lưu"
- **Kết quả mong muốn:**
  1. Chỉ tạo 1 TK "Nguyễn Văn Hai Lần"
  2. Không hiển thị lỗi trùng SĐT cho lần click thứ 2

### TC_KH_THEM_110 - Kiểm tra thông báo khi máy chủ lỗi lúc Lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000050"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Giả lập API thêm tài khoản trả lỗi 500
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Drawer không đóng, dữ liệu đã nhập được giữ
  3. Không tạo tài khoản

### TC_KH_THEM_111 - Kiểm tra thông báo khi mất mạng lúc Lưu

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000051"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Ngắt kết nối mạng (DevTools > Offline)
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Drawer không đóng

### TC_KH_THEM_112 - Kiểm tra Lưu khi TK chính đã chọn bị người khác khóa trước đó

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #6 (chỉ TK chính Đang hoạt động)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Người dùng thứ 2 sa2.test@momora.vn (Super Admin) ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000052"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Ở trình duyệt 2: khóa TK "Phạm Thị Không Phụ"
  10. Ở trình duyệt 1: click "Lưu"
- **Kết quả mong muốn:**
  1. Không tạo TK phụ liên kết với TK chính đã khóa
  2. Hiển thị thông báo lỗi cho trường Liên kết
- **Ghi chú:** SRS chưa mô tả thông báo cho trường hợp này - cần BA xác nhận

### TC_KH_THEM_113 - Kiểm tra 2 người cùng thêm TK phụ vào TK chính đang có 4 TK phụ

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 Điều kiện đặc biệt; huong-dan bước 6 (concurrency)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ. Người dùng thứ 2 sa2.test@momora.vn ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1 và 2 cùng mở drawer Thêm, liên kết với "Đỗ Thị Nhiều Bé" (SĐT 0903000053 và 0903000054)
  4. Trình duyệt 1 click "Lưu"
  5. Trình duyệt 2 click "Lưu"
- **Kết quả mong muốn:**
  1. Trình duyệt 1: tạo thành công
  2. Trình duyệt 2: hiển thị lỗi "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."
  3. "Đỗ Thị Nhiều Bé" có đúng 5 TK phụ

### TC_KH_THEM_114 - Kiểm tra 2 người cùng thêm TK phụ với cùng một SĐT

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.4 #4; huong-dan bước 6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ. Người dùng thứ 2 sa2.test@momora.vn ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Trình duyệt 1 và 2 cùng nhập SĐT "0903000055", liên kết "Phạm Thị Không Phụ"
  4. Trình duyệt 1 click "Lưu"
  5. Trình duyệt 2 click "Lưu"
- **Kết quả mong muốn:**
  1. Trình duyệt 1: tạo thành công
  2. Trình duyệt 2: hiển thị lỗi "Số điện thoại đã được sử dụng cho tài khoản khác."
  3. Hệ thống chỉ có 1 TK với SĐT 0903000055

### TC_KH_THEM_115 - Kiểm tra nhấn F5 khi đang nhập dữ liệu trên drawer

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** huong-dan mục 3 (F5)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000056"
  6. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại, drawer đóng
  2. Không tạo tài khoản với SĐT 0903000056

### TC_KH_THEM_116 - Kiểm tra nhấn Back trình duyệt khi drawer đang mở

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** huong-dan mục 3 (back button)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000057"
  6. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Không tạo tài khoản với SĐT 0903000057
  2. Không hiển thị lỗi hệ thống

### TC_KH_THEM_117 - Kiểm tra vai trò có quyền Thêm tạo được TK người thân

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7
- **Tiền điều kiện:** Vai trò tùy chỉnh 'VT Thêm KH' được cấp quyền Xem và Thêm tài khoản khách hàng (kh.them@momora.vn). Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.them@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Quyền Thêm"
  5. Nhập Số điện thoại "0903000058"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công, toast "Thêm tài khoản thành công."

### TC_KH_THEM_118 - Kiểm tra nút Thêm tài khoản người thân bị ẩn khi không có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 Header #2; Ma trận #7
- **Tiền điều kiện:** Người dùng kh.xem@momora.vn chỉ có quyền Xem TK khách hàng
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm tài khoản người thân"

### TC_KH_THEM_119 - Kiểm tra chặn gọi trực tiếp API thêm TK người thân khi không có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7
- **Tiền điều kiện:** Người dùng kh.xem@momora.vn chỉ có quyền Xem TK khách hàng. Công cụ gọi API (Postman) với token phiên của kh.xem
- **Bước kiểm thử:**
  1. Đăng nhập bằng kh.xem@momora.vn, lấy token phiên
  2. Gọi API thêm TK người thân với dữ liệu hợp lệ (SĐT 0903000059, liên kết FAM-TEST-02)
- **Kết quả mong muốn:**
  1. API trả lỗi không có quyền (HTTP 403)
  2. Không tạo tài khoản với SĐT 0903000059
- **Ghi chú:** Cần tài liệu API

### TC_KH_THEM_120 - Kiểm tra vai trò CSKH mặc định thêm được TK người thân

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.3.1 Tác nhân; Ma trận #7
- **Tiền điều kiện:** Người dùng có vai trò mặc định CSKH (cskh.test@momora.vn). Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn CSKH Thêm"
  5. Nhập Số điện thoại "0903000060"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Tạo tài khoản thành công
  2. Người tạo ghi nhận là cskh.test@momora.vn

### TC_KH_THEM_121 - Kiểm tra vai trò IT vận hành mặc định với chức năng Thêm TK người thân

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #7; SRS QLTK 2.3.1 Tác nhân
- **Tiền điều kiện:** Người dùng có vai trò mặc định IT vận hành (it.test@momora.vn). Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút "Thêm tài khoản người thân" và thêm được tài khoản
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp IT vận hành quyền Thêm TK KH; SRS 2.3.1 chỉ ghi Super Admin, CSKH

### TC_KH_THEM_122 - Kiểm tra thu hồi quyền Thêm trong khi người dùng đang mở drawer

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 4.1; Ma trận #7
- **Tiền điều kiện:** Vai trò 'VT Thêm KH' của kh.them@momora.vn đang có quyền Thêm; người dùng đang mở drawer Thêm
- **Bước kiểm thử:**
  1. Đăng nhập bằng kh.them@momora.vn, mở drawer Thêm, nhập dữ liệu hợp lệ (SĐT 0903000061)
  2. Super Admin bỏ quyền "Thêm tài khoản khách hàng" của vai trò 'VT Thêm KH' và Lưu
  3. Người dùng kh.them click "Lưu"
- **Kết quả mong muốn:**
  1. Hệ thống từ chối tạo tài khoản
  2. Không có TK với SĐT 0903000061
- **Ghi chú:** SRS ghi quyền mới có hiệu lực khi tải lại trang; phía máy chủ vẫn phải kiểm tra quyền khi lưu - cần BA xác nhận thông báo

### TC_KH_THEM_123 - Kiểm tra nhập mã script vào trường Họ và tên

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "<script>alert(1)</script>"
  5. Nhập Số điện thoại "0903000062"
  6. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  7. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  8. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  9. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi inline dưới Họ và tên (ký tự không hợp lệ)
  2. Không có hộp thoại alert bật lên
  3. Không tạo tài khoản
- **Ghi chú:** Chờ xác nhận Q-19 về câu lỗi

### TC_KH_THEM_124 - Kiểm tra nhập mã script vào trường Email

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập Họ và tên "Nguyễn Văn Người Thân"
  5. Nhập Số điện thoại "0903000063"
  6. Nhập Email "<script>alert(1)</script>@gmail.com"
  7. Nhập "Phạm Thị" vào trường Liên kết với tài khoản chính
  8. Chọn "Phạm Thị Không Phụ - 0901000002" trong danh sách gợi ý
  9. Chọn Mối quan hệ "Bố" trên dòng TK chính vừa chọn
  10. Click nút "Lưu"
- **Kết quả mong muốn:**
  1. Hiển thị lỗi "Email không hợp lệ."
  2. Không có hộp thoại alert bật lên

### TC_KH_THEM_125 - Kiểm tra nhập mã script vào ô tìm kiếm Liên kết với tài khoản chính

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "<img src=x onerror=alert(1)>" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert bật lên
  2. Danh sách gợi ý không hiển thị kết quả

### TC_KH_THEM_126 - Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm Liên kết với tài khoản chính

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
  4. Nhập "' OR '1'='1" vào trường Liên kết
- **Kết quả mong muốn:**
  1. Không hiển thị toàn bộ TK chính trong gợi ý
  2. Không hiển thị lỗi hệ thống/SQL
