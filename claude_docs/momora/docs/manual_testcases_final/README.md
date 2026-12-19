# Bộ testcase theo User Story (Epic 1, Epic 2) - Web quản trị Momora

> Sinh tự động bởi `_source/build.py`. Muốn sửa testcase: sửa file JSON trong `_source/` rồi chạy lại `python3 build.py`.
> Nguồn: `docs/testcases_from_ai_team/` (đã review, chuẩn hóa) và bộ chức năng `docs/testcases/`. Review: `pdr/review_testcases_ai_team.md`.

**Tổng: 275 testcase / 2 chức năng.**

| # | Module | Chức năng | Mã | Số TC | Cao | Trung bình | Thấp | Excel | Markdown |
|---|---|---|---|---|---|---|---|---|---|
| ep | Epic 1 - Đăng nhập Web quản trị | Epic 1: Đăng nhập, phiên làm việc, Sidebar, Đăng xuất | EP1 | 127 | 44 | 39 | 44 | `epic_1_dang_nhap_web.xlsx` | [epic_1_dang_nhap_web.md](epic_1_dang_nhap_web.md) |
| ep | Epic 2 - Trang chủ | Epic 2: Trang chủ - cập nhật thời gian thực, trạng thái camera, card thống kê, bảng camera | EP2 | 148 | 39 | 61 | 48 | `epic_2_trang_chu.xlsx` | [epic_2_trang_chu.md](epic_2_trang_chu.md) |

## Quy ước

- Mã TC: `TC_<Mã chức năng>_<số thứ tự 3 chữ số>`, đánh lại tự động theo thứ tự trong file JSON.
- Cột Excel A..J giữ nguyên theo `import_template/mau_kiem_thu.xlsx`; K..M (Mã TC, Mức ưu tiên, Tham chiếu tài liệu) là cột bổ sung.
- Cột Tester kiểm thử V1 / mới nhất có danh sách chọn: Đạt, Không đạt, Hủy, Chuyển nghiệm thu sau, Blocked (Bị chặn).
- Ghi chú "Chờ xác nhận Q-xx": kết quả mong muốn đang viết theo SRS, cần BA xác nhận (xem `pdr/cau_hoi_mo.md`).
- Vai trò dùng tên theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
