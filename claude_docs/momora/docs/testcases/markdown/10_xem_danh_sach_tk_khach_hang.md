# KH_DS - Xem danh sách tài khoản khách hàng

> Module: **Quản lý tài khoản khách hàng** · Tổng: **133** testcase · File Excel: `../10_xem_danh_sach_tk_khach_hang.xlsx` · Sinh từ `_source/10_xem_danh_sach_tk_khach_hang.json` (không sửa tay file này)

**Tài liệu nguồn:** docs/web_momora_quan_ly_tk.docx mục 2.1; pdr/srs_tai_khoan_khach_hang.md mục 1; pdr/srs_chung.md; pdr/ma_tran_phan_quyen.md quyền #6-10; Figma section 413-51020, frame 413-51292

**Tóm tắt:** Nhân viên có quyền xem danh sách TK App của khách hàng, nhóm theo TK chính (Mẹ) với các TK phụ (người thân) hiển thị khi mở rộng; hỗ trợ tìm theo Họ tên/SĐT/Mã gia đình, lọc Vai trò và Trạng thái (kết hợp VÀ), phân trang theo dòng TK chính và menu tác vụ theo trạng thái.

**Giả định:**

1. Bộ dữ liệu test (giả, không dùng dữ liệu khách thật): KH-A = TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'; KH-B = TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ; KH-C = TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa); KH-D = TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ; KH-E = TK chính 'Vũ Thị Đủ Phụ' (SĐT 0901000005, Mã gia đình FAM-TEST-05, Hoạt động) đã có 5 TK phụ. Mỗi TC nhắc lại dữ liệu cần dùng ở cột Tiền điều kiện.
2. Domain email tổ chức Momora giả định là momora.vn (theo dữ liệu mẫu trên Figma).
3. Tên vai trò dùng theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
4. Ô tìm kiếm chặn nhập khi đạt 100 ký tự (SRS không có câu lỗi cho trường này).
5. Khi không có kết quả, vùng danh sách hiển thị câu "Không có dữ liệu thỏa mãn điều kiện tìm kiếm." (Q-15).
6. Vai trò tùy chỉnh dùng cho test phân quyền: 'VT Xem KH' (chỉ quyền #6), 'VT Thêm KH' (#6, #7), 'VT Không KH' (không quyền nhóm KH).

**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): Q-01; Q-15; Q-18; Q-24; Q-25

**Thống kê:** Cao 45 · Trung bình 54 · Thấp 34

## Danh sách

