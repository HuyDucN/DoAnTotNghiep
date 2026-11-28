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

## 3. Kết quả rule-based (máy chấm, ngày chạy: điền khi bảo vệ)

| Hệ thống | Micro-P | Micro-R | Micro-F1 | Macro-F1 | Ghi chú |
|---|---|---|---|---|---|
| Rule-based (`_extract_skills`) | — | — | — | — | Chạy script trên, dán số vào |
| LLM (`gpt-4o-mini`) | — | — | — | — | Chưa chạy — tốn quota, ghi rõ |
| LLM (model thứ 2, tùy chọn) | — | — | — | — | Khuyến khích để có đối chứng |

Chi tiết từng mẫu xem `docs/skill_extraction_eval.json` (do script tự ghi đè mỗi lần chạy).

## 4. Phân tích lỗi (điền sau khi có số)

- Case rule thắng (LLM bịa skill / bỏ sót alias đã có trong catalog):
- Case LLM thắng (diễn đạt tự nhiên, skill ngoài catalog, alias chưa liệt kê):
- Case cả hai cùng thua (mẫu mơ hồ, nhãn tranh cãi):

## 5. Kết luận dùng trong báo cáo

- Rule đủ dùng cho skill phổ biến trong catalog, miễn phí, giải thích được.
- LLM vượt trội với diễn đạt tự nhiên và skill mới; chi phí/latency đo được là ...
- Hệ thống dùng LLM làm chính, rule làm fallback khi mất API key
  (đã kiểm chứng: `test_provider_failure_uses_local_parser_without_network`).
