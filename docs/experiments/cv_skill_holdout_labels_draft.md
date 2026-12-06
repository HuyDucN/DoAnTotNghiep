# Bảng nhãn kỹ năng 25 CV đã được duyệt

**Trạng thái: người dùng đã duyệt 230 nhãn của 25 CV và D1-D6 ngày 05/12/2026, với xác nhận “tôi đã duyệt”.**

Quy tắc bản 0.2 và 5 CV hiệu chỉnh đã được người dùng duyệt ngày 03/12/2026. Đợt rà soát này giữ 25 CV riêng, không sửa nội dung 53 nhãn đã duyệt. Nguồn là CV giả lập một trang, một cột và có lớp chữ.

Quy tắc nền: [bản 0.2 đã duyệt](cv_skill_pilot_labels_draft.md). Đề xuất cần duyệt: [kết quả rà soát và cách chấm](cv_skill_holdout_review.md). Dữ liệu: [JSON của 25 CV](../../data/ground_truth/cv_skill_holdout_labels_draft.json).

## Kết luận rà soát

- Đủ 25 CV, 230 nhãn và 237 trích đoạn có trong PDF nguồn; SHA-256 của ZIP, PDF và văn bản khớp dữ liệu đã lưu.
- 102 nhãn công nghệ và 128 nhãn kỹ thuật. Đã thu hẹp một số tên kỹ thuật để đúng hành động CV thực sự mô tả; mã nhãn được giữ ổn định.
- AWS ở CV-07 giữ mức làm quen tự khai, không khẳng định đã học hoặc đã triển khai.
- Phạm vi công nghệ/API, alias và phiên bản D1-D6 đã được duyệt; bộ chạy nghiên cứu dùng policy cố định riêng. Chưa thay mã nghiệp vụ của ứng dụng.
- Nhóm kỹ thuật là minh họa; không dùng danh sách 128 mục này làm bộ nhãn đầy đủ để tính F1 kỹ thuật.

## Phân bố bằng chứng công nghệ

| Trạng thái | Số nhãn |
|---|---:|
| Đã áp dụng | 87 |
| Đã áp dụng trong học tập/đồ án | 11 |
| Mới làm quen | 4 |
| Chỉ liệt kê | 0 |
| **Tổng** | **102** |

Không có nhãn công nghệ chỉ liệt kê trong tập 25 CV: chất lượng nhận diện nhóm đó chưa được kiểm chứng ở lần chấm cuối. Giữ nguyên dữ liệu, công bố giới hạn thay vì bổ sung đáp án theo kết quả mô hình.

## Tổng hợp theo CV

| CV | Nhóm | Ngôn ngữ | Công nghệ | Kỹ thuật | Tổng nhãn |
|---|---|---|---:|---:|---:|
| CV-01 | Backend | VI | 4 | 5 | 9 |
| CV-04 | Backend | EN | 4 | 5 | 9 |
| CV-05 | Backend | VI | 4 | 5 | 9 |
| CV-06 | Backend | EN | 6 | 6 | 12 |
| CV-07 | Backend | VI | 5 | 4 | 9 |
| CV-08 | Backend | EN | 5 | 5 | 10 |
| CV-09 | Frontend | VI | 4 | 5 | 9 |
| CV-10 | Frontend | EN | 6 | 5 | 11 |
| CV-11 | Frontend | VI | 5 | 4 | 9 |
| CV-12 | Frontend | EN | 4 | 5 | 9 |
| CV-13 | Frontend | VI | 3 | 4 | 7 |
| CV-15 | Frontend | VI | 3 | 6 | 9 |
| CV-16 | Frontend | EN | 6 | 4 | 10 |
| CV-18 | Data | EN | 3 | 6 | 9 |
| CV-19 | Data | VI | 4 | 5 | 9 |
| CV-20 | Data | EN | 3 | 6 | 9 |
| CV-21 | Data | VI | 3 | 5 | 8 |
| CV-22 | Data | EN | 4 | 6 | 10 |
| CV-23 | Data | VI | 3 | 5 | 8 |
| CV-24 | DevOps | EN | 4 | 5 | 9 |
| CV-26 | DevOps | EN | 3 | 6 | 9 |
| CV-27 | DevOps | VI | 4 | 5 | 9 |
| CV-28 | DevOps | EN | 5 | 5 | 10 |
| CV-29 | DevOps | VI | 4 | 5 | 9 |
| CV-30 | DevOps | EN | 3 | 6 | 9 |
| **Tổng** | | | **102** | **128** | **230** |

## Những trường hợp đã có đề xuất xử lý

| CV | Đề xuất để duyệt |
|---|---|
| CV-04 | Giữ OpenAPI theo D1; Go/Golang theo D2. Chấp nhận tên chuẩn/API có tên riêng trong phạm vi công nghệ đề xuất. |
| CV-07 | Giữ AWS là làm quen tự khai theo D4; chưa có bằng chứng đã học hoặc thực hành. |
| CV-10 | Chấm tên họ công nghệ Vue theo D3, giữ Vue 3 nguyên văn và kiểm tra phiên bản riêng; không xóa số tùy tiện. |
| CV-11 | CSS và CSS Grid đều được nêu: giữ hai tên thực thể, không xem là hai năng lực độc lập. |
| CV-12 | Next.js có liên quan React nhưng CV không nêu React: không tự thêm React. Tailwind CSS không tự tạo thêm nhãn CSS độc lập. |
| CV-13 | Giữ Reactive Forms là API/tính năng có tên riêng theo D1; ánh xạ tên đầy đủ cần ngữ cảnh Angular. |
| CV-15 | GraphQL mới ở mức nhập môn; REST được mô tả là cách dự án hiện tại sử dụng. Không tự suy ra GraphQL đã triển khai hoặc tự thêm JavaScript từ SvelteKit. |
| CV-16 | Giữ Web Components, IndexedDB và Service Worker theo D1; không suy ra thư viện hoặc framework khác. |
| CV-18 | Airflow và Apache Airflow là nhóm tên tương đương đề xuất D2; không loại do danh mục bộ luật chưa có. |
| CV-19 | Spark ở mục làm quen chỉ có bằng chứng đọc tài liệu môn học, chưa thực hành. Không tự thêm Jupyter từ từ notebook. |
| CV-21 | Giữ Spark Structured Streaming là tên được nêu; không tự sinh nhãn Spark riêng từ quan hệ nền tảng. |
| CV-27 | Docker và Docker Compose đều được nhắc trực tiếp nên giữ cả hai tên. Linux nằm ở học phần và có mô tả thực hành, không bỏ sót vì nằm ngoài mục kỹ năng. |
| CV-28 | Ánh xạ tên VPC/ECS/IAM/CloudWatch chỉ khi có bối cảnh AWS; không tự thêm nhãn AWS tổng quát. |

Các quyết định D1-D6 đã được duyệt và được lưu trong policy cố định của thực nghiệm. Tên liên quan hoặc tên cha-con không tự trở thành alias. Giữ toàn bộ dự đoán để chấm, không lọc bằng danh sách đáp án từng CV.

## CV-01 - Backend - VI