| Mã TC | Nhóm | Mô tả | Ưu tiên |
|---|---|---|---|
| TC_KH_DS_001 | Điều hướng | Kiểm tra khả năng điều hướng tới màn hình Danh sách khách hàng từ Sidebar | Cao |
| TC_KH_DS_002 | Điều hướng | Kiểm tra trạng thái active của menu Tài khoản khách hàng khi đang ở màn Danh sách khách hàng | Thấp |
| TC_KH_DS_003 | Điều hướng | Kiểm tra khả năng mở màn Chi tiết tài khoản khi click Họ và tên TK chính | Cao |
| TC_KH_DS_004 | Điều hướng | Kiểm tra khả năng mở màn Chi tiết tài khoản khi click icon Xem chi tiết | Cao |
| TC_KH_DS_005 | Điều hướng | Kiểm tra click Họ và tên TK phụ không mở màn Chi tiết tài khoản | Trung bình |
| TC_KH_DS_006 | Điều hướng | Kiểm tra khả năng mở drawer Thêm tài khoản người thân từ màn Danh sách | Cao |
| TC_KH_DS_007 | Điều hướng | Kiểm tra nút Back trình duyệt từ màn Chi tiết quay lại màn Danh sách khách hàng | Trung bình |
| TC_KH_DS_008 | Giao diện | Kiểm tra tiêu đề màn hình Danh sách khách hàng | Thấp |
| TC_KH_DS_009 | Giao diện | Kiểm tra badge số lượng cạnh tiêu đề màn hình | Thấp |
| TC_KH_DS_010 | Giao diện | Kiểm tra hiển thị nút Thêm tài khoản người thân | Thấp |
| TC_KH_DS_011 | Giao diện | Kiểm tra placeholder ô Tìm kiếm | Thấp |
| TC_KH_DS_012 | Giao diện | Kiểm tra giá trị mặc định của dropdown Vai trò | Trung bình |
| TC_KH_DS_013 | Giao diện | Kiểm tra danh sách giá trị của dropdown Vai trò | Trung bình |
| TC_KH_DS_014 | Giao diện | Kiểm tra giá trị mặc định của dropdown Trạng thái | Trung bình |
| TC_KH_DS_015 | Giao diện | Kiểm tra danh sách giá trị của dropdown Trạng thái | Trung bình |
| TC_KH_DS_016 | Giao diện | Kiểm tra trạng thái mặc định của nút Xóa lọc | Trung bình |
| TC_KH_DS_017 | Giao diện | Kiểm tra hiển thị nút Tìm kiếm | Thấp |
| TC_KH_DS_018 | Giao diện | Kiểm tra checkbox chọn hàng loạt trên mỗi dòng TK chính | Thấp |
| TC_KH_DS_019 | Giao diện | Kiểm tra hiển thị avatar ở cột Họ và tên của TK chính | Thấp |
| TC_KH_DS_020 | Giao diện | Kiểm tra Họ và tên TK chính hiển thị dạng hyperlink | Thấp |
| TC_KH_DS_021 | Giao diện | Kiểm tra hiển thị Mã khách hàng dưới Họ và tên TK chính | Trung bình |
| TC_KH_DS_022 | Giao diện | Kiểm tra hiển thị Phòng của TK chính khi có thông tin phòng | Trung bình |
| TC_KH_DS_023 | Giao diện | Kiểm tra hiển thị cột Họ và tên khi TK chính không có thông tin phòng | Thấp |
| TC_KH_DS_024 | Giao diện | Kiểm tra hiển thị cột Mã gia đình | Trung bình |
| TC_KH_DS_025 | Giao diện | Kiểm tra hiển thị cột SĐT | Trung bình |
| TC_KH_DS_026 | Giao diện | Kiểm tra cột Họ và tên bé hiển thị mỗi bé là 1 tag | Trung bình |
| TC_KH_DS_027 | Giao diện | Kiểm tra cột Họ và tên bé hiển thị "+N" khi số tag vượt độ rộng cột | Trung bình |
| TC_KH_DS_028 | Giao diện | Kiểm tra tooltip khi rê chuột vào tag "+N" ở cột Họ và tên bé | Thấp |
| TC_KH_DS_029 | Giao diện | Kiểm tra hiển thị trạng thái Hoạt động của TK chính | Trung bình |
| TC_KH_DS_030 | Giao diện | Kiểm tra hiển thị trạng thái Đã khóa của TK chính | Trung bình |
| TC_KH_DS_031 | Giao diện | Kiểm tra hiển thị icon Xem chi tiết trên dòng TK chính | Thấp |
| TC_KH_DS_032 | Giao diện | Kiểm tra hiển thị icon Tác vụ mở rộng trên dòng TK chính | Thấp |
| TC_KH_DS_033 | Giao diện | Kiểm tra icon mở rộng (+) hiển thị trên TK chính có TK phụ | Trung bình |
| TC_KH_DS_034 | Giao diện | Kiểm tra icon mở rộng không hiển thị trên TK chính không có TK phụ | Trung bình |
| TC_KH_DS_035 | Giao diện | Kiểm tra trạng thái mặc định thu gọn của các dòng TK chính | Trung bình |
| TC_KH_DS_036 | Giao diện | Kiểm tra dòng TK phụ hiển thị thụt lề so với dòng TK chính | Thấp |
| TC_KH_DS_037 | Giao diện | Kiểm tra hiển thị Avatar, Họ và tên, Mã khách hàng của TK phụ | Trung bình |
| TC_KH_DS_038 | Giao diện | Kiểm tra hiển thị SĐT của TK phụ | Trung bình |
| TC_KH_DS_039 | Giao diện | Kiểm tra hiển thị Mối quan hệ trong gia đình của TK phụ | Trung bình |
| TC_KH_DS_040 | Giao diện | Kiểm tra hiển thị trạng thái của TK phụ | Trung bình |
| TC_KH_DS_041 | Giao diện | Kiểm tra hiển thị icon Chỉnh sửa trên dòng TK phụ | Thấp |
| TC_KH_DS_042 | Giao diện | Kiểm tra icon Khóa hiển thị trên dòng TK phụ trạng thái Hoạt động | Trung bình |
| TC_KH_DS_043 | Giao diện | Kiểm tra icon Mở khóa hiển thị trên dòng TK phụ trạng thái Đã khóa | Trung bình |
| TC_KH_DS_044 | Giao diện | Kiểm tra icon Xóa hiển thị trên dòng TK phụ trạng thái Đã khóa | Trung bình |
| TC_KH_DS_045 | Giao diện | Kiểm tra icon Xóa không hiển thị trên dòng TK phụ trạng thái Hoạt động | Trung bình |
| TC_KH_DS_046 | Kiểm tra dữ liệu - Ô tìm kiếm | Kiểm tra nhập 99 ký tự vào ô tìm kiếm (biên dưới max) | Thấp |
| TC_KH_DS_047 | Kiểm tra dữ liệu - Ô tìm kiếm | Kiểm tra nhập 100 ký tự vào ô tìm kiếm (biên max) | Trung bình |
| TC_KH_DS_048 | Kiểm tra dữ liệu - Ô tìm kiếm | Kiểm tra nhập 101 ký tự vào ô tìm kiếm (vượt biên max) | Trung bình |
| TC_KH_DS_049 | Kiểm tra dữ liệu - Ô tìm kiếm | Kiểm tra dán chuỗi dài hơn 100 ký tự vào ô tìm kiếm | Thấp |
| TC_KH_DS_050 | Chức năng | Kiểm tra chức năng mở rộng hiển thị các TK phụ của TK chính | Cao |
| TC_KH_DS_051 | Chức năng | Kiểm tra chức năng thu gọn ẩn các TK phụ của TK chính | Cao |
| TC_KH_DS_052 | Chức năng | Kiểm tra mở rộng nhiều TK chính cùng lúc hoạt động độc lập | Trung bình |
| TC_KH_DS_053 | Chức năng | Kiểm tra TK phụ liên kết nhiều TK chính hiển thị dưới từng TK chính | Trung bình |
| TC_KH_DS_054 | Chức năng | Kiểm tra menu Tác vụ của TK chính trạng thái Hoạt động | Cao |
| TC_KH_DS_055 | Chức năng | Kiểm tra menu Tác vụ của TK chính trạng thái Đã khóa | Cao |
| TC_KH_DS_056 | Chức năng | Kiểm tra chọn mục Chỉnh sửa trong menu Tác vụ | Cao |
| TC_KH_DS_057 | Chức năng | Kiểm tra chọn mục Khóa tài khoản trong menu Tác vụ | Cao |
| TC_KH_DS_058 | Chức năng | Kiểm tra chọn mục Mở khóa tài khoản trong menu Tác vụ | Cao |
| TC_KH_DS_059 | Chức năng | Kiểm tra chọn mục Xóa tài khoản trong menu Tác vụ | Cao |
| TC_KH_DS_060 | Chức năng | Kiểm tra đóng menu Tác vụ khi click ra ngoài menu | Thấp |
| TC_KH_DS_061 | Chức năng | Kiểm tra số bản ghi mặc định trên 1 trang | Cao |
| TC_KH_DS_062 | Chức năng | Kiểm tra các lựa chọn số bản ghi/trang | Trung bình |
| TC_KH_DS_063 | Chức năng | Kiểm tra chọn hiển thị 10 bản ghi/trang | Trung bình |
| TC_KH_DS_064 | Chức năng | Kiểm tra chọn hiển thị 50 bản ghi/trang | Trung bình |
| TC_KH_DS_065 | Chức năng | Kiểm tra chọn hiển thị 100 bản ghi/trang | Thấp |
| TC_KH_DS_066 | Chức năng | Kiểm tra TK phụ không được tính vào số bản ghi/trang khi mở rộng | Cao |
| TC_KH_DS_067 | Chức năng | Kiểm tra chuyển sang trang kế tiếp bằng nút ">" | Trung bình |
| TC_KH_DS_068 | Chức năng | Kiểm tra quay lại trang trước bằng nút "<" | Trung bình |
| TC_KH_DS_069 | Chức năng | Kiểm tra số bản ghi ở trang cuối | Trung bình |
| TC_KH_DS_070 | Chức năng | Kiểm tra phân trang khi số TK chính bằng đúng số bản ghi/trang (biên 20) | Thấp |
| TC_KH_DS_071 | Chức năng | Kiểm tra phân trang khi số TK chính vượt số bản ghi/trang 1 đơn vị (biên 21) | Thấp |
| TC_KH_DS_072 | Chức năng | Kiểm tra trạng thái nút "<" khi đang ở trang đầu | Thấp |
| TC_KH_DS_073 | Chức năng | Kiểm tra sắp xếp mặc định theo thời gian tạo giảm dần | Trung bình |
| TC_KH_DS_074 | Chức năng | Kiểm tra tìm kiếm theo Họ và tên đầy đủ của TK chính | Cao |
| TC_KH_DS_075 | Chức năng | Kiểm tra tìm kiếm theo một phần Họ và tên (chứa chuỗi) | Cao |
| TC_KH_DS_076 | Chức năng | Kiểm tra tìm kiếm Họ và tên không dấu | Trung bình |
| TC_KH_DS_077 | Chức năng | Kiểm tra tìm kiếm không phân biệt chữ hoa, chữ thường | Trung bình |
| TC_KH_DS_078 | Chức năng | Kiểm tra tìm kiếm theo SĐT đầy đủ của TK chính | Cao |
| TC_KH_DS_079 | Chức năng | Kiểm tra tìm kiếm theo một phần SĐT | Trung bình |
| TC_KH_DS_080 | Chức năng | Kiểm tra tìm kiếm theo Mã gia đình đầy đủ | Cao |
| TC_KH_DS_081 | Chức năng | Kiểm tra tìm kiếm theo Mã gia đình viết thường | Trung bình |
| TC_KH_DS_082 | Chức năng | Kiểm tra tìm kiếm theo Họ và tên TK phụ hiển thị TK chính ở trạng thái mở rộng | Cao |
| TC_KH_DS_083 | Chức năng | Kiểm tra tìm kiếm theo SĐT TK phụ hiển thị TK chính ở trạng thái mở rộng | Cao |
| TC_KH_DS_084 | Chức năng | Kiểm tra tìm kiếm không có kết quả | Trung bình |
| TC_KH_DS_085 | Chức năng | Kiểm tra tìm kiếm tự loại bỏ khoảng trắng đầu và cuối từ khóa | Trung bình |
| TC_KH_DS_086 | Chức năng | Kiểm tra nhập từ khóa nhưng chưa bấm nút Tìm kiếm | Thấp |
| TC_KH_DS_087 | Chức năng | Kiểm tra danh sách quay về trang 1 sau khi tìm kiếm | Thấp |
| TC_KH_DS_088 | Chức năng | Kiểm tra lọc Vai trò = Khách hàng (chính) | Cao |
| TC_KH_DS_089 | Chức năng | Kiểm tra lọc Vai trò = Khách hàng phụ | Cao |
| TC_KH_DS_090 | Chức năng | Kiểm tra lọc Trạng thái = Hoạt động | Cao |
| TC_KH_DS_091 | Chức năng | Kiểm tra lọc Trạng thái = Đã khóa | Cao |
| TC_KH_DS_092 | Chức năng | Kiểm tra lọc kết hợp Vai trò = Khách hàng (chính) và Trạng thái = Đã khóa (điều kiện VÀ) | Cao |
| TC_KH_DS_093 | Chức năng | Kiểm tra kết hợp từ khóa tìm kiếm và lọc Trạng thái (điều kiện VÀ) | Cao |
| TC_KH_DS_094 | Chức năng | Kiểm tra kết hợp điều kiện không có kết quả | Trung bình |
| TC_KH_DS_095 | Chức năng | Kiểm tra nút Xóa lọc enable khi chọn điều kiện Vai trò khác mặc định | Trung bình |
| TC_KH_DS_096 | Chức năng | Kiểm tra nút Xóa lọc enable khi chọn điều kiện Trạng thái khác mặc định | Trung bình |
| TC_KH_DS_097 | Chức năng | Kiểm tra nút Xóa lọc enable khi nhập từ khóa tìm kiếm | Thấp |
| TC_KH_DS_098 | Chức năng | Kiểm tra chức năng Xóa lọc đưa các điều kiện về mặc định | Cao |
| TC_KH_DS_099 | Luồng nghiệp vụ | Kiểm tra TK chính mới đồng bộ từ MySpa hiển thị ở đầu danh sách | Cao |
| TC_KH_DS_100 | Luồng nghiệp vụ | Kiểm tra cột Họ và tên bé cập nhật khi thông tin bé thay đổi trên MySpa | Trung bình |
| TC_KH_DS_101 | Luồng nghiệp vụ | Kiểm tra danh sách phản ánh thay đổi trạng thái do người dùng khác thực hiện sau khi tải lại | Trung bình |
| TC_KH_DS_102 | Ngoại lệ | Kiểm tra thông báo khi máy chủ lỗi lúc tải danh sách | Trung bình |
| TC_KH_DS_103 | Ngoại lệ | Kiểm tra thông báo khi mất kết nối mạng lúc bấm Tìm kiếm | Trung bình |
| TC_KH_DS_104 | Ngoại lệ | Kiểm tra hiển thị khi hệ thống chưa có dữ liệu khách hàng | Thấp |
| TC_KH_DS_105 | Ngoại lệ | Kiểm tra double click nút Tìm kiếm không làm trùng lặp kết quả | Thấp |
| TC_KH_DS_106 | Ngoại lệ | Kiểm tra nhấn F5 khi đang ở màn Danh sách khách hàng | Thấp |
| TC_KH_DS_107 | Phân quyền | Kiểm tra menu Tài khoản khách hàng hiển thị với vai trò có quyền Xem danh sách TK khách hàng | Cao |
| TC_KH_DS_108 | Phân quyền | Kiểm tra menu Tài khoản khách hàng bị ẩn với vai trò không có quyền Xem | Cao |
| TC_KH_DS_109 | Phân quyền | Kiểm tra chặn truy cập trực tiếp URL Danh sách khách hàng khi không có quyền Xem | Cao |
| TC_KH_DS_110 | Phân quyền | Kiểm tra nút Thêm tài khoản người thân bị ẩn với vai trò không có quyền Thêm | Cao |
| TC_KH_DS_111 | Phân quyền | Kiểm tra nút Thêm tài khoản người thân hiển thị với vai trò có quyền Thêm | Cao |
| TC_KH_DS_112 | Phân quyền | Kiểm tra mục Chỉnh sửa trong menu Tác vụ bị ẩn khi không có quyền Chỉnh sửa | Cao |
| TC_KH_DS_113 | Phân quyền | Kiểm tra icon Chỉnh sửa trên dòng TK phụ bị ẩn khi không có quyền Chỉnh sửa | Cao |
| TC_KH_DS_114 | Phân quyền | Kiểm tra mục Khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa | Cao |
| TC_KH_DS_115 | Phân quyền | Kiểm tra icon Khóa/Mở khóa trên dòng TK phụ bị ẩn khi không có quyền Khóa/Mở khóa | Cao |
| TC_KH_DS_116 | Phân quyền | Kiểm tra mục Xóa tài khoản bị ẩn khi không có quyền Xóa | Cao |
| TC_KH_DS_117 | Phân quyền | Kiểm tra vai trò CSKH mặc định xem được danh sách và có tác vụ Chỉnh sửa | Cao |
| TC_KH_DS_118 | Phân quyền | Kiểm tra vai trò CSKH mặc định với tác vụ Khóa tài khoản | Cao |
| TC_KH_DS_119 | Phân quyền | Kiểm tra vai trò CSKH mặc định không có tác vụ Xóa tài khoản | Cao |
| TC_KH_DS_120 | Phân quyền | Kiểm tra vai trò IT vận hành mặc định với danh sách và các tác vụ | Cao |
| TC_KH_DS_121 | Phân quyền | Kiểm tra tài khoản chưa có vai trò không thấy menu Tài khoản khách hàng | Trung bình |
| TC_KH_DS_122 | Phân quyền | Kiểm tra quyền Xem bị thu hồi có hiệu lực khi người dùng tải lại trang | Trung bình |
| TC_KH_DS_123 | Bảo mật | Kiểm tra truy cập URL Danh sách khách hàng khi chưa đăng nhập | Cao |
| TC_KH_DS_124 | Bảo mật | Kiểm tra nhập mã script (XSS) vào ô tìm kiếm | Cao |
| TC_KH_DS_125 | Bảo mật | Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm | Cao |
| TC_KH_DS_126 | Bảo mật | Kiểm tra ký tự đại diện "%" trong ô tìm kiếm không trả về toàn bộ dữ liệu | Trung bình |
| TC_KH_DS_127 | Bảo mật | Kiểm tra Họ và tên chứa thẻ HTML được hiển thị dạng văn bản | Trung bình |
| TC_KH_DS_128 | Tương thích | Kiểm tra hiển thị màn Danh sách khách hàng ở độ phân giải 1440px | Thấp |
| TC_KH_DS_129 | Tương thích | Kiểm tra hiển thị màn Danh sách khách hàng ở độ phân giải 1920px | Thấp |
| TC_KH_DS_130 | Tương thích | Kiểm tra màn Danh sách khách hàng trên trình duyệt Google Chrome | Thấp |
| TC_KH_DS_131 | Tương thích | Kiểm tra màn Danh sách khách hàng trên trình duyệt Microsoft Edge | Thấp |
| TC_KH_DS_132 | Tương thích | Kiểm tra màn Danh sách khách hàng trên trình duyệt Mozilla Firefox | Thấp |
| TC_KH_DS_133 | Tương thích | Kiểm tra màn Danh sách khách hàng trên trình duyệt Safari | Thấp |

