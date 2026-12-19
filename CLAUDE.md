## Quy ước Lệnh Tùy Chỉnh (Custom Commands)

### Lệnh `create-testcases [tên folder]` (Tester Workflow)
Khi nhận được lệnh `create-testcases <tên folder>` hoặc `create-testcases "tên folder"` :
1. **Đọc ngữ cảnh đầu vào:**
   - Tự động đọc tất cả tài liệu trong thư mục `./claude_docs/[tên folder]/new_srs` (nếu có)
   - Đọc tất cả file thiết kế/đặc tả trong thư mục `./claude_docs/[tên folder]/new_design` (nếu có)
   - Truy cập file để lấy link trang figma thiết kế, truy cập link này trên trình duyệt Chrome, đọc và phân tích , đối chiếu với tài liệu SRS, chỉ đọc, xem, không chỉnh sửa `./claude_docs/[tên folder]/figma.txt` (nếu có) 
   - Áp dụng bộ quy tắc viết testcase tại `./claude_docs/huong-dan-viet-test-case.md` (nếu có)
   - Đọc file template mẫu testcase tại `./claude_docs/mau_kiem_thu.xlsx` và `./claude_docs/testcases.xlsx`
   - Đọc file danh sách user stories tại `./claude_docs/us.xlsx` (nếu có)
   - Tham khảo testcase đã có trong folder `./claude_docs/[tên folder]/docs/testcases` (nếu có)
   - Tham khảo các file tài liệu đã có của dự án trong folder `./claude_docs/[tên folder]/docs` (nếu cần)
   - Tham khảo lịch sử các phiên làm việc trước tại file `./claude_docs/[tên folder]/HANDOFF.md` (nếu cần)

2. **Xử lý:**
   - Phân tích kỹ lưỡng tài liệu đặc tả SRS và file thiết kế, link figma thiết kế
   - Dựa trên bộ quy tắc viết testcases và giả định là một tester nhiều năm kinh nghiệm kiểm thử, thực hiện phân tích, đưa ra phương án viết testcases cho bộ tài liệu SRS và Thiết kế này (ví dụ viết theo User Story hay Theo chức năng, hoặc phương án nào khác nếu có)
   - Sau khi phân tích kỹ lưỡng, hãy đưa ra phương án để người dùng lựa chọn thực thi, sau khi người dùng xác nhận phương án thực thi thì mới triển khai theo phương án đã duyệt
3. **Đầu ra (Output):**
   - Dựa trên file checklist template, phong cách, quy tắc viết tescases, hãy tạo file Checklist xlsx mới (mỗi chức năng hoặc user story là 1 file checklist) tại `./claude_docs/[tên folder]/docs/testcases` (tại đây nếu đã có sẵn các file testcases trước đó, tên mỗi file đều có số thứ tự, thì file mới tạo sẽ có số thứ tự tiếp theo, trường hợp folder này chưa có file nào thì bắt đầu tứ tự từ 1, quy tắc tên file testcase : số thứ tự_tên_chức_năng (hoặc user story))
   - Cũng là file checklist nói trên nhưng tạo ở dạng markdown trong folder `./claude_docs/[tên folder]/docs/testcases/markdown` (cần hỏi người dùng trước khi tạo)
   

---
### Lệnh `update-project [tên folder]` (Tester Workflow)
Khi nhận được lệnh `update-project <tên folder>` hoặc `update-project "tên folder"` :
1. **Đọc ngữ cảnh đầu vào**
- Tìm đọc tất cả các file trong folder `./claude_docs/[tên folder]/docs` (không đọc các sub-folder trong folder này)
- Nếu trong folder `./claude_docs/[tên folder]/docs` có file "figma.txt", hãy lấy thông tin đường link trong file này để truy cập trên Chrome nếu cầu, cần hỏi người dùng trước khi thực hiện truy cập chrome, trường hợp Chrome chưa được kết nối, hãy yêu cầu người dùng kết nối 
- Cập nhật, tóm tắt thông tin dự án đã đọc và phân tích được vào file "pdr.md" trong folder `./claude_docs/[tên folder]/pdr`, có thể tự tạo thêm các file markdown nêú cần, mục đích để lưu trữ cập nhật, chỉnh sửa tài liệu của dự án
- Đối chiếu với thông tin đã lưu, cập nhật những thông tin mới, cần hỏi ý kiến người dùng quyết định

### Lệnh `tcg-read-doc` (Tester Workflow)
Khi nhận được lệnh `tcg-read-doc`
1. **Đọc ngữ cảnh đầu vào**
- Tìm đọc file tài liệu tailieu.docx trong folder `./claude_docs/tcg/doc`
2. **xử lý**
- Chuyển toàn bộ nội dung của file tailieu.docx sang dạng markdown (bỏ nội dung cột "Thu âm" hoặc "Ghi âm")
3. **Đầu ra (output)**
- Lưu file markdown đã tạo vào folder `./claude_docs/tcg/`, đặt tên là "tailieu.md"

### Lệnh `tcg-read-template` 
Khi nhận được lệnh `tcg-read-template` 
1.**Đọc ngữ cảnh đầu vào**
- Tìm đọc file tài liệu template.pptx trong folder  `./claude_docs/tcg/temp`
2. **Xử lý**
- Ghi nhớ, phân tích bố cục của file template.pptx
3. **Đầu ra (output)**
- Lưu nội dung phân tích bố cục, cấu trúc file template vào folder `./claude_docs/tcg/`, đặt tên là "template.md"

## Lệnh `tcg-create-slide` 
Khi nhận được lệnh `tcg-create-slide` 
1. **Đọc ngữ cảnh đầu vào**
- Đọc, tổng hợp lại toàn bộ thông tin từ các file markdown trong folder `./claude_docs/tcg/`, các file trong folder `./claude_docs/tcg/doc` và `./claude_docs/tcg/temp`
2. **Xử lý**
- Dựa trên thông tin từ file tailieu.md , thực thi phân tích, lên kế hoạch chi tiết cho việc ghép nội dung thông tin tại file tailieu.md để tạo thành file slide thuyết trình slide_full.pptx, sử dụng template file : "template.pptx" trong folder `./claude_docs/tcg/temp` , 
- Nguyên tắc quan trọng cần tuân thủ : lấy đủ thông tin từ file tài liệu, không được bỏ sót, cũng không được tự ý thêm thông tin không có trong file tài liệu
3. **Đầu ra (output)**
- Đưa ra bản kế hoạch chi tiết của việc tạo file slide "slide_full.pptx" để người dùng xem , trao đổi và đưa ra quyết định
- Chỉ khi người dùng chốt đồng ý thực hiện thì mới bắt đầu tạo file slide 

##lệnh `tcg-read-image`
Khi nhận được lệnh `tcg-read-image` 
1. **Đọc ngữ cảnh đầu vào**
- Đọc và phân tích toàn bộ file ảnh trong folder `./claude_docs/tcg/images`
2. **Xử lý**
- Đối chiếu với nội dung file "slide_full.pptx"
- Phân tích xem những file ảnh nào phù hợp , tương ứng với slide nào
3. **Đầu ra (output)**
- Đưa ra bảng nhận xét, đối chiếu các ảnh tương ứng với nội dung slide nào
- Nêu kế hoạch đề xuất để ghép ảnh vào slide
- Đưa kế hoạch ra để người dùng xem và quyết định