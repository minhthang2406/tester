---
name: tcg-read-doc
description: "Chuyển đổi toàn bộ tài liệu trong ./claude_docs/tcg/doc/ sang ./claude_docs/tcg/tailieu.md (bỏ cột Thu âm/Ghi âm)"
---

# TCG Read Doc

1. **Chạy script chuyển đổi trực tiếp ra file** (không in toàn bộ nội dung ra terminal):
   ```powershell
   python .agents/skills/tcg-read-doc/scripts/parse_docs.py
   ```
   - Script tự động đọc toàn bộ file `.docx`, `.md`, `.txt` trong `./claude_docs/tcg/doc/` (bỏ qua file tạm `~$*`, `.*`), loại bỏ cột `Thu âm`/`Ghi âm`, gộp nhiều file với `# Nguồn: <tên file>` và ghi thẳng vào `./claude_docs/tcg/tailieu.md`.
2. **Xử lý kết quả:**
   - Nếu báo `EMPTY` hoặc `ERROR`: thông báo cho người dùng và dừng.
   - Nếu thành công: báo cáo ngắn gọn số file, đề mục, bảng đã chuyển đổi và các file bị bỏ qua (nếu có). Không cần đọc lại toàn bộ `tailieu.md`.
