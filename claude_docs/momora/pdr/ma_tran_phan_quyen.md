# Ma trận phân quyền - Momora

> Nguồn: `docs/ma_tran_phan_quyen.xlsx`, sheet "Ma trận phân quyền", phiên bản **v1 - 12/10/2026**.
> x = được cấp quyền. Trong file gốc: ô nền vàng là ô được chỉnh sửa, ô nền xám là ô cố định.
> **Lưu ý:** file dùng tên vai trò cũ "Nhân viên IT", "Lễ tân". Theo SRS v1.2: **Nhân viên IT = IT vận hành**, **Lễ tân = CSKH**.

## 1. Quyền theo vai trò

| # | Nhóm quyền | Quyền | Super Admin | IT vận hành | CSKH | KH (chính) | KH (người thân) | Ràng buộc / ghi chú |
|---|---|---|:-:|:-:|:-:|:-:|:-:|---|
| 1 | QL TK nhân viên | Xem danh sách và chi tiết TK NV | x | x | | | | |
| 2 | | Thêm TK NV | x | x | | | | Tên đăng nhập (email) duy nhất toàn hệ thống |
| 3 | | Chỉnh sửa TK NV | x | x | | | | Không tự đổi vai trò của chính mình; không đổi vai trò Super Admin hoạt động cuối cùng |
| 4 | | Khóa / Mở khóa TK NV | x | x | | | | Không khóa chính mình; không khóa Super Admin hoạt động cuối cùng |
| 5 | | Xóa TK NV | x | x | | | | Chỉ xóa TK Đã khóa |
| 6 | QL TK khách hàng | Xem danh sách và chi tiết TK KH | x | x | x | | | |
| 7 | | Thêm TK KH (chính, người thân) | x | x | x | | | TK chính phải khớp hồ sơ MySpa theo SĐT; tối đa 5 người thân/TK chính |
| 8 | | Chỉnh sửa TK KH | x | x | x | | | Gỡ liên kết người thân → TK người thân bị khóa, mất quyền xem camera |
| 9 | | Khóa / Mở khóa TK KH | x | x | x | | | Khóa TK chính → khóa toàn bộ người thân cùng Mã gia đình |
| 10 | | Xóa TK KH | x | x | | | | Chỉ xóa TK Đã khóa; TK chính không còn người thân liên kết |
| 11 | QL vai trò | Xem danh sách vai trò | x | x | | | | |
| 12 | | Thêm vai trò | x | | | | | Tên vai trò duy nhất, không trùng tên vai trò hệ thống |
| 13 | | Chỉnh sửa mô tả vai trò | x | | | | | Không đổi tên vai trò Super Admin, Khách hàng |
| 14 | | Phân quyền cho vai trò | x | | | | | Không áp dụng cho Super Admin, Khách hàng và vai trò của chính người dùng |
| 15 | | Xóa vai trò | x | | | | | Chỉ vai trò không gán cho tài khoản nào; không xóa Super Admin, Khách hàng |
| 16 | QL camera | Xem danh sách và chi tiết camera | x | x | x | | | |
| 17 | | Xem trực tiếp camera | x | x | x | | | Không bị giới hạn khung giờ/thời hạn của KH; **tự dừng sau 10 phút xem liên tục** |
| 18 | | Thêm camera | x | x | | | | Tên camera, Mã thiết bị duy nhất |
| 19 | | Chỉnh sửa thông tin camera | x | x | x | | | Chỉ chọn Active/Bảo trì (Offline do hệ thống xác định). Người có quyền này nhận thông báo camera mất kết nối |
| 20 | | Xem sơ đồ camera | x | x | x | | | |
| 21 | Gán camera | Xem cấu hình gán camera | x | x | x | | | |
| 22 | | Cấu hình xem camera (gán/gỡ, khung giờ, thời hạn) | x | x | x | | | 1 camera chỉ gán cho 1 TK chính trong 1 khoảng thời gian |
| 23 | App Khách hàng | Xem thông tin cá nhân mẹ-bé | | | | x | x | 1 TK chính tối đa 5 người thân; 1 TK người thân tối đa 3 TK chính |
| 24 | | Xem thông tin chăm sóc hàng ngày của bé | | | | x | | |
| 25 | | Xem lịch sự kiện - dịch vụ | | | | x | | |
| 26 | | Đặt mua / sửa đơn hàng sản phẩm, dịch vụ | | | | x | | |
| 27 | | Đặt / sửa lịch spa | | | | x | | |
| 28 | | Xem lịch sử mua hàng | | | | x | | |
| 29 | | Xem camera | | | | x | x | TK người thân nhận quyền xem camera theo TK chính |
| | | **Tổng số quyền** | **22** | **18** | **10** | **7** | **2** | |

[Phân tích] Đếm lại theo bảng: IT vận hành = 18 ✓; CSKH = 10 (6,7,8,9,16,17,19,20,21,22) ✓; Super Admin = 22 (quyền 1-22) ✓.

## 2. Chức năng mặc định (không cần phân quyền)

Áp dụng cho Super Admin, IT vận hành, CSKH, KH (chính), KH (người thân):
1. Đăng nhập, Quên mật khẩu
2. Trang chủ
3. Tài khoản của tôi
4. Đổi mật khẩu
5. Đăng xuất

Ghi chú: tài khoản nhân viên thao tác trên web; tài khoản khách hàng thao tác trên App.
[Phân tích] Web đăng nhập bằng Google SSO nên "Quên mật khẩu" và "Đổi mật khẩu" có lẽ chỉ áp dụng cho App → Q-22.

## 3. So sánh ma trận với SRS

| Quyền | Ma trận | SRS |
|---|---|---|
| 1-5 TK nhân viên | Super Admin, IT | Chỉ Super Admin |
| 7, 8 Thêm/Sửa TK KH | Super Admin, IT, CSKH | Super Admin, CSKH |
| 9 Khóa/Mở khóa TK KH | Super Admin, IT, CSKH | Super Admin |
| 10 Xóa TK KH | Super Admin, IT | Super Admin |
| 11 Xem danh sách vai trò | Super Admin, IT | Super Admin |
| 7 Thêm TK **chính** | Có (khớp MySpa theo SĐT) | Không tạo TK chính trên Web |

Chi tiết xem Q-01, Q-02, Q-07 trong `cau_hoi_mo.md`.

## 4. Gợi ý dùng cho kiểm thử [Phân tích]

- Mỗi quyền × mỗi vai trò kiểm tra 3 mức: **menu** hiện/ẩn → **nút** hiện/ẩn → **truy cập trực tiếp** bằng URL/API bị chặn.
- Ràng buộc "chính mình" và "Super Admin cuối cùng" cần dữ liệu riêng: hệ thống chỉ còn 1 Super Admin Hoạt động.
- Đổi quyền vai trò khi người dùng đang đăng nhập → kiểm tra hiệu lực sau khi tải lại trang.