## Chi tiết

### TC_KH_DS_001 - Kiểm tra khả năng điều hướng tới màn hình Danh sách khách hàng từ Sidebar

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 bước 1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại ít nhất 1 TK khách hàng
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị màn hình "Danh sách khách hàng"
  2. Bảng danh sách hiển thị các dòng TK chính

### TC_KH_DS_002 - Kiểm tra trạng thái active của menu Tài khoản khách hàng khi đang ở màn Danh sách khách hàng

- **Nhóm:** Điều hướng · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Menu con "Tài khoản khách hàng" được đánh dấu đang chọn (highlight) trong nhóm Quản lý tài khoản
- **Ghi chú:** Theo thiết kế Figma (menu con được tô nền khi chọn)

### TC_KH_DS_003 - Kiểm tra khả năng mở màn Chi tiết tài khoản khi click Họ và tên TK chính

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click vào Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết tài khoản khách hàng của TK "Trần Thị Mẹ Test"

### TC_KH_DS_004 - Kiểm tra khả năng mở màn Chi tiết tài khoản khi click icon Xem chi tiết

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Xem chi tiết (hình con mắt) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị màn hình Chi tiết tài khoản khách hàng của TK "Trần Thị Mẹ Test"

### TC_KH_DS_005 - Kiểm tra click Họ và tên TK phụ không mở màn Chi tiết tài khoản

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 bảng TK phụ #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon mở rộng (+) trên dòng TK "Trần Thị Mẹ Test"
  4. Click vào Họ và tên TK phụ "Nguyễn Văn Bố Test"
- **Kết quả mong muốn:**
  1. Không chuyển sang màn Chi tiết tài khoản khách hàng (chức năng Chi tiết chỉ áp dụng cho TK chính)
- **Ghi chú:** SRS bảng TK phụ ghi cột Họ và tên là Hyperlink nhưng mục 2.1.2 nói Chi tiết chỉ áp dụng TK chính - cần BA xác nhận hành vi khi click

### TC_KH_DS_006 - Kiểm tra khả năng mở drawer Thêm tài khoản người thân từ màn Danh sách

- **Nhóm:** Điều hướng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 Header #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút "Thêm tài khoản người thân"
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Thêm tài khoản người thân" bên phải màn hình
- **Ghi chú:** Chờ xác nhận Q-18: SRS 2.1.4 gọi nút là "Thêm khách hàng"

### TC_KH_DS_007 - Kiểm tra nút Back trình duyệt từ màn Chi tiết quay lại màn Danh sách khách hàng

- **Nhóm:** Điều hướng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click Họ và tên "Trần Thị Mẹ Test" để mở Chi tiết
  4. Click nút Back của trình duyệt
- **Kết quả mong muốn:**
  1. Quay lại màn hình "Danh sách khách hàng"
  2. Danh sách hiển thị đầy đủ, không lỗi
- **Ghi chú:** SRS chưa mô tả việc giữ điều kiện tìm kiếm/lọc khi quay lại

### TC_KH_DS_008 - Kiểm tra tiêu đề màn hình Danh sách khách hàng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Tiêu đề màn hình hiển thị "Danh sách khách hàng"

### TC_KH_DS_009 - Kiểm tra badge số lượng cạnh tiêu đề màn hình

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 25 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cạnh tiêu đề hiển thị badge số lượng (theo Figma)
  2. Giá trị badge bằng tổng số TK chính đang có trong hệ thống (25)
- **Ghi chú:** SRS không mô tả badge; Figma có badge (vd 234). Cần BA xác nhận badge đếm TK chính hay tổng TK chính + TK phụ

### TC_KH_DS_010 - Kiểm tra hiển thị nút Thêm tài khoản người thân

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #2; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Thêm tài khoản người thân" hiển thị góc trên bên phải màn hình, có icon "+"
- **Ghi chú:** Chờ xác nhận Q-18: SRS 2.1.4 ghi tên nút "Thêm khách hàng", Figma ghi "Thêm tài khoản người thân"

### TC_KH_DS_011 - Kiểm tra placeholder ô Tìm kiếm

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Ô tìm kiếm hiển thị placeholder "Tìm tên, SĐT hoặc mã gia đình"
- **Ghi chú:** Chờ xác nhận Q-24: Figma ghi "Tìm kiếm tên, số điện thoại hoặc mã gia đình"

### TC_KH_DS_012 - Kiểm tra giá trị mặc định của dropdown Vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dropdown Vai trò hiển thị giá trị mặc định "Tất cả"

### TC_KH_DS_013 - Kiểm tra danh sách giá trị của dropdown Vai trò

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click dropdown Vai trò
- **Kết quả mong muốn:**
  1. Dropdown hiển thị đúng 3 giá trị theo thứ tự: "Tất cả", "Khách hàng (chính)", "Khách hàng phụ"
- **Ghi chú:** SRS 2.1.2 ghi "Khách hàng (phụ)", 2.1.4 ghi "Khách hàng phụ" - cần thống nhất nhãn

### TC_KH_DS_014 - Kiểm tra giá trị mặc định của dropdown Trạng thái

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dropdown Trạng thái hiển thị giá trị mặc định "Tất cả trạng thái"
- **Ghi chú:** Figma hiển thị "Trạng thái: Tất cả" (Q-24)

