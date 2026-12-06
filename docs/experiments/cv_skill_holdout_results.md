# Kết quả thực nghiệm AI trên 25 CV đã duyệt

Kết luận: F1 tên trung bình 0,993416; F1 cặp tên–trạng thái 0,924336. Cần đọc cùng phân tích độ phủ danh mục và lỗi phân biệt học tập/công việc.

## 4.7. Thực nghiệm AI trích xuất kỹ năng từ CV giả lập

Thực nghiệm ngày 05/12/2026 đánh giá khả năng tìm tên công nghệ và phân biệt trạng thái bằng chứng trong hồ sơ. Trên 25 CV giả lập, đầu ra nghiên cứu ai-context đạt Micro-F1 tên trung bình 0,993416 qua ba lần chạy; bộ luật hiện có đạt 0,537931. Micro-F1 của cặp tên–trạng thái của AI trung bình là 0,924336. Chênh lệch giữa hai phép đo cho thấy tìm đúng tên chưa đồng nghĩa hiểu đúng bối cảnh ứng dụng kỹ năng.

## 4.7.1. Dữ liệu, nhãn và cách chia tập

Bộ nguồn gồm 30 CV tự biên soạn, mỗi CV một trang PDF, bố cục một cột và có lớp văn bản. Tên, học vấn, kinh nghiệm và số liệu trong hồ sơ đều giả lập. Năm CV-02, CV-03, CV-14, CV-17 và CV-25 được dùng để chốt quy tắc và kiểm tra pipeline. Hai mươi lăm CV còn lại được dành cho lần đánh giá cuối. Hai tập không trùng mã CV; cùng nguồn biên soạn nên chưa thể xem là độc lập về cách tạo dữ liệu hoặc đại diện hồ sơ tuyển dụng thực tế.

**Bảng 4.9. Phân bố bộ CV dành cho đánh giá cuối**

| Nhóm nghề | Số CV | Tiếng Việt | Tiếng Anh |
|---|---|---|---|
| Backend | 6 | 3 | 3 |
| Frontend | 7 | 4 | 3 |
| Data | 6 | 3 | 3 |
| DevOps | 6 | 2 | 4 |
| Tổng | 25 | 12 | 13 |

Nhãn do trợ lý lập dự thảo từ hồ sơ, có đoạn trích nguyên văn, sau đó được chủ dự án duyệt trong hội thoại. Đây là kiểm duyệt nội dung của chủ dự án, chưa phải gán nhãn độc lập bởi nhiều chuyên gia. Tập cuối có 102 lượt nhãn công nghệ theo CV và 128 nhãn kỹ thuật dùng minh họa. Một tên có thể xuất hiện ở nhiều CV; 102 không phải số công nghệ duy nhất. Nhóm kỹ thuật chưa được xác nhận đầy đủ để chấm F1, nên không gộp vào mẫu số công nghệ.

**Bảng 4.10. Trạng thái bằng chứng của 102 nhãn công nghệ**

| Trạng thái | Số nhãn | Cách hiểu trong thực nghiệm |
|---|---|---|
| Đã áp dụng | 87 | CV mô tả hành động sử dụng trong công việc/dự án ngoài học tập. |
| Trong học tập/đồ án | 11 | Có mô tả sử dụng ở môn học, đồ án hoặc lab. |
| Chỉ liệt kê | 0 | Tự khai tên kỹ năng, chưa mô tả áp dụng hoặc mới học. |
| Mới làm quen | 4 | Khai báo mức làm quen hoặc việc học/đọc tài liệu; chưa có mô tả thực hành. |

CV-07 đặt AWS trong mục “Mức làm quen” nhưng chỉ nói chưa từng triển khai dự án. Nhãn familiar_only ở đây ghi nhận mức làm quen tự khai; không xác nhận đã học khóa học hoặc làm bài lab. Việc thiếu lớp “chỉ liệt kê” trong tập cuối được giữ nguyên và công bố là giới hạn, không dùng kết quả mô hình để sửa nhãn.

## 4.7.2. Hai phương pháp và cấu hình chạy

Mốc so sánh rule dùng nguyên hàm _extract_skills của parser JD với danh mục 47 mục. Khi áp dụng sang CV, gộp tên được trả về từ hai nhóm bắt buộc/ưu tiên; không thêm tên từ đáp án và không tự suy ra trạng thái bằng chứng. Vì parser gốc phục vụ JD, kết quả là mốc từ khóa chuyển miền sang CV, chưa phải một hệ trích xuất CV tối ưu.

Phương pháp ai-context là đầu ra thử nghiệm riêng, yêu cầu trả JSON gồm technologies, tên, evidence_status và đoạn trích chứng minh. Các trạng thái là applied, applied_in_study, listed_only và familiar_only. CVAnalysis hiện hành của ứng dụng chưa có trạng thái bằng chứng theo kỹ năng; vì vậy thực nghiệm này đánh giá phiên bản nghiên cứu có bổ sung ngữ cảnh, chưa đo đầy đủ đầu ra đang dùng trong giao diện.

