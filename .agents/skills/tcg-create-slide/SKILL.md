---
name: tcg-create-slide
description: "Lên kế hoạch ghép nội dung từ tailieu.md vào template.pptx để tạo slide_full.pptx"
---

# TCG Create Slide

1. **Đọc đúng 2 file đầu vào** (không quét thừa các file khác trừ khi người dùng yêu cầu):
   - `./claude_docs/tcg/tailieu.md`
   - `./claude_docs/tcg/template.md`
2. **Lập kế hoạch ánh xạ slide:**
   - Phân bổ nội dung từ `tailieu.md` vào từng slide theo đúng layout/placeholder trong `template.md`.
   - **Bắt buộc:** Giữ đầy đủ thông tin từ `tailieu.md`, không bỏ sót ý và không tự thêm thông tin ngoài tài liệu gốc.
3. **Trình bày & chờ xác nhận:**
   - Trình bày kế hoạch ánh xạ từng slide cho người dùng xem và chỉnh sửa.
   - **TUYỆT ĐỐI KHÔNG TẠO `.pptx` NGAY:** Chỉ chạy script `python-pptx` xuất `./claude_docs/tcg/slide_full.pptx` sau khi người dùng chốt phương án.