### TC_KH_DS_015 - Kiểm tra danh sách giá trị của dropdown Trạng thái

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click dropdown Trạng thái
- **Kết quả mong muốn:**
  1. Dropdown hiển thị đúng 3 giá trị: "Tất cả", "Hoạt động", "Đã khóa"

### TC_KH_DS_016 - Kiểm tra trạng thái mặc định của nút Xóa lọc

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" ở trạng thái disable khi mọi điều kiện đang ở giá trị mặc định

### TC_KH_DS_017 - Kiểm tra hiển thị nút Tìm kiếm

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #7; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "Tìm kiếm" hiển thị bên phải nút "Xóa lọc" và ở trạng thái enable

### TC_KH_DS_018 - Kiểm tra checkbox chọn hàng loạt trên mỗi dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** Figma 413-51292; SRS QLTK 2.5.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Mỗi dòng TK chính hiển thị 1 checkbox ở cột đầu tiên
  2. Header bảng có checkbox chọn tất cả
- **Ghi chú:** Bảng trường 2.1.4 không mô tả checkbox; SRS 2.5 có chức năng khóa hàng loạt; Figma có checkbox

### TC_KH_DS_019 - Kiểm tra hiển thị avatar ở cột Họ và tên của TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có ảnh đại diện
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK "Trần Thị Mẹ Test" hiển thị ảnh avatar bên trái Họ và tên

### TC_KH_DS_020 - Kiểm tra Họ và tên TK chính hiển thị dạng hyperlink

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Rê chuột lên Họ và tên "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Họ và tên hiển thị dạng liên kết (gạch chân/màu liên kết theo Figma)
  2. Con trỏ chuột đổi thành hình bàn tay khi rê vào

### TC_KH_DS_021 - Kiểm tra hiển thị Mã khách hàng dưới Họ và tên TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng phụ dưới Họ và tên hiển thị Mã khách hàng "KH-TEST-01"

### TC_KH_DS_022 - Kiểm tra hiển thị Phòng của TK chính khi có thông tin phòng

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng phụ dưới Họ và tên hiển thị Phòng "201" sau Mã khách hàng

### TC_KH_DS_023 - Kiểm tra hiển thị cột Họ và tên khi TK chính không có thông tin phòng

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2 ("Phòng (nếu có)")
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ, chưa có thông tin phòng
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng phụ chỉ hiển thị Mã khách hàng, không hiển thị phần Phòng và không hiển thị ký tự phân cách thừa

### TC_KH_DS_024 - Kiểm tra hiển thị cột Mã gia đình

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột có tiêu đề "Mã gia đình"
  2. Dòng TK "Trần Thị Mẹ Test" hiển thị "FAM-TEST-01"

### TC_KH_DS_025 - Kiểm tra hiển thị cột SĐT

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột có tiêu đề số điện thoại
  2. Dòng TK "Trần Thị Mẹ Test" hiển thị "0901000001"
- **Ghi chú:** SRS ghi tiêu đề "SĐT", Figma ghi "Số điện thoại" kèm icon điện thoại

### TC_KH_DS_026 - Kiểm tra cột Họ và tên bé hiển thị mỗi bé là 1 tag

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK "Trần Thị Mẹ Test" hiển thị 2 tag riêng biệt "Nguyễn Bé Một" và "Nguyễn Bé Hai"

### TC_KH_DS_027 - Kiểm tra cột Họ và tên bé hiển thị "+N" khi số tag vượt độ rộng cột

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #5; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột hiển thị các tag vừa độ rộng cột
  2. Các bé còn lại được gộp thành tag "+N" với N = số bé không hiển thị

### TC_KH_DS_028 - Kiểm tra tooltip khi rê chuột vào tag "+N" ở cột Họ và tên bé

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Rê chuột vào tag "+N" trên dòng TK "Đỗ Thị Nhiều Bé"
- **Kết quả mong muốn:**
  1. Hiển thị tooltip chứa danh sách đầy đủ họ tên cả 4 bé

### TC_KH_DS_029 - Kiểm tra hiển thị trạng thái Hoạt động của TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Trạng thái của TK "Trần Thị Mẹ Test" hiển thị "Hoạt động" kèm chấm màu xanh lá

### TC_KH_DS_030 - Kiểm tra hiển thị trạng thái Đã khóa của TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Trạng thái của TK "Hoàng Thị Khóa Test" hiển thị "Đã khóa" kèm chấm màu đỏ

### TC_KH_DS_031 - Kiểm tra hiển thị icon Xem chi tiết trên dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #7; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Tác vụ của dòng TK chính hiển thị icon Xem chi tiết (hình con mắt)

### TC_KH_DS_032 - Kiểm tra hiển thị icon Tác vụ mở rộng trên dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #8; Figma 413-51292
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Cột Tác vụ của dòng TK chính hiển thị icon Tác vụ mở rộng (⋮)

### TC_KH_DS_033 - Kiểm tra icon mở rộng (+) hiển thị trên TK chính có TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 TK chính #1
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK "Trần Thị Mẹ Test" hiển thị icon mở rộng (+)

### TC_KH_DS_034 - Kiểm tra icon mở rộng không hiển thị trên TK chính không có TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng TK "Phạm Thị Không Phụ" không hiển thị icon mở rộng (+)
- **Ghi chú:** Chờ xác nhận Q-24: Figma hiển thị icon (+) trên mọi dòng

### TC_KH_DS_035 - Kiểm tra trạng thái mặc định thu gọn của các dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 TK chính #1 (mặc định Thu gọn)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Các TK phụ của "Trần Thị Mẹ Test" không hiển thị khi vừa mở màn hình
  2. Icon trên dòng ở trạng thái (+)

### TC_KH_DS_036 - Kiểm tra dòng TK phụ hiển thị thụt lề so với dòng TK chính

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng TK phụ hiển thị ngay dưới dòng TK chính
  2. Dòng TK phụ thụt lề vào trong so với dòng TK chính

### TC_KH_DS_037 - Kiểm tra hiển thị Avatar, Họ và tên, Mã khách hàng của TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Nguyễn Văn Bố Test" hiển thị avatar, Họ và tên và Mã khách hàng của TK phụ

### TC_KH_DS_038 - Kiểm tra hiển thị SĐT của TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng TK phụ "Nguyễn Văn Bố Test" hiển thị SĐT "0902000001"

### TC_KH_DS_039 - Kiểm tra hiển thị Mối quan hệ trong gia đình của TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" hiển thị Mối quan hệ "Bố"
  2. Dòng "Lê Thị Bà Test" hiển thị Mối quan hệ "Bà ngoại"

### TC_KH_DS_040 - Kiểm tra hiển thị trạng thái của TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. "Nguyễn Văn Bố Test" hiển thị "Hoạt động" kèm chấm xanh lá
  2. "Lê Thị Bà Test" hiển thị "Đã khóa" kèm chấm đỏ

### TC_KH_DS_041 - Kiểm tra hiển thị icon Chỉnh sửa trên dòng TK phụ

- **Nhóm:** Giao diện · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Mỗi dòng TK phụ hiển thị icon Chỉnh sửa

### TC_KH_DS_042 - Kiểm tra icon Khóa hiển thị trên dòng TK phụ trạng thái Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" (Hoạt động) hiển thị icon Khóa, không hiển thị icon Mở khóa

### TC_KH_DS_043 - Kiểm tra icon Mở khóa hiển thị trên dòng TK phụ trạng thái Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Lê Thị Bà Test" (Đã khóa) hiển thị icon Mở khóa, không hiển thị icon Khóa

### TC_KH_DS_044 - Kiểm tra icon Xóa hiển thị trên dòng TK phụ trạng thái Đã khóa

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Lê Thị Bà Test" (Đã khóa) hiển thị icon Xóa

### TC_KH_DS_045 - Kiểm tra icon Xóa không hiển thị trên dòng TK phụ trạng thái Hoạt động

- **Nhóm:** Giao diện · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK phụ #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" (Hoạt động) không hiển thị icon Xóa

### TC_KH_DS_046 - Kiểm tra nhập 99 ký tự vào ô tìm kiếm (biên dưới max)

- **Nhóm:** Kiểm tra dữ liệu - Ô tìm kiếm · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #3 (Max 100 ký tự)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập chuỗi 99 ký tự "a" vào ô tìm kiếm
- **Kết quả mong muốn:**
  1. Ô tìm kiếm nhận đủ 99 ký tự

### TC_KH_DS_047 - Kiểm tra nhập 100 ký tự vào ô tìm kiếm (biên max)

- **Nhóm:** Kiểm tra dữ liệu - Ô tìm kiếm · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập chuỗi 100 ký tự "a" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Ô tìm kiếm nhận đủ 100 ký tự
  2. Thực hiện tìm kiếm bình thường, không báo lỗi

### TC_KH_DS_048 - Kiểm tra nhập 101 ký tự vào ô tìm kiếm (vượt biên max)

