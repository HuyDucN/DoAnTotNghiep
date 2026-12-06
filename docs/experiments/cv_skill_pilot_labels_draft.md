# Bảng nhãn kỹ năng 5 CV đã được người dùng duyệt

**Trạng thái: người dùng đã duyệt quy tắc bản 0.2 và 53 nhãn của 5 CV ngày 03/12/2026, với xác nhận “tôi duyệt”.**

Đây là duyệt của chủ dự án trong hội thoại; chưa phải thẩm định độc lập của chuyên gia tuyển dụng. Năm CV này dùng để hiệu chỉnh, không thuộc tập đánh giá cuối.

Ngày lập: 03/12/2026. Bản quy tắc 0.2 điều chỉnh theo yêu cầu phản ánh thực tế đọc hồ sơ. Nguồn là bộ CV giả lập do người dùng cung cấp. Mọi tên, kinh nghiệm và số liệu trong CV là nội dung mô phỏng.

Nguồn ZIP: `Bo-30-CV-Gia-Lap-Trong-Tam-Ky-Nang.zip`. SHA-256: `442d66ff87db85ccc7992333598e1320cc195040e654eae104a28bddab073b8b`.

## Quy tắc gán nhãn theo ngữ cảnh hồ sơ - bản 0.2

Mục tiêu nghiệp vụ là ghi nhận ứng viên khai báo biết gì, đã dùng ở đâu và phần nào mới tìm hiểu. Các quy tắc dưới đây là đề xuất cho thực nghiệm của đồ án, chưa phải tiêu chuẩn đánh giá năng lực đã được kiểm chứng. CV chỉ cung cấp thông tin tự khai; phỏng vấn, bài tập thực hành hoặc hồ sơ dự án cần thiết khi muốn xác minh năng lực.

