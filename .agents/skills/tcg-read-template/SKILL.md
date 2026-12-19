---
name: tcg-read-template
description: "Phân tích bố cục toàn bộ file template (mọi loại file) trong folder temp và lưu cấu trúc vào template.md"
---

# TCG Read Template

Thực hiện quy trình phân tích template slide TCG:

1. **Đọc ngữ cảnh đầu vào:**
   - Liệt kê và đọc **toàn bộ file** (mọi định dạng) trong thư mục `./claude_docs/tcg/temp/` (không chỉ riêng `template.pptx`; bỏ qua file tạm `~$...`, file script `.py`, các thư mục con như `preview`) (với `.pptx` sử dụng thư viện `python-pptx` qua terminal để kiểm tra danh sách Slide Layouts, Placeholders, kích thước, font chữ, màu sắc và cấu trúc từng slide mẫu)[cite: 1].

2. **Xử lý:**
   - Phân tích chi tiết bố cục (layout), vị trí các khung chứa văn bản/hình ảnh và mục đích sử dụng của từng slide trong từng file template[cite: 1]. Với file khác `.pptx`: `.xlsx` dùng `openpyxl`, `.docx` dùng `python-docx`, `.md`/`.txt`/`.csv`/`.json` đọc trực tiếp, ảnh thì xem và mô tả bố cục/màu sắc/font; định dạng không đọc được thì ghi chú lại trong báo cáo. Nếu thư mục `temp` không có file nào thì báo lại người dùng và dừng.

3. **Đầu ra:**
   - Lưu toàn bộ nội dung phân tích bố cục và cấu trúc file template vào `./claude_docs/tcg/template.md`[cite: 1]. Nếu có nhiều file, gộp vào cùng `template.md`, mỗi file là một phần mở đầu bằng tiêu đề `# Template: <tên file>`.
