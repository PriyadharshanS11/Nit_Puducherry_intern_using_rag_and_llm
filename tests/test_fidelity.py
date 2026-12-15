import unittest
from Pipeline.rewriting.guard import check_fidelity

class TestFidelityGuard(unittest.TestCase):
    def test_fidelity_pass_on_valid_clinical_rewrite(self):
        orig = "What is the chemo for stage 2b cervical cancer?"
        rew = "Recommended chemotherapy protocol for FIGO stage IIB cervical cancer"
        res = check_fidelity(orig, rew)
        self.assertTrue(res.ok, f"Expected fidelity pass, got reasons: {res.reasons}")

    def test_fidelity_detects_dropped_cancer_type(self):
        orig = "What is the chemotherapy for ovarian cancer?"
        rew = "What is the chemotherapy protocol for general malignancies?"
        res = check_fidelity(orig, rew)
        self.assertFalse(res.ok)
        self.assertTrue(any("Dropped original cancer type" in r for r in res.reasons))

    def test_fidelity_detects_hallucinated_drug(self):
        orig = "Radiation therapy options for cervical cancer"
        rew = "Radiation therapy with paclitaxel for cervical cancer"
        res = check_fidelity(orig, rew)
        self.assertFalse(res.ok)
        self.assertTrue(any("Introduced hallucinated drug" in r for r in res.reasons))

    def test_fidelity_detects_missing_negation(self):
        orig = "Treatment for endometrial cancer without surgery"
        rew = "Surgical treatment options for endometrial cancer"
        res = check_fidelity(orig, rew)
        self.assertFalse(res.ok)
        self.assertTrue(any("Missing clinical negation" in r for r in res.reasons))

if __name__ == "__main__":
    unittest.main()
