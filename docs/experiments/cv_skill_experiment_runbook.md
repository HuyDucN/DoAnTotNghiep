# Chạy thực nghiệm trích xuất kỹ năng CV

Ngày chuẩn bị: 05/12/2026. Người dùng đã duyệt nhãn của 25 CV và cách chấm D1-D6 bằng xác nhận “tôi đã duyệt”. Năm CV hiệu chỉnh đã được duyệt trước đó.

## Kết quả cuối đã hoàn tất ngày 05/12/2026

Lượt `holdout-final` đã hoàn tất trên 25 CV: bộ luật xử lý 25/25 mẫu; AI xử lý 75/75 bản ghi qua ba lần lặp, không có lỗi, retry hoặc fallback. Micro-F1 tên của bộ luật là 0,537931; trung bình ba lần AI là 0,993416. Micro-F1 cặp tên–trạng thái trung bình của AI là 0,924336. Không cần chạy lại các lệnh của thư mục này.

Đã tính lại từ bản ghi gốc và đối chiếu với báo cáo lưu sẵn. Xem [phân tích đầy đủ và giới hạn](cv_skill_holdout_results.md), [dữ liệu đối chiếu](cv_skill_holdout_analysis.json) và [bản báo cáo tốt nghiệp đã bổ sung thực nghiệm](../Bao-cao-tot-nghiep-Nguyen-Huy-Duc-ket-qua-AI.docx). Nhãn, prompt, policy và mã nguồn được giữ nguyên sau khi xem tập cuối. Những mục hiệu chỉnh bên dưới ghi lại các bước đã thực hiện trước lượt cuối.

Cập nhật sau lượt AI thật: model mặc định `gpt-4o-mini` không được khóa API hiện tại cấp kênh phục vụ, gây 15 lỗi HTTP 503. Đã chạy lại 5/5 CV thành công với `--model grok-4.20-0309-non-reasoning` trong thư mục mới. Xem [nguyên nhân và kết quả khắc phục](cv_ai_provider_fix_20261205.md). Các lệnh AI dưới đây đã truyền model rõ ràng; tệp `.env` của ứng dụng được giữ nguyên.

## Những gì đã sẵn sàng

- [Bộ nhãn 5 CV hiệu chỉnh](../../data/ground_truth/cv_skill_pilot_labels_draft.json): CV-02, CV-03, CV-14, CV-17, CV-25.
- [Bộ nhãn 25 CV đánh giá cuối](../../data/ground_truth/cv_skill_holdout_labels_draft.json): 102 nhãn công nghệ và 128 nhãn kỹ thuật minh họa.
- [Policy đã cố định](../../data/ground_truth/cv_skill_evaluation_policy.json): tên tương đương, phạm vi, quy tắc tính điểm, hash mã nguồn, nhãn và prompt.
- [Bộ chạy](../../scripts/run_cv_experiment.py), [bộ chấm](../../scripts/cv_experiment_core.py) và [kiểm thử](../../tests/test_cv_experiment.py).
- Môi trường Python riêng `.venv-cv-experiment`, cài theo `backend/requirements-dev.txt`; không cần kích hoạt môi trường backend cũ.

Mỗi lần chạy có thư mục mới, lưu đầu vào đã che email/số điện thoại, cấu hình công khai, từng phản hồi, thời gian, lần thử lại và token. Không lưu API key vào kết quả. Đầu vào dùng parser CV của ứng dụng, sau đó che thông tin liên hệ và giới hạn 12.000 ký tự như nhau cho hai phương pháp. Bộ dữ liệu hiện tại không bị cắt nội dung.

## Hai phương pháp được so sánh

| Phương pháp | Đầu vào và đầu ra | Cách diễn giải |
|---|---|---|
| `rule` | Bộ `_extract_skills` hiện có đọc cùng văn bản CV, lấy tên trong hai nhóm required/preferred. Không thêm danh mục mới và không suy ra trạng thái bằng chứng. | Mốc tìm từ khóa từ parser JD được áp dụng sang CV. Có F1 tên, không có F1 trạng thái. |
| `ai-context` | Gọi API tương thích OpenAI bằng mô hình được cấu hình; trả `technologies` gồm tên, một trong bốn trạng thái và trích đoạn nguyên văn. | Đầu ra thử nghiệm nghiên cứu, có F1 tên và cặp tên-trạng thái. Chưa thay thế schema phân tích CV trong ứng dụng. |

Prompt không chứa đáp án hoặc danh sách nhãn của từng CV. Phạm vi công nghệ/API theo D1 được áp dụng cho cả hai phương pháp. Nhóm tên ngoài phạm vi như REST API, CI/CD và GitOps được ghi vào `excluded_predictions` với lý do, không âm thầm bỏ dự đoán. Công nghệ lạ mà AI thêm vào vẫn được giữ để có thể tính thành dự thừa. Không lọc dự đoán bằng danh sách đáp án.