Tệp trong ZIP: `Backend/CV-01.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-01-01 | Java | Đã áp dụng | “Dùng Java và Spring Boot viết REST API.” |
| CV-01-02 | Spring Boot | Đã áp dụng | “Dùng Java và Spring Boot viết REST API.” |
| CV-01-03 | PostgreSQL | Đã áp dụng | “Lưu lịch hẹn trong PostgreSQL, đánh chỉ mục theo mã chi nhánh và ngày.” |
| CV-01-04 | JUnit | Đã áp dụng | “Viết test JUnit cho trường hợp đặt trùng.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-01-05 | Xây dựng REST API | Đã áp dụng | “Dùng Java và Spring Boot viết REST API.” |
| CV-01-06 | Thiết kế chỉ mục cơ sở dữ liệu | Đã áp dụng | “Lưu lịch hẹn trong PostgreSQL, đánh chỉ mục theo mã chi nhánh và ngày.” |
| CV-01-07 | Giao dịch và khóa | Đã áp dụng | “Thêm giao dịch khóa theo khung giờ và dùng 24 ca kiểm thử đồng thời để kiểm tra hai người đặt cùng một suất.” |
| CV-01-08 | Kiểm thử đồng thời | Đã áp dụng | “dùng 24 ca kiểm thử đồng thời để kiểm tra hai người đặt cùng một suất.” |
| CV-01-09 | Viết migration | Đã áp dụng trong học tập/đồ án | “Tự viết migration và dữ liệu mẫu để nhóm có thể chạy thử trên máy riêng.” |

Lưu ý khi kiểm duyệt:

- **CV-01-07 - Giao dịch và khóa:** CV mô tả dùng giao dịch và khóa; không suy ra loại khóa hoặc mức cô lập cụ thể.
- **CV-01-09 - Viết migration:** Nguồn là dự án học kỳ; không đồng nhất với migration trong công việc.

## CV-04 - Backend - EN

Tệp trong ZIP: `Backend/CV-04.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-04-01 | Go | Đã áp dụng | “Implemented handlers in Go.” |
| CV-04-02 | SQLite | Đã áp dụng | “Used SQLite for local development and PostgreSQL in the shared environment.” |
| CV-04-03 | PostgreSQL | Đã áp dụng | “Used SQLite for local development and PostgreSQL in the shared environment.” |
| CV-04-04 | OpenAPI | Đã áp dụng | “published an OpenAPI specification for partner teams.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-04-05 | REST API | Chỉ liệt kê | “Programming and APIs · Go, REST API, OpenAPI, pagination” |
| CV-04-06 | Kiểm thử tích hợp | Đã áp dụng | “Added integration tests for pagination and authorization.” |
| CV-04-07 | Phân trang | Đã áp dụng | “Tested pagination against 1,200 generated events and fixed repeated entries when new updates arrived between page requests.” |
| CV-04-08 | Kiểm thử phân quyền | Đã áp dụng | “Added integration tests for pagination and authorization.” |
| CV-04-09 | Kiểm tra dữ liệu đầu vào | Đã áp dụng | “Returned field-level validation errors and published an OpenAPI specification for partner teams.” |

Lưu ý khi kiểm duyệt:

- **CV-04-04 - OpenAPI:** Đề xuất giữ OpenAPI trong phạm vi công nghệ/chuẩn/API có tên riêng; CV mô tả đã công bố một đặc tả. Phạm vi này chờ người dùng duyệt trong đề xuất ngày 05/12/2026.
- **CV-04-05 - REST API:** Dự án có endpoints nhưng chưa nêu rõ REST ngoài mục kỹ năng; ghi tự khai.
- **CV-04-08 - Kiểm thử phân quyền:** Bằng chứng là kiểm thử; không tự gán thiết kế toàn bộ cơ chế phân quyền.
- **CV-04-09 - Kiểm tra dữ liệu đầu vào:** CV mô tả trả lỗi theo trường dữ liệu. Dùng “kiểm tra” để tránh nhầm với xác thực danh tính; không suy ra cơ chế authentication.

## CV-05 - Backend - VI

Tệp trong ZIP: `Backend/CV-05.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-05-01 | C# | Đã áp dụng | “Xây consumer bằng C# và .NET.” |
| CV-05-02 | .NET | Đã áp dụng | “Xây consumer bằng C# và .NET.” |
| CV-05-03 | RabbitMQ | Đã áp dụng | “Cấu hình RabbitMQ chuyển thư lỗi sang hàng đợi riêng.” |
| CV-05-04 | SQL Server | Đã áp dụng | “Lưu lịch sử gửi trong SQL Server.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-05-05 | Xử lý nền | Đã áp dụng | “Chuyển luồng gửi thông báo sang xử lý nền để thao tác cập nhật đơn phản hồi nhanh hơn.” |
| CV-05-06 | Giới hạn số lần thử lại | Đã áp dụng | “Thêm cơ chế giới hạn số lần xử lý lại.” |
| CV-05-07 | Xử lý hàng đợi lỗi | Đã áp dụng | “Cấu hình RabbitMQ chuyển thư lỗi sang hàng đợi riêng.” |
| CV-05-08 | Gửi lại thông báo có nhật ký | Đã áp dụng | “Bổ sung công cụ gửi lại theo mã đơn, với nhật ký người thao tác và lý do gửi.” |
| CV-05-09 | Đối soát | Đã áp dụng trong học tập/đồ án | “Phụ trách xử lý thay đổi trạng thái và lập bảng đối soát.” |

Lưu ý khi kiểm duyệt:

- **CV-05-04 - SQL Server:** Giữ SQL Server là tên sản phẩm; không tự tạo nhãn SQL hoặc MySQL từ quan hệ tên.
- **CV-05-09 - Đối soát:** Bảng đối soát thuộc dự án học phần; CV không nêu công cụ cụ thể.

## CV-06 - Backend - EN

Tệp trong ZIP: `Backend/CV-06.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-06-01 | Kotlin | Đã áp dụng | “Used Kotlin and Spring Boot for the new service.” |
| CV-06-02 | Spring Boot | Đã áp dụng | “Used Kotlin and Spring Boot for the new service.” |
| CV-06-03 | PostgreSQL | Đã áp dụng | “Captured PostgreSQL changes with Debezium and published them to Kafka.” |
| CV-06-04 | Debezium | Đã áp dụng | “Captured PostgreSQL changes with Debezium and published them to Kafka.” |
| CV-06-05 | Kafka | Đã áp dụng | “Captured PostgreSQL changes with Debezium and published them to Kafka.” |
| CV-06-06 | Grafana | Đã áp dụng | “Used Grafana panels to track replication lag during rollout.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-06-07 | Tương thích API | Đã áp dụng | “Kept the old and new API contracts compatible during migration and defined rollback criteria with QA.” |
| CV-06-08 | Hướng dẫn kiểm thử hợp đồng API | Đã áp dụng | “Mentored two engineers on contract testing.” |
| CV-06-09 | Thu nhận thay đổi dữ liệu | Đã áp dụng | “Captured PostgreSQL changes with Debezium and published them to Kafka.” |
| CV-06-10 | Migration theo giai đoạn | Đã áp dụng | “Led a staged split of a membership service.” |
| CV-06-11 | Đối chiếu dữ liệu sau migration | Đã áp dụng | “Reconciled record counts and compared authorization outcomes for five common member roles.” |
| CV-06-12 | Kiểm tra bằng shadow traffic | Đã áp dụng | “Ran shadow traffic during the migration window and used the differences to resolve two mapping errors before cutover.” |