1. **Đọc toàn bộ CV và gắn đúng người thực hiện.** Tìm bằng chứng ở mục kỹ năng, công việc, dự án và học vấn. Không nhận công nghệ chỉ được nhắc như kế hoạch tương lai, yêu cầu của vị trí, thành tích của đồng đội hoặc tên công ty thành kỹ năng đã có của ứng viên. Ví dụ “nhóm hạ tầng dùng AWS, tôi làm giao diện” chưa chứng minh ứng viên biết AWS.
2. **Ghi nhận kỹ năng ứng viên tự khai.** Nếu JavaScript được liệt kê trong mục kỹ năng, ghi nhận JavaScript với trạng thái “Chỉ liệt kê”. Không loại chỉ vì thiếu câu kể dự án, cũng không nâng lên “Đã áp dụng” chỉ vì CV đồng thời có Node.js. “Chỉ liệt kê” nghĩa là cần hỏi thêm, không đồng nghĩa ứng viên không biết hoặc khai sai.
3. **Ưu tiên mô tả hành động khi xác định đã áp dụng.** Câu như “dùng Ansible để cấu hình Nginx” là bằng chứng CV mô tả ứng dụng cụ thể. Trích đoạn phải thể hiện đủ hành động và công nghệ; không lấy tên công cụ đứng riêng làm bằng chứng đã áp dụng. Ghi chú phạm vi trách nhiệm cá nhân hay môi trường chung khi CV chưa nói rõ.
4. **Công nhận thực hành trong học tập và đồ án.** Git dùng để chia nhánh trong bài tập vẫn là kinh nghiệm áp dụng trong học tập. Lưu đúng bối cảnh đó, không quy đổi thành kinh nghiệm doanh nghiệp hoặc tự giảm giá trị vì ứng viên chưa đi làm. “Môi trường đồ án dùng Docker Compose” xác nhận bối cảnh sử dụng của đồ án; chưa xác nhận ai tự viết cấu hình.
5. **Giữ chi tiết của mức làm quen.** “Đã đọc tài liệu”, “đã học nhập môn” và “đã làm bài lab” là các mô tả khác nhau. Lưu nguyên bằng chứng thay vì gom chúng thành có kinh nghiệm thực hành. Kubernetes ở CV-03 mới có bằng chứng đọc tài liệu; Terraform ở CV-25 có khai báo học nhập môn nhưng chưa dùng trong công việc. Nếu một CV khác có bài lab cụ thể, ghi nhận thực hành học tập cho chính bài lab đó.
6. **Hiểu phủ định và thời điểm trong cả câu.** “Chưa dùng trong công việc” không phủ nhận việc đã học hoặc dùng trong đồ án. “Muốn học Kubernetes” chỉ là dự định. Nếu kỹ năng được ghi mới tìm hiểu ở một đoạn nhưng có dự án đã áp dụng ở đoạn khác, giữ cả hai bằng chứng, xét thời điểm nếu có và ghi chú mâu thuẫn khi không giải thích được; không chọn mức cao hơn một cách máy móc.
7. **Chuẩn hóa tên tương đương, giữ quan hệ công nghệ riêng.** Có thể thống nhất tên viết tắt hoặc biến thể như NodeJS/Node.js, Postgres/PostgreSQL khi cùng chỉ một công nghệ. Danh sách ánh xạ phải được duyệt, lưu phiên bản và cố định trước lần chấm cuối. Node.js không phải tên đồng nghĩa của JavaScript. Docker Compose liên quan Docker nhưng không tự tạo thêm một nhãn Docker độc lập hoặc xác nhận kinh nghiệm vận hành Docker sâu hơn.
8. **Ghi nhận kỹ thuật có ích cho công việc.** Kiểm thử API, đối soát, quản lý focus và khôi phục dịch vụ đều có ý nghĩa nếu có đoạn chứng minh. Không loại chỉ vì chúng không nằm trong danh mục công nghệ. Khi chấm tự động, cần quy tắc tên tương đương và tránh đếm chồng một hành động thành nhiều năng lực độc lập. Nhóm 28 nhãn kỹ thuật đã được duyệt về nội dung, là danh sách minh họa chưa đủ để tính F1 kỹ thuật.
9. **Chưa đủ dữ kiện thì để chưa xác định.** Không tự gán mức intermediate hoặc số năm cho một kỹ năng chỉ vì ứng viên mang chức danh Senior, có tổng số năm đi làm hoặc dùng một framework liên quan. Bằng chứng áp dụng cũng chưa chứng minh kỹ năng đáp ứng một JD cụ thể; cần xem yêu cầu và mức độc lập, độ phức tạp, phạm vi trách nhiệm được mô tả.
10. **Ghi đoạn chứng minh có thể kiểm tra lại.** Mỗi dòng là một nhãn trên một CV; có tệp, trang, phần nội dung và trích đoạn nguyên văn. Nối dòng do PDF nhưng không sửa ý nghĩa. Khi chỉ có tên liệt kê thì trích đúng danh sách đó; khi diễn giải thành kỹ thuật thì ghi rõ phần diễn giải để người duyệt quyết định.
11. **Chấm đúng tên và đúng ngữ cảnh, công bố riêng từng kết quả.** F1 tên công nghệ chỉ đo tìm đúng tên; đủ 25 tên không chứng minh trích xuất đúng năng lực. Mục tiêu nghiệp vụ còn cần đối chiếu trạng thái bằng chứng, đặc biệt lỗi nâng “mới làm quen” hoặc “chỉ liệt kê” thành “đã áp dụng”. Có thể báo cáo F1 của cặp tên-trạng thái và ma trận nhầm trạng thái khi đầu ra hỗ trợ trường này. Không tự gán trạng thái cho đầu ra chỉ có tên để làm đẹp kết quả.
12. **Giữ phép so sánh công bằng.** Quy định phạm vi công nghệ, cách chuẩn hóa và cách tính lỗi trước khi chạy. Không lọc dự đoán theo đáp án từng CV; công nghệ AI bịa thêm vẫn là dự thừa. Không bỏ công nghệ nguồn chỉ vì bộ luật chưa hỗ trợ. Cùng một quy tắc áp dụng cho bộ luật và AI; kết quả trên 5 CV dùng chỉnh quy tắc phải tách khỏi 25 CV đánh giá cuối.

## Áp dụng cụ thể trên 5 CV

