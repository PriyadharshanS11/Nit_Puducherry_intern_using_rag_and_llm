import unittest
from Pipeline.rewriting.inference import ClinicalQueryRewriter

class TestRewriterInference(unittest.TestCase):
    def setUp(self):
        self.rewriter = ClinicalQueryRewriter()

    def test_hinglish_rewrite_and_fidelity_pass(self):
        query = "meri relative ko cervical stage 2b hai konsi chemo lagegi?"
        res = self.rewriter.rewrite(query)
        self.assertTrue(len(res.rewritten_query) > 0)
        self.assertIn("cervical", res.rewritten_query.lower())
        self.assertIn("stage", res.rewritten_query.lower())
        self.assertTrue(res.fidelity_result.ok)
        self.assertFalse(res.fallback_triggered)
        self.assertEqual(res.effective_query, res.rewritten_query)

    def test_emotional_boilerplate_cleaned(self):
        query = "I am so terrified and crying, what is the chemotherapy for ovarian cancer?"
        res = self.rewriter.rewrite(query)
        self.assertNotIn("terrified", res.rewritten_query.lower())
        self.assertNotIn("crying", res.rewritten_query.lower())
        self.assertIn("ovarian", res.rewritten_query.lower())
        self.assertTrue(res.fidelity_result.ok)

    def test_empty_or_nonsense_query_fallback(self):
        query = "hello please"
        res = self.rewriter.rewrite(query)
        # Should execute safely without error
        self.assertIsNotNone(res.effective_query)

if __name__ == "__main__":
    unittest.main()