- **Nhóm:** Kiểm tra dữ liệu - Ô tìm kiếm · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập chuỗi 101 ký tự "a" vào ô tìm kiếm
- **Kết quả mong muốn:**
  1. Ô tìm kiếm chỉ nhận 100 ký tự, ký tự thứ 101 không được nhập
- **Ghi chú:** Giả định chặn nhập khi đạt 100 ký tự (SRS không có thông báo lỗi cho trường này)

### TC_KH_DS_049 - Kiểm tra dán chuỗi dài hơn 100 ký tự vào ô tìm kiếm

- **Nhóm:** Kiểm tra dữ liệu - Ô tìm kiếm · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #3
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Copy chuỗi 150 ký tự
  4. Dán (Ctrl/Cmd+V) vào ô tìm kiếm
- **Kết quả mong muốn:**
  1. Ô tìm kiếm chỉ giữ 100 ký tự đầu tiên
- **Ghi chú:** Giả định chặn nhập khi đạt 100 ký tự

### TC_KH_DS_050 - Kiểm tra chức năng mở rộng hiển thị các TK phụ của TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Hiển thị đủ 2 dòng TK phụ "Nguyễn Văn Bố Test" và "Lê Thị Bà Test" ngay dưới TK chính
  2. Icon đổi từ (+) sang (–)

### TC_KH_DS_051 - Kiểm tra chức năng thu gọn ẩn các TK phụ của TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng TK "Trần Thị Mẹ Test"
  4. Click icon (–) trên cùng dòng
- **Kết quả mong muốn:**
  1. Các dòng TK phụ bị ẩn
  2. Icon đổi từ (–) về (+)

### TC_KH_DS_052 - Kiểm tra mở rộng nhiều TK chính cùng lúc hoạt động độc lập

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai' và TK chính 'Đỗ Thị Nhiều Bé' (SĐT 0901000004, Mã gia đình FAM-TEST-04, Hoạt động) có 4 bé và 4 TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  4. Click icon (+) trên dòng "Đỗ Thị Nhiều Bé"
  5. Click icon (–) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Sau bước 4: TK phụ của "Trần Thị Mẹ Test" bị ẩn
  2. TK phụ của "Đỗ Thị Nhiều Bé" vẫn hiển thị

### TC_KH_DS_053 - Kiểm tra TK phụ liên kết nhiều TK chính hiển thị dưới từng TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.3.1 (TK phụ liên kết tối đa 3 TK chính); Figma 413-51205
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK phụ 'Ngô Văn Ông Test' (0902000009) liên kết đồng thời với KH-A (mối quan hệ Ông ngoại) và KH-B (mối quan hệ Ông nội)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  4. Click icon (+) trên dòng "Phạm Thị Không Phụ"
- **Kết quả mong muốn:**
  1. "Ngô Văn Ông Test" hiển thị dưới cả 2 TK chính
  2. Mối quan hệ hiển thị "Ông ngoại" dưới "Trần Thị Mẹ Test" và "Ông nội" dưới "Phạm Thị Không Phụ"
- **Ghi chú:** Giả định mối quan hệ lưu theo từng liên kết (Figma drawer Sửa TK phụ có dropdown Mối quan hệ cho từng TK chính)

### TC_KH_DS_054 - Kiểm tra menu Tác vụ của TK chính trạng thái Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 TK chính #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng (⋮) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Menu hiển thị đúng 2 mục: "Chỉnh sửa", "Khóa tài khoản"
  2. Không hiển thị "Mở khóa tài khoản", "Xóa tài khoản"

### TC_KH_DS_055 - Kiểm tra menu Tác vụ của TK chính trạng thái Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.1.4 TK chính #8
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon Tác vụ mở rộng (⋮) trên dòng "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Menu hiển thị đúng 3 mục: "Chỉnh sửa", "Mở khóa tài khoản", "Xóa tài khoản"
  2. Không hiển thị "Khóa tài khoản"

### TC_KH_DS_056 - Kiểm tra chọn mục Chỉnh sửa trong menu Tác vụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.4
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
  4. Click "Chỉnh sửa"
- **Kết quả mong muốn:**
  1. Hiển thị drawer "Chỉnh sửa tài khoản" với dữ liệu hiện tại của TK "Trần Thị Mẹ Test"

### TC_KH_DS_057 - Kiểm tra chọn mục Khóa tài khoản trong menu Tác vụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
  4. Click "Khóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Khóa tài khoản" của TK "Trần Thị Mẹ Test (0901000001)"

### TC_KH_DS_058 - Kiểm tra chọn mục Mở khóa tài khoản trong menu Tác vụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Hoàng Thị Khóa Test"
  4. Click "Mở khóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Mở khóa tài khoản" của TK "Hoàng Thị Khóa Test (0901000003)"

### TC_KH_DS_059 - Kiểm tra chọn mục Xóa tài khoản trong menu Tác vụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Hoàng Thị Khóa Test"
  4. Click "Xóa tài khoản"
- **Kết quả mong muốn:**
  1. Hiển thị popup xác nhận "Xóa tài khoản" của TK "Hoàng Thị Khóa Test (0901000003)"

### TC_KH_DS_060 - Kiểm tra đóng menu Tác vụ khi click ra ngoài menu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
  4. Click vào vùng trống ngoài menu
- **Kết quả mong muốn:**
  1. Menu Tác vụ đóng lại
  2. Không có thao tác nào được thực hiện
- **Ghi chú:** Giả định hành vi chuẩn của menu dropdown

### TC_KH_DS_061 - Kiểm tra số bản ghi mặc định trên 1 trang

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9; srs_chung - Phân trang
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính (trong đó có TK chính có TK phụ)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 20 dòng TK chính
  2. Bộ chọn số bản ghi hiển thị "20/trang"

### TC_KH_DS_062 - Kiểm tra các lựa chọn số bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click bộ chọn số bản ghi/trang
- **Kết quả mong muốn:**
  1. Hiển thị đúng 4 lựa chọn: 10, 20, 50, 100

### TC_KH_DS_063 - Kiểm tra chọn hiển thị 10 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn "10/trang" ở bộ chọn số bản ghi
- **Kết quả mong muốn:**
  1. Trang hiển thị 10 dòng TK chính
  2. Phân trang hiển thị 5 trang

### TC_KH_DS_064 - Kiểm tra chọn hiển thị 50 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn "50/trang" ở bộ chọn số bản ghi
- **Kết quả mong muốn:**
  1. Trang hiển thị đủ 45 dòng TK chính
  2. Phân trang chỉ có 1 trang

### TC_KH_DS_065 - Kiểm tra chọn hiển thị 100 bản ghi/trang

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 120 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn "100/trang" ở bộ chọn số bản ghi
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 100 dòng TK chính
  2. Phân trang hiển thị 2 trang

### TC_KH_DS_066 - Kiểm tra TK phụ không được tính vào số bản ghi/trang khi mở rộng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.1 Điều kiện đặc biệt
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính; trong 20 TK chính đầu tiên có TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Ở trang 1 (20/trang), click icon (+) trên dòng "Trần Thị Mẹ Test"
  4. Đếm số dòng TK chính trên trang
- **Kết quả mong muốn:**
  1. Trang 1 vẫn hiển thị đủ 20 dòng TK chính
  2. 2 dòng TK phụ hiển thị thêm, không đẩy TK chính nào sang trang 2

### TC_KH_DS_067 - Kiểm tra chuyển sang trang kế tiếp bằng nút ">"

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click nút ">" ở thanh phân trang
- **Kết quả mong muốn:**
  1. Hiển thị trang 2 với 20 TK chính tiếp theo (bản ghi 21-40)
  2. Số trang 2 được đánh dấu đang chọn

### TC_KH_DS_068 - Kiểm tra quay lại trang trước bằng nút "<"

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính, đang ở trang 2
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click số trang "2"
  4. Click nút "<"
- **Kết quả mong muốn:**
  1. Hiển thị lại trang 1 với 20 TK chính đầu tiên

### TC_KH_DS_069 - Kiểm tra số bản ghi ở trang cuối

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click số trang "3"
- **Kết quả mong muốn:**
  1. Trang 3 hiển thị 5 dòng TK chính (bản ghi 41-45)

### TC_KH_DS_070 - Kiểm tra phân trang khi số TK chính bằng đúng số bản ghi/trang (biên 20)

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có đúng 20 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị 20 dòng TK chính
  2. Phân trang chỉ có 1 trang

### TC_KH_DS_071 - Kiểm tra phân trang khi số TK chính vượt số bản ghi/trang 1 đơn vị (biên 21)

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có đúng 21 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Trang 1 hiển thị 20 dòng TK chính
  2. Phân trang có 2 trang, trang 2 có 1 dòng

### TC_KH_DS_072 - Kiểm tra trạng thái nút "<" khi đang ở trang đầu

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 TK chính #9
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Nút "<" ở trạng thái disable khi đang ở trang 1
- **Ghi chú:** Giả định theo hành vi phân trang chuẩn

### TC_KH_DS_073 - Kiểm tra sắp xếp mặc định theo thời gian tạo giảm dần

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc hiển thị; srs_chung - Danh sách
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. KH-B được tạo (đồng bộ) sau KH-A
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. TK chính được tạo gần nhất hiển thị ở dòng đầu tiên
  2. "Phạm Thị Không Phụ" hiển thị phía trên "Trần Thị Mẹ Test"