| Tình huống | Cách ghi nhận thực tế | Điều chưa thể kết luận |
|---|---|---|
| JavaScript trong mục kỹ năng CV-03 | Kỹ năng tự khai, trạng thái “Chỉ liệt kê”; vẫn giữ trong hồ sơ. | Đã dùng JavaScript ở dự án nào, thành thạo đến đâu. |
| Kubernetes ở CV-03 | Mới làm quen, chi tiết là đã đọc tài liệu. | Đã triển khai hoặc vận hành Kubernetes. |
| Terraform ở CV-25 | Mới làm quen, đã học nhập môn, chưa dùng trong công việc. | Không biết Terraform, hoặc đã có kinh nghiệm triển khai thực tế. |
| Git ở phần học vấn CV-03 | Đã áp dụng trong học tập để chia nhánh theo chức năng. | Kinh nghiệm quản lý quy trình Git ở doanh nghiệp. |
| Docker Compose ở CV-03 | Đã dùng trong môi trường đồ án, trách nhiệm cấu hình cá nhân chưa rõ. | Tự thiết kế toàn bộ môi trường, biết Kubernetes hoặc vận hành container trong production. |
| Nhật ký dịch vụ và nhật ký truy cập ở CV-25 | Giữ bằng chứng riêng và mối liên hệ trong vận hành; chỉ nhật ký truy cập có mô tả áp dụng trong học tập. | Hai loại nhật ký luôn tương đương hoặc ứng viên đã thiết kế hệ thống logging. |

## Quan hệ với chức năng hiện có của dự án

Schema kết quả AI hiện có tên, nhóm, mức thành thạo và số năm; chưa có trường trạng thái bằng chứng hoặc trích đoạn theo từng kỹ năng. Bộ so khớp dùng mức thành thạo cho yêu cầu bắt buộc và chỉ cần kỹ năng xuất hiện đối với nhóm ưu tiên. Vì vậy, tệp nhãn có ngữ cảnh chưa làm ứng dụng tự phân biệt được “đã dùng” với “mới đọc tài liệu”. Đợt này chỉ sửa quy tắc và dữ liệu dự thảo. Khi chuẩn bị bộ chạy thực nghiệm cần công bố rõ đang đánh giá đầu ra hiện hành hay một đầu ra thử nghiệm có bổ sung ngữ cảnh; không khẳng định phần này đã được triển khai trong ứng dụng.

Đối với 5 CV đã duyệt, F1 tên công nghệ có 25 nhãn tham chiếu. Trong số đó có 22 nhãn mô tả áp dụng (gồm học tập/đồ án), 1 nhãn chỉ liệt kê và 2 nhãn mới làm quen. Các con số này mô tả nội dung CV, không phải số kỹ năng đã xác minh hoặc số yêu cầu tuyển dụng được đáp ứng.

## Tổng hợp

| CV | Nhóm | Ngôn ngữ | Công nghệ | Kỹ thuật | Tổng nhãn |
|---|---|---|---:|---:|---:|
| CV-02 | Backend | EN | 4 | 6 | 10 |
| CV-03 | Backend | VI | 8 | 4 | 12 |
| CV-14 | Frontend | EN | 4 | 6 | 10 |
| CV-17 | Data | VI | 3 | 5 | 8 |
| CV-25 | DevOps | VI | 6 | 7 | 13 |
| **Tổng** | | | **25** | **28** | **53** |

## CV-02 - Backend - EN

Tệp nguồn trong ZIP: `Backend/CV-02.pdf`. Trang 1.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-02-01 | Python | Đã áp dụng | “Built asynchronous workers with Python and Celery.” |
| CV-02-02 | Celery | Đã áp dụng | “Built asynchronous workers with Python and Celery.” |
| CV-02-03 | Redis | Đã áp dụng | “Used Redis for queue coordination and PostgreSQL for invoice state.” |
| CV-02-04 | PostgreSQL | Đã áp dụng | “Used Redis for queue coordination and PostgreSQL for invoice state.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-02-05 | Idempotency | Đã áp dụng | “Added idempotency keys so payment callbacks could be retried safely.” |
| CV-02-06 | Xử lý bất đồng bộ | Đã áp dụng | “Built asynchronous workers with Python and Celery.” |
| CV-02-07 | Đọc nhật ký có cấu trúc | Đã áp dụng | “Investigated duplicate events from structured logs.” |
| CV-02-08 | Đối soát hóa đơn | Đã áp dụng | “Paired with support to document how to reconcile failed invoices.” |
| CV-02-09 | Phát lại sự kiện | Đã áp dụng | “Built a replay command scoped by invoice and date.” |
| CV-02-10 | Webhook thanh toán | Chỉ liệt kê | “Programming and APIs · Python, payment webhooks, idempotency” |

Các điểm cần người duyệt lưu ý:

- **CV-02-05 - Idempotency:** Bằng chứng là dùng khóa idempotency cho callback thanh toán; không suy ra mức thành thạo.
- **CV-02-07 - Đọc nhật ký có cấu trúc:** Chứng minh sử dụng log để điều tra; chưa chứng minh tự thiết kế hệ thống structured logging.
- **CV-02-08 - Đối soát hóa đơn:** Mức bằng chứng: phối hợp viết hướng dẫn đối soát; không khẳng định tự thực hiện toàn bộ quy trình.
- **CV-02-10 - Webhook thanh toán:** Phần dự án nêu payment callbacks nhưng không gọi rõ là webhook; giữ nhãn chỉ liệt kê để tránh suy diễn.

