---
name: tcg-review-slide
description: "Review và sửa lỗi bố cục, thẩm mỹ toàn bộ slide_full.pptx trực tiếp bằng python-pptx (không render ảnh)"
---

# TCG Review Slide

1. **Chạy script kiểm tra nhanh** (chỉ in ra các slide có lỗi, không render PDF/ảnh):
   ```powershell
   python .agents/skills/tcg-review-slide/scripts/review_slides.py
   ```
2. **Checklist rà soát:**
   - **Chồng đè / Tràn khung:** Shape/chữ/ảnh chồng lên nhau hoặc vượt biên slide.
   - **Ảnh:** Méo tỉ lệ, quá nhỏ (<0.8"), đè lên tiêu đề/nội dung.
   - **Font & Bố cục:** Cỡ chữ <12pt, lẫn quá nhiều font, slide quá dày chữ (>900 ký tự).
3. **Sửa lỗi & lặp lại (tối đa 3 vòng):**
   - Chỉnh trực tiếp `./claude_docs/tcg/slide_full.pptx` bằng `python-pptx` (dịch/co giãn ảnh giữ tỉ lệ, giảm cỡ chữ vừa đủ, tách slide dài theo layout template, thống nhất font).
   - **Không làm mất hoặc thay đổi nội dung gốc** từ `tailieu.md`.
   - Chạy lại `review_slides.py` sau mỗi vòng sửa cho đến khi hết lỗi (tối đa 3 vòng).
4. **Báo cáo:**
   - Liệt kê ngắn gọn theo số slide: lỗi đã phát hiện, cách đã sửa, và lỗi tồn đọng (nếu có).
