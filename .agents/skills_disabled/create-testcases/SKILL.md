---
name: create-testcases
description: "Phân tích SRS, Design, Figma và tạo checklist test cases (.xlsx, .md) cho folder dự án"
---

# Create Testcases

Thực hiện quy trình tạo Test Cases cho thư mục dự án: `"{{args}}"`.
(Lưu ý: Nếu người dùng truyền vào có dấu ngoặc kép, hãy tự loại bỏ dấu ngoặc kép để lấy đúng tên folder; nếu người dùng truyền tên folder trực tiếp sau `/create-testcases <tên folder>`, sử dụng tên folder đó thay cho `{{args}}`).

1. **Đọc ngữ cảnh đầu vào:**
   - Tự động đọc tất cả tài liệu trong thư mục `./claude_docs/{{args}}/new_srs` (nếu có)[cite: 1].
   - Đọc tất cả file thiết kế/đặc tả trong thư mục `./claude_docs/{{args}}/new_design` (nếu có)[cite: 1].
   - Kiểm tra file `./claude_docs/{{args}}/figma.txt` (nếu có): đọc file để lấy link trang Figma thiết kế, sử dụng công cụ trình duyệt Chrome (Browser/MCP) để truy cập link này, đọc, phân tích và đối chiếu với tài liệu SRS (chỉ đọc và xem, tuyệt đối không chỉnh sửa)[cite: 1].
   - Áp dụng bộ quy tắc viết testcase tại `./claude_docs/huong-dan-viet-test-case.md` (nếu có)[cite: 1].
   - Đọc file template mẫu testcase tại `./claude_docs/mau_kiem_thu.xlsx` và `./claude_docs/testcases.xlsx` (dùng Python script để đọc cấu trúc sheet/cột nếu cần)[cite: 1].
   - Đọc file danh sách user stories tại `./claude_docs/us.xlsx` (nếu có)[cite: 1].
   - Tham khảo testcase đã có trong folder `./claude_docs/{{args}}/docs/testcases` (nếu có)[cite: 1].
   - Tham khảo các file tài liệu đã có của dự án trong folder `./claude_docs/{{args}}/docs` (nếu cần)[cite: 1].
   - Tham khảo lịch sử các phiên làm việc trước tại file `./claude_docs/{{args}}/HANDOFF.md` (nếu cần)[cite: 1].

2. **Xử lý & Phân tích:**
   - Phân tích kỹ lưỡng tài liệu đặc tả SRS, file thiết kế và giao diện Figma[cite: 1].
   - Đóng vai một QA/Tester nhiều năm kinh nghiệm, áp dụng bộ quy tắc đã đọc để đề xuất phương án viết testcases tối ưu (ví dụ: chia theo User Story, chia theo Chức năng, hay phương án kết hợp)[cite: 1].
   - **DỪNG LẠI VÀ HỎI Ý KIẾN:** Trình bày phương án phân tích chi tiết để người dùng lựa chọn. Chỉ triển khai bước 3 sau khi người dùng xác nhận chốt phương án[cite: 1].

3. **Đầu ra (Sau khi được duyệt):**
   - Dựa trên file checklist template và quy tắc viết testcases, tạo file Checklist `.xlsx` mới (mỗi chức năng hoặc user story là 1 file riêng) tại `./claude_docs/{{args}}/docs/testcases`[cite: 1].
   - Quy tắc đánh số và đặt tên file: Kiểm tra các file đã có trong `./claude_docs/{{args}}/docs/testcases`. Nếu đã có file đánh số thứ tự thì lấy số thứ tự tiếp theo; nếu chưa có thì bắt đầu từ `1`. Định dạng tên file: `<số_thứ_tự>_<tên_chức_năng_hoặc_user_story>.xlsx`[cite: 1].
   - Hỏi người dùng xem có muốn xuất thêm phiên bản Markdown của các file checklist trên vào thư mục `./claude_docs/{{args}}/docs/testcases/markdown` hay không trước khi tạo[cite: 1].
