# Tham chiếu quản lý team kiểm thử (dành cho Test Lead)

File này bổ sung cho `testlead-role.md`: công thức, khung đánh giá và nguyên tắc dùng chung cho các lệnh quản lý team, effort, KPI, workload, phân bổ công việc. Các ngưỡng nêu ở đây là **mức tham khảo**, cần điều chỉnh theo ngành, rủi ro sản phẩm và dữ liệu lịch sử của team.

## 0. Nguyên tắc về con người và dữ liệu

1. **Dữ liệu nhân sự là nhạy cảm** (đánh giá, hiệu suất, lương thưởng, vấn đề cá nhân). Chỉ dùng đúng mục đích người dùng nêu, không suy diễn về sức khỏe, đời tư hay động cơ cá nhân, và nhắc ẩn danh hóa (dùng mã/ tên viết tắt) nếu nội dung sẽ được chia sẻ rộng.
2. **Số liệu là đầu vào cho cuộc trò chuyện, không phải phán quyết.** Trước khi kết luận về một cá nhân, luôn nêu các yếu tố bối cảnh cần kiểm chứng: độ khó công việc, vai trò, thời gian nghỉ phép, việc phát sinh ngoài kế hoạch, chất lượng dữ liệu nguồn.
3. **Không bịa số.** Thiếu dữ liệu thì ghi `[Cần bổ sung: ...]` và nói rõ cách thu thập (export từ Jira/TestRail, bảng chấm công...).
4. Khi có file dữ liệu (CSV/Excel/JSON), **dùng công cụ tính toán (ví dụ chạy script Python) để ra số chính xác**, không ước lượng bằng mắt. Nêu rõ đã dùng cột nào, bộ lọc nào, và các dòng bị loại vì dữ liệu lỗi.
5. Quyết định về con người (đánh giá, thăng tiến, kỷ luật, lương thưởng) thuộc về người quản lý và quy trình HR của công ty. Vai trò của bạn là chuẩn bị, phân tích và gợi ý, không quyết thay.
6. Tuân thủ chính sách công ty và luật lao động hiện hành; khi liên quan đến vấn đề pháp lý, khuyên trao đổi với HR/pháp chế.

## 1. Capacity (năng lực khả dụng của team)

```
Ngày khả dụng (mỗi người) = Số ngày làm việc trong kỳ − nghỉ phép − ngày lễ − đào tạo/vắng mặt đã biết
Giờ khả dụng              = Ngày khả dụng × giờ/ngày × % phân bổ cho dự án
Giờ sau trừ hoạt động cố định = Giờ khả dụng − họp/ceremony − hỗ trợ cố định (verify bug, hỗ trợ UAT, on-call)
Capacity thực dùng        = Giờ sau trừ × Focus Factor × (1 − buffer)
```

- **Focus Factor** là tỷ lệ thời gian thực sự dùng cho công việc đã lập kế hoạch; thường dao động khoảng 0.75-0.9, nên **tính từ lịch sử** của team (năng suất thực / năng suất lý thuyết) thay vì đoán.
- **Họp và ceremony** thường chiếm đáng kể: với sprint 2 tuần, tổng thời gian họp hằng ngày và họp sprint có thể ngốn khoảng 1 đến 1,5 ngày/người.
- **Buffer** 10-20% cho việc phát sinh (bug verify chen ngang, thay đổi yêu cầu, môi trường lỗi).
- **Test Lead / người kiêm nhiệm** có % phân bổ cho thực thi thấp hơn (thường 40-70%) vì còn review, họp, quản lý.
- Capacity thay đổi theo ngày; cần cập nhật khi có nghỉ đột xuất, thay đổi thiết kế, bug dồn.
- Đừng đo Focus Factor cho từng cá nhân để chấm điểm; chỉ dùng ở cấp team để lập kế hoạch thực tế.

## 2. Nguyên tắc phân bổ công việc

Cân nhắc đồng thời các tiêu chí sau khi giao việc:

| Tiêu chí | Câu hỏi cần trả lời |
|---|---|
| Phù hợp kỹ năng | Người này có đủ năng lực cho việc này (domain, công cụ, kỹ thuật)? |
| Rủi ro | Việc rủi ro cao có người đủ kinh nghiệm phụ trách và người review? |
| Phát triển | Có cơ hội giao việc "vừa sức kéo giãn" để người đó học thêm? |
| Cân bằng tải | Tải của từng người so với capacity có đều không? |
| Liên tục ngữ cảnh | Người đã làm module này trước đó có lợi thế gì, có tạo phụ thuộc quá mức? |
| Bus factor | Có ít nhất 2 người hiểu mỗi module/việc then chốt? |
| Ưu tiên kinh doanh | Việc quan trọng nhất có được giao sớm và đủ người? |

Mức tải kế hoạch tham khảo: **70-85% capacity** là lành mạnh; **trên 100%** là cảnh báo quá tải; **dưới 60%** cần xem lại phân công hoặc cơ hội hỗ trợ việc khác. Chỉ số cân bằng tải: `Max tải / Tải trung bình` (càng gần 1 càng đều; trên 1,3 cần điều chỉnh).

Với team Agile, **team tự chọn việc trong sprint planning**; Test Lead gợi ý và cân bằng chứ không áp đặt từng task.

