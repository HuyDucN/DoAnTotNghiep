"""Chay bo doc rule-based tren tap ground-truth de ra predictions.json.

Dung cho bao cao thuc nghiem: so sanh trung thuc rule vs LLM tren cung
tap mau, thay vi con so F1=1.0 tuyet doi khong co doi chung.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app.services.job_description_parser import _extract_skills  # noqa: E402


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    truth = json.loads((root / "data/ground_truth/skill_extraction.json").read_text(encoding="utf-8"))
    predictions = []
    for row in truth:
        required, preferred = _extract_skills(row["text"])
        skills = sorted({item["skill_name"] for item in required + preferred})
        predictions.append({"id": row["id"], "skills": skills})
    out = root / "data/ground_truth/rule_predictions.json"
    out.write_text(json.dumps(predictions, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Da ghi {len(predictions)} du doan rule-based: {out}")
    print("Chay tiep: python scripts/evaluate_skill_extraction.py data/ground_truth/rule_predictions.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
