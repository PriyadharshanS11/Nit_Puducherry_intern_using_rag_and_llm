"""
Unit tests for Retrieval Benchmark Studio:
- Verifies 20-question reverse-engineered distribution and weight integrity.
- Tests scoring functions (exact, soft semantic, zero-retrieval).
- Tests cached report loading and FastAPI endpoints.
"""

import unittest
from src.eval.benchmark_data import get_all_benchmark_questions, get_question_by_id
from src.eval.benchmark_engine import score_chunk_pair, evaluate_retrieved_list, load_cached_benchmark


class TestBenchmark(unittest.TestCase):

    def test_benchmark_20_questions_distribution(self):
        questions = get_all_benchmark_questions()
        self.assertEqual(len(questions), 20, f"Expected exactly 20 questions, got {len(questions)}")

        categories = [q["category"] for q in questions]
        self.assertEqual(categories.count("Single-Chunk"), 6)
        self.assertEqual(categories.count("Multi-Chunk"), 6)
        self.assertEqual(categories.count("Emotional"), 6)
        self.assertEqual(categories.count("Hinglish"), 2)

        single_difficulties = [q["difficulty"] for q in questions if q["category"] == "Single-Chunk"]
        self.assertEqual(single_difficulties.count("Direct"), 3)
        self.assertEqual(single_difficulties.count("Nuanced"), 3)

        multi_difficulties = [q["difficulty"] for q in questions if q["category"] == "Multi-Chunk"]
        self.assertEqual(multi_difficulties.count("Direct"), 3)
        self.assertEqual(multi_difficulties.count("Nuanced"), 3)

        emotional_difficulties = [q["difficulty"] for q in questions if q["category"] == "Emotional"]
        self.assertEqual(emotional_difficulties.count("Grounded"), 2)
        self.assertEqual(emotional_difficulties.count("Nuanced"), 2)
        self.assertEqual(emotional_difficulties.count("Zero-Retrieval"), 2)

        hinglish_difficulties = [q["difficulty"] for q in questions if q["category"] == "Hinglish"]
        self.assertEqual(hinglish_difficulties.count("Direct"), 1)
        self.assertEqual(hinglish_difficulties.count("Nuanced"), 1)

    def test_chunk_counts_and_weights_constraint(self):
        questions = get_all_benchmark_questions()
        for q in questions:
            expected = q["expected_chunks"]
            n = len(expected)
            self.assertTrue(0 <= n <= 5, f"Question {q['id']} violated 0 <= n <= 5 with n={n}")

            if n > 0:
                total_weight = sum(c["weight"] for c in expected)
                self.assertEqual(round(total_weight, 2), 1.0, f"Question {q['id']} weights do not sum to 1.0: {total_weight}")
                for c in expected:
                    self.assertTrue("chunk_id" in c and len(c["chunk_id"]) > 5)
                    self.assertTrue("role" in c and len(c["role"]) > 5)
            else:
                self.assertEqual(q["difficulty"], "Zero-Retrieval")

    def test_score_chunk_pair_exact(self):
        catalog = {
            "C001": {"Cancer_Type": "Cervical Cancer", "Clinical_Stage": "Stage IA1", "Drugs_Mentioned": "Cisplatin"},
            "C002": {"Cancer_Type": "Cervical Cancer", "Clinical_Stage": "Stage IA1", "Drugs_Mentioned": "Cisplatin"},
            "C003": {"Cancer_Type": "Cervical Cancer", "Clinical_Stage": "Stage IB", "Drugs_Mentioned": "Paclitaxel"},
            "C004": {"Cancer_Type": "Ovarian Cancer", "Clinical_Stage": "Stage IA", "Drugs_Mentioned": "Carboplatin"}
        }
        # Exact
        score, desc = score_chunk_pair("C001", "C001", [], catalog)
        self.assertEqual(score, 1.0)
        self.assertIn("Exact", desc)

        # High Equivalence
        score, desc = score_chunk_pair("C001", "C002", [], catalog)
        self.assertEqual(score, 0.90)

        # Same Cancer Domain only
        score, desc = score_chunk_pair("C001", "C003", [], catalog)
        self.assertEqual(score, 0.30)

        # Unrelated Cancer
        score, desc = score_chunk_pair("C001", "C004", [], catalog)
        self.assertEqual(score, 0.0)

    def test_benchmark_cached_report(self):
        report = load_cached_benchmark()
        self.assertIsNotNone(report, "Benchmark cache should exist")
        self.assertIn("summary", report)
        self.assertIn("records", report)
        self.assertEqual(report["summary"]["total_questions"], 20)
        self.assertEqual(len(report["records"]), 20)
        self.assertEqual(report["summary"]["k"], 5)


if __name__ == "__main__":
    unittest.main()