## CV-03 - Backend - VI

Tệp nguồn trong ZIP: `Backend/CV-03.pdf`. Trang 1.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-03-01 | JavaScript | Chỉ liệt kê | “Lập trình và API · JavaScript, Node.js, Express, đăng nhập” |
| CV-03-02 | Node.js | Đã áp dụng trong học tập/đồ án | “Dùng Node.js với Express, lưu dữ liệu trong MySQL.” |
| CV-03-03 | Express | Đã áp dụng trong học tập/đồ án | “Dùng Node.js với Express, lưu dữ liệu trong MySQL.” |
| CV-03-04 | MySQL | Đã áp dụng trong học tập/đồ án | “Dùng Node.js với Express, lưu dữ liệu trong MySQL.” |
| CV-03-05 | Postman | Đã áp dụng trong học tập/đồ án | “Thử từng endpoint bằng Postman và ghi lại ví dụ request cho bạn làm giao diện.” |
| CV-03-06 | Docker Compose | Đã áp dụng trong học tập/đồ án | “môi trường đồ án dùng Docker Compose.” |
| CV-03-07 | Git | Đã áp dụng trong học tập/đồ án | “Bài tập nhóm sử dụng Git để chia nhánh theo chức năng.” |
| CV-03-08 | Kubernetes | Mới làm quen | “Kubernetes — đã đọc tài liệu; môi trường đồ án dùng Docker Compose.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-03-09 | Chức năng đăng nhập | Đã áp dụng trong học tập/đồ án | “Phụ trách đăng nhập, tra cứu sách và lịch sử mượn.” |
| CV-03-10 | Kiểm thử API | Đã áp dụng trong học tập/đồ án | “Thử từng endpoint bằng Postman và ghi lại ví dụ request cho bạn làm giao diện.” |
| CV-03-11 | Mô hình hóa dữ liệu | Đã áp dụng trong học tập/đồ án | “Học phần cơ sở dữ liệu thiết kế mô hình sách, bản sao và lượt mượn.” |
| CV-03-12 | Quản lý nhánh mã nguồn | Đã áp dụng trong học tập/đồ án | “Bài tập nhóm sử dụng Git để chia nhánh theo chức năng.” |

Các điểm cần người duyệt lưu ý:

- **CV-03-01 - JavaScript:** Ghi nhận là kỹ năng ứng viên tự khai dù chưa có mô tả áp dụng riêng. Node.js/Express không đủ để nâng trạng thái thành đã áp dụng hoặc khẳng định ngôn ngữ mã nguồn.
- **CV-03-06 - Docker Compose:** Xác nhận Docker Compose được dùng trong môi trường đồ án. CV chưa nói rõ trách nhiệm cấu hình cá nhân; không suy ra tự thiết kế toàn bộ môi trường hoặc vận hành Docker trong production.
- **CV-03-08 - Kubernetes:** Ghi nhận đúng mức đã đọc tài liệu. Có thể lưu vào nhóm làm quen để định hướng học tập; không nâng thành đã triển khai hoặc vận hành Kubernetes.
- **CV-03-09 - Chức năng đăng nhập:** Không suy ra JWT, OAuth hoặc một cơ chế xác thực cụ thể.

## CV-14 - Frontend - EN

Tệp nguồn trong ZIP: `Frontend/CV-14.pdf`. Trang 1.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-14-01 | React | Đã áp dụng | “Implemented accessible components in React.” |
| CV-14-02 | Storybook | Đã áp dụng | “Documented variant behavior in Storybook and added visual snapshots with Chromatic.” |
| CV-14-03 | Chromatic | Đã áp dụng | “Documented variant behavior in Storybook and added visual snapshots with Chromatic.” |
| CV-14-04 | Playwright | Đã áp dụng | “maintained keyboard regression scenarios in Playwright.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-14-05 | Bảo trì thư viện thành phần | Đã áp dụng | “Maintained a shared component library for four internal tools.” |
| CV-14-06 | Design tokens | Đã áp dụng | “Introduced token-based spacing and a staged migration plan for consumers.” |
| CV-14-07 | Quản lý focus | Đã áp dụng | “Introduced focus restoration and clear escape-key behavior.” |
| CV-14-08 | Điều hướng bàn phím | Đã áp dụng | “maintained keyboard regression scenarios in Playwright.” |
| CV-14-09 | Kiểm thử hồi quy trực quan | Đã áp dụng | “Regression testing · Chromatic, Playwright”<br>“added visual snapshots with Chromatic.” |
| CV-14-10 | Khả năng tiếp cận của hộp thoại | Đã áp dụng | “Introduced focus restoration and clear escape-key behavior.” |

