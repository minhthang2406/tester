# SRS - Quản lý tài khoản khách hàng

> Nguồn: `docs/web_momora_quan_ly_tk.docx` (v1 - 13/10/2026), phần 2. Quy tắc chung xem `srs_chung.md`.

## Danh sách chức năng
Xem danh sách · Xem chi tiết · Thêm TK phụ (người thân) · Chỉnh sửa · Khóa · Mở khóa · Xóa

## 0. Quy tắc nghiệp vụ cốt lõi [Nguồn]

| # | Quy tắc |
|---|---|
| R1 | **TK chính (Mẹ) đồng bộ từ MySpa, không tạo mới trên Web.** Web chỉ tạo **TK phụ**. |
| R2 | Mỗi **Mã gia đình chỉ có 1 TK chính** (không tính TK đã xóa). |
| R3 | Mỗi **TK chính liên kết tối đa 5 TK phụ**. |
| R4 | Mỗi **TK phụ liên kết tối đa 3 TK chính**. |
| R5 | TK phụ **bắt buộc** có ít nhất 1 liên kết; TK chính không bắt buộc có TK phụ. |
| R6 | TK phụ mới **kế thừa toàn bộ camera, khung giờ, thời hạn** đang gán cho TK chính (nếu có), nhận Mã gia đình của TK chính. |
| R7 | Đổi liên kết: TK phụ nhận Mã gia đình + quyền camera của TK chính mới, **mất quyền camera của TK chính cũ**. |
| R8 | **Khóa / Mở khóa / Xóa TK chính → toàn bộ TK phụ liên kết bị áp dụng theo.** |
| R9 | Xóa chỉ áp dụng TK **Đã khóa**. |
| R10 | SĐT và Vai trò (chính/phụ) **không sửa được**. SĐT TK phụ không trùng với TK khách khác. |
| R11 | Thông tin bé lấy từ MySpa, chỉ hiển thị. |
| R12 | Mối quan hệ trong gia đình: **Bố, Bà ngoại, Ông ngoại, Bà nội, Ông nội**. |

- Ma trận phân quyền thêm: gỡ liên kết người thân → **TK người thân bị khóa, mất quyền xem camera**; chỉ xóa TK chính khi **không còn người thân liên kết** (mâu thuẫn R8) → Q-02, Q-05.
- [Phân tích] R4 + R8: TK phụ liên kết 3 TK chính, khóa/xóa 1 TK chính thì TK phụ có bị khóa/xóa luôn không (vẫn còn 2 TK chính khác)? → Q-06.

## 1. Danh sách khách hàng

- **Tác nhân:** Super Admin, CSKH, IT vận hành (có quyền Xem).
- Nhóm theo TK chính; TK phụ hiện bên dưới khi mở rộng. **Phân trang tính theo dòng TK chính**; TK phụ không tính vào số bản ghi/trang.
- Icon mở rộng (+) / thu gọn (–): **mặc định thu gọn**; **chỉ hiện khi TK chính có ≥1 TK phụ** (Figma hiện ở mọi dòng).
- Click Họ tên hoặc icon Xem chi tiết → màn Chi tiết (**chỉ TK chính**).
- Icon Tác vụ (⋮): Hoạt động → Chỉnh sửa, Khóa; Đã khóa → Chỉnh sửa, Mở khóa, Xóa.

### Tìm kiếm / lọc
- Tìm theo **Họ tên, SĐT, Mã gia đình** (chứa chuỗi, không phân biệt hoa/thường, dấu). Max 100 ký tự.
- **TK phụ khớp → hiện TK chính của nó ở trạng thái mở rộng.**
- Lọc Vai trò: Tất cả / Khách hàng (chính) / Khách hàng (phụ). Lọc Trạng thái: Tất cả / Hoạt động / Đã khóa.
- **Kết hợp điều kiện bằng VÀ.** Xóa lọc enable khi có ≥1 điều kiện khác mặc định. Nút Tìm kiếm để bắt đầu tìm.

### Bảng TK chính

| Cột | Mô tả |
|---|---|
| Mở rộng/Thu gọn | |
| Họ và tên | Avatar + Họ tên + Mã KH + Phòng (nếu có). Hyperlink → Chi tiết |
| Mã gia đình | |
| SĐT | |
| Họ và tên bé | Mỗi bé 1 tag; tràn cột → "+N", tooltip đầy đủ |
| Trạng thái | Hoạt động (chấm xanh) / Đã khóa (chấm đỏ) |
| Xem chi tiết (icon) | |
| Tác vụ mở rộng (icon) | |
| Phân trang | 20 |

### Bảng TK phụ (dòng con, thụt lề)

