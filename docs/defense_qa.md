# 6 câu phản biện khó + gợi ý trả lời — Đồ án AI CV Skill Gap

## Câu 1. "AI ở đâu? Tắt API OpenAI thì hệ thống còn lại gì?"
- Thừa nhận: hệ thống là **ứng dụng LLM + engine luật**, không train mô hình riêng.
- Còn lại khi tắt API: rule-based fallback đầy đủ — parse JD bằng catalog ~45 skill,
  matching heuristic, recommendation mẫu. Đã kiểm chứng:
  `test_provider_failure_uses_local_parser_without_network`.
- Đóng góp: thiết kế pipeline redact PII → prompt chống injection → parse JSON →
  validate Pydantic; đo đạc so sánh rule vs LLM (docs/skill_extraction_eval.md).

## Câu 2. "Vì sao trọng số required-high = 1.0 mà không phải số khác?"
- Thừa nhận: đây là **heuristic sản phẩm**, không phải tham số tối ưu.
- Cơ sở: required luôn nặng hơn preferred; high > medium > low trong từng nhóm.
- Đã làm: weak skill nửa công (0.5×) thay vì 0; job rỗng trả 422 thay vì 0%.
- Hướng cải tiến: ablation 2-3 bộ trọng số trên 20-30 cặp CV-JD, kiểm tra ổn định thứ hạng.

## Câu 3. "Số năm kinh nghiệm không tham gia công thức — vậy trích xuất để làm gì?"
- Thừa nhận giới hạn, đã ghi trong báo cáo.
- Hiện dùng để hiển thị tham khảo + lưu lịch sử; chưa chuẩn hóa được
  (5 năm ở công ty lớn ≠ 5 năm tự học).
- Hướng cải tiến: hệ số seniority nhân thêm 0.9/1.0/1.1 theo ngưỡng năm.

## Câu 4. "Recruiter sửa JD sau khi ứng viên match — lịch sử cũ còn giá trị không?"
- Có giá trị lịch sử: mỗi kết quả lưu `job_snapshot` + `cv_input_hash` + `matched_at`
  cùng giao dịch với điểm (job_matching.py).
- Lịch sử hiển thị đúng JD tại thời điểm match; nhãn `job_snapshot_available=false`
  khi snapshot hỏng → fallback job hiện tại, ghi rõ nguồn.
- Không tự viết lại điểm cũ; muốn điểm mới phải match lại (409 nếu dữ liệu đổi giữa chừng).

## Câu 5. "Dữ liệu CV gửi lên LLM vendor — bảo mật/quyền riêng tư thế nào?"
- Redact email/phone cục bộ trước khi gửi (cv_contacts.py); prompt yêu cầu bỏ qua
  chỉ dẫn nhúng trong CV (chống prompt injection).
- `OPENAI_BASE_URL` cấu hình được → vận hành chọn nhà cung cấp phù hợp, công bố
  chính sách xử lý dữ liệu trước deploy (requirements.md).
- Chưa có: consent checkbox riêng trong UI, mã hóa at-rest cho file CV — ghi nhận giới hạn.

## Câu 6. "Hệ thống chịu tải thế nào? Race condition khi 2 người match cùng lúc?"
- Row-lock `with_for_update + populate_existing` khi đọc user/CV/job/skills;
  snapshot signature so sánh trước–sau khi gọi AI; upsert có unique constraint
  (uq_skill_gap_user_cv_job), xung đột trả 409 rollback.
- Hàng đợi: Redis list + SET NX khi có REDIS_URL (multi-worker); fallback
  BackgroundTasks + poll DB 15s chỉ cho dev single-worker (đã ghi rõ production bắt buộc Redis).
- Chưa kiểm chứng deadlock MySQL dưới tải cao — kiểm thử hiện tại dùng SQLite + AI giả lập.