Các điểm cần người duyệt lưu ý:

- **CV-14-06 - Design tokens:** Bằng chứng cụ thể là token cho khoảng cách; chưa khẳng định đầy đủ token màu, chữ và mọi biến thể.
- **CV-14-09 - Kiểm thử hồi quy trực quan:** Nhãn diễn giải từ tiêu đề Regression testing và thao tác visual snapshots; cần người duyệt xác nhận cách đặt tên.
- **CV-14-10 - Khả năng tiếp cận của hộp thoại:** Bằng chứng giới hạn ở khôi phục focus và phím Escape; không khẳng định đáp ứng một tiêu chuẩn accessibility đầy đủ.

## CV-17 - Data - VI

Tệp nguồn trong ZIP: `Data/CV-17.pdf`. Trang 1.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-17-01 | SQL | Đã áp dụng | “Dùng SQL để ghép dữ liệu đơn với phiếu hoàn.” |
| CV-17-02 | Power BI | Đã áp dụng | “Dùng Power BI và DAX tạo chỉ số với mẫu số nhất quán giữa các bộ lọc.” |
| CV-17-03 | DAX | Đã áp dụng | “Dùng Power BI và DAX tạo chỉ số với mẫu số nhất quán giữa các bộ lọc.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-17-04 | Phân tích tỷ lệ hoàn hàng | Đã áp dụng | “So sánh các nhóm sản phẩm theo tỷ lệ hoàn trên số đơn đã giao.” |
| CV-17-05 | Ghép dữ liệu | Đã áp dụng | “Dùng SQL để ghép dữ liệu đơn với phiếu hoàn.” |
| CV-17-06 | Xây dựng chỉ số theo bộ lọc | Đã áp dụng | “Dùng Power BI và DAX tạo chỉ số với mẫu số nhất quán giữa các bộ lọc.” |
| CV-17-07 | Đối chiếu dữ liệu | Đã áp dụng | “Đối chiếu số liệu với nhóm vận hành và ghi rõ cách xử lý đơn đổi sản phẩm trước khi công bố báo cáo.” |
| CV-17-08 | Chuẩn hóa mã phân loại | Đã áp dụng | “Chuẩn hóa 18 mã lý do hoàn thành 6 nhóm để so sánh theo tuần.” |

Các điểm cần người duyệt lưu ý:

- **CV-17-05 - Ghép dữ liệu:** Không tự bổ sung kiểu JOIN hoặc kỹ thuật tối ưu chưa được CV nêu.

## CV-25 - DevOps - VI

Tệp nguồn trong ZIP: `DevOps/CV-25.pdf`. Trang 1.

### Tên công nghệ

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-25-01 | Linux | Đã áp dụng | “Duy trì môi trường kiểm thử trên các máy Linux.” |
| CV-25-02 | Nginx | Đã áp dụng | “Dùng Ansible để cấu hình Nginx và systemd.” |
| CV-25-03 | systemd | Đã áp dụng | “Dùng Ansible để cấu hình Nginx và systemd.” |
| CV-25-04 | Ansible | Đã áp dụng | “Dùng Ansible để cấu hình Nginx và systemd.” |
| CV-25-05 | Bash | Đã áp dụng | “Dùng Bash thu thập trạng thái dịch vụ và lưu bản sao cấu hình theo phiên bản.” |
| CV-25-06 | Terraform | Mới làm quen | “Terraform — đã học nhập môn, chưa dùng trong công việc.” |

### Kỹ thuật và cách làm việc

