---
name: tcg-read-image
description: "Phân tích ảnh trong ./claude_docs/tcg/images, đối chiếu với slide_full.pptx và lập kế hoạch chèn/tạo/chỉnh sửa ảnh"
---

# TCG Read Image

1. **Trích xuất danh sách ảnh & nội dung tóm tắt từng slide:**
   ```powershell
   python .agents/skills/tcg-read-image/scripts/extract_slide_text.py
   ```
2. **Quét ảnh tiết kiệm token:**
   - Đọc các ảnh trong `./claude_docs/tcg/images` với `MediaResolution: "low"` để phân loại và đối chiếu với từng slide (chỉ đọc `medium`/`high` khi cần kiểm tra chi tiết nhỏ).
3. **Nguyên tắc chọn, tạo và chỉnh sửa ảnh:**
   - **Ảnh theo từng bước:** Slide có nhiều bước quy trình/quy định phải có ảnh minh họa riêng cho từng bước, không dùng 1 ảnh chung chung.
   - **Hạn chế lặp ảnh** giữa các slide.
   - **Tạo ảnh mới (nếu cần):** Dựa trên phong cách/trang phục ảnh đã có; **không đưa logo, text lên trang phục**.
   - **Ảnh mẫu có người xem & người làm mẫu:** Loại bỏ toàn bộ người đang xem, chỉ giữ người làm mẫu/hướng dẫn và **thay đổi gương mặt** người làm mẫu.
4. **Đầu ra & chờ xác nhận:**
   - Trình bày bảng đối chiếu: `Tên file ảnh | Mô tả ngắn | Slide tương ứng | Đề xuất chèn/tạo/sửa`.
   - Dừng lại chờ người dùng duyệt trước khi tạo ảnh hoặc sửa `./claude_docs/tcg/slide_full.pptx`.
   - Sau khi chèn ảnh xong, dùng skill `tcg-review-slide` để rà soát bố cục và thẩm mỹ.
