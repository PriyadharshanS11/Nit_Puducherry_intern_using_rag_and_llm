import unittest
from scripts.retrieval.metrics import hit_at_k, recall_at_k, mrr, ndcg_at_k, compute_drift_rate, bootstrap_ci
from Pipeline.rewriting.guard import FidelityResult

class TestEvalMetrics(unittest.TestCase):
    def test_hit_and_recall_at_k(self):
        retrieved = ["doc1", "doc2", "doc3", "doc4"]
        gold = ["doc3", "doc5"]

        self.assertEqual(hit_at_k(retrieved, gold, k=1), 0.0)
        self.assertEqual(hit_at_k(retrieved, gold, k=3), 1.0)
        self.assertEqual(recall_at_k(retrieved, gold, k=2), 0.0)
        self.assertEqual(recall_at_k(retrieved, gold, k=3), 0.5)

    def test_mrr(self):
        retrieved = ["docA", "docB", "docC"]
        gold = ["docB"]
        self.assertAlmostEqual(mrr(retrieved, gold), 0.5)

        # when gold not retrieved
        self.assertEqual(mrr(retrieved, ["docZ"]), 0.0)

    def test_ndcg_at_k(self):
        retrieved = ["doc1", "doc2", "doc3"]
        gold = ["doc1"]
        # rank 1 is ideal rank
        self.assertAlmostEqual(ndcg_at_k(retrieved, gold, k=3), 1.0)

        # rank 2
        gold2 = ["doc2"]
        val = ndcg_at_k(retrieved, gold2, k=3)
        self.assertTrue(0.0 < val < 1.0)

    def test_drift_rate(self):
        results = [
            FidelityResult(ok=True),
            FidelityResult(ok=False, reasons=["drift"]),
            FidelityResult(ok=True),
            FidelityResult(ok=False, reasons=["drift"])
        ]
        self.assertAlmostEqual(compute_drift_rate(results), 0.5)

    def test_bootstrap_ci(self):
        vals = [1.0, 1.0, 0.0, 1.0, 1.0]
        mean, low, high = bootstrap_ci(vals, n_bootstraps=200)
        self.assertAlmostEqual(mean, 0.8)
        self.assertTrue(low <= mean <= high)

if __name__ == "__main__":
    unittest.main()
