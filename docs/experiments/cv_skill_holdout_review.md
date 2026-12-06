# Đề xuất duyệt bộ nhãn 25 CV

**Ngày rà soát: 05/12/2026. Kết luận: phù hợp để người dùng duyệt trong phạm vi thực nghiệm ban đầu trên CV giả lập, sau các điều chỉnh bên dưới.**

Người dùng đã duyệt bộ nhãn 25 CV và D1-D6 ngày 05/12/2026 bằng xác nhận “tôi đã duyệt”. JSON đã ghi nhận quyết định. Quyết định ngày 03/12 vẫn áp dụng riêng cho quy tắc 0.2 và 5 CV hiệu chỉnh. Việc duyệt nhãn chưa xác nhận chất lượng AI.

## Nội dung đề xuất duyệt

Duyệt một gói gồm: nội dung 230 nhãn của 25 CV sau sửa, cách hiểu bằng chứng, phạm vi công nghệ/API và cách chuẩn hóa tên ở D1-D6. Việc duyệt cho phép chuẩn bị bộ chạy/chấm; chưa phải xác nhận chất lượng AI hoặc kết quả thực nghiệm.

## Kết quả kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Tài liệu nguồn | 25 PDF, mỗi tệp một trang; đủ bốn nhóm nghề, 12 CV tiếng Việt và 13 tiếng Anh. |
| Nhãn và chứng minh | 230 nhãn, 237 trích đoạn tìm thấy trong nguồn sau khi nối khoảng trắng do PDF. |
| Toàn vẹn | Hash ZIP, PDF và văn bản khớp; không trùng ID nhãn hoặc khóa trong cùng CV. |
| Chia tập | 5 CV hiệu chỉnh và 25 CV đánh giá không trùng mã. Không sửa 53 nhãn đã duyệt. |
| Chuẩn hóa đề xuất | Không có alias trỏ sang hai đích hoặc làm gộp hai nhãn công nghệ khác nhau trên cùng CV trong bộ hiện tại. |
| Phạm vi kiểm chứng | Đối chiếu với nội dung tự khai; không xác minh năng lực người thật, OCR, hệ thống production hay hiệu quả tuyển dụng. |

## Điều chỉnh để sát bằng chứng

| Mã | Trước | Sau | Lý do |
|---|---|---|---|
| CV-04-09 | Xác thực dữ liệu đầu vào | Kiểm tra dữ liệu đầu vào | CV mô tả trả lỗi theo trường dữ liệu. Dùng “kiểm tra” để tránh nhầm với xác thực danh tính; không suy ra cơ chế authentication. |
| CV-06-08 | Kiểm thử hợp đồng API | Hướng dẫn kiểm thử hợp đồng API | Bằng chứng trực tiếp là hướng dẫn hai kỹ sư về contract testing; không tự khẳng định ứng viên đã viết hoặc chạy toàn bộ bộ kiểm thử. |
| CV-09-05 | Thiết kế giao diện thích ứng | Thiết kế giao diện cho điện thoại | CV mô tả trang đặt lịch trên điện thoại. Chưa có đủ mô tả để kết luận thiết kế thích ứng trên nhiều loại màn hình. |
| CV-12-07 | Loại CSS không dùng | Loại bỏ định dạng trình bày không dùng | Nguồn chỉ nêu unused styles. Giữ đúng phạm vi trình bày, không tự chuyển thành bằng chứng một nhãn công nghệ CSS độc lập. |
| CV-15-05 | Thiết kế giao diện thích ứng | Trình bày dữ liệu trên màn hình nhỏ | Bằng chứng là chuyển giữa bảng và biểu đồ để đọc trên màn hình nhỏ; không suy ra toàn bộ thiết kế responsive. |
| CV-20-09 | Thiết kế thực nghiệm - Chỉ liệt kê | Thiết kế thực nghiệm - Mới làm quen | CV ghi đã học experimental design, không mô tả bài thực hành cụ thể. Ghi đã học/làm quen theo quy tắc 0.2; không suy ra đã thiết kế hoặc thực hiện thực nghiệm. |
| CV-22-10 | Thiết kế nhánh dự phòng khi thiếu dữ liệu | Đề xuất quy tắc dự phòng khi thiếu dữ liệu | Nguồn ghi Proposed fallback rules: xác nhận hành động đề xuất, chưa xác nhận đã hiện thực, triển khai hoặc đo hiệu quả. |
| CV-27-06 | Khôi phục bản dựng | Ghi hướng dẫn khôi phục bản dựng | CV mô tả ghi lại lệnh và hướng dẫn cho môi trường lab; chưa xác nhận đã thực hiện một lần phục hồi thành công. |

Mã nhãn và đoạn chứng minh được giữ nguyên. AWS ở CV-07 được bổ sung cờ nguồn tự khai theo tiêu đề, vì câu chỉ nói chưa triển khai. Các chú thích của Storybook, axe-core và nhóm AWS cũng được tách cho đúng công nghệ tương ứng.

## Quyết định cụ thể đề xuất