Tên được chuẩn hóa đối xứng theo policy. Không tự gộp Docker/Docker Compose, Spark/Spark Structured Streaming, C/C++/C# hoặc suy ra công nghệ cha. Alias cần ngữ cảnh nhưng thiếu ngữ cảnh và tên có nhiều trạng thái mâu thuẫn được đưa vào `adjudication_required`; báo cáo có cờ `needs_adjudication`, chưa dùng điểm đó để công bố cuối.

## Kiểm tra đã chạy ngày 05/12/2026

- 19 ca kiểm thử mới về phép chấm, alias, lỗi API giả lập, trạng thái, bảo toàn dữ liệu và luồng PDF → bộ luật → điểm.
- Chạy cùng 22 kiểm thử parser JD hiện có: tổng 41 ca đạt. Lời gọi API trong kiểm thử được giả lập; chưa xác nhận chất lượng AI thật.
- Tại bước chuẩn bị ban đầu, parser của ứng dụng đọc thành công cả 5 CV hiệu chỉnh và 25 CV nguồn của tập cuối; khi đó chưa chạy phương pháp hoặc tính điểm trên tập cuối. Kết quả cuối được cập nhật ở đầu tài liệu.
- Bộ luật xử lý thành công 5/5 CV hiệu chỉnh. Micro-P = 0,928571; Micro-R = 0,52; Micro-F1 = 0,666667; Macro-F1 theo CV = 0,611429.

Xem [kết quả hiệu chỉnh của bộ luật](runs/calibration-20261205/rule-scores.md) và [chi tiết JSON](runs/calibration-20261205/rule-scores.json). Đây là số liệu kiểm tra pipeline trên 5 CV hiệu chỉnh, không dùng làm kết quả cuối hoặc làm bằng chứng AI tốt hơn bộ luật. Không chỉnh danh mục theo 25 CV cuối để cải thiện kết quả.

## Lượt AI trên 5 CV hiệu chỉnh đã hoàn tất

Lượt `calibration-20261205` dùng `gpt-4o-mini` nhận 15 lỗi HTTP 503 và 0/5 CV thành công, do nhà cung cấp trả `model_not_found`. Điểm 0 của lượt này phản ánh lỗi phục vụ, không đủ để kết luận khả năng trích xuất của mô hình.

Lượt mới `calibration-grok-20261205` giữ cùng đầu vào, nhãn, prompt và policy; dùng model `grok-4.20-0309-non-reasoning` do endpoint cấp quyền và có 5/5 CV thành công ngay lần đầu. Micro-F1 tên = 0,979592; Micro-F1 cặp tên–trạng thái = 0,775510. Xem [báo cáo lượt AI thành công](runs/calibration-grok-20261205/ai-context-scores.md) và [phân tích lỗi hiệu chỉnh](cv_ai_provider_fix_20261205.md).

Lệnh đọc `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL` từ biến môi trường hoặc `backend/.env`; biến môi trường có ưu tiên cao hơn. `--model` ghi đè lựa chọn mô hình cho riêng lượt chạy. Với khóa hiện tại, dùng model có trong danh sách được cấp quyền; lựa chọn mặc định GPT-4o-mini không có kênh phục vụ. Tên model trả về là thông tin do nhà cung cấp API công bố, không phải kiểm chứng độc lập mô hình phía sau.

Không cần chạy lại các thư mục đã có đầy đủ kết quả. Ví dụ bên dưới tạo một thư mục mới nếu muốn đo thêm số lần lặp. Các lệnh AI gọi dịch vụ thật và dùng quota.

Một lượt trên 5 CV có tối đa 15 lần gọi khi mọi mẫu phải thử lại đủ ba lần. SDK không tự retry ngoài số lần đã ghi. Không có fallback sang bộ luật ở phương pháp AI: sau ba lỗi, mẫu giữ trạng thái `error` và được chấm với dự đoán rỗng. Thời gian bao gồm các lượt thử và khoảng chờ; token tính mọi phản hồi có usage, không chỉ phản hồi cuối.

Muốn đo độ ổn định ba lần, tạo một thư mục hiệu chỉnh mới và chọn `--repeats 3` khi bắt đầu; không thay số lần lặp của thư mục đã có.

## Tạo một lần chạy mới

Ví dụ chạy lại hiệu chỉnh trong thư mục mới:

