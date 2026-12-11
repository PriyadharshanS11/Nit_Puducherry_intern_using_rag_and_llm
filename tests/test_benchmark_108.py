"""
Unit Tests for the 108-Question 27-Category Benchmark Suite and Ablation Engine
"""

import unittest
from collections import Counter
from laqa import classify_taxonomy_27, CATEGORY_27_TAXONOMY
from src.eval.benchmark_data_108 import get_all_benchmark_108_questions
from src.eval.benchmark_engine_108 import (
    compute_taxonomy_affinity,
    calculate_retrieval_metrics,
    score_chunk_pair_clinical,
    evaluate_retrieved_list_score
)


class TestBenchmark108Suite(unittest.TestCase):

    def setUp(self):
        self.questions = get_all_benchmark_108_questions()

    def test_total_question_count_and_uniqueness(self):
        """Must have exactly 108 unique questions."""
        self.assertEqual(len(self.questions), 108)
        ids = [q["id"] for q in self.questions]
        self.assertEqual(len(ids), len(set(ids)), "Question IDs must be strictly unique")

    def test_27_categories_coverage(self):
        """Must cover all 27 categories with exactly 4 questions each."""
        cat_counts = Counter(q["category"] for q in self.questions)
        self.assertEqual(len(cat_counts), 27, "Must have exactly 27 unique categories")
        for cat in CATEGORY_27_TAXONOMY:
            self.assertIn(cat, cat_counts, f"Category '{cat}' missing from dataset")
            self.assertEqual(cat_counts[cat], 4, f"Category '{cat}' must have exactly 4 questions")

    def test_complexity_and_weights_distribution(self):
        """Must have 27 ES, 27 HS, 27 EM, 27 HM, with weights summing to 1.0."""
        comp_counts = Counter(q["complexity"] for q in self.questions)
        self.assertEqual(comp_counts["Easy Single-Chunk"], 27)
        self.assertEqual(comp_counts["Hard Single-Chunk"], 27)
        self.assertEqual(comp_counts["Easy Multi-Chunk"], 27)
        self.assertEqual(comp_counts["Hard Multi-Chunk"], 27)

        for q in self.questions:
            expected = q["expected_chunks"]
            self.assertTrue(len(expected) >= 1, f"Question {q['id']} has no expected chunks")
            weight_sum = sum(ec.get("weight", 0.0) for ec in expected)
            self.assertAlmostEqual(weight_sum, 1.0, places=2, msg=f"Weights in {q['id']} must sum to 1.0")

            if "Single-Chunk" in q["complexity"]:
                self.assertEqual(len(expected), 1, f"Single-chunk question {q['id']} must have exactly 1 expected chunk")
            else:
                self.assertGreater(len(expected), 1, f"Multi-chunk question {q['id']} must have >1 expected chunks")

    def test_taxonomy_classifier_accuracy(self):
        """Taxonomy classification must return correct oncology category for clinical inputs."""
        test_cases = [
            ("What is the recommended weekly Cisplatin dosage in cervical cancer?", "Medications"),
            ("What are common presenting symptoms of ovarian carcinoma?", "Symptoms"),
            ("What surgical debulking margins define optimal cytoreduction in ovarian cancer?", "Surgical Findings"),
            ("What are the key risk factors and HPV genotypes associated with cervical malignancy?", "Risk Factors"),
            ("Explain the role of homologous recombination deficiency (HRD) and synthetic lethality with PARP inhibitors.", "Molecular Mechanisms")
        ]
        for query, expected_cat in test_cases:
            pred = classify_taxonomy_27(query)
            self.assertEqual(pred, expected_cat, f"Query '{query}' expected '{expected_cat}', got '{pred}'")

    def test_soft_boosting_affinity(self):
        """Soft boosting affinity must assign 1.0 for primary, 0.70 for adjacent, 0.35 for neutral."""
        # Primary match test for Medications
        chunk_med = {
            "chunk_type": "pharmacology & dosing",
            "treatment_modality": "medical oncology",
            "section_heading": "Cisplatin dosing and hydration",
            "procedures": "",
            "drugs_mentioned": "Cisplatin + Fluorouracil"
        }
        score_med = compute_taxonomy_affinity("Medications", chunk_med)
        self.assertEqual(score_med, 1.00)

        # Adjacent match test for Diagnosis
        chunk_diag_adj = {
            "chunk_type": "radiology workup",
            "treatment_modality": "",
            "section_heading": "Pelvic MRI staging",
            "procedures": "",
            "drugs_mentioned": ""
        }
        score_diag = compute_taxonomy_affinity("Diagnosis", chunk_diag_adj)
        self.assertEqual(score_diag, 0.70)

        # Neutral match test
        chunk_neutral = {
            "chunk_type": "finance and insurance",
            "treatment_modality": "",
            "section_heading": "Billing codes",
            "procedures": "",
            "drugs_mentioned": ""
        }
        score_neutral = compute_taxonomy_affinity("Medications", chunk_neutral)
        self.assertEqual(score_neutral, 0.35)

    def test_metric_calculations(self):
        """Retrieval metrics math should calculate correct Precision, Recall, and MRR."""
        retrieved = [["CHK_01", "CHK_02", "CHK_03", "CHK_04", "CHK_05"]]
        expected = [["CHK_01", "CHK_03"]]
        scores = [85.0]

        metrics = calculate_retrieval_metrics(retrieved, expected, scores)
        self.assertEqual(metrics["precision_at_3"], round(2 / 3, 4))
        self.assertEqual(metrics["precision_at_5"], 0.40)
        self.assertEqual(metrics["recall_at_5"], 1.00)
        self.assertEqual(metrics["mrr"], 1.00)
        self.assertEqual(metrics["hit_rate_at_5"], 1.00)
        self.assertEqual(metrics["avg_score"], 85.0)


if __name__ == "__main__":
    unittest.main()
