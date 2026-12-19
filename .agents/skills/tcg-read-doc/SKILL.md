---
name: tcg-read-doc
description: "Chuyển đổi toàn bộ file tài liệu (.docx) trong folder doc sang tailieu.md (bỏ cột Thu âm/Ghi âm)"
---

# TCG Read Doc

Thực hiện quy trình chuyển đổi tài liệu TCG sang Markdown:

1. **Đọc ngữ cảnh đầu vào:**
   - Liệt kê và đọc **toàn bộ file** trong thư mục `./claude_docs/tcg/doc/` (không chỉ riêng `tailieu.docx`). Với file `.docx` dùng thư viện `python-docx` qua terminal để trích xuất chính xác các đoạn văn và bảng biểu; với file `.md`/`.txt` thì đọc trực tiếp. Bỏ qua file tạm (tên bắt đầu bằng `~$` hoặc `.`) và định dạng không đọc được (ghi chú lại trong báo cáo).
   - Nếu thư mục trống thì báo lại cho người dùng và dừng.

2. **Xử lý:**
   - Chuyển toàn bộ nội dung sang định dạng Markdown chuẩn, giữ nguyên cấu trúc đề mục và bảng[cite: 1].
   - **Loại bỏ hoàn toàn** nội dung của cột có tiêu đề "Thu âm" hoặc "Ghi âm" trong các bảng[cite: 1].

3. **Đầu ra:**
   - Lưu nội dung Markdown đã xử lý vào file `./claude_docs/tcg/tailieu.md`[cite: 1]. Nếu có nhiều file, gộp tất cả vào cùng `tailieu.md`, mỗi file là một phần mở đầu bằng tiêu đề `# Nguồn: <tên file>` (sắp xếp theo tên file).
   - Báo cáo tóm tắt số lượng mục/bảng đã chuyển đổi sau khi hoàn tất.