| Mã nhãn | Kỹ năng đề xuất | Trạng thái | Trích đoạn chứng minh |
|---|---|---|---|
| CV-25-07 | Theo dõi trạng thái dịch vụ | Đã áp dụng | “Dùng Bash thu thập trạng thái dịch vụ và lưu bản sao cấu hình theo phiên bản.” |
| CV-25-08 | Sao lưu cấu hình | Đã áp dụng | “Dùng Bash thu thập trạng thái dịch vụ và lưu bản sao cấu hình theo phiên bản.” |
| CV-25-09 | Theo dõi hạn chứng chỉ | Đã áp dụng | “Thêm kiểm tra thời hạn chứng chỉ vào lịch chạy hằng ngày.” |
| CV-25-10 | Khôi phục dịch vụ | Đã áp dụng | “Khi một máy thử bị cập nhật lỗi, dựng lại từ cấu hình đã lưu và đối chiếu dịch vụ theo danh sách bàn giao.” |
| CV-25-11 | Reverse proxy | Đã áp dụng trong học tập/đồ án | “Đồ án cuối khóa dựng reverse proxy cho ba ứng dụng nội bộ và theo dõi nhật ký truy cập theo máy.” |
| CV-25-12 | Theo dõi nhật ký truy cập | Đã áp dụng trong học tập/đồ án | “Đồ án cuối khóa dựng reverse proxy cho ba ứng dụng nội bộ và theo dõi nhật ký truy cập theo máy.” |
| CV-25-13 | Nhật ký dịch vụ | Chỉ liệt kê | “Vận hành Linux · Nginx, systemd, nhật ký dịch vụ” |

Các điểm cần người duyệt lưu ý:

- **CV-25-06 - Terraform:** Có khai báo đã học nhập môn, chưa dùng trong công việc. Ghi nhận phần học đó; không diễn giải thành không biết Terraform hoặc đã có kinh nghiệm triển khai trong công việc.
- **CV-25-13 - Nhật ký dịch vụ:** Nhật ký truy cập trong phần học vấn không tự chứng minh thao tác với nhật ký dịch vụ; giữ hai khái niệm riêng.

## Các nội dung đã được người dùng duyệt ngày 03/12/2026

1. Duyệt cách đọc hồ sơ theo tên kỹ năng, người thực hiện, bối cảnh và trạng thái bằng chứng; không dùng F1 tên công nghệ để kết luận năng lực ứng viên.
2. Rà soát JavaScript tự khai, Kubernetes mới đọc tài liệu, Terraform đã học nhập môn, Git trong học tập và phạm vi trách nhiệm với Docker Compose.
3. Duyệt tên và ánh xạ tương đương trước khi chấm. Giữ 25 nhãn công nghệ cho phép đo tên; 28 nhãn kỹ thuật còn chờ rà soát phạm vi và tránh đếm chồng.
4. Rà soát các nhãn diễn giải hoặc dễ nhầm: webhook/callback, đọc log/thiết kế logging, visual snapshots/kiểm thử hồi quy, khả năng tiếp cận hộp thoại và hai loại nhật ký ở CV-25.
5. Khi chuẩn bị chạy, ghi rõ đầu ra nào có thể đánh giá: tên công nghệ, trạng thái bằng chứng hoặc cả hai. Chỉ báo cáo chỉ số trạng thái khi có dự đoán tương ứng thực sự được thu thập.

Nếu dùng 5 CV này để chỉnh quy tắc hoặc prompt, chỉ báo cáo kết quả đánh giá cuối trên 25 CV còn lại. Bộ dữ liệu là giả lập, một cột và có lớp chữ; kết luận không mở rộng thành hiệu quả trên mọi CV thật hoặc OCR.

## Kiểm tra đã thực hiện

- Đối chiếu đủ 5 PDF một trang.
- Kiểm tra mọi trích đoạn đều xuất hiện trong văn bản nguồn sau khi chuẩn hóa khoảng trắng do ngắt dòng PDF.
- Kiểm tra nhãn không trùng khóa trong cùng một CV.
- Kiểm tra 53 nhãn gồm 25 công nghệ và 28 kỹ thuật; mọi nhãn đã được người dùng duyệt, nội dung và đoạn chứng minh được giữ nguyên.
- Bản 0.2 bổ sung cách xử lý tự khai, phủ định, dự định, trách nhiệm cá nhân/nhóm, học tập và quan hệ giữa công nghệ. Trạng thái duyệt được cập nhật sau quyết định “tôi duyệt” của người dùng.

## Bản nhãn của 25 CV còn lại

Đã lập [bảng nhãn dự thảo cho 25 CV](cv_skill_holdout_labels_draft.md) theo quy tắc bản 0.2. Các nhãn mới vẫn chờ kiểm duyệt riêng; quyết định duyệt 5 CV này không tự áp dụng thành duyệt nội dung 25 CV còn lại.