Lưu ý khi kiểm duyệt:

- **CV-06-08 - Hướng dẫn kiểm thử hợp đồng API:** Bằng chứng trực tiếp là hướng dẫn hai kỹ sư về contract testing; không tự khẳng định ứng viên đã viết hoặc chạy toàn bộ bộ kiểm thử.
- **CV-06-09 - Thu nhận thay đổi dữ liệu:** Diễn giải hành động bắt thay đổi dữ liệu; không thêm nhãn công nghệ CDC riêng.

## CV-07 - Backend - VI

Tệp trong ZIP: `Backend/CV-07.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-07-01 | PHP | Đã áp dụng | “Viết API bằng PHP và Laravel.” |
| CV-07-02 | Laravel | Đã áp dụng | “Viết API bằng PHP và Laravel.” |
| CV-07-03 | Eloquent | Đã áp dụng | “Dùng Eloquent cho truy vấn và Redis để giữ mã xác nhận có thời hạn.” |
| CV-07-04 | Redis | Đã áp dụng | “Dùng Eloquent cho truy vấn và Redis để giữ mã xác nhận có thời hạn.” |
| CV-07-05 | AWS | Mới làm quen | “Mức làm quen · AWS — chưa từng triển khai dự án lên nền tảng này.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-07-06 | Webhook thanh toán | Đã áp dụng | “Tích hợp webhook từ cổng thanh toán ở môi trường thử nghiệm.” |
| CV-07-07 | Mã xác nhận có thời hạn | Đã áp dụng | “Dùng Eloquent cho truy vấn và Redis để giữ mã xác nhận có thời hạn.” |
| CV-07-08 | Giao dịch xử lý mã nhận món | Đã áp dụng | “Làm chức năng quét mã tại quầy, kiểm tra thời hạn và đánh dấu đã nhận trong giao dịch.” |
| CV-07-09 | Kiểm thử mã trùng và phân quyền cửa hàng | Đã áp dụng | “Bộ kiểm thử có ca khách đổi giờ, nhân viên quét lại mã và mã thuộc sai cửa hàng.” |

Lưu ý khi kiểm duyệt:

- **CV-07-05 - AWS:** Giữ familiar_only vì ứng viên đặt AWS trong mục “Mức làm quen”. Câu chỉ xác nhận chưa từng triển khai; không xác nhận đã hoàn thành khóa học, bài lab hoặc thậm chí đã đọc tài liệu. Khi báo cáo cần ghi đây là mức làm quen tự khai; bằng chứng thực hành chưa xác định.
- **CV-07-06 - Webhook thanh toán:** Có mô tả tích hợp tại môi trường thử nghiệm; không khẳng định đã vận hành production.
- **CV-07-09 - Kiểm thử mã trùng và phân quyền cửa hàng:** CV nêu bộ test; chưa chỉ rõ ứng viên tự viết từng ca.

## CV-08 - Backend - EN

Tệp trong ZIP: `Backend/CV-08.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-08-01 | TypeScript | Đã áp dụng | “Wrote TypeScript services with NestJS.” |
| CV-08-02 | NestJS | Đã áp dụng | “Wrote TypeScript services with NestJS.” |
| CV-08-03 | MongoDB | Đã áp dụng | “Used MongoDB for policy documents and Jest for integration tests.” |
| CV-08-04 | Jest | Đã áp dụng | “Used MongoDB for policy documents and Jest for integration tests.” |
| CV-08-05 | k6 | Đã áp dụng | “Ran a small load test with k6 before opening the feature to all teams.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-08-06 | Kiểm soát truy cập bằng middleware | Đã áp dụng | “Moved common access checks into middleware and added an audit record for policy changes.” |
| CV-08-07 | Kiểm thử tích hợp | Đã áp dụng | “Used MongoDB for policy documents and Jest for integration tests.” |
| CV-08-08 | Phân tích hiệu năng truy vấn | Đã áp dụng | “Profiled slow lookups and simplified the policy query.” |
| CV-08-09 | Kiểm thử tải | Đã áp dụng | “Ran a small load test with k6 before opening the feature to all teams.” |
| CV-08-10 | Xuất dữ liệu có phân trang và giới hạn quyền | Đã áp dụng | “Implemented a paginated export of resource grants for internal access reviews.”<br>“checked that delegated administrators only received grants within their scope.” |

Lưu ý khi kiểm duyệt:

- **CV-08-09 - Kiểm thử tải:** Giữ đúng quy mô small load test; không suy ra tải cao đã được kiểm chứng.

## CV-09 - Frontend - VI

Tệp trong ZIP: `Frontend/CV-09.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-09-01 | React | Đã áp dụng | “Hiện thực bằng React và TypeScript.” |
| CV-09-02 | TypeScript | Đã áp dụng | “Hiện thực bằng React và TypeScript.” |
| CV-09-03 | React Hook Form | Đã áp dụng | “Dùng React Hook Form cho biểu mẫu, kiểm tra nhãn và thứ tự focus khi dùng bàn phím.” |
| CV-09-04 | Playwright | Đã áp dụng | “Viết kiểm thử Playwright cho luồng đổi hoặc hủy lịch.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-09-05 | Thiết kế giao diện cho điện thoại | Đã áp dụng | “Làm trang đặt lịch trên điện thoại.” |
| CV-09-06 | Khả năng tiếp cận biểu mẫu | Đã áp dụng | “Dùng React Hook Form cho biểu mẫu, kiểm tra nhãn và thứ tự focus khi dùng bàn phím.” |
| CV-09-07 | Kiểm thử luồng người dùng | Đã áp dụng | “Viết kiểm thử Playwright cho luồng đổi hoặc hủy lịch.” |
| CV-09-08 | Điều hướng bàn phím | Đã áp dụng | “kiểm tra nhãn và thứ tự focus khi dùng bàn phím.” |
| CV-09-09 | Giữ trạng thái khi đổi lựa chọn | Đã áp dụng | “Thiết kế lại bước chọn khung giờ để khách có thể đổi ngày mà vẫn giữ chi nhánh đã chọn.” |

Lưu ý khi kiểm duyệt:

- **CV-09-05 - Thiết kế giao diện cho điện thoại:** CV mô tả trang đặt lịch trên điện thoại. Chưa có đủ mô tả để kết luận thiết kế thích ứng trên nhiều loại màn hình.

## CV-10 - Frontend - EN

Tệp trong ZIP: `Frontend/CV-10.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-10-01 | Vue 3 | Đã áp dụng | “Used Vue 3, Pinia and TypeScript.” |
| CV-10-02 | Pinia | Đã áp dụng | “Used Vue 3, Pinia and TypeScript.” |
| CV-10-03 | TypeScript | Đã áp dụng | “Used Vue 3, Pinia and TypeScript.” |
| CV-10-04 | Storybook | Đã áp dụng | “Wrote component stories in Storybook and checked keyboard interactions with axe-core.” |
| CV-10-05 | axe-core | Đã áp dụng | “Wrote component stories in Storybook and checked keyboard interactions with axe-core.” |
| CV-10-06 | Vitest | Đã áp dụng | “Added Vitest tests for filter serialization.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-10-07 | Tách logic nghiệp vụ khỏi giao diện | Đã áp dụng | “Split business rules from presentation so two screens could reuse the same filters.” |
| CV-10-08 | Tải thành phần khi cần | Đã áp dụng | “Reduced initial work by lazy-loading the charting module.” |
| CV-10-09 | Lưu bộ lọc trong URL | Đã áp dụng | “Encoded filter state into shareable URLs and defined rules for unavailable filters.” |
| CV-10-10 | Kiểm thử tuần tự hóa bộ lọc | Đã áp dụng | “Added Vitest tests for filter serialization.” |
| CV-10-11 | Kiểm tra khả năng tiếp cận | Đã áp dụng | “Wrote component stories in Storybook and checked keyboard interactions with axe-core.” |