**Bảng 4.11. Cấu hình và kiểm soát thực nghiệm AI**

| Thành phần | Giá trị hoặc quy tắc |
|---|---|
| Model do API công bố | grok-4.20-0309-non-reasoning; cả 75 phản hồi ghi cùng ID. |
| Nhà cung cấp | API tương thích OpenAI tại api1.shupremium.com; không xác minh độc lập backend mô hình. |
| Tham số | temperature = 0,1; max_tokens = 4096; JSON object; SDK OpenAI 1.51.0. |
| Số lần chạy | Bộ luật chạy một lần; AI lặp ba lần trên cùng 25 CV. |
| Đầu vào | Parser CV PyMuPDF của ứng dụng; che email/điện thoại; giới hạn 12.000 ký tự. Cả 25 CV không bị cắt. |
| Toàn vẹn | Lưu hash đầu vào, PDF, nhãn, prompt, policy và mã; cùng văn bản cho cả hai phương pháp. |
| Xử lý lỗi | SDK không tự retry; tối đa ba lượt thử có log; không dùng fallback như kết quả AI thành công. |

Phép chấm dùng cùng bảng tên tương đương cho đáp án và dự đoán, như Postgres/PostgreSQL và Airflow/Apache Airflow. Tên Vue 3 được giữ trong nguồn, còn phép đo tên so theo họ công nghệ Vue và ghi xung đột phiên bản riêng. Không đồng nhất Docker với Docker Compose, Spring với Spring Boot hoặc tự bổ sung React từ Next.js. Tên dự thừa được giữ để tính lỗi; không lọc đầu ra theo danh sách đáp án của từng CV.

JSON được kiểm tra cấu trúc và trích đoạn có xuất hiện trong đầu vào. Bước này xác nhận câu chữ tồn tại, chưa xác minh ý nghĩa của đoạn hoặc năng lực của ứng viên. Điểm tên dựa trên TP/FP/FN; điểm cặp tên–trạng thái chỉ nhận TP khi cả hai cùng đúng. Mẫu lỗi xử lý được chấm bằng dự đoán rỗng và vẫn nằm trong mẫu số. Không tính điểm trạng thái cho bộ luật vì phương pháp này không tạo dự đoán trạng thái.

## 4.7.3. Kết quả tìm tên công nghệ

**Bảng 4.12. Kết quả tên công nghệ trên 25 CV**

| Phương pháp | TP | FP | FN | Micro-P | Micro-R | Micro-F1 |
|---|---|---|---|---|---|---|
| Bộ luật | 39 | 4 | 63 | 0,906977 | 0,382353 | 0,537931 |
| AI lần 1 | 100 | 0 | 2 | 1,000000 | 0,980392 | 0,990099 |
| AI lần 2 | 101 | 0 | 1 | 1,000000 | 0,990196 | 0,995074 |
| AI lần 3 | 101 | 0 | 1 | 1,000000 | 0,990196 | 0,995074 |

Micro-F1 tên trung bình của AI là 0,993416, dao động từ 0,990099 đến 0,995074; độ lệch chuẩn mẫu giữa ba lần là 0,002872. Macro-F1 tên tính trung bình theo CV lần lượt là 0,986286; 0,994286; 0,994286. Ba lượt dự đoán trên cùng bộ 25 CV không tạo thành 75 hồ sơ độc lập, nên độ dao động này chỉ mô tả tính lặp của đợt chạy.

Lần 1, AI bỏ sót Excel ở CV-23 và Linux ở CV-27. Hai lần sau tìm được Excel nhưng vẫn bỏ Linux. Linux nằm trong đoạn học phần của CV-27, cho thấy thông tin ở phần học vấn vẫn có thể bị bỏ qua dù parser đã đọc được. Không có tên công nghệ dự thừa trên ba lượt theo phạm vi và nhãn đã duyệt. Tập tên dự đoán giống nhau qua ba lần ở 24/25 CV; CV-23 là trường hợp thay đổi.

Danh mục mốc từ khóa chỉ bao phủ 39/102 lượt tên tham chiếu sau chuẩn hóa, và bộ luật tìm được đủ 39 lượt này. Cả 63 lượt tên bị thiếu đều nằm ngoài danh mục. Bốn tên dự thừa là Spring ở CV-01 và CV-06, SQL ở CV-05 và AWS ở CV-28; chúng phát sinh khi nhận diện tên rộng hơn tên nguồn cụ thể. Vì vậy, chênh lệch F1 còn phản ánh độ phủ danh mục đóng so với đầu ra mở của LLM. Thực nghiệm chưa tách riêng mức đóng góp của hiểu ngữ cảnh so với độ phủ từ vựng.

## 4.7.4. Kết quả trạng thái bằng chứng và sai số

**Bảng 4.13. Điểm cặp tên–trạng thái của AI**

| Lần | TP cặp | FP cặp | FN cặp | Micro-F1 cặp | Macro-F1 lớp có nhãn |
|---|---|---|---|---|---|
| 1 | 93 | 7 | 9 | 0,920792 | 0,794709 |
| 2 | 94 | 7 | 8 | 0,926108 | 0,796632 |
| 3 | 94 | 7 | 8 | 0,926108 | 0,796632 |

