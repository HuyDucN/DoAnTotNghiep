# Yêu cầu hệ thống

## Mục tiêu
- Cho phép ứng viên tải CV lên, xem dữ liệu đã trích xuất và phân tích lại CV.
- So sánh kỹ năng trong CV với các yêu cầu của vị trí đang tuyển.
- Hiển thị kỹ năng phù hợp, còn thiếu hoặc chưa đạt mức yêu cầu; đưa ra gợi ý học tập.
- Cung cấp giao diện quản trị người dùng, CV, vị trí tuyển dụng và danh mục kỹ năng.

## Vai trò và quyền hạn
- Người dùng đăng ký/đăng nhập, quản lý hồ sơ cá nhân, CV của mình và lịch sử so khớp.
- Người dùng chỉ được xem/tải/xóa CV thuộc tài khoản của mình.
- Admin quản lý người dùng, bật/tắt tài khoản, CV, job và skill.
- Nhà tuyển dụng (recruiter) đăng ký chờ admin phê duyệt (`is_verified`); chưa duyệt không được quản lý job. Admin duyệt/thu hồi qua `PATCH /api/admin/users/{id}/verify` (thu hồi JWT cũ).
- Nhật ký kiểm toán ghi hành động quản trị (`GET /api/admin/audit-logs`): khóa/mở user, duyệt recruiter, CRUD job/skill, review ứng viên, xóa CV.
- Job cũ chưa có chủ (`owner_id` NULL) thuộc quyền admin.
- Không cho admin tự khóa tài khoản hoặc khóa admin hoạt động cuối cùng.
- Các thao tác quản trị dùng chung xác thực admin; endpoint đăng ký, đăng nhập, phục hồi mật khẩu, upload CV và match có giới hạn tần suất.

## Tính năng
- Xác thực bằng JWT; hỗ trợ đăng ký, đăng nhập, đăng xuất và đặt lại mật khẩu.
- Upload PDF hoặc DOCX, giới hạn mặc định 10 MB; trích xuất văn bản PDF/DOCX và OCR PDF scan bằng Tesseract.
- Phân tích CV qua API tương thích OpenAI; văn bản gửi đi được giới hạn 12.000 ký tự và che email/số điện thoại.
- Quản lý hồ sơ ứng viên, CV và kết quả phân tích.
- Tạo/cập nhật/xóa job cùng danh sách kỹ năng bắt buộc và ưu tiên.
- Lọc job theo danh mục, cấp bậc và từ khóa; job ngừng hoạt động không xuất hiện ở API chi tiết hoặc match.
- So khớp CV-job và lưu lịch sử kết quả; admin có màn hình tìm kiếm, khóa/mở khóa người dùng.
- Tuyển dụng xem ứng viên đã match từng job của họ (`GET /api/jobs/admin/{id}/applicants`, lọc trạng thái, phân trang) và cập nhật pipeline sơ tuyển (`PATCH /api/jobs/admin/applicants/{id}`): new/viewed/shortlisted/rejected/hired kèm ghi chú nội bộ; ứng viên chỉ thấy trạng thái của mình, không thấy ghi chú.
- Thống kê sơ tuyển từng job (`GET /api/jobs/admin/{id}/stats`): số ứng viên, điểm trung bình, phân bổ trạng thái, nhóm điểm, top kỹ năng thiếu/yếu. Recruiter có tổng quan nhanh job của họ (`GET /api/jobs/admin-overview/mine`); admin có thống kê vận hành toàn hệ thống (`GET /api/admin/stats`, dữ liệu mới theo `days`).
- Thông báo ứng viên mới (`GET /api/jobs/admin/notifications/new-applicants`, lọc theo `days`); nhân bản job kèm kỹ năng (`POST /api/jobs/admin/{id}/duplicate`, bản sao để ẩn); xuất CSV ứng viên (`GET /api/jobs/admin/{id}/applicants/export`, tối đa 2000 dòng, lọc theo trạng thái).