### TC_KH_DS_074 - Kiểm tra tìm kiếm theo Họ và tên đầy đủ của TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Trần Thị Mẹ Test" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK "Trần Thị Mẹ Test"

### TC_KH_DS_075 - Kiểm tra tìm kiếm theo một phần Họ và tên (chứa chuỗi)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Mẹ Test" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị các TK có Họ và tên chứa "Mẹ Test", trong đó có "Trần Thị Mẹ Test"

### TC_KH_DS_076 - Kiểm tra tìm kiếm Họ và tên không dấu

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm; srs_chung - Ô tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "tran thi me test" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK "Trần Thị Mẹ Test"

### TC_KH_DS_077 - Kiểm tra tìm kiếm không phân biệt chữ hoa, chữ thường

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "TRẦN THỊ MẸ" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK "Trần Thị Mẹ Test"

### TC_KH_DS_078 - Kiểm tra tìm kiếm theo SĐT đầy đủ của TK chính

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "0901000001" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK "Trần Thị Mẹ Test"

### TC_KH_DS_079 - Kiểm tra tìm kiếm theo một phần SĐT

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (0901000001) và KH-B (0901000002)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "09010000" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị các TK có SĐT chứa "09010000", gồm "Trần Thị Mẹ Test" và "Phạm Thị Không Phụ"

### TC_KH_DS_080 - Kiểm tra tìm kiếm theo Mã gia đình đầy đủ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "FAM-TEST-01" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK chính "Trần Thị Mẹ Test" thuộc Mã gia đình FAM-TEST-01

### TC_KH_DS_081 - Kiểm tra tìm kiếm theo Mã gia đình viết thường

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "fam-test-01" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK chính "Trần Thị Mẹ Test"

### TC_KH_DS_082 - Kiểm tra tìm kiếm theo Họ và tên TK phụ hiển thị TK chính ở trạng thái mở rộng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Nguyễn Văn Bố Test" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị dòng TK chính "Trần Thị Mẹ Test"
  2. Dòng TK chính ở trạng thái mở rộng (icon (–))
  3. TK phụ "Nguyễn Văn Bố Test" hiển thị bên dưới TK chính

### TC_KH_DS_083 - Kiểm tra tìm kiếm theo SĐT TK phụ hiển thị TK chính ở trạng thái mở rộng

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc tìm kiếm
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "0902000001" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách hiển thị TK chính "Trần Thị Mẹ Test" ở trạng thái mở rộng
  2. TK phụ "Nguyễn Văn Bố Test" hiển thị bên dưới

### TC_KH_DS_084 - Kiểm tra tìm kiếm không có kết quả

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Danh sách và phân trang
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Không Tồn Tại XYZ" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
- **Ghi chú:** Chờ xác nhận Q-15: srs_chung còn có câu "Không tìm thấy kết quả." cho ô tìm kiếm

### TC_KH_DS_085 - Kiểm tra tìm kiếm tự loại bỏ khoảng trắng đầu và cuối từ khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Định dạng dữ liệu (trim)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "   Trần Thị Mẹ Test   " vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả giống khi tìm "Trần Thị Mẹ Test": hiển thị TK "Trần Thị Mẹ Test"

### TC_KH_DS_086 - Kiểm tra nhập từ khóa nhưng chưa bấm nút Tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #7 (Click để bắt đầu tìm kiếm)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Trần Thị Mẹ Test" vào ô tìm kiếm
  4. Không click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chưa thay đổi, vẫn hiển thị toàn bộ TK như ban đầu

### TC_KH_DS_087 - Kiểm tra danh sách quay về trang 1 sau khi tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính, đang ở trang 3
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click số trang "3"
  4. Nhập "Test" vào ô tìm kiếm
  5. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả tìm kiếm hiển thị từ trang 1
- **Ghi chú:** Giả định hành vi chuẩn khi đổi điều kiện tìm kiếm

### TC_KH_DS_088 - Kiểm tra lọc Vai trò = Khách hàng (chính)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (có TK phụ), KH-B, KH-C
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Vai trò = "Khách hàng (chính)"
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị các dòng TK chính
  2. Không có TK phụ nào hiển thị dưới dạng dòng kết quả độc lập

### TC_KH_DS_089 - Kiểm tra lọc Vai trò = Khách hàng phụ

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai' và TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Vai trò = "Khách hàng phụ"
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả chỉ gồm các TK phụ ("Nguyễn Văn Bố Test", "Lê Thị Bà Test"...)
  2. TK chính không có TK phụ ("Phạm Thị Không Phụ") không xuất hiện
- **Ghi chú:** SRS chưa mô tả cách hiển thị TK phụ khi lọc (độc lập hay dưới TK chính mở rộng như quy tắc tìm kiếm) - cần BA xác nhận

