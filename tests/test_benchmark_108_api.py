"""
Integration Tests for 108-Question Benchmark REST Endpoints in server.py:
- GET /api/benchmark/108
- GET /api/benchmark/108/export
"""

import unittest
from fastapi.testclient import TestClient
from server import app


class TestBenchmark108API(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_get_benchmark_108_endpoint(self):
        resp = self.client.get("/api/benchmark/108")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn("summary", data)
        self.assertIn("table_8_ablation", data)
        self.assertIn("category_summary", data)
        self.assertIn("complexity_summary", data)
        self.assertIn("records", data)
        self.assertEqual(data["total_questions"], 108)
        self.assertEqual(len(data["records"]), 108)

    def test_get_benchmark_108_export_endpoint(self):
        resp = self.client.get("/api/benchmark/108/export")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("text/csv", resp.headers.get("content-type", ""))
        self.assertIn("Question ID", resp.text)
        self.assertIn("Q001", resp.text)
        self.assertIn("Q108", resp.text)


if __name__ == "__main__":
    unittest.main()