Lưu ý khi kiểm duyệt:

- **CV-10-04 - Storybook:** CV mô tả viết component stories bằng Storybook; ghi nhận đã áp dụng Storybook. Chưa suy ra chất lượng hoặc mức bao phủ bộ kiểm thử.
- **CV-10-05 - axe-core:** Giữ nguyên việc CV mô tả dùng axe-core. Nhãn chỉ phản ánh tự khai sử dụng công cụ; không xác nhận axe-core tự kiểm tra đầy đủ hành vi bàn phím hoặc sản phẩm đạt chuẩn accessibility.
- **CV-10-11 - Kiểm tra khả năng tiếp cận:** Chỉ xác nhận hoạt động kiểm tra được CV mô tả; không khẳng định đạt chuẩn accessibility đầy đủ hoặc công cụ tự xác minh mọi thao tác bàn phím.

## CV-11 - Frontend - VI

Tệp trong ZIP: `Frontend/CV-11.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-11-01 | HTML | Đã áp dụng trong học tập/đồ án | “Dùng HTML, CSS và JavaScript thuần.” |
| CV-11-02 | CSS | Đã áp dụng trong học tập/đồ án | “Dùng HTML, CSS và JavaScript thuần.” |
| CV-11-03 | JavaScript | Đã áp dụng trong học tập/đồ án | “Dùng HTML, CSS và JavaScript thuần.” |
| CV-11-04 | CSS Grid | Đã áp dụng trong học tập/đồ án | “Tạo bố cục với CSS Grid, bổ sung mô tả ảnh và kiểm tra độ tương phản.” |
| CV-11-05 | React | Mới làm quen | “React — đã học qua khóa cơ bản; dự án dùng JavaScript thuần.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-11-06 | Thiết kế giao diện thích ứng | Đã áp dụng trong học tập/đồ án | “Chia lại nội dung để đọc tốt trên màn hình nhỏ.” |
| CV-11-07 | Mô tả ảnh và kiểm tra độ tương phản | Đã áp dụng trong học tập/đồ án | “Tạo bố cục với CSS Grid, bổ sung mô tả ảnh và kiểm tra độ tương phản.” |
| CV-11-08 | Lọc dữ liệu lịch | Đã áp dụng trong học tập/đồ án | “Thêm bộ lọc theo tháng, trạng thái hết chỗ và lối tắt đến mục đăng ký.” |
| CV-11-09 | Thiết kế ưu tiên điện thoại | Đã áp dụng trong học tập/đồ án | “Bài tập giao diện áp dụng thiết kế ưu tiên điện thoại.” |

Lưu ý khi kiểm duyệt:

- **CV-11-04 - CSS Grid:** Tính năng của CSS; giữ riêng vì tên được nêu trực tiếp, không suy ra từ mỗi tên CSS.
- **CV-11-05 - React:** Có khai báo học khóa cơ bản; chưa có mô tả thực hành React trong dự án này.

## CV-12 - Frontend - EN

Tệp trong ZIP: `Frontend/CV-12.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-12-01 | Next.js | Đã áp dụng | “Built pages with Next.js and MDX.” |
| CV-12-02 | MDX | Đã áp dụng | “Built pages with Next.js and MDX.” |
| CV-12-03 | Tailwind CSS | Đã áp dụng | “Used Tailwind CSS for layout and Lighthouse to check performance on a slow mobile profile.” |
| CV-12-04 | Lighthouse | Đã áp dụng | “Used Tailwind CSS for layout and Lighthouse to check performance on a slow mobile profile.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-12-05 | Điều hướng và liên kết neo | Đã áp dụng | “Added search result highlighting and preserved section anchors when pages were reorganized.” |
| CV-12-06 | Đánh giá hiệu năng trên điện thoại | Đã áp dụng | “Used Tailwind CSS for layout and Lighthouse to check performance on a slow mobile profile.” |
| CV-12-07 | Loại bỏ định dạng trình bày không dùng | Đã áp dụng | “Removed unused styles from shared templates.” |
| CV-12-08 | Kiểm tra liên kết và menu di động | Đã áp dụng | “Tested broken anchors and mobile menus before publishing.” |
| CV-12-09 | Chuyển hướng URL | Đã áp dụng | “Consolidated duplicate headings and added redirects for moved pages.” |

Lưu ý khi kiểm duyệt:

- **CV-12-07 - Loại bỏ định dạng trình bày không dùng:** Nguồn chỉ nêu unused styles. Giữ đúng phạm vi trình bày, không tự chuyển thành bằng chứng một nhãn công nghệ CSS độc lập.

## CV-13 - Frontend - VI

Tệp trong ZIP: `Frontend/CV-13.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-13-01 | Angular | Đã áp dụng | “Dùng Angular, RxJS và Reactive Forms.” |
| CV-13-02 | RxJS | Đã áp dụng | “Dùng Angular, RxJS và Reactive Forms.” |
| CV-13-03 | Reactive Forms | Đã áp dụng | “Dùng Angular, RxJS và Reactive Forms.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-13-04 | Tích hợp máy quét | Đã áp dụng | “Thêm chế độ nhập nhanh bằng máy quét và thông báo khi người dùng quét trùng một mã.” |
| CV-13-05 | Giữ trạng thái biểu mẫu khi mất kết nối | Đã áp dụng | “Tách trạng thái đọc mã khỏi biểu mẫu để tránh mất dữ liệu khi thiết bị ngắt.” |
| CV-13-06 | Kiểm thử mất kết nối | Đã áp dụng | “Viết test cho luồng ngắt kết nối giữa chừng và ghi lại các bước tái hiện cho QA.” |
| CV-13-07 | Rà soát dữ liệu trước khi lưu | Đã áp dụng | “Thêm phần xem lại các mã vừa quét và tùy chọn sửa số lượng tại dòng lỗi.” |

Lưu ý khi kiểm duyệt:

- **CV-13-01 - Angular:** Giữ đủ tên CV nêu; không tự bổ sung ngôn ngữ hoặc thư viện liên quan.
- **CV-13-02 - RxJS:** Giữ đủ tên CV nêu; không tự bổ sung ngôn ngữ hoặc thư viện liên quan.
- **CV-13-03 - Reactive Forms:** Giữ đủ tên CV nêu; không tự bổ sung ngôn ngữ hoặc thư viện liên quan.

## CV-15 - Frontend - VI

Tệp trong ZIP: `Frontend/CV-15.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-15-01 | SvelteKit | Đã áp dụng | “Dùng SvelteKit và Chart.js.” |
| CV-15-02 | Chart.js | Đã áp dụng | “Dùng SvelteKit và Chart.js.” |
| CV-15-03 | GraphQL | Mới làm quen | “GraphQL — đã tìm hiểu ở mức nhập môn; dự án dùng REST.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-15-04 | Sử dụng REST | Đã áp dụng | “dự án dùng REST.” |
| CV-15-05 | Trình bày dữ liệu trên màn hình nhỏ | Đã áp dụng | “Người dùng có thể chuyển giữa biểu đồ và bảng để đọc số liệu trên màn hình nhỏ.” |
| CV-15-06 | Trực quan hóa dữ liệu | Đã áp dụng | “Dùng SvelteKit và Chart.js.”<br>“Người dùng có thể chuyển giữa biểu đồ và bảng để đọc số liệu trên màn hình nhỏ.” |
| CV-15-07 | Xử lý trạng thái tải, lỗi và dữ liệu rỗng | Đã áp dụng | “Thêm trạng thái tải, lỗi và dữ liệu rỗng để người dùng biết cần làm gì tiếp theo.” |
| CV-15-08 | Điều hướng bàn phím | Đã áp dụng | “Thử điều hướng bằng bàn phím.” |
| CV-15-09 | Đồng bộ nguồn dữ liệu bảng và biểu đồ | Đã áp dụng | “Dùng cùng một nguồn dữ liệu cho bảng và biểu đồ, tránh lệch số liệu khi có ngày thiếu chỉ số.” |