| Cột | Mô tả |
|---|---|
| Họ và tên | Avatar + Họ tên + Mã KH |
| SĐT | |
| Mối quan hệ | Bố / Bà ngoại / Ông ngoại / Bà nội / Ông nội |
| Trạng thái | |
| Icon Chỉnh sửa / Khóa-Mở khóa / Xóa (Xóa chỉ khi Đã khóa) | |

- Nút thêm: SRS lúc gọi "Thêm khách hàng", lúc "Thêm tài khoản người thân" (Figma: "Thêm tài khoản người thân") → Q-18. Hiện khi có quyền Thêm TK khách hàng.
- Figma có checkbox chọn hàng loạt; SRS chỉ nhắc chọn hàng loạt ở chức năng Khóa.

## 2. Chi tiết tài khoản khách hàng (chỉ TK chính)

- **Tác nhân:** Super Admin, CSKH, IT vận hành.
- Header: Ảnh đại diện (không có → avatar chữ viết tắt), Họ tên, Mã gia đình; nút **Chỉnh sửa**, **Khóa/Mở khóa**, **Xóa** (chỉ khi Đã khóa). Nút chỉ hiện khi có quyền.
- **Khối Thông tin tài khoản:** Họ tên; SĐT (icon copy); Email (icon copy); Vai trò "Khách hàng (Chính)" / "Khách hàng (Người thân)"; Trạng thái (toggle).
- **Khối Tài khoản liên kết:** mỗi dòng avatar chữ tắt, Họ tên, SĐT, mối quan hệ. Không có → "Chưa có tài khoản liên kết."
- **Khối Thông tin bé:** Họ tên, Mã KH, Ngày sinh (DD/MM/YYYY), Giới tính (Nam/Nữ), Mã nôi, Vị trí, Camera kết nối (camera đang gán trong thời hạn; không có → "-"; "Xem cam" mở popup live).
- Figma: có **tab "Thông tin" và tab "Camera"**, breadcrumb, SĐT dạng "+84…", bé có thể có nhiều camera (CAM01 [1], [2]), link "Vị trí nôi"; các frame Gỡ cam / Đổi cam → thuộc chức năng Gán camera (chưa có SRS).

## 3. Thêm tài khoản người thân (TK phụ)

- **Tác nhân:** Super Admin, CSKH (ma trận: thêm IT vận hành).
- Drawer "Thêm tài khoản người thân". Thành công: toast **"Thêm tài khoản thành công."**, đóng drawer, tải lại màn đang mở; TK **Hoạt động**, ở đầu danh sách; ghi Người tạo, Thời gian tạo; áp dụng R6.

| # | Trường | Bắt buộc | Quy tắc / lỗi |
|---|---|---|---|
| 2 | Vai trò hệ thống | x (read-only) | Mặc định "Khách hàng (người thân)" |
| 3 | Họ và tên | x | Max **100**; **chỉ chữ cái (có dấu) và khoảng trắng**. "Họ và tên không được để trống." / "Họ và tên không được vượt quá 100 ký tự." (thiếu câu lỗi cho ký tự không hợp lệ) |
| 4 | Số điện thoại | x | 10 số, bắt đầu 0; không trùng TK khách khác. "Số điện thoại không được để trống." / "Số điện thoại không hợp lệ. Vui lòng nhập 10 chữ số, bắt đầu bằng số 0." / "Số điện thoại đã được sử dụng cho tài khoản khác." |
| 5 | Email | | Đúng định dạng. "Email không hợp lệ." |
| 6 | Liên kết với tài khoản chính | x | Combobox tìm theo tên/SĐT/Mã gia đình; **gợi ý sau ≥2 ký tự, tối đa 10 kết quả, chỉ TK chính Hoạt động**; mỗi dòng Họ tên + SĐT; chọn 1. "Vui lòng chọn tài khoản chính để liên kết." TK chính đã đủ 5: "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân." (inline dưới trường Liên kết) |
| - | Mối quan hệ | ? | Có trong luồng (chọn cho từng TK chính đã chọn), **không có trong bảng trường** → Q-19 |
| 7 | Hủy / X | | Đóng drawer |
| 8 | Lưu | | **Enable khi có ≥1 thay đổi** |

## 4. Chỉnh sửa tài khoản khách hàng

- **Tác nhân:** Super Admin, CSKH (ma trận: thêm IT vận hành).
- Mở từ icon Sửa ở danh sách hoặc nút "Chỉnh sửa" ở Chi tiết.
- Phụ đề: "Áp dụng cho tài khoản [Họ và tên] ([SĐT])" + tag Mã gia đình (bảng trường ghi "([Tên đăng nhập]) – Mã gia đình").
- Sửa được: Họ tên, Email, Liên kết. **Không sửa SĐT, Vai trò.**