## Quy tắc so khớp
- Ngưỡng năng lực tối thiểu theo cấp bậc: intern/fresher = beginner; junior/mid = intermediate; senior/lead = advanced.
- Kỹ năng bắt buộc chỉ được tính là phù hợp khi có trong CV và đạt ngưỡng cấp bậc; kỹ năng yếu được ghi thành weak skill.
- Kỹ năng ưu tiên được tính phù hợp khi có trong CV.
- Điểm là tổng trọng số kỹ năng đạt chia tổng trọng số yêu cầu × 100, làm tròn một chữ số thập phân. Bắt buộc high/medium/low có trọng số 1.0/0.8/0.6; ưu tiên high/medium/low có trọng số 0.5/0.3/0.2. Kỹ năng yếu (có nhưng chưa đạt ngưỡng cấp bậc) được nửa công (0.5× trọng số). Kỹ năng thiếu được 0. Không có kỹ năng yêu cầu thì API trả 422 "không đủ dữ liệu" thay vì 0%. Số năm kinh nghiệm được lưu trong kết quả nhưng chưa tham gia công thức điểm — đây là giới hạn đã ghi nhận.
- Biểu đồ dùng tỷ lệ trọng số từng nhóm do backend trả về; không tính kỹ năng yếu là nửa điểm. Dữ liệu cũ thiếu metadata không được dựng biểu đồ bằng giá trị suy đoán.

## API chính
- `/api/auth`: register, login, logout, forgot-password, reset-password.
- `/api/users`: thông tin cá nhân, hồ sơ và đổi mật khẩu.
- `/api/cv`: upload, list, chi tiết, file có xác thực chủ sở hữu, xóa và reanalyze.
- `/api/jobs`: danh sách/chi tiết job, match CV-job, lịch sử skill-gap; `/admin` quản lý job.
- `/api/skills`: danh sách và CRUD skill.
- `/api/admin`: danh sách/khóa người dùng, danh sách/xóa CV.

## Dữ liệu và tích hợp
- Cơ sở dữ liệu MySQL gồm users, profiles, cvs, skills, cv_skills, jobs, job_skills và skill_gaps.
- Phân tích AI gửi văn bản CV đã giới hạn và che email/số điện thoại đến endpoint OpenAI-compatible được cấu hình bằng `OPENAI_BASE_URL`. Nhà vận hành cần công bố chính sách xử lý dữ liệu và chọn nhà cung cấp phù hợp trước khi triển khai.
- Tập đánh giá gồm 20 mẫu trong `data/ground_truth/skill_extraction.json`; chạy `python scripts/evaluate_skill_extraction.py predictions.json` để tính Precision/Recall/F1 (micro + macro, chuẩn hóa tên qua `skill_names.py`). Kết quả baseline bộ đọc cục bộ: micro P/R/F1 = 1.0, macro = 1.0, chi tiết từng mẫu trong `docs/skill_extraction_eval.json`. Đánh giá AI thật cần chạy thêm trên cùng tập và so sánh.

## Yêu cầu vận hành
- Cấu hình bí mật, mật khẩu DB, URL AI, CORS, thư mục upload và Tesseract qua biến môi trường.
- Production yêu cầu `SECRET_KEY` tối thiểu 32 ký tự, DB password và `DEBUG=False`.
- Rate limit dùng địa chỉ IP kết nối trực tiếp và route template, không tin `X-Forwarded-For` trừ proxy trong `TRUSTED_PROXIES`; khi cấu hình `REDIS_URL` thì dùng Redis sliding-window dùng chung nhiều worker, lỗi Redis cho qua để không chặn dịch vụ, chưa cấu hình thì fallback bộ nhớ từng tiến trình.
- Schema mới được tạo tự động trong môi trường development; thay đổi schema DB hiện hữu cần chạy migration có kiểm soát.
