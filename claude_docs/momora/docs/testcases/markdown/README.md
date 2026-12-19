# Bộ testcase Web quản trị Momora

> Sinh tự động bởi `_source/build.py`. Muốn sửa testcase: sửa file JSON trong `_source/` rồi chạy lại `python3 build.py`.
> Tài liệu gốc tóm tắt ở `claude_docs/momora/pdr/`; câu hỏi mở ở `pdr/cau_hoi_mo.md`.

**Tổng: 1543 testcase / 22 chức năng.**

| # | Module | Chức năng | Mã | Số TC | Cao | Trung bình | Thấp | Excel | Markdown |
|---|---|---|---|---|---|---|---|---|---|
| 01 | Đăng nhập & Trang chủ | Đăng nhập | DN | 60 | 19 | 22 | 19 | `../01_dang_nhap.xlsx` | [01_dang_nhap.md](01_dang_nhap.md) |
| 02 | Đăng nhập & Trang chủ | Đăng xuất | DX | 20 | 5 | 11 | 4 | `../02_dang_xuat.xlsx` | [02_dang_xuat.md](02_dang_xuat.md) |
| 03 | Đăng nhập & Trang chủ | Trang chủ | TCHU | 100 | 31 | 39 | 30 | `../03_trang_chu.xlsx` | [03_trang_chu.md](03_trang_chu.md) |
| 04 | Quản lý tài khoản nhân viên | Xem danh sách tài khoản nhân viên | NV_DS | 104 | 27 | 41 | 36 | `../04_xem_danh_sach_tk_nhan_vien.xlsx` | [04_xem_danh_sach_tk_nhan_vien.md](04_xem_danh_sach_tk_nhan_vien.md) |
| 05 | Quản lý tài khoản nhân viên | Thêm tài khoản nhân viên | NV_THEM | 97 | 20 | 44 | 33 | `../05_them_tk_nhan_vien.xlsx` | [05_them_tk_nhan_vien.md](05_them_tk_nhan_vien.md) |
| 06 | Quản lý tài khoản nhân viên | Chỉnh sửa tài khoản nhân viên | NV_SUA | 68 | 19 | 33 | 16 | `../06_chinh_sua_tk_nhan_vien.xlsx` | [06_chinh_sua_tk_nhan_vien.md](06_chinh_sua_tk_nhan_vien.md) |
| 07 | Quản lý tài khoản nhân viên | Khóa tài khoản nhân viên | NV_KHOA | 37 | 13 | 14 | 10 | `../07_khoa_tk_nhan_vien.xlsx` | [07_khoa_tk_nhan_vien.md](07_khoa_tk_nhan_vien.md) |
| 08 | Quản lý tài khoản nhân viên | Mở khóa tài khoản nhân viên | NV_MOKHOA | 26 | 8 | 8 | 10 | `../08_mo_khoa_tk_nhan_vien.xlsx` | [08_mo_khoa_tk_nhan_vien.md](08_mo_khoa_tk_nhan_vien.md) |
| 09 | Quản lý tài khoản nhân viên | Xóa tài khoản nhân viên | NV_XOA | 28 | 11 | 9 | 8 | `../09_xoa_tk_nhan_vien.xlsx` | [09_xoa_tk_nhan_vien.md](09_xoa_tk_nhan_vien.md) |
| 10 | Quản lý tài khoản khách hàng | Xem danh sách tài khoản khách hàng | KH_DS | 133 | 45 | 54 | 34 | `../10_xem_danh_sach_tk_khach_hang.xlsx` | [10_xem_danh_sach_tk_khach_hang.md](10_xem_danh_sach_tk_khach_hang.md) |
| 11 | Quản lý tài khoản khách hàng | Xem chi tiết tài khoản khách hàng | KH_CT | 76 | 27 | 34 | 15 | `../11_xem_chi_tiet_tk_khach_hang.xlsx` | [11_xem_chi_tiet_tk_khach_hang.md](11_xem_chi_tiet_tk_khach_hang.md) |
| 12 | Quản lý tài khoản khách hàng | Thêm tài khoản người thân (TK phụ) | KH_THEM | 126 | 34 | 66 | 26 | `../12_them_tk_nguoi_than.xlsx` | [12_them_tk_nguoi_than.md](12_them_tk_nguoi_than.md) |
| 13 | Quản lý tài khoản khách hàng | Chỉnh sửa tài khoản khách hàng | KH_SUA | 122 | 43 | 56 | 23 | `../13_chinh_sua_tk_khach_hang.xlsx` | [13_chinh_sua_tk_khach_hang.md](13_chinh_sua_tk_khach_hang.md) |
| 14 | Quản lý tài khoản khách hàng | Khóa tài khoản khách hàng | KH_KHOA | 47 | 20 | 17 | 10 | `../14_khoa_tk_khach_hang.xlsx` | [14_khoa_tk_khach_hang.md](14_khoa_tk_khach_hang.md) |
| 15 | Quản lý tài khoản khách hàng | Mở khóa tài khoản khách hàng | KH_MOKHOA | 32 | 13 | 13 | 6 | `../15_mo_khoa_tk_khach_hang.xlsx` | [15_mo_khoa_tk_khach_hang.md](15_mo_khoa_tk_khach_hang.md) |
| 16 | Quản lý tài khoản khách hàng | Xóa tài khoản khách hàng | KH_XOA | 40 | 20 | 13 | 7 | `../16_xoa_tk_khach_hang.xlsx` | [16_xoa_tk_khach_hang.md](16_xoa_tk_khach_hang.md) |
| 17 | Quản lý vai trò | Xem danh sách vai trò | VT_DS | 57 | 17 | 18 | 22 | `../17_xem_danh_sach_vai_tro.xlsx` | [17_xem_danh_sach_vai_tro.md](17_xem_danh_sach_vai_tro.md) |
| 18 | Quản lý vai trò | Xem chi tiết vai trò | VT_CT | 40 | 14 | 14 | 12 | `../18_xem_chi_tiet_vai_tro.xlsx` | [18_xem_chi_tiet_vai_tro.md](18_xem_chi_tiet_vai_tro.md) |
| 19 | Quản lý vai trò | Thêm vai trò | VT_THEM | 82 | 20 | 36 | 26 | `../19_them_vai_tro.xlsx` | [19_them_vai_tro.md](19_them_vai_tro.md) |
| 20 | Quản lý vai trò | Chỉnh sửa vai trò | VT_SUA | 71 | 31 | 27 | 13 | `../20_chinh_sua_vai_tro.xlsx` | [20_chinh_sua_vai_tro.md](20_chinh_sua_vai_tro.md) |
| 21 | Quản lý vai trò | Xóa vai trò | VT_XOA | 35 | 17 | 9 | 9 | `../21_xoa_vai_tro.xlsx` | [21_xoa_vai_tro.md](21_xoa_vai_tro.md) |
| 22 | Phân quyền | Ma trận phân quyền | PQ | 142 | 109 | 30 | 3 | `../22_ma_tran_phan_quyen.xlsx` | [22_ma_tran_phan_quyen.md](22_ma_tran_phan_quyen.md) |

## Quy ước

- Mã TC: `TC_<Mã chức năng>_<số thứ tự 3 chữ số>`, đánh lại tự động theo thứ tự trong file JSON.
- Cột Excel A..J giữ nguyên theo `import_template/mau_kiem_thu.xlsx`; K..M (Mã TC, Mức ưu tiên, Tham chiếu tài liệu) là cột bổ sung.
- Cột Tester kiểm thử V1 / mới nhất có danh sách chọn: Đạt, Không đạt, Hủy, Chuyển nghiệm thu sau, Blocked (Bị chặn).
- Ghi chú "Chờ xác nhận Q-xx": kết quả mong muốn đang viết theo SRS, cần BA xác nhận (xem `pdr/cau_hoi_mo.md`).
- Vai trò dùng tên theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT).