Lưu ý khi kiểm duyệt:

- **CV-15-03 - GraphQL:** Ghi đúng phần mới tìm hiểu; chưa có bằng chứng triển khai GraphQL.
- **CV-15-04 - Sử dụng REST:** CV xác nhận cách dự án dùng REST, chưa nói rõ trách nhiệm thiết kế API phía backend của ứng viên.
- **CV-15-05 - Trình bày dữ liệu trên màn hình nhỏ:** Bằng chứng là chuyển giữa bảng và biểu đồ để đọc trên màn hình nhỏ; không suy ra toàn bộ thiết kế responsive.
- **CV-15-08 - Điều hướng bàn phím:** Bằng chứng kiểm tra hành vi; chưa mô tả đầy đủ chuẩn accessibility.

## CV-16 - Frontend - EN

Tệp trong ZIP: `Frontend/CV-16.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-16-01 | TypeScript | Đã áp dụng | “Used TypeScript and Lit for web components.” |
| CV-16-02 | Lit | Đã áp dụng | “Used TypeScript and Lit for web components.” |
| CV-16-03 | Web Components | Đã áp dụng | “Used TypeScript and Lit for web components.” |
| CV-16-04 | IndexedDB | Đã áp dụng | “Stored local drafts in IndexedDB and queued updates with a service worker.” |
| CV-16-05 | Service Worker | Đã áp dụng | “Stored local drafts in IndexedDB and queued updates with a service worker.” |
| CV-16-06 | Cypress | Đã áp dụng | “Covered offline and reconnect flows with Cypress.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-16-07 | Xử lý trạng thái ngoại tuyến | Đã áp dụng | “Implemented an offline-friendly survey editor for field teams.” |
| CV-16-08 | Phục hồi bản nháp | Đã áp dụng | “Preserved drafts across refreshes and surfaced conflicts when a saved version had changed.” |
| CV-16-09 | Phát hiện xung đột phiên bản | Đã áp dụng | “Preserved drafts across refreshes and surfaced conflicts when a saved version had changed.” |
| CV-16-10 | Kiểm thử ngoại tuyến và kết nối lại | Đã áp dụng | “Covered offline and reconnect flows with Cypress.” |

Lưu ý khi kiểm duyệt:

- **CV-16-01 - TypeScript:** CV nêu trực tiếp TypeScript và Lit trong mô tả áp dụng. Không tự bổ sung công nghệ liên quan.
- **CV-16-02 - Lit:** CV nêu trực tiếp TypeScript và Lit trong mô tả áp dụng. Không tự bổ sung công nghệ liên quan.
- **CV-16-03 - Web Components:** Đề xuất tính Web Components là tên nhóm API/nền tảng trong phạm vi công nghệ của thực nghiệm; có mô tả dùng cùng Lit. Không suy ra một framework khác.
- **CV-16-04 - IndexedDB:** Giữ tên API/nền tảng nguồn, chưa suy ra tên thư viện hỗ trợ.
- **CV-16-05 - Service Worker:** Giữ tên API/nền tảng nguồn, chưa suy ra tên thư viện hỗ trợ.
- **CV-16-09 - Phát hiện xung đột phiên bản:** Cùng hành động có nhiều khía cạnh; chưa cộng các nhãn kỹ thuật như năng lực độc lập để chấm điểm.

## CV-18 - Data - EN

Tệp trong ZIP: `Data/CV-18.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-18-01 | Apache Airflow | Đã áp dụng | “Scheduled tasks with Apache Airflow.” |
| CV-18-02 | BigQuery | Đã áp dụng | “Loaded data into BigQuery and used dbt for transformations and schema tests.” |
| CV-18-03 | dbt | Đã áp dụng | “Loaded data into BigQuery and used dbt for transformations and schema tests.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-18-04 | Nạp bù dữ liệu | Đã áp dụng | “Added a backfill command when delayed files caused regional totals to differ from finance exports.” |
| CV-18-05 | Biến đổi dữ liệu và kiểm thử schema | Đã áp dụng | “Loaded data into BigQuery and used dbt for transformations and schema tests.” |
| CV-18-06 | Cảnh báo thiếu tệp và trùng khóa | Đã áp dụng | “Added alerts for missing files and duplicate customer keys.” |
| CV-18-07 | Phục hồi dữ liệu theo phân vùng | Đã áp dụng | “Simulated two missed deliveries and reran only the affected dates, keeping downstream reports consistent.” |
| CV-18-08 | Đối soát dữ liệu | Đã áp dụng | “Added partition-level reconciliation against delivery manifests.” |
| CV-18-09 | So sánh nạp tăng dần và dựng lại toàn bộ | Đã áp dụng trong học tập/đồ án | “University project imported large public transit timetables and compared incremental loads against full rebuilds.” |

## CV-19 - Data - VI

