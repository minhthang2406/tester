---
name: tcg-create-slide
description: "Lên kế hoạch ghép nội dung từ tailieu.md vào template.pptx để tạo slide_full.pptx"
---

# TCG Create Slide

Thực hiện quy trình lập kế hoạch tạo bài thuyết trình TCG:

1. **Đọc ngữ cảnh đầu vào:**
   - Đọc toàn bộ các file markdown trong `./claude_docs/tcg/` (đặc biệt là `tailieu.md` và `template.md`)[cite: 1].
   - Kiểm tra thêm các file tham chiếu trong `./claude_docs/tcg/doc` và `./claude_docs/tcg/temp` nếu cần[cite: 1].

2. **Xử lý & Lập kế hoạch:**
   - Dựa trên nội dung từ `tailieu.md` và cấu trúc bố cục từ `template.pptx`, lập bản kế hoạch chi tiết phân bổ nội dung từng phần vào từng slide cụ thể để tạo file `slide_full.pptx`[cite: 1].
   - **Nguyên tắc bắt buộc:** Phải lấy đầy đủ thông tin từ `tailieu.md`, tuyệt đối không được bỏ sót ý và không tự ý thêm thông tin ngoài tài liệu gốc[cite: 1].

3. **Đầu ra:**
   - Trình bày chi tiết bản kế hoạch ánh xạ nội dung từng slide cho người dùng xem, trao đổi và chỉnh sửa[cite: 1].
   - **TUYỆT ĐỐI KHÔNG TẠO FILE `.pptx` NGAY:** Chỉ khi người dùng chốt đồng ý phương án thì mới chạy script (`python-pptx`) để xuất file `./claude_docs/tcg/slide_full.pptx`[cite: 1].
