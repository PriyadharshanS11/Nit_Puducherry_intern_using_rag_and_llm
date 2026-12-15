"""
Unit Tests for the 200-Question Benchmark Dataset and 5-Way Evaluation Engine
"""

import unittest
from collections import Counter
import pandas as pd

from scripts.retrieval.benchmark_data_200 import get_all_benchmark_200_questions
from scripts.retrieval.benchmark_engine_200 import (
    compute_taxonomy_affinity,
    calculate_retrieval_metrics,
    score_chunk_pair_clinical,
    evaluate_retrieved_list_score
)


class TestBenchmark200Suite(unittest.TestCase):

    def setUp(self):
        self.questions = get_all_benchmark_200_questions()

    def test_total_question_count_and_blended_split(self):
        """Must have exactly 200 questions: 180 core + 20 blended boundary pairs."""
        self.assertEqual(len(self.questions), 200)
        blended = [q for q in self.questions if q.get("is_blended")]
        core = [q for q in self.questions if not q.get("is_blended")]
        self.assertEqual(len(blended), 20, "Must have exactly 20 blended boundary questions")
        self.assertEqual(len(core), 180, "Must have exactly 180 core category questions")

    def test_all_weights_sum_to_one(self):
        """For every question, sum of weights must equal 1.0."""
        for q in self.questions:
            w_sum = sum(ec.get("weight", 0.0) for ec in q["expected_chunks"])
            self.assertAlmostEqual(w_sum, 1.0, places=2, msg=f"Question {q['id']} weights do not sum to 1.0")

    def test_blended_questions_have_dual_evidence(self):
        """Every blended question must specify secondary category and have >=2 chunks."""
        blended = [q for q in self.questions if q.get("is_blended")]
        for b in blended:
            self.assertIn("secondary_category", b, f"{b['id']} missing secondary_category")
            self.assertTrue(len(b["secondary_category"]) > 0)
            self.assertGreaterEqual(len(b["expected_chunks"]), 2, f"{b['id']} must have >= 2 expected chunks")
            self.assertNotEqual(b["category"], b["secondary_category"])

    def test_soft_boosting_affinity_blended(self):
        """Combined affinity on blended questions accounts for both categories."""
        chunk_symptom = {
            "chunk_type": "patient education",
            "section_heading": "Postmenopausal bleeding symptom recognition"
        }
        chunk_diagnosis = {
            "chunk_type": "diagnostic workup",
            "section_heading": "Endometrial biopsy diagnostic criteria"
        }

        # Symptom chunk should match Symptoms
        aff_s = compute_taxonomy_affinity("Symptoms", chunk_symptom)
        self.assertEqual(aff_s, 1.00)

        # Diagnosis chunk should match Diagnosis
        aff_d = compute_taxonomy_affinity("Diagnosis", chunk_diagnosis)
        self.assertEqual(aff_d, 1.00)

        # Max combined affinity for blended question
        combined_s = max(compute_taxonomy_affinity("Symptoms", chunk_symptom), compute_taxonomy_affinity("Diagnosis", chunk_symptom))
        combined_d = max(compute_taxonomy_affinity("Symptoms", chunk_diagnosis), compute_taxonomy_affinity("Diagnosis", chunk_diagnosis))
        self.assertEqual(combined_s, 1.00)
        self.assertEqual(combined_d, 1.00)


if __name__ == "__main__":
    unittest.main()