Tệp trong ZIP: `Data/CV-19.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-19-01 | Python | Đã áp dụng trong học tập/đồ án | “Dùng Python và pandas làm sạch ngày tháng, sau đó vẽ biểu đồ bằng Matplotlib.” |
| CV-19-02 | pandas | Đã áp dụng trong học tập/đồ án | “Dùng Python và pandas làm sạch ngày tháng, sau đó vẽ biểu đồ bằng Matplotlib.” |
| CV-19-03 | Matplotlib | Đã áp dụng trong học tập/đồ án | “Dùng Python và pandas làm sạch ngày tháng, sau đó vẽ biểu đồ bằng Matplotlib.” |
| CV-19-04 | Spark | Mới làm quen | “Spark — đã đọc tài liệu môn học, chưa thực hành trong dự án.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-19-05 | Làm sạch ngày tháng | Đã áp dụng trong học tập/đồ án | “Dùng Python và pandas làm sạch ngày tháng, sau đó vẽ biểu đồ bằng Matplotlib.” |
| CV-19-06 | Trực quan hóa dữ liệu | Đã áp dụng trong học tập/đồ án | “Dùng Python và pandas làm sạch ngày tháng, sau đó vẽ biểu đồ bằng Matplotlib.” |
| CV-19-07 | Lưu dấu vết lọc dữ liệu | Đã áp dụng trong học tập/đồ án | “Giữ lại nhật ký các dòng bị loại để đối chiếu.” |
| CV-19-08 | Phân tích theo nhóm và kiểm tra cỡ mẫu | Đã áp dụng trong học tập/đồ án | “Tạo bảng tổng hợp theo ngày trong tuần và đánh dấu nhóm ít hơn 20 lượt hẹn.” |
| CV-19-09 | So sánh phân bố trước và sau lọc | Đã áp dụng trong học tập/đồ án | “So sánh phân bố giờ hẹn trước và sau bước lọc dữ liệu thiếu.” |

Lưu ý khi kiểm duyệt:

- **CV-19-04 - Spark:** Giữ mức đọc tài liệu; không nâng thành kinh nghiệm xử lý dữ liệu bằng Spark.

## CV-20 - Data - EN

Tệp trong ZIP: `Data/CV-20.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-20-01 | dbt | Đã áp dụng | “Modeled events in dbt on Snowflake.” |
| CV-20-02 | Snowflake | Đã áp dụng | “Modeled events in dbt on Snowflake.” |
| CV-20-03 | SQL | Đã áp dụng | “Used SQL window functions to identify the first qualifying action in a session.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-20-04 | Mô hình hóa dữ liệu sự kiện | Đã áp dụng | “Rebuilt product activity tables around a consistent event grain.” |
| CV-20-05 | Hàm cửa sổ SQL | Đã áp dụng | “Used SQL window functions to identify the first qualifying action in a session.” |
| CV-20-06 | Kiểm tra độ mới dữ liệu | Đã áp dụng | “Added source freshness checks and wrote a short guide on how to interpret late events in the weekly numbers.” |
| CV-20-07 | Báo cáo theo cohort | Đã áp dụng | “Built a daily model of signup cohorts with a fixed reporting cut-off.” |
| CV-20-08 | Đối chiếu báo cáo | Đã áp dụng | “Diffed two weeks of old and new reports to explain changes from reopened accounts and test workspace activity.” |
| CV-20-09 | Thiết kế thực nghiệm | Mới làm quen | “Studied experimental design and time-series reporting.” |

Lưu ý khi kiểm duyệt:

- **CV-20-05 - Hàm cửa sổ SQL:** Kỹ thuật thuộc SQL, không đếm thành một công nghệ độc lập.
- **CV-20-09 - Thiết kế thực nghiệm:** CV ghi đã học experimental design, không mô tả bài thực hành cụ thể. Ghi đã học/làm quen theo quy tắc 0.2; không suy ra đã thiết kế hoặc thực hiện thực nghiệm.

## CV-21 - Data - VI

Tệp trong ZIP: `Data/CV-21.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-21-01 | Kafka | Đã áp dụng | “Đọc dữ liệu từ Kafka bằng Spark Structured Streaming.” |
| CV-21-02 | Spark Structured Streaming | Đã áp dụng | “Đọc dữ liệu từ Kafka bằng Spark Structured Streaming.” |
| CV-21-03 | Delta Lake | Đã áp dụng | “Ghi bảng theo ngày vào Delta Lake và đặt ngưỡng cho sự kiện đến muộn.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-21-04 | Loại trùng sự kiện | Đã áp dụng | “Bổ sung bước loại bản ghi trùng theo mã thiết bị và thời điểm gửi.” |
| CV-21-05 | Xử lý sự kiện đến muộn | Đã áp dụng | “Ghi bảng theo ngày vào Delta Lake và đặt ngưỡng cho sự kiện đến muộn.” |
| CV-21-06 | Theo dõi độ trễ dữ liệu | Đã áp dụng | “Tạo bảng kiểm tra độ trễ theo từng nguồn.” |
| CV-21-07 | Đối soát dữ liệu theo thiết bị | Đã áp dụng | “Thêm bước đối chiếu số bản ghi theo mã thiết bị giữa tầng tiếp nhận và bảng tổng hợp.” |
| CV-21-08 | Khôi phục dữ liệu theo phân vùng | Đã áp dụng | “Chạy lại phân vùng bị gián đoạn bằng dữ liệu đã lưu, sau đó xác nhận không tăng số bản ghi trùng.” |

## CV-22 - Data - EN

Tệp trong ZIP: `Data/CV-22.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-22-01 | LightGBM | Đã áp dụng | “Trained LightGBM models using Python and scikit-learn.” |
| CV-22-02 | Python | Đã áp dụng | “Trained LightGBM models using Python and scikit-learn.” |
| CV-22-03 | scikit-learn | Đã áp dụng | “Trained LightGBM models using Python and scikit-learn.” |
| CV-22-04 | MLflow | Đã áp dụng | “Logged runs in MLflow and compared results against a seasonal baseline.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-22-05 | Dự báo nhu cầu | Đã áp dụng | “Built a demand forecasting baseline for a small inventory planning team.” |
| CV-22-06 | Đánh giá theo cửa sổ thời gian | Đã áp dụng | “Used rolling validation so the results reflected how forecasts would be made in practice.” |
| CV-22-07 | So sánh với mốc mùa vụ | Đã áp dụng | “Logged runs in MLflow and compared results against a seasonal baseline.” |
| CV-22-08 | Theo dõi thực nghiệm | Đã áp dụng | “Logged runs in MLflow and compared results against a seasonal baseline.” |
| CV-22-09 | Phân tích sai số và độ lệch dự báo | Đã áp dụng | “Compared forecast error over eight rolling windows and tracked bias separately for fast and slow movers.” |
| CV-22-10 | Đề xuất quy tắc dự phòng khi thiếu dữ liệu | Đã áp dụng | “Proposed fallback rules for items with insufficient sales history.” |

Lưu ý khi kiểm duyệt:

- **CV-22-10 - Đề xuất quy tắc dự phòng khi thiếu dữ liệu:** Nguồn ghi Proposed fallback rules: xác nhận hành động đề xuất, chưa xác nhận đã hiện thực, triển khai hoặc đo hiệu quả.

## CV-23 - Data - VI

