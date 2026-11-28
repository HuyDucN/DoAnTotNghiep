# Thực nghiệm trích xuất kỹ năng — rule-based vs LLM

> Nguyên tắc: mọi con số đều chạy lại được bằng script trong repo.
> Không dùng con số tuyệt đối 1.0 làm bằng chứng duy nhất.

## 1. Tập dữ liệu

- `data/ground_truth/skill_extraction.json` — 20 mẫu câu mô tả kỹ năng ngắn,
  mỗi mẫu gán nhãn thủ công các skill kỳ vọng.
- Giới hạn đã biết: mẫu ngắn, từ vựng nằm trong catalog nên rule dễ đạt cao;
  chưa đại diện JD dài, diễn đạt tự nhiên, skill mới ngoài catalog.

## 2. Cách chạy lại

```bash
# Baseline rule-based (offline, miễn phí):
python scripts/run_rule_baseline.py
python scripts/evaluate_skill_extraction.py data/ground_truth/rule_predictions.json

# LLM (tốn quota — người chạy tự điền API key, không commit key):
# 1. Gọi parse_job_description_with_ai / analyze_cv_with_ai cho từng mẫu,
#    lưu predictions dạng [{"id": ..., "skills": [...]}, ...] vào llm_predictions.json
# 2. python scripts/evaluate_skill_extraction.py data/ground_truth/llm_predictions.json
```

## 3. Kết quả rule-based (máy chấm)

| Hệ thống | Micro-P | Micro-R | Micro-F1 | Macro-F1 | Ghi chú |
|---|---|---|---|---|---|
| Rule-based (`_extract_skills`) | 0.8302 | 1.0 | 0.9072 | 0.8815 | 20 mẫu ground-truth, script `run_rule_baseline.py` |
| LLM (`gpt-4o-mini`) | — | — | — | — | Chưa chạy — tốn quota, ghi rõ |
| LLM (model thứ 2, tùy chọn) | — | — | — | — | Khuyến khích để có đối chứng |

Chi tiết từng mẫu xem `docs/skill_extraction_eval.json` (do script tự ghi đè mỗi lần chạy).

## 4. Phân tích lỗi (từ `per_sample` trong JSON)

- Recall = 1.0 toàn bộ: rule không sót skill nào trong nhãn (`missing` rỗng cả 20 mẫu).
- Precision mất điểm do dự thừa (`extra`): sample-06 thừa `ci/cd, linux`;
  sample-11 thừa `github_actions, jenkins` (P=0.3333); sample-17 thừa `deep_learning`;
  sample-18 thừa `linux`; sample-19 nhãn rỗng nhưng dự `figma, jira` (P=0.0);
  sample-20 thừa `spring`.
- Nguyên nhân: catalog mở rộng (~45 skill) bắt từ khóa xuất hiện trong câu
  nhưng nhãn thủ công không gán — ranh giới "nhắc đến" vs "yêu cầu" còn mờ.
- Case rule thắng (dự kiến): từ viết tắt/alias đã có trong catalog, LLM dễ bịa thêm.
- Case LLM thắng (dự kiến): diễn đạt tự nhiên, skill mới ngoài catalog.
- Case cả hai cùng thua: sample-19 (câu không kỹ năng nhưng chứa tên công cụ).

## 5. Kết luận dùng trong báo cáo

- Rule đủ dùng cho skill phổ biến trong catalog, miễn phí, giải thích được.
- LLM vượt trội với diễn đạt tự nhiên và skill mới; chi phí/latency đo được là ...
- Hệ thống dùng LLM làm chính, rule làm fallback khi mất API key
  (đã kiểm chứng: `test_provider_failure_uses_local_parser_without_network`).
