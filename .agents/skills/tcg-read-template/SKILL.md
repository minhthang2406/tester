---
name: tcg-read-template
description: "Phân tích bố cục toàn bộ file template trong ./claude_docs/tcg/temp/ và lưu vào ./claude_docs/tcg/template.md"
---

# TCG Read Template

1. **Chạy script phân tích trực tiếp ra file** (không dump toàn bộ chi tiết ra terminal):
   ```powershell
   python .agents/skills/tcg-read-template/scripts/parse_templates.py
   ```
   - Script tự động xử lý `.pptx`, `.xlsx`, `.docx`, `.md`, `.txt`, `.csv`, `.json` trong `./claude_docs/tcg/temp/` (bỏ qua `~$*`, `.*`, `.py`, thư mục con), ghi thẳng kết quả vào `./claude_docs/tcg/template.md`.
2. **Xử lý ảnh template (nếu có):**
   - Chỉ khi `images_to_inspect` khác rỗng, đọc các file ảnh đó với `MediaResolution: "low"` (hoặc `"medium"` nếu cần đọc chữ nhỏ) rồi cập nhật mô tả bố cục/màu sắc/font vào phần tương ứng trong `./claude_docs/tcg/template.md`.
3. **Báo cáo:**
   - Nếu `EMPTY` hoặc `ERROR`: báo cho người dùng và dừng.
   - Nếu thành công: báo cáo tóm tắt số file template đã phân tích và file bỏ qua (nếu có).