| Mã | Chủ đề | Nội dung |
|---|---|---|
| D1 | Phạm vi công nghệ | Tính ngôn ngữ, framework, thư viện, sản phẩm, dịch vụ, đặc tả và API/tính năng nền tảng có tên riêng được CV nêu. Giữ OpenAPI, CSS Grid, Reactive Forms, Web Components, IndexedDB, Service Worker và GraphQL. REST/REST API, CI/CD và GitOps vẫn thuộc kỹ thuật/phong cách làm việc; không trộn vào phép đo tên công nghệ. |
| D2 | Tên tương đương | Áp dụng cùng bảng ánh xạ đề xuất cho đáp án và dự đoán của cả hai phương pháp, bảo toàn tên gốc. Không mở rộng quan hệ cha-con thành tên đồng nghĩa. Phần AWS/Angular chỉ áp dụng khi ngữ cảnh nguồn đủ rõ; trường hợp chưa rõ đưa vào danh sách cần phân xử, không tự cho khớp. |
| D3 | Phiên bản | Phép đo tên dùng họ công nghệ Vue; vẫn lưu Vue 3 nguyên văn và lưu phiên bản 3 riêng. Tên Vue chung không bị coi là sai tên; phiên bản mâu thuẫn phải được báo riêng, không diễn giải F1 tên thành chính xác phiên bản. Không tự xóa mọi số trong tên công nghệ (ví dụ k6). |
| D4 | AWS ở CV-07 | Giữ familiar_only với nguồn là tiêu đề Mức làm quen tự khai; câu không xác nhận đã học hoặc thực hành AWS. Khi đối chiếu bằng chứng, báo riêng trường hợp tự khai này và không dùng làm ví dụ đã hoàn thành khóa học. |
| D5 | Kỹ thuật và năng lực | Giữ 128 nhãn kỹ thuật làm minh họa có bằng chứng. Chưa chấm F1 kỹ thuật vì chưa có bộ nhãn đầy đủ và quy tắc chống đếm chồng. Không quy đổi số tên công nghệ thành số năng lực độc lập hoặc mức đáp ứng JD. |
| D6 | Tập đánh giá và chỉ số | Chỉ dùng 25 CV để chấm cuối sau khi chốt thiết kế. Báo cáo riêng F1 tên và kết quả tên-trạng thái khi có đầu ra trạng thái; không suy đoán trạng thái từ tên hoặc proficiency_level. Giữ lỗi, lượt thử lại và kết quả dự phòng trong log, không ghi fallback thành kết quả AI thành công. |

## Bảng tên tương đương đề xuất

Danh sách áp dụng đối xứng cho nhãn và dự đoán, không phụ thuộc phương pháp. Giữ skill_key và tên nguồn; đây là lớp chuẩn hóa của phép đo, chưa thay hàm chuẩn hóa trong ứng dụng. Các tên chưa có ánh xạ dùng chuẩn hóa chữ/khoảng trắng sẵn có; không tự thêm alias sau khi xem điểm mô hình.

| Tên chung dùng so sánh | Tên chấp nhận | Điều kiện |
|---|---|---|
| Node.js | Node.js, NodeJS, Node JS | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| PostgreSQL | PostgreSQL, Postgres | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Go | Go, Golang | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| .NET | .NET, DotNet, Dot Net | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| React | React, React.js, ReactJS | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Next.js | Next.js, NextJS | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| NestJS | NestJS, Nest.js | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Express | Express, Express.js | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Vue | Vue, Vue.js, VueJS, Vue 3, Vue3, Vue.js 3 | Chỉ so họ công nghệ; lưu phiên bản 3 riêng, báo mâu thuẫn phiên bản riêng. |
| Apache Airflow | Apache Airflow, Airflow | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Spark | Spark, Apache Spark | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Spark Structured Streaming | Spark Structured Streaming, Apache Spark Structured Streaming | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Spring Boot | Spring Boot, SpringBoot | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| SQL Server | SQL Server, Microsoft SQL Server, MSSQL, MS SQL Server | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| scikit-learn | scikit-learn, scikit learn, sklearn | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Power BI | Power BI, PowerBI, Microsoft Power BI | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Argo CD | Argo CD, ArgoCD | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Service Worker | Service Worker, Service Workers | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Web Components | Web Components, Web Component | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| CSS Grid | CSS Grid, CSS Grid Layout | Tên tương đương; không mở rộng sang công nghệ liên quan. |
| Reactive Forms | Reactive Forms, Angular Reactive Forms | Nguồn phải xác định Angular. |
| GitLab CI | GitLab CI, GitLab CI/CD | Đúng sản phẩm pipeline của GitLab, không phải CI/CD tổng quát. |
| AWS VPC | AWS VPC, Amazon VPC, Amazon Virtual Private Cloud, VPC | Nguồn phải xác định dịch vụ AWS; tên chung thiếu ngữ cảnh đưa ra phân xử. |
| ECS | ECS, Amazon ECS, AWS ECS, Amazon Elastic Container Service | Nguồn phải xác định dịch vụ AWS; tên chung thiếu ngữ cảnh đưa ra phân xử. |
| IAM | IAM, AWS IAM, Amazon IAM, AWS Identity and Access Management | Nguồn phải xác định dịch vụ AWS; tên chung thiếu ngữ cảnh đưa ra phân xử. |
| CloudWatch | CloudWatch, Amazon CloudWatch, AWS CloudWatch | Nguồn phải xác định dịch vụ AWS; tên chung thiếu ngữ cảnh đưa ra phân xử. |

