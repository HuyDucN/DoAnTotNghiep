"""Quy tắc và phép chấm riêng cho thực nghiệm CV, không truy cập mạng/DB."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))
from app.services.skill_names import normalize_skill_name

STATES = ("applied", "applied_in_study", "listed_only", "familiar_only")
MISSING = "__missing__"
EXTRA = "__extra__"


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_new_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def normalized_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def approved_dataset(dataset: dict) -> None:
    if not dataset.get("approved_by_human") or dataset.get("status") != "approved_by_user":
        raise ValueError("Bộ nhãn chưa được người dùng duyệt.")
    ids = set()
    for sample in dataset["samples"]:
        if not re.fullmatch(r"CV-\d{2}", sample["id"]) or sample["id"] in ids:
            raise ValueError("Mã CV không hợp lệ hoặc bị trùng.")
        ids.add(sample["id"])
        keys = set()
        for item in sample["labels"]:
            if item.get("review_status") != "approved_by_user":
                raise ValueError(f"Nhãn của {sample['id']} chưa được duyệt.")
            key = normalize_skill_name(item["name"])
            if key != item["skill_key"] or key in keys or item["evidence_status"] not in STATES:
                raise ValueError(f"Nhãn của {sample['id']} trùng hoặc không hợp lệ.")
            keys.add(key)


class NamePolicy:
    def __init__(self, policy: dict):
        if policy.get("status") != "approved_by_user":
            raise ValueError("Chính sách chấm chưa được duyệt.")
        self.policy = policy
        self.aliases = {}
        for group in policy["alias_groups"]:
            for name in group["accepted_names"]:
                key = normalize_skill_name(name)
                target = (normalize_skill_name(group["canonical_name"]), group["condition"])
                if key in self.aliases and self.aliases[key] != target:
                    raise ValueError("Ánh xạ tên bị xung đột.")
                self.aliases[key] = target
        self.excluded = {normalize_skill_name(n) for n in policy["non_technology_names"]}

    def canonical(self, name: str, text: str) -> tuple[str, dict | None, str | None]:
        key = normalize_skill_name(name)
        version = None
        # Chỉ Vue có quy tắc họ công nghệ đã duyệt; không xóa số của k6.
        vue = re.fullmatch(r"vue(?:\.?js)?[\s_-]*v?(\d+(?:\.\d+)*)", name.strip(), re.I)
        if vue:
            key = normalize_skill_name("Vue")
            version = {"name": name, "version": vue.group(1), "technology": key}
        found = self.aliases.get(normalize_skill_name(name))
        if not found:
            return key, version, None
        target, condition = found
        predicates = {
            "always": True,
            "technology_family_with_version_recorded_separately": True,
            "angular_context": bool(re.search(r"\bangular\b", text, re.I)),
            "gitlab_product_context": bool(re.search(r"\bgitlab\b", text, re.I)),
            "aws_service_context": bool(re.search(r"\bAWS\b|Amazon Web Services|Amazon (?:VPC|ECS|CloudWatch)", text, re.I)),
        }
        if condition not in predicates:
            raise ValueError("Điều kiện ánh xạ chưa được hỗ trợ.")
        if not predicates[condition]:
            return key, version, "alias_context_unresolved"
        return target, version, None

    def names(self, rows: list[dict], text: str) -> dict:
        by_name, excluded, versions, issues = {}, [], [], []
        for row in rows:
            name = row["name"]
            if normalize_skill_name(name) in self.excluded or row.get("kind") == "competency":
                excluded.append({"name": name, "reason": "out_of_technology_scope"})
                continue
            key, version, issue = self.canonical(name, text)
            if version:
                versions.append(version)
            if issue:
                issues.append({"name": name, "issue": issue})
            by_name.setdefault(key, []).append(row)
        for key, values in by_name.items():
            states = {v.get("evidence_status") for v in values if v.get("evidence_status") is not None}
            if len(states) > 1:
                issues.append({"name": key, "issue": "conflicting_evidence_statuses"})
        return {"by_name": by_name, "excluded": excluded, "versions": versions, "issues": issues}


def validate_ai_output(data: dict, text: str) -> list[dict]:
    if not isinstance(data, dict) or not isinstance(data.get("technologies"), list):
        raise ValueError("AI phải trả danh sách technologies.")
    result = []
    for row in data["technologies"]:
        if not isinstance(row, dict):
            raise ValueError("Mỗi công nghệ phải là một object.")
        name, state, evidence = row.get("name"), row.get("evidence_status"), row.get("evidence")
        if not isinstance(name, str) or not name.strip() or len(name) > 255:
            raise ValueError("Tên công nghệ không hợp lệ.")
        if state not in STATES:
            raise ValueError("Trạng thái bằng chứng không hợp lệ.")
        if not isinstance(evidence, list) or not evidence or any(not isinstance(q, str) or not q.strip() for q in evidence):
            raise ValueError("Cần trích đoạn nguyên văn cho mỗi công nghệ.")
        # Chỉ kiểm tra đoạn có tồn tại. Ngữ nghĩa của đoạn vẫn do nhãn tham chiếu đối chiếu.
        if any(normalized_text(q) not in normalized_text(text) for q in evidence):
            raise ValueError("Trích đoạn AI không có trong đầu vào.")
        result.append({"name": name.strip(), "kind": "technology", "evidence_status": state, "evidence": evidence})
    return result


def prf(tp: int, fp: int, fn: int) -> dict:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else None
    f1 = 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None
    return {"tp": tp, "fp": fp, "fn": fn,
            "precision": round(precision, 6),
            "recall": round(recall, 6) if recall is not None else None,
            "f1": round(f1, 6) if f1 is not None else None}


def score_records(samples: list[dict], records: list[dict], texts: dict[str, str], policy: dict,
                  *, supports_status: bool) -> dict:
    """Chấm một lần lặp, giữ lỗi xử lý trong mẫu số toàn tập."""
    names = NamePolicy(policy)
    expected = {s["id"]: s for s in samples}
    predictions = {}
    for record in records:
        if record["id"] not in expected or record["id"] in predictions:
            raise ValueError("Dự đoán có mã CV lạ hoặc trùng.")
        predictions[record["id"]] = record
    if set(predictions) != set(expected):
        raise ValueError("Thiếu bản ghi xử lý; không được bỏ CV khỏi phép chấm.")
    total, pair_total = Counter(), Counter()
    confusion, state_counts, found_counts, class_tp, class_fp = Counter(), Counter(), Counter(), Counter(), Counter()
    details, review, versions, times, token_usage = [], [], [], [], Counter()
    successful = 0
    for sid, sample in expected.items():
        record = predictions[sid]
        if record["status"] not in {"ok", "error"}:
            raise ValueError("Trạng thái bản ghi không hợp lệ.")
        raw = record.get("skills", []) if record["status"] == "ok" else []
        if supports_status and record["status"] == "ok" and any(x.get("evidence_status") not in STATES for x in raw):
            raise ValueError("Không có dự đoán trạng thái; không được tự suy ra từ tên.")
        gold_rows = [x for x in sample["labels"] if x["kind"] == "technology"]
        gold = names.names(gold_rows, texts[sid])
        guess = names.names(raw, texts[sid])
        if gold["issues"]:
            raise ValueError("Nhãn nguồn có ánh xạ chưa xác định; cần xử lý trước khi chấm.")
        actual, predicted = set(gold["by_name"]), set(guess["by_name"])
        tp, fp, fn = len(actual & predicted), len(predicted - actual), len(actual - predicted)
        total.update(tp=tp, fp=fp, fn=fn)
        metrics = prf(tp, fp, fn)
        for issue in guess["issues"]:
            review.append({"id": sid, **issue})
        for gver in gold["versions"]:
            for pver in guess["versions"]:
                if gver["technology"] == pver["technology"] and gver["version"] != pver["version"]:
                    versions.append({"id": sid, "reference": gver, "prediction": pver})
        gold_pairs, guess_pairs = set(), set()
        for key, rows in gold["by_name"].items():
            state = rows[0]["evidence_status"]
            state_counts[state] += 1
            found_counts[state] += key in predicted
            gold_pairs.add((key, state))
        if supports_status:
            for key, rows in guess["by_name"].items():
                for row in rows:
                    guess_pairs.add((key, row["evidence_status"]))
            pair_total.update(tp=len(gold_pairs & guess_pairs), fp=len(guess_pairs - gold_pairs), fn=len(gold_pairs - guess_pairs))
            for key, state in gold_pairs:
                matches = {s for k, s in guess_pairs if k == key}
                if not matches:
                    confusion[(state, MISSING)] += 1
                for pstate in matches:
                    confusion[(state, pstate)] += 1
            for key, state in guess_pairs:
                if key not in actual:
                    confusion[(EXTRA, state)] += 1
                if (key, state) in gold_pairs:
                    class_tp[state] += 1
                else:
                    class_fp[state] += 1
        successful += record["status"] == "ok"
        times.append(float(record.get("elapsed_seconds", 0)))
        for attempt in record.get("attempts", []):
            token_usage.update({k: v for k, v in attempt.get("usage", {}).items() if isinstance(v, int)})
        details.append({"id": sid, "status": record["status"], "name_score": metrics,
                        "missing": sorted(actual - predicted), "extra": sorted(predicted - actual),
                        "excluded_predictions": guess["excluded"], "elapsed_seconds": times[-1]})
    micro = prf(total["tp"], total["fp"], total["fn"])
    macro = {k: round(sum(row["name_score"][k] or 0 for row in details) / len(details), 6)
             for k in ("precision", "recall", "f1")}
    state_results = None
    if supports_status:
        per_class = {}
        for state in STATES:
            result = prf(class_tp[state], class_fp[state], state_counts[state] - class_tp[state])
            result["reference_support"] = state_counts[state]
            if not state_counts[state]:
                result["recall"] = result["f1"] = None
            per_class[state] = result
        state_results = {
            "pair_micro": prf(pair_total["tp"], pair_total["fp"], pair_total["fn"]),
            "per_class": per_class,
            "macro_f1_supported_classes": round(sum(v["f1"] for v in per_class.values() if v["f1"] is not None) /
                                                    max(1, sum(v["f1"] is not None for v in per_class.values())), 6),
            "confusion": [{"reference": a, "prediction": b, "count": count}
                          for (a, b), count in sorted(confusion.items())],
            "confusion_note": "Có hàng tên dự thừa và cột tên thiếu; dự đoán trùng tên nhưng khác trạng thái được giữ, gắn cờ phân xử.",
        }
    return {"publication_status": "needs_adjudication" if review else "scored_with_declared_limits",
            "sample_count": len(details), "success_count": successful,
            "failure_count": len(details) - successful,
            "name_micro": micro, "name_macro_per_cv": macro,
            "name_recall_by_reference_state": {s: {"support": state_counts[s], "found": found_counts[s],
                                                    "recall": round(found_counts[s] / state_counts[s], 6) if state_counts[s] else None}
                                               for s in STATES},
            "evidence_status_score": state_results,
            "mean_elapsed_seconds_all_samples": round(sum(times) / len(times), 6),
            "token_usage_all_attempts": dict(token_usage),
            "version_conflicts": versions, "adjudication_required": review, "per_sample": details,
            "notes": ["Điểm gồm cả CV lỗi xử lý với dự đoán rỗng; không chỉ chấm mẫu thành công.",
                      "Nhóm kỹ thuật không có F1; kiểu tên công nghệ không chứng minh năng lực đã xác minh.",
                      "Cặp tên-trạng thái không được tính cho phương pháp chỉ trả tên."]}