Tệp trong ZIP: `Data/CV-23.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-23-01 | PostgreSQL | Đã áp dụng | “Dùng PostgreSQL tạo bảng tổng hợp, dựng biểu đồ bằng Metabase.” |
| CV-23-02 | Metabase | Đã áp dụng | “Dùng PostgreSQL tạo bảng tổng hợp, dựng biểu đồ bằng Metabase.” |
| CV-23-03 | Excel | Đã áp dụng | “Xuất mẫu dữ liệu sang Excel để đối chiếu trường hợp sát giờ giao ca.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-23-04 | Tạo bảng tổng hợp và báo cáo | Đã áp dụng | “Dùng PostgreSQL tạo bảng tổng hợp, dựng biểu đồ bằng Metabase.” |
| CV-23-05 | Định nghĩa thời gian phản hồi theo ca trực | Đã áp dụng | “Tách yêu cầu theo kênh và chỉ tính thời gian trong ca trực khi đo cam kết xử lý.” |
| CV-23-06 | Đối chiếu dữ liệu | Đã áp dụng | “Xuất mẫu dữ liệu sang Excel để đối chiếu trường hợp sát giờ giao ca.” |
| CV-23-07 | Phân biệt phản hồi tự động và phản hồi nhân viên | Đã áp dụng | “Phân biệt phản hồi tự động với trả lời của nhân viên trong các bảng nguồn.” |
| CV-23-08 | Kiểm chứng chỉ số bằng mẫu thủ công | Đã áp dụng | “Đối chiếu thủ công 30 phiếu thuộc ba kênh để chốt logic đo trước khi đưa lên dashboard.” |

## CV-24 - DevOps - EN

Tệp trong ZIP: `DevOps/CV-24.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-24-01 | Kubernetes | Đã áp dụng | “Ran workloads on Kubernetes.” |
| CV-24-02 | Helm | Đã áp dụng | “Used Helm charts and GitHub Actions to promote images across environments.” |
| CV-24-03 | GitHub Actions | Đã áp dụng | “Used Helm charts and GitHub Actions to promote images across environments.” |
| CV-24-04 | Prometheus | Đã áp dụng | “set Prometheus alerts for failed readiness probes during release windows.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-24-05 | Chuẩn hóa quy trình triển khai | Đã áp dụng | “Standardized deployment for three internal services.” |
| CV-24-06 | Kiểm tra nhanh trước phát hành | Đã áp dụng | “added a pre-release smoke check.” |
| CV-24-07 | Khôi phục phiên bản triển khai | Đã áp dụng | “Exercised rollback in staging with a failed database migration and recorded recovery steps for the release team.” |
| CV-24-08 | Cảnh báo trạng thái sẵn sàng | Đã áp dụng | “set Prometheus alerts for failed readiness probes during release windows.” |
| CV-24-09 | Kiểm soát phê duyệt phát hành | Đã áp dụng | “Added a manual promotion gate and a dependency health check to a shared pipeline.” |

Lưu ý khi kiểm duyệt:

- **CV-24-07 - Khôi phục phiên bản triển khai:** Thử ở staging; không suy ra đã xử lý sự cố production.

## CV-26 - DevOps - EN

Tệp trong ZIP: `DevOps/CV-26.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-26-01 | Prometheus | Đã áp dụng | “Built Prometheus recording rules and Grafana dashboards.” |
| CV-26-02 | Grafana | Đã áp dụng | “Built Prometheus recording rules and Grafana dashboards.” |
| CV-26-03 | OpenTelemetry | Đã áp dụng | “Used OpenTelemetry traces to investigate timeout spikes between services.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-26-04 | Thiết kế ngân sách lỗi | Đã áp dụng | “Designed an error budget policy for a booking service.” |
| CV-26-05 | Thiết kế cảnh báo vận hành | Đã áp dụng | “Replaced frequent low-value alerts with alerts tied to latency and customer-visible errors.” |
| CV-26-06 | Điều tra timeout bằng tracing | Đã áp dụng | “Used OpenTelemetry traces to investigate timeout spikes between services.” |
| CV-26-07 | Rà soát sự cố | Đã áp dụng | “Facilitated incident reviews and coordinated a load exercise to verify that the team could handle partial network failures.” |
| CV-26-08 | Diễn tập tải và lỗi phụ thuộc | Đã áp dụng | “Tuned alert windows and ran a dependency failure drill to verify how the booking service behaved during partial outages.” |
| CV-26-09 | Phân tích ảnh hưởng thời gian thử lại | Đã áp dụng | “Traced intermittent checkout latency to client retry timing.” |

Lưu ý khi kiểm duyệt:

- **CV-26-09 - Phân tích ảnh hưởng thời gian thử lại:** Xác nhận phân tích nguyên nhân; không suy ra đã tự sửa thuật toán retry.

## CV-27 - DevOps - VI

Tệp trong ZIP: `DevOps/CV-27.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-27-01 | GitLab CI | Đã áp dụng trong học tập/đồ án | “Viết pipeline GitLab CI để chạy kiểm thử và đóng gói image Docker.” |
| CV-27-02 | Docker | Đã áp dụng trong học tập/đồ án | “Viết pipeline GitLab CI để chạy kiểm thử và đóng gói image Docker.” |
| CV-27-03 | Docker Compose | Đã áp dụng trong học tập/đồ án | “Dùng Docker Compose chạy ứng dụng cùng cơ sở dữ liệu.” |
| CV-27-04 | Linux | Đã áp dụng trong học tập/đồ án | “Học phần Linux thực hành cấu hình quyền tệp, nhật ký dịch vụ và sao lưu máy ảo.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-27-05 | CI/CD | Đã áp dụng trong học tập/đồ án | “CI/CD · GitLab CI, chạy kiểm thử và tạo bản dựng”<br>“Viết pipeline GitLab CI để chạy kiểm thử và đóng gói image Docker.” |
| CV-27-06 | Ghi hướng dẫn khôi phục bản dựng | Đã áp dụng trong học tập/đồ án | “Ghi lại lệnh xem log và khôi phục bản dựng trước đó. Việc triển khai chỉ diễn ra trong phòng lab.” |
| CV-27-07 | Đặt phiên bản image theo commit | Đã áp dụng trong học tập/đồ án | “Đặt thẻ image theo mã commit để nhóm dễ quay về bản demo đã kiểm thử.” |
| CV-27-08 | Kiểm tra cấu hình và ghi log khởi động | Đã áp dụng trong học tập/đồ án | “Bổ sung kiểm tra biến cấu hình cần có và ghi log ngay khi dịch vụ khởi động lỗi.” |
| CV-27-09 | Quyền tệp và sao lưu máy ảo | Đã áp dụng trong học tập/đồ án | “Học phần Linux thực hành cấu hình quyền tệp, nhật ký dịch vụ và sao lưu máy ảo.” |

Lưu ý khi kiểm duyệt:

- **CV-27-05 - CI/CD:** Có pipeline trong lab; không suy ra triển khai liên tục hoặc kiểm soát phát hành ở doanh nghiệp.
- **CV-27-06 - Ghi hướng dẫn khôi phục bản dựng:** CV mô tả ghi lại lệnh và hướng dẫn cho môi trường lab; chưa xác nhận đã thực hiện một lần phục hồi thành công.
- **CV-27-09 - Quyền tệp và sao lưu máy ảo:** Kỹ thuật học phần được mô tả theo nhóm; chưa phải danh sách năng lực độc lập để cộng điểm.

## CV-28 - DevOps - EN

