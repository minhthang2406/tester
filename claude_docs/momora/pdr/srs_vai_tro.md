# SRS - Quản lý vai trò

> Nguồn: `docs/web_momora_quan_ly_vai_tro.docx` (v1 - 13/10/2026). Quy tắc chung xem `srs_chung.md`.
> **Tác nhân trong SRS: Super Admin.** Ma trận cho IT vận hành quyền Xem danh sách vai trò → Q-01.

## Danh sách chức năng
Xem danh sách · Xem chi tiết · Thêm · Chỉnh sửa (mô tả, tên, phân quyền) · Xóa

## 0. Vai trò mặc định [Nguồn - mục 1.1]

| Vai trò | Quyền | Sửa tên | Sửa mô tả | Sửa phân quyền | Xóa |
|---|---|---|---|---|---|
| Super Admin | Luôn toàn bộ quyền nhân viên | Không | Có | **Không** | Không |
| Khách hàng (chính) | Luôn toàn bộ quyền App KH | Không | Có | Không | Không |
| Khách hàng (người thân) | Một số quyền App KH | Không | Có | **Mục 1.1: Có; mục 4.1: Không** → Q-04 | Không |

## 1. Danh sách vai trò

- Sidebar "Quản lý vai trò".
- Click "Thêm vai trò" → màn/drawer Thêm (SRS không thống nhất → Q-08). Click tên hoặc icon "Sửa" → Chi tiết vai trò. Icon "Xóa" → popup xác nhận (mục 5 lại nói "Xóa vai trò" nằm trong **menu tác vụ**).
- Mô tả tối đa **2 dòng**, tràn "…", tooltip đầy đủ.
- Avatar tài khoản thuộc vai trò: tối đa **5** + "+N"; tooltip danh sách họ tên (tối đa **10** tên).
- Mới tạo ở đầu; 20/trang (10/20/50/100).
- Không có tìm kiếm / lọc.

| Cột | Mô tả |
|---|---|
| Tên vai trò | Hyperlink → Chi tiết |
| Mô tả | 2 dòng + tooltip |
| Số quyền | "[N] Quyền" = tổng quyền đang bật |
| Tài khoản | Avatar tối đa 5 + "+N" |

- Nút "Thêm vai trò" hiển thị khi có quyền Thêm.

## 2. Chi tiết vai trò

- Tên vai trò (max 50, không trùng; read-only với vai trò mặc định), Mô tả (max 255).
- Danh sách quyền theo nhóm: **dòng nhóm in hoa, nền xám**, checkbox nhóm 3 trạng thái (tất cả / không / một phần); dòng quyền có checkbox.
- Icon "Chỉnh sửa" → chuyển sang chế độ sửa; icon "Xóa" → popup.
- Hủy / Lưu: enable khi có thay đổi.

## 3. Thêm vai trò

- Danh sách quyền hiển thị theo nhóm, **mặc định tất cả không chọn**.
- **Một vai trò chỉ chọn quyền trong nhóm quyền nhân viên HOẶC nhóm quyền App Khách hàng, không được cả 2.** (SRS chưa nói UI chặn thế nào → Q-21)
- Tên không trùng (không phân biệt hoa/thường; trim).

| Trường | Bắt buộc | Quy tắc |
|---|---|---|
| Tên vai trò | x | Placeholder "Nhập tên vai trò". Max 50. Không trùng |
| Mô tả vai trò | | Placeholder "Nhập mô tả ở đây". Max 255, **có bộ đếm ký tự** |
| Danh sách quyền | x | Checkbox nhóm chọn/bỏ cả nhóm; trạng thái một phần. **Chọn bất kỳ quyền thao tác → tự chọn quyền Xem danh sách của nhóm; bỏ Xem danh sách → bỏ toàn bộ quyền của nhóm** |
| Hủy / X | | Về Quản lý vai trò, không lưu |
| Lưu | | Kiểm tra và lưu |

**Thông báo lỗi**
- "Tên vai trò không được để trống."
- "Tên vai trò không được vượt quá 50 ký tự."
- "Tên vai trò đã tồn tại."
- "Mô tả vai trò không được vượt quá 255 ký tự."
- Chưa chọn quyền: inline dưới Danh sách phân quyền "Vui lòng chọn ít nhất 1 quyền."

**Thành công:** toast "Thêm vai trò thành công.", tải lại Quản lý vai trò, vai trò mới ở đầu danh sách **và xuất hiện trong dropdown Vai trò của drawer Thêm/Sửa nhân viên**.

## 4. Chỉnh sửa vai trò

- Vào từ icon "Chỉnh sửa" ở danh sách, hoặc "Chỉnh sửa" ở Chi tiết.
- Sửa Tên (không phải vai trò mặc định), Mô tả, quyền. Kiểm tra như Thêm; **kiểm tra trùng loại trừ chính vai trò đang sửa**.
- Thành công: toast "Cập nhật vai trò thành công.", tải lại Chi tiết, cập nhật Số quyền ở danh sách.
- Không có quyền nào: **toast** "Vai trò phải có ít nhất 1 quyền." (Thêm mới thì báo inline, Sửa thì báo toast.)
- **Quyền mới áp dụng cho mọi tài khoản thuộc vai trò, có hiệu lực khi tài khoản đó tải lại trang hoặc chuyển màn kế tiếp; menu/nút hiện hoặc ẩn theo quyền mới.**
- Ngoại lệ:
  - Vai trò đã bị xóa trước khi lưu → toast "Vai trò không còn tồn tại." và tải lại.
  - Rời màn khi có thay đổi chưa lưu → popup "Dữ liệu chưa được lưu. Bạn có chắc chắn muốn thoát không?"
- Ma trận: phân quyền **không áp dụng cho vai trò của chính người dùng** (SRS không có) → Q-03.

## 5. Xóa vai trò

- Không xóa Super Admin, Khách hàng (mục "Xóa vai trò" bị ẩn).
- **Không xóa vai trò đang gán cho ≥1 tài khoản (kể cả TK Đã khóa)** → toast: "Không thể xóa vai trò [Tên vai trò] vì đang được gán cho [N] tài khoản. Vui lòng chuyển các tài khoản sang vai trò khác trước khi xóa." và dừng.
- Không có tài khoản → popup "Xóa vai trò" (icon thùng rác đỏ): "Bạn có chắc chắn muốn xóa vai trò [Tên vai trò]? Vai trò đã xóa sẽ không thể khôi phục." Nút "Hủy" / "Xóa vai trò" (đỏ).
- Xác nhận: toast "Xóa vai trò thành công.", tải lại. Hủy / X: đóng, không xóa.
- [Phân tích] Tài khoản tự tạo "chưa có vai trò" và tài khoản đã xóa có tính vào [N] không?