Không gộp: Docker/Docker Compose, Spark/Spark Structured Streaming, Spring/Spring Boot, C/C++/C#, AWS/AWS VPC, React/Next.js, Git/GitLab CI. Không suy ra SQL từ SQL Server hoặc JavaScript từ Node.js. Nếu hai tên đều được CV nêu trực tiếp thì giữ các thực thể tương ứng, không xem số tên là số năng lực độc lập.

## Giới hạn phải ghi trong báo cáo

| Trạng thái công nghệ | Số nhãn |
|---|---:|
| Đã áp dụng | 87 |
| Trong học tập/đồ án | 11 |
| Mới làm quen | 4 |
| Chỉ liệt kê | 0 |

- Tập cuối không có nhãn công nghệ chỉ liệt kê. Recall và F1 theo lớp đó chưa có đủ hỗ trợ để diễn giải; ghi N/A và số đếm, không đặt thành 0 hoặc 1 như một kết quả đã kiểm chứng. Nếu mô hình dự đoán sai lớp đó, vẫn phải ghi nhận các dự đoán sai trong ma trận và điểm tổng.
- Bốn nhãn làm quen quá ít để kết luận độ tin cậy trên thị trường. Báo cả số đếm và từng trường hợp, đặc biệt AWS tự khai ở CV-07.
- Bộ CV giả lập có bố cục đồng nhất và lớp chữ; không đại diện PDF scan, CV nhiều cột hoặc biến thể tự nhiên của hồ sơ thật.
- Kỹ thuật chỉ có danh sách minh họa; chưa công bố F1 kỹ thuật hoặc dùng tổng 230 nhãn làm mẫu số chung cho công nghệ.
- Nếu đầu ra hiện hành không có trạng thái, chỉ công bố kết quả tên công nghệ của đầu ra đó. Phiên bản thử nghiệm có bổ sung trạng thái phải được mô tả riêng, không gọi là tính năng đã có trong ứng dụng.
- Bộ luật hiện tại xuất phát từ parser JD. Nếu dùng làm mốc trên CV, mô tả rõ chuyển miền đầu vào và giữ nguyên cấu hình; không khẳng định đó là một hệ trích xuất CV đã tối ưu.
- Không dùng script chấm 20 câu trực tiếp cho JSON này. Chuẩn bị bộ chạy có đường dẫn đầu ra riêng để không ghi đè docs/skill_extraction_eval.json.

## Căn cứ cho thiết kế

Các lựa chọn D1-D6 là định nghĩa vận hành đề xuất cho đồ án, không phải tiêu chuẩn tuyển dụng phổ quát. [Hướng dẫn đánh giá của OpenAI](https://developers.openai.com/api/docs/guides/evaluation-best-practices) khuyến nghị đánh giá theo tác vụ và dữ liệu đại diện, kết hợp số đo với người đánh giá. [Đặc tả OpenAPI](https://spec.openapis.org/oas/latest.html) mô tả một chuẩn giao diện cho HTTP API; vì vậy OpenAPI được đề xuất giữ như tên chuẩn/API. [Tài liệu Vue](https://vuejs.org/guide/introduction.html) xác định phiên bản 3; phép đo tên họ công nghệ và phép đối chiếu phiên bản được tách rõ. Các trang được đọc ngày 05/12/2026.

## Nội dung để người dùng xác nhận

> Tôi duyệt bộ nhãn 25 CV sau rà soát ngày 05/12/2026 và các đề xuất D1-D6; hãy chuẩn bị bộ chạy thực nghiệm theo phạm vi này.

Việc xin duyệt nhãn mới xuất phát từ yêu cầu của người dùng trong hội thoại: kiểm duyệt trước khi chốt toàn bộ dữ liệu. Đây là bản đề xuất cụ thể để duyệt, không yêu cầu người dùng tự xử lý các chi tiết kỹ thuật.

[Mở bảng 25 CV sau sửa](cv_skill_holdout_labels_draft.md). [Mở dữ liệu JSON](../../data/ground_truth/cv_skill_holdout_labels_draft.json).


## Quyết định đã nhận

Ngày 05/12/2026: người dùng xác nhận “tôi đã duyệt”. Phạm vi gồm nhãn 25 CV sau rà soát, D1-D6 và chuẩn bị bộ chạy. Xem [hướng dẫn thực nghiệm](cv_skill_experiment_runbook.md). Các mục đề xuất phía trên được giữ làm lịch sử nội dung đã duyệt.