### TC_KH_DS_090 - Kiểm tra lọc Trạng thái = Hoạt động

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (Hoạt động) và KH-C (Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Trạng thái = "Hoạt động"
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK có trạng thái "Hoạt động"
  2. "Hoàng Thị Khóa Test" không xuất hiện

### TC_KH_DS_091 - Kiểm tra lọc Trạng thái = Đã khóa

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (Hoạt động) và KH-C (Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Trạng thái = "Đã khóa"
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị TK có trạng thái "Đã khóa", gồm "Hoàng Thị Khóa Test"
  2. "Trần Thị Mẹ Test" không xuất hiện dưới dạng TK thỏa điều kiện
- **Ghi chú:** KH-A có TK phụ Đã khóa "Lê Thị Bà Test": cần BA xác nhận TK phụ này hiển thị thế nào khi lọc Đã khóa

### TC_KH_DS_092 - Kiểm tra lọc kết hợp Vai trò = Khách hàng (chính) và Trạng thái = Đã khóa (điều kiện VÀ)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc (kết hợp VÀ)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (chính, Hoạt động), KH-C (chính, Đã khóa), TK phụ "Lê Thị Bà Test" (Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Vai trò = "Khách hàng (chính)"
  4. Chọn Trạng thái = "Đã khóa"
  5. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Chỉ hiển thị TK chính có trạng thái Đã khóa ("Hoàng Thị Khóa Test")
  2. Không hiển thị TK chính Hoạt động và TK phụ Đã khóa

### TC_KH_DS_093 - Kiểm tra kết hợp từ khóa tìm kiếm và lọc Trạng thái (điều kiện VÀ)

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.2 Quy tắc lọc
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại KH-A (0901000001, Hoạt động) và KH-C (0901000003, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "090100000" vào ô tìm kiếm
  4. Chọn Trạng thái = "Hoạt động"
  5. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Kết quả gồm TK có SĐT chứa "090100000" VÀ trạng thái Hoạt động
  2. "Hoàng Thị Khóa Test" không xuất hiện

### TC_KH_DS_094 - Kiểm tra kết hợp điều kiện không có kết quả

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Danh sách và phân trang
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Không có TK chính nào trạng thái Đã khóa có SĐT chứa "0901000001"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "0901000001" vào ô tìm kiếm
  4. Chọn Trạng thái = "Đã khóa"
  5. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."

### TC_KH_DS_095 - Kiểm tra nút Xóa lọc enable khi chọn điều kiện Vai trò khác mặc định

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Vai trò = "Khách hàng (chính)"
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable

### TC_KH_DS_096 - Kiểm tra nút Xóa lọc enable khi chọn điều kiện Trạng thái khác mặc định

- **Nhóm:** Chức năng · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Chọn Trạng thái = "Đã khóa"
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable

### TC_KH_DS_097 - Kiểm tra nút Xóa lọc enable khi nhập từ khóa tìm kiếm

- **Nhóm:** Chức năng · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Test" vào ô tìm kiếm
- **Kết quả mong muốn:**
  1. Nút "Xóa lọc" chuyển sang trạng thái enable
- **Ghi chú:** Giả định từ khóa tìm kiếm được tính là 1 điều kiện khác mặc định

### TC_KH_DS_098 - Kiểm tra chức năng Xóa lọc đưa các điều kiện về mặc định

- **Nhóm:** Chức năng · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 Header #6
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Test" vào ô tìm kiếm
  4. Chọn Vai trò = "Khách hàng (chính)"
  5. Chọn Trạng thái = "Đã khóa"
  6. Click nút "Tìm kiếm"
  7. Click nút "Xóa lọc"
- **Kết quả mong muốn:**
  1. Ô tìm kiếm được xóa trống
  2. Vai trò về "Tất cả"
  3. Trạng thái về "Tất cả trạng thái"
  4. Danh sách hiển thị lại toàn bộ 45 TK chính (20/trang)
  5. Nút "Xóa lọc" trở về disable

### TC_KH_DS_099 - Kiểm tra TK chính mới đồng bộ từ MySpa hiển thị ở đầu danh sách

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.1 Điều kiện đặc biệt; srs_chung - Đồng bộ dữ liệu
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Môi trường test có kết nối đồng bộ MySpa
- **Bước kiểm thử:**
  1. Trên MySpa tạo hồ sơ mẹ "Bùi Thị Đồng Bộ" (SĐT 0901000010, Mã gia đình FAM-TEST-10) có 1 bé
  2. Chờ đồng bộ sang Web quản trị
  3. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  4. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. TK chính "Bùi Thị Đồng Bộ" hiển thị ở dòng đầu danh sách
  2. Mã gia đình "FAM-TEST-10", SĐT "0901000010" hiển thị đúng như MySpa
  3. Trạng thái "Hoạt động"
- **Ghi chú:** Cần môi trường MySpa test. SRS chưa nêu trạng thái mặc định của TK chính đồng bộ - giả định Hoạt động

### TC_KH_DS_100 - Kiểm tra cột Họ và tên bé cập nhật khi thông tin bé thay đổi trên MySpa

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Đồng bộ dữ liệu
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Phạm Thị Không Phụ' (SĐT 0901000002, Mã gia đình FAM-TEST-02, Hoạt động) không có TK phụ có bé "Phạm Bé Cũ"
- **Bước kiểm thử:**
  1. Trên MySpa đổi tên bé "Phạm Bé Cũ" thành "Phạm Bé Mới"
  2. Chờ đồng bộ
  3. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  4. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Dòng "Phạm Thị Không Phụ" hiển thị tag "Phạm Bé Mới", không còn "Phạm Bé Cũ"
- **Ghi chú:** Cần môi trường MySpa test

### TC_KH_DS_101 - Kiểm tra danh sách phản ánh thay đổi trạng thái do người dùng khác thực hiện sau khi tải lại

- **Nhóm:** Luồng nghiệp vụ · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS QLTK 2.1.2; SRS QLTK 2.5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động). Người dùng thứ 2 (sa2.test@momora.vn, Super Admin) đăng nhập ở trình duyệt khác
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Ở trình duyệt 2, người dùng sa2.test khóa TK "Trần Thị Mẹ Test"
  4. Ở trình duyệt 1, nhấn F5
- **Kết quả mong muốn:**
  1. Dòng "Trần Thị Mẹ Test" hiển thị trạng thái "Đã khóa" kèm chấm đỏ
  2. Menu Tác vụ của dòng có "Mở khóa tài khoản", "Xóa tài khoản"

### TC_KH_DS_102 - Kiểm tra thông báo khi máy chủ lỗi lúc tải danh sách

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Giả lập API danh sách khách hàng trả lỗi 500 (DevTools/Mock)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau." ở góc trên bên phải
  2. Toast tự đóng sau 3 giây

### TC_KH_DS_103 - Kiểm tra thông báo khi mất kết nối mạng lúc bấm Tìm kiếm

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Trung bình · **Tham chiếu:** srs_chung - Thông báo
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Ngắt kết nối mạng (DevTools > Network > Offline)
  4. Nhập "Test" vào ô tìm kiếm
  5. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Hiển thị toast "Đã có lỗi xảy ra. Vui lòng thử lại sau."
  2. Danh sách hiện tại không bị xóa trắng

### TC_KH_DS_104 - Kiểm tra hiển thị khi hệ thống chưa có dữ liệu khách hàng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Danh sách và phân trang
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống chưa có TK khách hàng nào
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
  2. Không hiển thị lỗi
- **Ghi chú:** SRS chưa có câu riêng cho trạng thái rỗng ban đầu - dùng câu chung (Q-15)

### TC_KH_DS_105 - Kiểm tra double click nút Tìm kiếm không làm trùng lặp kết quả

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.4 Header #7
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Trần Thị Mẹ Test" vào ô tìm kiếm
  4. Double click nhanh nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Danh sách chỉ hiển thị 1 dòng "Trần Thị Mẹ Test", không bị lặp dòng

### TC_KH_DS_106 - Kiểm tra nhấn F5 khi đang ở màn Danh sách khách hàng

- **Nhóm:** Ngoại lệ · **Ưu tiên:** Thấp · **Tham chiếu:** SRS QLTK 2.1.2
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "Trần" vào ô tìm kiếm, click "Tìm kiếm"
  4. Nhấn F5
- **Kết quả mong muốn:**
  1. Trang tải lại không lỗi, vẫn ở màn "Danh sách khách hàng"
  2. Người dùng vẫn giữ phiên đăng nhập
- **Ghi chú:** SRS chưa mô tả việc giữ điều kiện tìm kiếm sau F5

### TC_KH_DS_107 - Kiểm tra menu Tài khoản khách hàng hiển thị với vai trò có quyền Xem danh sách TK khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6; srs_chung - Bố cục
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản trên Sidebar
- **Kết quả mong muốn:**
  1. Menu con "Tài khoản khách hàng" hiển thị
  2. Click vào menu mở được màn "Danh sách khách hàng"

### TC_KH_DS_108 - Kiểm tra menu Tài khoản khách hàng bị ẩn với vai trò không có quyền Xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6; srs_chung - Bố cục
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Không KH' không được cấp quyền nào thuộc nhóm Quản lý tài khoản khách hàng (kh.khong@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.khong@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị menu con "Tài khoản khách hàng"

### TC_KH_DS_109 - Kiểm tra chặn truy cập trực tiếp URL Danh sách khách hàng khi không có quyền Xem

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #6
- **Tiền điều kiện:** Người dùng kh.khong@momora.vn không có quyền Xem TK khách hàng. Biết URL màn Danh sách khách hàng
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.khong@momora.vn
  2. Nhập trực tiếp URL màn Danh sách khách hàng vào thanh địa chỉ
- **Kết quả mong muốn:**
  1. Không hiển thị dữ liệu danh sách khách hàng
  2. Hệ thống chặn truy cập (chuyển về Trang chủ hoặc hiển thị thông báo không có quyền)
- **Ghi chú:** SRS chưa mô tả màn/thông báo khi không có quyền - cần BA xác nhận

### TC_KH_DS_110 - Kiểm tra nút Thêm tài khoản người thân bị ẩn với vai trò không có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 Header #2; Ma trận #7
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị nút "Thêm tài khoản người thân"

### TC_KH_DS_111 - Kiểm tra nút Thêm tài khoản người thân hiển thị với vai trò có quyền Thêm

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.4 Header #2; Ma trận #7
- **Tiền điều kiện:** Vai trò tùy chỉnh 'VT Thêm KH' được cấp quyền Xem và Thêm tài khoản khách hàng (kh.them@momora.vn)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.them@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Hiển thị nút "Thêm tài khoản người thân"

### TC_KH_DS_112 - Kiểm tra mục Chỉnh sửa trong menu Tác vụ bị ẩn khi không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #8
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Chỉnh sửa"
- **Ghi chú:** Nếu vai trò không còn tác vụ nào thì icon (⋮) được ẩn - cần BA xác nhận

### TC_KH_DS_113 - Kiểm tra icon Chỉnh sửa trên dòng TK phụ bị ẩn khi không có quyền Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #8
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng TK phụ không hiển thị icon Chỉnh sửa

### TC_KH_DS_114 - Kiểm tra mục Khóa tài khoản bị ẩn khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #9
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Khóa tài khoản"

### TC_KH_DS_115 - Kiểm tra icon Khóa/Mở khóa trên dòng TK phụ bị ẩn khi không có quyền Khóa/Mở khóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Dòng "Nguyễn Văn Bố Test" không hiển thị icon Khóa
  2. Dòng "Lê Thị Bà Test" không hiển thị icon Mở khóa

### TC_KH_DS_116 - Kiểm tra mục Xóa tài khoản bị ẩn khi không có quyền Xóa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** srs_chung - Bố cục; Ma trận #10
- **Tiền điều kiện:** Người dùng có vai trò tùy chỉnh 'VT Xem KH' chỉ được cấp quyền "Xem danh sách và chi tiết tài khoản khách hàng" (kh.xem@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google kh.xem@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Xóa tài khoản"

### TC_KH_DS_117 - Kiểm tra vai trò CSKH mặc định xem được danh sách và có tác vụ Chỉnh sửa

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** SRS QLTK 2.1.1, 2.3.1, 2.4.1; Ma trận #6-8
- **Tiền điều kiện:** Người dùng có vai trò mặc định CSKH (cskh.test@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Mở được màn "Danh sách khách hàng"
  2. Hiển thị nút "Thêm tài khoản người thân"
  3. Menu Tác vụ có mục "Chỉnh sửa"

### TC_KH_DS_118 - Kiểm tra vai trò CSKH mặc định với tác vụ Khóa tài khoản

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #9; SRS QLTK 2.5.1
- **Tiền điều kiện:** Người dùng có vai trò mặc định CSKH (cskh.test@momora.vn). Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ có mục "Khóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp CSKH quyền Khóa/Mở khóa TK KH; SRS 2.5.1 ghi tác nhân chỉ Super Admin

### TC_KH_DS_119 - Kiểm tra vai trò CSKH mặc định không có tác vụ Xóa tài khoản

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #10; SRS QLTK 2.7.1
- **Tiền điều kiện:** Người dùng có vai trò mặc định CSKH (cskh.test@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google cskh.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Menu Tác vụ không có mục "Xóa tài khoản"

### TC_KH_DS_120 - Kiểm tra vai trò IT vận hành mặc định với danh sách và các tác vụ

- **Nhóm:** Phân quyền · **Ưu tiên:** Cao · **Tham chiếu:** Ma trận #6-10; SRS QLTK 2.1.1
- **Tiền điều kiện:** Người dùng có vai trò mặc định IT vận hành (it.test@momora.vn). Tồn tại TK chính 'Hoàng Thị Khóa Test' (SĐT 0901000003, Mã gia đình FAM-TEST-03, Đã khóa)
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google it.test@momora.vn
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (⋮) trên dòng "Hoàng Thị Khóa Test"
- **Kết quả mong muốn:**
  1. Mở được màn "Danh sách khách hàng"
  2. Menu Tác vụ có "Chỉnh sửa", "Mở khóa tài khoản", "Xóa tài khoản"
- **Ghi chú:** Chờ xác nhận Q-01: ma trận cấp IT vận hành quyền Thêm/Sửa/Khóa/Xóa TK KH; SRS chỉ ghi Super Admin/CSKH

### TC_KH_DS_121 - Kiểm tra tài khoản chưa có vai trò không thấy menu Tài khoản khách hàng

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Đăng nhập 1.1.2
- **Tiền điều kiện:** TK nhân viên nv.moi@momora.vn vừa tự tạo khi đăng nhập lần đầu, chưa có vai trò
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google nv.moi@momora.vn
  2. Quan sát Sidebar
- **Kết quả mong muốn:**
  1. Không hiển thị menu "Tài khoản khách hàng"
  2. Trang chủ hiển thị "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên."

### TC_KH_DS_122 - Kiểm tra quyền Xem bị thu hồi có hiệu lực khi người dùng tải lại trang

- **Nhóm:** Phân quyền · **Ưu tiên:** Trung bình · **Tham chiếu:** SRS Vai trò 4.1 (quyền mới có hiệu lực khi tải lại trang)
- **Tiền điều kiện:** Vai trò 'VT Xem KH' của kh.xem@momora.vn đang có quyền Xem TK khách hàng; người dùng đang mở màn Danh sách khách hàng
- **Bước kiểm thử:**
  1. Đăng nhập bằng kh.xem@momora.vn, mở màn Danh sách khách hàng
  2. Super Admin bỏ quyền "Xem danh sách và chi tiết tài khoản khách hàng" của vai trò 'VT Xem KH' và Lưu
  3. Người dùng kh.xem nhấn F5
- **Kết quả mong muốn:**
  1. Menu "Tài khoản khách hàng" bị ẩn
  2. Người dùng không còn xem được danh sách khách hàng

### TC_KH_DS_123 - Kiểm tra truy cập URL Danh sách khách hàng khi chưa đăng nhập

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** SRS Đăng nhập 1.1
- **Tiền điều kiện:** Người dùng chưa đăng nhập. Biết URL màn Danh sách khách hàng
- **Bước kiểm thử:**
  1. Mở trình duyệt ở chế độ ẩn danh
  2. Nhập trực tiếp URL màn Danh sách khách hàng
- **Kết quả mong muốn:**
  1. Hệ thống chuyển về màn hình Đăng nhập
  2. Không hiển thị dữ liệu khách hàng

### TC_KH_DS_124 - Kiểm tra nhập mã script (XSS) vào ô tìm kiếm

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan mục 2 bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "<script>alert('xss')</script>" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không có hộp thoại alert nào bật lên
  2. Chuỗi được xử lý như văn bản thường; vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."

### TC_KH_DS_125 - Kiểm tra nhập chuỗi SQL injection vào ô tìm kiếm

- **Nhóm:** Bảo mật · **Ưu tiên:** Cao · **Tham chiếu:** huong-dan mục 2 bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "' OR '1'='1" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Không trả về toàn bộ danh sách
  2. Vùng danh sách hiển thị "Không có dữ liệu thỏa mãn điều kiện tìm kiếm."
  3. Không hiển thị lỗi hệ thống/SQL

### TC_KH_DS_126 - Kiểm tra ký tự đại diện "%" trong ô tìm kiếm không trả về toàn bộ dữ liệu

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** huong-dan mục 2 bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hệ thống có 45 TK chính
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Nhập "%" vào ô tìm kiếm
  4. Click nút "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Chỉ hiển thị TK có Họ tên/SĐT/Mã gia đình chứa ký tự "%" (nếu không có: "Không có dữ liệu thỏa mãn điều kiện tìm kiếm.")

### TC_KH_DS_127 - Kiểm tra Họ và tên chứa thẻ HTML được hiển thị dạng văn bản

- **Nhóm:** Bảo mật · **Ưu tiên:** Trung bình · **Tham chiếu:** huong-dan mục 2 bước 5
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Hồ sơ đồng bộ từ MySpa có Họ và tên mẹ chứa thẻ HTML "<b>Mẹ HTML</b>"
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
- **Kết quả mong muốn:**
  1. Họ và tên hiển thị nguyên văn "<b>Mẹ HTML</b>" dạng text, không bị render thành chữ đậm
  2. Không thực thi mã
- **Ghi chú:** Cần chuẩn bị dữ liệu qua MySpa test hoặc DB

### TC_KH_DS_128 - Kiểm tra hiển thị màn Danh sách khách hàng ở độ phân giải 1440px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường (tối thiểu 1440px)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Màn hình độ phân giải chiều ngang 1440px
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng hiển thị đầy đủ, không chồng lấn
  2. Không xuất hiện thanh cuộn ngang của trang

### TC_KH_DS_129 - Kiểm tra hiển thị màn Danh sách khách hàng ở độ phân giải 1920px

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường (tối thiểu 1440px)
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Màn hình độ phân giải chiều ngang 1920px
- **Bước kiểm thử:**
  1. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  2. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  3. Click icon (+) trên dòng "Trần Thị Mẹ Test"
- **Kết quả mong muốn:**
  1. Bố cục header, bộ lọc, bảng hiển thị đầy đủ, không chồng lấn
  2. Không xuất hiện thanh cuộn ngang của trang

### TC_KH_DS_130 - Kiểm tra màn Danh sách khách hàng trên trình duyệt Google Chrome

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Trình duyệt Google Chrome phiên bản mới nhất
- **Bước kiểm thử:**
  1. Mở Google Chrome
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  5. Nhập "Trần" vào ô tìm kiếm, click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Màn hình hiển thị đúng như thiết kế
  2. Click (+) hiển thị các dòng TK phụ; tìm kiếm trả về cùng kết quả như trên Google Chrome với cùng dữ liệu test

### TC_KH_DS_131 - Kiểm tra màn Danh sách khách hàng trên trình duyệt Microsoft Edge

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Trình duyệt Microsoft Edge phiên bản mới nhất
- **Bước kiểm thử:**
  1. Mở Microsoft Edge
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  5. Nhập "Trần" vào ô tìm kiếm, click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Màn hình hiển thị đúng như thiết kế
  2. Click (+) hiển thị các dòng TK phụ; tìm kiếm trả về cùng kết quả như trên Google Chrome với cùng dữ liệu test

### TC_KH_DS_132 - Kiểm tra màn Danh sách khách hàng trên trình duyệt Mozilla Firefox

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Trình duyệt Mozilla Firefox phiên bản mới nhất
- **Bước kiểm thử:**
  1. Mở Mozilla Firefox
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  5. Nhập "Trần" vào ô tìm kiếm, click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Màn hình hiển thị đúng như thiết kế
  2. Click (+) hiển thị các dòng TK phụ; tìm kiếm trả về cùng kết quả như trên Google Chrome với cùng dữ liệu test

### TC_KH_DS_133 - Kiểm tra màn Danh sách khách hàng trên trình duyệt Safari

- **Nhóm:** Tương thích · **Ưu tiên:** Thấp · **Tham chiếu:** srs_chung - Môi trường
- **Tiền điều kiện:** Người dùng có vai trò Super Admin (sa.test@momora.vn), trạng thái Hoạt động. Tồn tại TK chính 'Trần Thị Mẹ Test' (SĐT 0901000001, Mã gia đình FAM-TEST-01, Mã KH KH-TEST-01, Phòng 201, Hoạt động) có 2 TK phụ: 'Nguyễn Văn Bố Test' (0902000001, Bố, Hoạt động) và 'Lê Thị Bà Test' (0902000002, Bà ngoại, Đã khóa); 2 bé 'Nguyễn Bé Một', 'Nguyễn Bé Hai'. Trình duyệt Safari phiên bản mới nhất
- **Bước kiểm thử:**
  1. Mở Safari
  2. Đăng nhập Web quản trị Momora bằng tài khoản Google của Super Admin (sa.test@momora.vn)
  3. Click menu Quản lý tài khoản > Tài khoản khách hàng trên Sidebar
  4. Click icon (+) trên dòng "Trần Thị Mẹ Test"
  5. Nhập "Trần" vào ô tìm kiếm, click "Tìm kiếm"
- **Kết quả mong muốn:**
  1. Màn hình hiển thị đúng như thiết kế
  2. Click (+) hiển thị các dòng TK phụ; tìm kiếm trả về cùng kết quả như trên Google Chrome với cùng dữ liệu test