Micro-F1 cặp tên–trạng thái trung bình là 0,924336. Macro-F1 tính trên các lớp có nhãn tham chiếu trung bình là 0,795991, thấp hơn do lớp học tập/đồ án được nhận đúng ít hơn lớp đã áp dụng. Không dùng F1 tên 0,993416 làm chỉ số chung cho toàn bộ mức hiểu hồ sơ.

**Bảng 4.14. Phân bố đối chiếu trạng thái ở từng lần chạy**

| Trạng thái nguồn | Đúng trạng thái | Bị gán đã áp dụng | Thiếu tên | Số nhãn |
|---|---|---|---|---|
| Đã áp dụng, lần 1 | 86 | 0 | 1 | 87 |
| Đã áp dụng, lần 2–3 | 87 | 0 | 0 | 87 mỗi lần |
| Học tập/đồ án, cả ba lần | 3 | 7 | 1 | 11 mỗi lần |
| Mới làm quen, cả ba lần | 4 | 0 | 0 | 4 mỗi lần |
| Chỉ liệt kê | N/A | N/A | N/A | 0 |

Cả ba lần, HTML, CSS, CSS Grid và JavaScript của CV-11 cùng Python, pandas và Matplotlib của CV-19 bị gán applied thay vì applied_in_study. Nguồn lần lượt ghi “Đồ án cá nhân” và “Bài tập nhóm”, nhưng mô hình dùng câu kể thao tác mà bỏ mất bối cảnh học tập. Đây là bảy tên duy nhất có lỗi trạng thái lặp lại ở mỗi lần, tương ứng 21 lượt sai trạng thái; không coi 21 lượt là 21 tình huống độc lập.

Lớp học tập/đồ án chỉ có 3/11 nhãn được nhận đúng cả tên lẫn trạng thái ở mỗi lần, Recall = 0,272727 và F1 = 0,428571. Bốn nhãn mới làm quen được nhận đúng nhưng số mẫu còn nhỏ. Lớp chỉ liệt kê không có nhãn tham chiếu, nên Recall/F1 theo lớp ghi N/A. Trong đợt này không có xung đột phiên bản hoặc mục alias/trạng thái trùng cần phân xử do bộ chấm phát hiện; điều đó không thay thế kiểm tra chất lượng ngữ nghĩa.

## 4.7.5. Thời gian, khả năng tái lập và giới hạn

Cả 75 bản ghi AI thành công ở lần gọi đầu, không có retry hoặc fallback. Thời gian trung bình của bước gọi và kiểm tra đầu ra là 3,194060 giây/CV, trung vị 3,000297 giây/CV. Tổng token do nhà cung cấp báo là 82.314, gồm 69.804 token đầu vào và 12.510 đầu ra. Những giá trị này không phải số đo toàn bộ luồng upload–OCR–cơ sở dữ liệu, cũng không xác nhận chi phí hóa đơn thực tế.

Bằng chứng lưu tại docs/experiments/runs/holdout-final: manifest, policy, văn bản đầu vào, cấu hình, prompt, từng phản hồi và báo cáo từng lần. Phân tích kiểm tra lại từ bản ghi gốc được lưu trong cv_skill_holdout_analysis.json; tái tính từ dữ liệu cho cùng số đếm và chỉ số. Bản phân tích không gọi thêm API và không đổi nhãn, prompt hoặc công thức sau khi xem kết quả. Hướng dẫn dùng thư mục mới cho mỗi lần chạy nằm trong cv_skill_experiment_runbook.md.

Kết quả hỗ trợ kết luận rằng phiên bản ai-context nhận diện tốt tên công nghệ trên bộ CV giả lập đã chọn và vượt mốc từ khóa về độ phủ tên. Chưa thể suy rộng thành độ chính xác 99,34% trên CV thực tế, năng lực tuyển dụng hoặc khả năng hiểu đúng mọi ngữ cảnh. Dữ liệu có phần kỹ năng rõ, bố cục đồng nhất, chưa có scan hoặc nhiều cột; chưa có người gán nhãn độc lập. Chỉ có một mô hình do nhà cung cấp trung gian định danh và ba lượt trên cùng 25 CV.

Lỗi phân biệt học tập với công việc vẫn cần được xử lý ở nghiên cứu tiếp theo. Sau khi đã xem điểm tập cuối, mọi thay đổi prompt hoặc danh mục phải được ghi thành phiên bản mới và đánh giá trên dữ liệu mới nếu muốn giữ tuyên bố đánh giá độc lập. Bộ nhãn kỹ thuật, lời khuyên học tập, trình độ kỹ năng, số năm và chất lượng xếp hạng CV–JD vẫn cần phép đo riêng.

Nguồn: [báo cáo AI](runs/holdout-final/ai-context-scores.json), [báo cáo bộ luật](runs/holdout-final/rule-scores.json), [phân tích tái kiểm tra](cv_skill_holdout_analysis.json), [hướng dẫn chạy](cv_skill_experiment_runbook.md).