Tệp trong ZIP: `DevOps/CV-28.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-28-01 | AWS VPC | Đã áp dụng | “Provisioned AWS VPC and ECS resources with Terraform.” |
| CV-28-02 | ECS | Đã áp dụng | “Provisioned AWS VPC and ECS resources with Terraform.” |
| CV-28-03 | Terraform | Đã áp dụng | “Provisioned AWS VPC and ECS resources with Terraform.” |
| CV-28-04 | IAM | Đã áp dụng | “Used IAM role assumptions and CloudWatch dashboards to trace failed tasks.” |
| CV-28-05 | CloudWatch | Đã áp dụng | “Used IAM role assumptions and CloudWatch dashboards to trace failed tasks.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-28-06 | Hạ tầng dưới dạng mã | Đã áp dụng | “Provisioned AWS VPC and ECS resources with Terraform.” |
| CV-28-07 | Tách quyền giữa các môi trường | Đã áp dụng | “Separated staging and production permissions and reviewed cost changes after each rollout.” |
| CV-28-08 | Giám sát và điều tra tác vụ lỗi | Đã áp dụng | “Used IAM role assumptions and CloudWatch dashboards to trace failed tasks.” |
| CV-28-09 | Rà soát chi phí triển khai | Đã áp dụng | “reviewed cost changes after each rollout.” |
| CV-28-10 | Kiểm tra cô lập tài nguyên | Đã áp dụng | “Checked that scheduled tasks in staging could not access the production output bucket.” |

Lưu ý khi kiểm duyệt:

- **CV-28-01 - AWS VPC:** Tên VPC/ECS nằm trong bối cảnh AWS rõ ràng. Đề xuất chấp nhận tên đầy đủ của đúng dịch vụ qua ánh xạ có điều kiện; không sinh thêm nhãn AWS tổng quát.
- **CV-28-02 - ECS:** Tên VPC/ECS nằm trong bối cảnh AWS rõ ràng. Đề xuất chấp nhận tên đầy đủ của đúng dịch vụ qua ánh xạ có điều kiện; không sinh thêm nhãn AWS tổng quát.
- **CV-28-03 - Terraform:** Có mô tả provisioning tài nguyên bằng Terraform. Không dùng chú thích của VPC/ECS để suy ra thêm tên hãng hoặc công nghệ khác.
- **CV-28-04 - IAM:** IAM được gắn với vai trò và cơ chế assume role trong bối cảnh AWS của CV này. Ánh xạ AWS IAM cần đúng bối cảnh; không đồng nhất mọi nội dung quản lý danh tính nói chung với dịch vụ AWS IAM.
- **CV-28-05 - CloudWatch:** CV mô tả dùng dashboard CloudWatch để điều tra tác vụ lỗi; không suy ra năng lực cấu hình mọi chức năng IAM.
- **CV-28-06 - Hạ tầng dưới dạng mã:** Diễn giải từ thao tác provisioning bằng Terraform; người duyệt cần xác nhận tên kỹ thuật.
- **CV-28-09 - Rà soát chi phí triển khai:** Mô tả rà soát chi phí; chưa có số liệu chứng minh đã tối ưu hoặc giảm chi phí.

## CV-29 - DevOps - VI

Tệp trong ZIP: `DevOps/CV-29.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-29-01 | Argo CD | Đã áp dụng | “Dùng Argo CD đồng bộ manifest lên Kubernetes.” |
| CV-29-02 | Kubernetes | Đã áp dụng | “Dùng Argo CD đồng bộ manifest lên Kubernetes.” |
| CV-29-03 | Kustomize | Đã áp dụng | “Chuẩn hóa cấu hình với Kustomize và lưu thông tin nhạy cảm trong Vault.” |
| CV-29-04 | Vault | Đã áp dụng | “Chuẩn hóa cấu hình với Kustomize và lưu thông tin nhạy cảm trong Vault.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-29-05 | GitOps | Đã áp dụng | “GitOps · Argo CD, Kubernetes, Kustomize”<br>“Dùng Argo CD đồng bộ manifest lên Kubernetes.” |
| CV-29-06 | Quản lý cấu hình theo môi trường | Đã áp dụng | “Tách thay đổi cấu hình theo môi trường để có thể xem lại trước khi đồng bộ.” |
| CV-29-07 | Quản lý thông tin nhạy cảm | Đã áp dụng | “Chuẩn hóa cấu hình với Kustomize và lưu thông tin nhạy cảm trong Vault.” |
| CV-29-08 | Khôi phục bằng hoàn tác commit | Đã áp dụng | “Thử khôi phục phiên bản trước bằng cách hoàn tác commit cấu hình.” |
| CV-29-09 | Xem trước thay đổi và kiểm tra pod | Đã áp dụng | “Thêm bước xem trước bản khác biệt với cấu hình đang chạy.”<br>“Chạy diễn tập thu hồi cấu hình sai ở môi trường thử và ghi lại cách xác nhận các pod đã sẵn sàng.” |

Lưu ý khi kiểm duyệt:

- **CV-29-03 - Kustomize:** Giữ Vault đúng tên nguồn; không tự bổ sung sản phẩm/hãng hoặc dịch vụ khác.
- **CV-29-04 - Vault:** Giữ Vault đúng tên nguồn; không tự bổ sung sản phẩm/hãng hoặc dịch vụ khác.
- **CV-29-05 - GitOps:** Có khai báo và thao tác đồng bộ; không suy ra thêm nhãn công nghệ Git chỉ từ GitOps.

## CV-30 - DevOps - EN

Tệp trong ZIP: `DevOps/CV-30.pdf`. Trang 1. Trạng thái: người dùng đã duyệt ngày 05/12/2026.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-30-01 | Jenkins | Đã áp dụng | “Used Jenkins pipelines and PowerShell build scripts.” |
| CV-30-02 | PowerShell | Đã áp dụng | “Used Jenkins pipelines and PowerShell build scripts.” |
| CV-30-03 | Artifactory | Đã áp dụng | “Published versioned artifacts to Artifactory and tracked promotion by commit hash.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-30-04 | CI/CD | Đã áp dụng | “CI/CD · Jenkins, PowerShell, repeatable builds”<br>“Used Jenkins pipelines and PowerShell build scripts.” |
| CV-30-05 | Bản dựng có thể lặp lại | Đã áp dụng | “Made builds repeatable and separated unsigned test artifacts from release candidates.” |
| CV-30-06 | Quản lý phiên bản sản phẩm build | Đã áp dụng | “Published versioned artifacts to Artifactory and tracked promotion by commit hash.” |
| CV-30-07 | Kiểm tra nhanh trước phát hành | Đã áp dụng | “Worked with QA to define a smoke test before release tagging.” |
| CV-30-08 | Kiểm tra metadata và checksum | Đã áp dụng | “Generated a manifest containing the package version, commit and artifact checksum.”<br>“Verified it during promotion and exercised a stale-package scenario during the weekly release rehearsal.” |
| CV-30-09 | Sao lưu và phục hồi | Đã áp dụng trong học tập/đồ án | “Built a scheduled backup and restore lab, with checks that compared restored archives to the source.” |

Lưu ý khi kiểm duyệt:

- **CV-30-04 - CI/CD:** Có khai báo pipeline build/phát hành; không suy ra mọi bước triển khai hoàn toàn tự động.
- **CV-30-05 - Bản dựng có thể lặp lại:** CV tự khai hành vi; chưa có log build để xác nhận độ tái lập thực tế.
- **CV-30-07 - Kiểm tra nhanh trước phát hành:** Bằng chứng phối hợp định nghĩa smoke test, không tự khẳng định đã viết/chạy toàn bộ bộ kiểm thử.

## Bước tiếp theo sau khi duyệt

Cố định nhãn và đề xuất chấm đã duyệt, rồi chuẩn bị bộ chạy/chấm riêng cho CV. Dùng 5 CV hiệu chỉnh để kiểm tra pipeline; 25 CV chỉ dùng cho đánh giá cuối. Chưa gọi AI trong đợt rà soát này. Script chấm 20 câu hiện hành không hỗ trợ schema này và sẽ ghi đè báo cáo cũ nếu dùng trực tiếp.


## Bộ chạy thực nghiệm

Xem [hướng dẫn chạy](cv_skill_experiment_runbook.md) và [policy đã cố định](../../data/ground_truth/cv_skill_evaluation_policy.json). Tên tệp giữ hậu tố draft để bảo toàn các liên kết đã có; trạng thái chính thức nằm trong JSON.
