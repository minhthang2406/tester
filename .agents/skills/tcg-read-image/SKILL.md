---
name: tcg-read-image
description: "Phân tích ảnh trong thư mục images, đối chiếu với slide_full.pptx và review/sửa lỗi bố cục, thẩm mỹ toàn bộ slide"
---

# TCG Read Image

Thực hiện quy trình đối chiếu hình ảnh cho bài thuyết trình TCG:

1. **Đọc ngữ cảnh đầu vào:**
   - Quét và xem/phân tích toàn bộ các file ảnh trong thư mục `./claude_docs/tcg/images`[cite: 1].
   - Đọc nội dung văn bản của từng slide trong file `./claude_docs/tcg/slide_full.pptx` (dùng `python-pptx` để trích xuất nội dung từng slide theo số thứ tự)[cite: 1].

2. **Xử lý:**
   - Đối chiếu nội dung trực quan của từng file ảnh với nội dung của từng slide trong `slide_full.pptx` để xác định ảnh nào khớp với slide nào[cite: 1].

3. **Đầu ra:**
   - Trình bày **bảng nhận xét và đối chiếu** (Tên file ảnh | Mô tả nội dung ảnh | Slide tương ứng | Đề xuất vị trí/bố cục chèn)[cite: 1].
   - Nêu kế hoạch chèn ảnh vào slide và dừng lại chờ người dùng xem xét, quyết định trước khi chỉnh sửa file `slide_full.pptx`[cite: 1].

4. **Review bố cục & thẩm mỹ (thực hiện sau khi đã chèn ảnh, hoặc khi người dùng yêu cầu review; với `images/` trống vẫn review bộ slide hiện có):**
   - **Kiểm tra trực tiếp bằng `python-pptx` (không cần render PDF/ảnh):** đọc tọa độ (`left`, `top`, `width`, `height`), kích thước slide, thông tin ảnh, font chữ, cỡ chữ và độ dài văn bản trên từng slide để phát hiện lỗi nhanh.
   - **Kiểm tra từng slide theo checklist:**
     - Chồng đè: văn bản/ảnh/hình chồng lên nhau; phần tử bị che khuất.
     - Tràn khung: chữ hoặc ảnh vượt ngoài vùng slide hoặc ra ngoài placeholder; chữ quá dài bị cắt.
     - Ảnh: méo tỉ lệ, vỡ/mờ hình, kích thước quá nhỏ không đọc được, ảnh đè lên tiêu đề/nội dung.
     - Font: lỗi font (ký tự ô vuông, mất dấu tiếng Việt), lẫn nhiều font/cỡ chữ không đồng nhất, cỡ chữ quá nhỏ (<12pt) hoặc chữ thiếu tương phản với nền.
     - Bố cục: căn lề/khoảng cách không đều, lệch hàng cột, slide quá dày chữ hoặc quá trống, không nhất quán với template.
   - **Sửa lỗi:** với mỗi vấn đề phát hiện, chỉnh trực tiếp trong `slide_full.pptx` bằng `python-pptx` (dịch/co giãn ảnh giữ tỉ lệ, giảm cỡ chữ vừa đủ, tách nội dung dài sang slide kế tiếp theo đúng layout template, thống nhất font theo template). **Không được làm mất hoặc thay đổi nội dung gốc** từ `tailieu.md`.
   - **Lặp lại:** sau khi sửa, kiểm tra lại bằng `python-pptx` các slide đã chỉnh, tối đa 3 vòng, cho đến khi không còn lỗi.
   - **Báo cáo:** liệt kê theo số slide: lỗi đã phát hiện, cách đã sửa, và lỗi còn tồn đọng (nếu có) để người dùng quyết định.