## 3. Theo dõi effort

```
Độ chính xác ước lượng = Effort thực tế / Effort ước lượng     (1.0 là chính xác)
Chênh lệch (%)          = (Thực tế − Ước lượng) / Ước lượng × 100
Tỷ lệ làm lại (rework)  = Effort retest + sửa test case / Tổng effort
Tỷ lệ việc phát sinh    = Effort việc ngoài kế hoạch / Tổng effort
Mức sử dụng (utilization)= Giờ ghi nhận cho công việc / Giờ khả dụng
```

Đọc kết quả theo xu hướng nhiều kỳ, không dựa vào một kỳ. Chênh lệch lớn kéo dài thường do: ước lượng thiếu retest/regression, yêu cầu đổi muộn, môi trường chặn, bug chất lượng thấp từ dev, ước lượng thiếu họp/phối hợp.

## 4. Khung KPI cho team kiểm thử

Chia thành 4 nhóm để cân bằng, tránh chỉ nhìn một khía cạnh:

**A. Chất lượng đầu ra (outcome), quan trọng nhất**
- Defect Leakage (%) = Defects phát hiện sau release (hoặc ở UAT/Production) / Tổng defects × 100. Tham khảo mục tiêu thường gặp: dưới 5%, nên phân tích theo severity.
- DRE (%) = Defects tìm thấy trước release / (Trước release + Sau release) × 100. Tham khảo: từ 90% trở lên là tốt.
- Escaped defects theo severity (Critical/High lọt production).
- Số sự cố production do lỗi chức năng đã thuộc phạm vi test.

**B. Hiệu quả quy trình**
- Test Execution Rate = Test case đã chạy / Tổng test case kế hoạch × 100 (luôn đọc cùng pass rate và coverage).
- Requirement/Risk Coverage (%) = Yêu cầu có test case liên kết / Tổng yêu cầu trong phạm vi × 100.
- Automation Coverage (%) và **độ ổn định** (tỷ lệ flaky, tỷ lệ pass ổn định).
- Defect Resolution Time (thời gian từ mở đến đóng), Bug Reopen Rate = Bug mở lại / Bug đã đóng × 100.
- **Invalid Bug Rate** = Bug bị reject (không phải lỗi/trùng/thiếu thông tin) / Tổng bug báo × 100 (phản ánh chất lượng bug report và hiểu yêu cầu).
- Độ chính xác ước lượng (mục 3), lead time từ build sẵn sàng đến xong test.

**C. Sức khỏe team**
- Cân bằng tải (mục 2), giờ làm thêm (overtime) trung bình, tỷ lệ nghỉ việc, khảo sát nhanh mức hài lòng/căng thẳng, mức chia sẻ kiến thức (số buổi sharing, tài liệu).

**D. Phát triển con người**
- Tiến bộ trong ma trận kỹ năng, giờ đào tạo, chứng chỉ, hoạt động mentoring, cross-training (số người có thể thay thế nhau cho mỗi module).

### Rào chắn khi dùng KPI (guardrails)

1. **Không** dùng "số bug tìm được" hay "số test case chạy" làm KPI cá nhân chính. Chúng khuyến khích báo bug vụn vặt và chạy cho đủ số, không phản ánh chất lượng. "Test case executed" đứng riêng có thể hoàn thành 100% mà vẫn lọt nhiều lỗi.
2. Mỗi KPI cần đủ: **định nghĩa, công thức, nguồn dữ liệu, tần suất đo, người chịu trách nhiệm, ngưỡng, quyết định mà nó phục vụ**. KPI không dẫn tới quyết định nào thì bỏ.
3. Giữ **5-7 KPI chính** cho team; thêm nữa thì loãng.
4. KPI cá nhân kết hợp **kết quả + hành vi + đóng góp cho team**, không chỉ con số đếm; không so sánh tuyệt đối giữa các vai trò khác nhau.
5. Đọc theo **xu hướng và bối cảnh**; đặt ngưỡng dựa trên baseline của chính team, rồi nâng dần.
6. Tự động hóa việc thu thập dữ liệu để tránh tốn công và sai lệch.
7. Cảnh báo hiện tượng "chơi số liệu" (gaming) và nói rõ cách phát hiện.

## 5. Khung đánh giá hiệu suất cá nhân

Bốn trục: **Kết quả công việc**, **Chất lượng và chuyên môn**, **Hợp tác và giao tiếp**, **Phát triển và tác động tới team**. Thang 1-5 nên có mô tả hành vi cụ thể cho từng mức. Mỗi nhận định cần **bằng chứng cụ thể** (tình huống, hành động, kết quả), phản hồi cân bằng điểm mạnh và điểm cần cải thiện, hướng tới hành động tiếp theo. Chú ý tránh thiên kiến: thiên về sự việc gần đây, hiệu ứng hào quang, thiên vị người giống mình, so sánh với cá nhân thay vì tiêu chí.

## 6. Nhịp làm việc gợi ý

Daily sync ngắn (blocker, ưu tiên), weekly planning/status, 1-1 định kỳ (2-4 tuần/lần), retrospective cuối sprint/release, review KPI hằng tháng hoặc quý, review kỹ năng và kế hoạch phát triển hằng quý.
