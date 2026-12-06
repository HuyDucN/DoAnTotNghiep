"""Kiểm tra các tình huống có thể làm sai số liệu thực nghiệm CV."""
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch
from zipfile import ZipFile
import hashlib
import json
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from cv_experiment_core import NamePolicy, approved_dataset, score_records, validate_ai_output
from run_cv_experiment import SYSTEM_PROMPT, ai_prediction, load_run, prepare, run_method, score_method


def policy():
    return {"status": "approved_by_user", "non_technology_names": ["CI/CD", "REST", "Machine Learning"],
            "alias_groups": [
                {"canonical_name": "PostgreSQL", "accepted_names": ["PostgreSQL", "Postgres"], "condition": "always"},
                {"canonical_name": "IAM", "accepted_names": ["IAM", "AWS IAM"], "condition": "aws_service_context"},
                {"canonical_name": "Vue", "accepted_names": ["Vue", "Vue.js", "Vue 3"],
                 "condition": "technology_family_with_version_recorded_separately"}]}


def skill(name, state="applied", **extra):
    return {"name": name, "kind": "technology", "evidence_status": state, "evidence": ["Dùng Python"], **extra}


def sample(*rows):
    return {"id": "CV-01", "labels": list(rows)}


def record(rows=None, status="ok"):
    return {"id": "CV-01", "status": status, "skills": rows or [], "elapsed_seconds": 1, "attempts": []}


class CVExperimentScoringTests(TestCase):
    def score(self, gold, guess, *, status=True, text="Dùng Python và Postgres"):
        return score_records([sample(*gold)], [guess], {"CV-01": text}, policy(), supports_status=status)

    def test_unapproved_labels_are_rejected(self):
        with self.assertRaises(ValueError):
            approved_dataset({"status": "pending_human_review", "approved_by_human": False})

    def test_alias_matches_but_unknown_technology_remains_false_positive(self):
        result = self.score([skill("PostgreSQL")], record([skill("Postgres"), skill("MadeUpDB")]))
        self.assertEqual(result["name_micro"], {"tp": 1, "fp": 1, "fn": 0, "precision": 0.5, "recall": 1.0, "f1": 0.666667})

    def test_related_technologies_are_not_treated_as_synonyms(self):
        result = self.score([skill("Docker Compose")], record([skill("Docker")]))
        self.assertEqual((result["name_micro"]["tp"], result["name_micro"]["fp"], result["name_micro"]["fn"]), (0, 1, 1))

    def test_failure_is_kept_in_denominator(self):
        result = self.score([skill("Python"), skill("Postgres")], record(status="error"))
        self.assertEqual(result["failure_count"], 1)
        self.assertEqual(result["name_micro"]["fn"], 2)
        self.assertEqual(result["name_micro"]["f1"], 0)

    def test_name_match_does_not_hide_overstated_experience(self):
        result = self.score([skill("Python", "familiar_only")], record([skill("Python", "applied")]))
        self.assertEqual(result["name_micro"]["f1"], 1)
        self.assertEqual(result["evidence_status_score"]["pair_micro"]["f1"], 0)
        self.assertIn({"reference": "familiar_only", "prediction": "applied", "count": 1},
                      result["evidence_status_score"]["confusion"])

    def test_name_only_method_has_no_fabricated_status_score(self):
        result = self.score([skill("Python")], record([skill("Python", None)]), status=False)
        self.assertIsNone(result["evidence_status_score"])
        with self.assertRaises(ValueError):
            self.score([skill("Python")], record([skill("Python", None)]))

    def test_no_reference_support_returns_na_but_keeps_wrong_predictions(self):
        result = self.score([skill("Python")], record([skill("Python", "listed_only")]))
        per_class = result["evidence_status_score"]["per_class"]["listed_only"]
        self.assertEqual(per_class["fp"], 1)
        self.assertIsNone(per_class["f1"])
        self.assertIsNone(per_class["recall"])
        self.assertEqual(result["evidence_status_score"]["pair_micro"]["fp"], 1)

    def test_conflicting_states_are_not_silently_overwritten(self):
        result = self.score([skill("Python")], record([skill("Python"), skill("Python", "familiar_only")]))
        self.assertEqual(result["name_micro"]["tp"], 1)
        self.assertEqual(result["evidence_status_score"]["pair_micro"]["fp"], 1)
        self.assertEqual(result["publication_status"], "needs_adjudication")

    def test_conditional_alias_without_context_needs_adjudication(self):
        rules = NamePolicy(policy())
        result = rules.names([skill("AWS IAM")], "Một ứng viên chưa mô tả nền tảng")
        self.assertTrue(result["issues"])
        self.assertIn("aws_iam", result["by_name"])
        self.assertEqual(rules.canonical("AWS IAM", "Đã dùng AWS VPC")[0], "iam")

    def test_version_conflict_is_recorded_without_breaking_family_match(self):
        result = self.score([skill("Vue 3")], record([skill("Vue 2")]), text="Used Vue 3")
        self.assertEqual(result["name_micro"]["f1"], 1)
        self.assertEqual(len(result["version_conflicts"]), 1)
        self.assertEqual(NamePolicy(policy()).canonical("k6", "")[0], "k6")

    def test_out_of_scope_does_not_depend_on_gold_list(self):
        result = self.score([skill("Python")], record([skill("Python"), skill("CI/CD"), skill("UnknownProduct")]))
        self.assertEqual(result["per_sample"][0]["extra"], ["unknownproduct"])
        self.assertEqual(result["per_sample"][0]["excluded_predictions"][0]["name"], "CI/CD")

    def test_missing_duplicate_or_foreign_cv_records_cannot_inflate_results(self):
        for records in ([], [record(), record()], [{"id": "CV-99", "status": "ok", "skills": []}]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                score_records([sample(skill("Python"))], records, {"CV-01": "Dùng Python"}, policy(), supports_status=True)

    def test_invalid_or_fabricated_evidence_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ai_output({"technologies": [skill("Python", evidence=["Dùng Docker"])]}, "Dùng Python")
        with self.assertRaises(ValueError):
            validate_ai_output({"technologies": [skill("Python", "advanced")]}, "Dùng Python")
        result = validate_ai_output({"technologies": [skill("Python", evidence=["Dùng\nPython"])]}, "Dùng Python")
        self.assertEqual(result[0]["evidence_status"], "applied")

    def test_api_retry_preserves_raw_invalid_response_and_usage(self):
        def response(content):
            return SimpleNamespace(model="test-model", usage=SimpleNamespace(model_dump=lambda: {"total_tokens": 12}),
                                   choices=[SimpleNamespace(message=SimpleNamespace(content=content))])
        replies = [response("not-json"), response(json.dumps({"technologies": [skill("Python")]}))]
        client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=lambda **kwargs: replies.pop(0))))
        with patch("run_cv_experiment.time.sleep"):
            result = ai_prediction(client, "test-model", "Dùng Python")
        self.assertEqual(result["status"], "ok")
        self.assertEqual(len(result["attempts"]), 2)
        self.assertEqual(result["attempts"][0]["raw_response"], "not-json")
        self.assertEqual(sum(x["usage"]["total_tokens"] for x in result["attempts"]), 24)

    def test_api_failure_has_no_fallback_or_secret_error_message(self):
        def fail(**kwargs):
            raise RuntimeError("sensitive-key-in-message")
        client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=fail)))
        with patch("run_cv_experiment.time.sleep"):
            result = ai_prediction(client, "test-model", "Dùng Python", max_attempts=2)
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["skills"], [])
        self.assertNotIn("sensitive-key", json.dumps(result))


