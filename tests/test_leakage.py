import unittest
from scripts.rewrite.generate_synthetic import partition_documents

class TestSplitLeakage(unittest.TestCase):
    def test_zero_document_overlap_between_splits(self):
        docs = [f"guideline_doc_{i:02d}.pdf" for i in range(40)]
        doc_splits = partition_documents(docs, train_ratio=0.70, dev_ratio=0.15, seed=42)

        train_docs = set(d for d, s in doc_splits.items() if s == "train")
        dev_docs = set(d for d, s in doc_splits.items() if s == "dev")
        test_docs = set(d for d, s in doc_splits.items() if s == "test")

        # Check disjoint sets
        self.assertEqual(len(train_docs.intersection(dev_docs)), 0, "Train and Dev documents overlap!")
        self.assertEqual(len(train_docs.intersection(test_docs)), 0, "Train and Test documents overlap!")
        self.assertEqual(len(dev_docs.intersection(test_docs)), 0, "Dev and Test documents overlap!")

        # Check total count coverage
        self.assertEqual(len(train_docs) + len(dev_docs) + len(test_docs), 40)

if __name__ == "__main__":
    unittest.main()