**Đang sửa TK chính**
- Khối "Tài khoản phụ được liên kết": Avatar + Họ tên + SĐT + Mối quan hệ, icon gỡ/thêm. Không bắt buộc có TK phụ.
- Tìm và chọn TK người thân. Nếu người thân đang liên kết TK chính khác → popup: "Tài khoản [Họ và tên] đang liên kết với tài khoản chính [Họ và tên TK chính]. Bạn có muốn thêm liên kết với tài khoản hiện tại không?" ("Đồng ý" thêm / "Hủy" bỏ chọn).
- Đủ **5** TK phụ: ô tìm kiếm **disable**, tooltip "Tài khoản chính đã liên kết tối đa 5 tài khoản người thân."

**Đang sửa TK phụ** (Figma: drawer "Chỉnh sửa tài khoản người thân")
- Trường "Liên kết với tài khoản chính" hiện các TK chính hiện tại: Avatar + Họ tên + SĐT + Mã gia đình + **Mối quan hệ riêng cho từng TK chính**, icon gỡ. **Bắt buộc ≥1 liên kết.**
- Thêm TK chính khác, cùng popup xác nhận như trên.
- Đủ **3** TK chính: ô tìm kiếm **disable**, tooltip "Tài khoản phụ đã liên kết tối đa 3 tài khoản chính." (Figma có dòng gợi ý "Liên kết tối đa đến 3 tài khoản chính".)

- Tìm kiếm tài khoản liên kết chỉ trả về TK **Hoạt động**.
- Kiểm tra như Thêm TK phụ; lỗi inline, không lưu. Lưu enable khi có ≥1 thay đổi.
- Hợp lệ: toast **"Cập nhật tài khoản thành công."**, đóng drawer, tải lại; áp dụng R7 nếu đổi liên kết.
- Ngoại lệ: TK đã bị xóa trước khi lưu → toast **"Tài khoản không còn tồn tại."** và tải lại danh sách.

## 5. Khóa tài khoản khách hàng

- SRS ghi tác nhân Super Admin (ma trận: Super Admin, IT, CSKH). Điều kiện đầu vào ghi nhầm "màn hình Danh sách nhân viên".
- Từ: icon Khóa (chỉ TK Hoạt động), chọn hàng loạt → "Khóa tài khoản", hoặc nút ở Chi tiết.
- Kết quả: Hoạt động → Đã khóa; phiên đang đăng nhập (App) bị hủy ở thao tác kế tiếp; **TK chính → TK phụ liên kết bị khóa theo.**

| Trường hợp | Nội dung popup |
|---|---|
| 1 TK chính | "Bạn có chắc chắn muốn khóa tài khoản [Họ và tên (SĐT)]? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống.Tài khoản liên kết với tài khoản này cũng sẽ bị khóa." |
| Nhiều TK chính | "Bạn có chắc chắn muốn khóa [số lượng] tài khoản? Tài khoản liên kết với các tài khoản này cũng sẽ bị khóa." |
| 1 TK phụ | "Bạn có chắc chắn muốn khóa tài khoản [Họ và tên (SĐT)]? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống." |
| Nhiều TK phụ | "Bạn có chắc chắn muốn khóa [số lượng] tài khoản? Sau khi khóa, người dùng sẽ không thể đăng nhập vào hệ thống." |

- [Phân tích] Chọn hàng loạt lẫn cả TK chính và TK phụ thì hiện popup nào? → Q-20.

## 6. Mở khóa tài khoản khách hàng

- Icon/nút chỉ hiện với TK Đã khóa. Từ danh sách hoặc Chi tiết. **TK chính → TK phụ mở khóa theo.**
- 1 TK phụ: "Bạn có chắc chắn muốn mở khóa tài khoản [Họ và tên (SĐT)]?"
- 1 TK chính: "… Tài khoản liên kết với tài khoản này cũng sẽ được mở khóa."
- [Phân tích] TK phụ bị khóa riêng trước khi khóa TK chính → mở khóa TK chính có mở luôn TK phụ đó không? → Q-06.

## 7. Xóa tài khoản khách hàng

- Chỉ TK Đã khóa. Từ danh sách hoặc Chi tiết. **TK chính → TK phụ bị xóa theo** (mâu thuẫn ma trận → Q-02).
- 1 TK phụ: "Bạn có chắc chắn muốn xóa tài khoản [Họ và tên (SĐT)]? Tài khoản đã xóa sẽ không thể khôi phục."
- 1 TK chính: "… Tài khoản liên kết với tài khoản này cũng sẽ bị xóa. Tài khoản đã xóa sẽ không thể khôi phục."
- [Phân tích] Xóa TK chính thì Mã gia đình đó có nhận TK chính mới từ MySpa không (R2 "không tính TK đã xóa")?