class CVExperimentPipelineTests(TestCase):
    def setUp(self):
        import fitz
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        pdf = fitz.open()
        page = pdf.new_page()
        page.insert_text((72, 72), "Python developer. Used Python in a project. contact@example.com")
        page.insert_text((72, 92), "Project details: developed a small service with documented endpoints and data validation.")
        content = pdf.tobytes()
        pdf.close()
        self.archive = self.root / "corpus.zip"
        with ZipFile(self.archive, "w") as z:
            z.writestr("nested/CV-01.pdf", content)
        labels = {"status": "approved_by_user", "approved_by_human": True, "samples": [{
            "id": "CV-01", "source_pdf": "nested/CV-01.pdf", "source_pdf_sha256": hashlib.sha256(content).hexdigest(),
            "labels": [skill("Python", skill_key="python", review_status="approved_by_user", label_id="CV-01-01",
                             evidence=["Used Python in a project."])]}]}
        self.labels_path = self.root / "labels.json"
        self.labels_path.write_text(json.dumps(labels), encoding="utf-8")
        contract = {**policy(), "frozen_files": {str(self.labels_path): hashlib.sha256(self.labels_path.read_bytes()).hexdigest()},
                    "prompt_sha256": hashlib.sha256(SYSTEM_PROMPT.encode("utf-8")).hexdigest(),
                    "source_archive_sha256": hashlib.sha256(self.archive.read_bytes()).hexdigest(),
                    "max_input_characters": 12000, "limits": ["Synthetic integration test"],
                    "datasets": {"calibration": str(self.labels_path), "holdout": str(self.labels_path)}}
        self.policy_path = self.root / "policy.json"
        self.policy_path.write_text(json.dumps(contract), encoding="utf-8")
        self.run_dir = self.root / "run"

    def test_prepare_rule_score_roundtrip_uses_same_redacted_text(self):
        manifest = prepare(self.archive, self.run_dir, "calibration", self.policy_path)
        self.assertEqual(len(manifest["samples"]), 1)
        row = json.loads((self.run_dir / "inputs/CV-01.json").read_text(encoding="utf-8"))
        self.assertNotIn("contact@example.com", row["text"])
        self.assertIn("[EMAIL]", row["text"])
        run_method(self.run_dir, "rule", 1, self.root / "unused.env", None)
        result = score_method(self.run_dir, "rule")
        self.assertEqual(result["repetitions"][0]["name_micro"]["f1"], 1)
        self.assertIsNone(result["repetitions"][0]["evidence_status_score"])
        with self.assertRaises(ValueError):
            score_method(self.run_dir, "rule")

    def test_input_fingerprint_metadata_tampering_is_rejected(self):
        prepare(self.archive, self.run_dir, "calibration", self.policy_path)
        path = self.run_dir / "inputs/CV-01.json"
        row = json.loads(path.read_text(encoding="utf-8"))
        row["input_sha256"] = "0" * 64
        path.write_text(json.dumps(row), encoding="utf-8")
        with self.assertRaises(ValueError):
            load_run(self.run_dir)

    def test_source_label_changes_after_prepare_are_rejected(self):
        prepare(self.archive, self.run_dir, "calibration", self.policy_path)
        self.labels_path.write_text("{}", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_run(self.run_dir)

    def test_new_run_does_not_overwrite_existing_inputs(self):
        prepare(self.archive, self.run_dir, "calibration", self.policy_path)
        with self.assertRaises(ValueError):
            prepare(self.archive, self.run_dir, "calibration", self.policy_path)


if __name__ == "__main__":
    import unittest
    unittest.main()