```powershell
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py prepare --archive D:\Bo-30-CV-Gia-Lap-Trong-Tam-Ky-Nang.zip --run-dir docs/experiments/runs/calibration-new --split calibration
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py run --run-dir docs/experiments/runs/calibration-new --method rule
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py run --run-dir docs/experiments/runs/calibration-new --method ai-context --repeats 3 --model grok-4.20-0309-non-reasoning
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py score --run-dir docs/experiments/runs/calibration-new --method rule
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py score --run-dir docs/experiments/runs/calibration-new --method ai-context
```

Nếu tiến trình bị ngắt, dùng lại đúng lệnh `run` và thêm `--resume`. Chỉ tiếp tục với cùng method, model, endpoint, phiên bản SDK và số lần lặp; bản ghi đã hoàn tất, kể cả bản ghi lỗi, được giữ nguyên. Nếu muốn thử lại sau khi thay cấu hình hoặc sửa lỗi, tạo thư mục mới và báo cáo cả nguyên nhân lần cũ; không xóa mẫu lỗi để làm tăng điểm.

## Lần đánh giá cuối trên 25 CV

Sau khi kiểm tra pipeline và chốt prompt/model bằng tập hiệu chỉnh, chuẩn bị tập cuối với `--split holdout`. Không sửa prompt, danh mục, alias hoặc trọng số dựa vào điểm của 25 CV này.

```powershell
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py prepare --archive D:\Bo-30-CV-Gia-Lap-Trong-Tam-Ky-Nang.zip --run-dir docs/experiments/runs/holdout-final --split holdout
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py run --run-dir docs/experiments/runs/holdout-final --method rule
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py run --run-dir docs/experiments/runs/holdout-final --method ai-context --repeats 3 --model grok-4.20-0309-non-reasoning
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py score --run-dir docs/experiments/runs/holdout-final --method rule
.\.venv-cv-experiment\Scripts\python.exe scripts/run_cv_experiment.py score --run-dir docs/experiments/runs/holdout-final --method ai-context
```

Lưu ý chọn model giống tập hiệu chỉnh, hoặc ghi rõ nếu nghiên cứu so sánh nhiều mô hình. Ba lần lặp trên 25 CV có ít nhất 75 yêu cầu khi mỗi CV thành công ngay; tối đa 225 lần gọi nếu đều thử lại ba lần. Thư mục kết quả lưu riêng từng lần lặp, không chỉ chọn lượt có điểm cao nhất.

## Cách đọc báo cáo

- F1 tên đo đúng công nghệ được nêu; cặp tên-trạng thái còn kiểm tra AI có nâng sai “mới học” thành “đã dùng” hay không.
- `name_macro_per_cv` là trung bình theo CV. `macro_f1_supported_classes` của trạng thái chỉ tính lớp có nhãn tham chiếu; không nhầm hai cách lấy trung bình.
- Mẫu AI lỗi vẫn nằm trong mẫu số. Tên lạ/dự thừa tạo FP; tên thiếu tạo FN. Lần thử lại không được gọi thành thành công ngay lượt đầu.
- Tập cuối có 87 nhãn công nghệ đã áp dụng, 11 trong học tập, 4 làm quen và 0 chỉ liệt kê. Recall/F1 theo lớp không có nhãn tham chiếu ghi `null`/N/A; các dự đoán sai vào lớp đó vẫn tính ở FP, ma trận và điểm micro tổng.
- Vue 3 so tên họ công nghệ Vue; phiên bản mâu thuẫn nằm trong `version_conflicts`, không bị che bởi F1 tên.
- Đoạn chứng minh có trong đầu vào chỉ xác nhận tồn tại câu chữ. Đúng ngữ nghĩa và đúng trạng thái cần đối chiếu nhãn đã duyệt; không xem kiểm tra chuỗi là xác minh năng lực.
- Dữ liệu giả lập một cột có lớp chữ không đại diện CV thật, CV nhiều cột, OCR hoặc hiệu quả tuyển dụng.

## Bảo toàn phiên bản

Nếu label, prompt hoặc các tệp mã trong policy bị sửa, chương trình dừng để tránh chấm lẫn phiên bản. Không sửa hash bằng tay để tiếp tục một lần đang chạy. Khi có thay đổi được thống nhất, tạo phiên bản policy và thư mục lần chạy mới, ghi lý do thay đổi.

Các tệp có hậu tố `_draft` được giữ tên để bảo toàn liên kết; trường `status: approved_by_user` và quyết định duyệt trong JSON xác định trạng thái hiện tại. Script `evaluate_skill_extraction.py` cũ vẫn phục vụ bộ 20 câu và không được dùng trực tiếp cho schema CV mới; kết quả cũ không bị ghi đè.

Chạy lại kiểm thử của bộ thực nghiệm:

```powershell
.\.venv-cv-experiment\Scripts\python.exe -m unittest discover -s tests -p test_cv_experiment.py -v
```
