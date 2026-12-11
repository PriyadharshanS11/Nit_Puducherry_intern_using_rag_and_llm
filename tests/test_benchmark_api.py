"""
Test FastAPI endpoints for Benchmark Studio:
- GET /api/benchmark
- GET /api/benchmark/export
"""

import unittest
from fastapi.testclient import TestClient
from server import app


class TestBenchmarkAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_get_benchmark_endpoint(self):
        resp = self.client.get("/api/benchmark")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn("summary", data)
        self.assertIn("records", data)
        self.assertEqual(data["summary"]["total_questions"], 20)
        self.assertEqual(len(data["records"]), 20)

    def test_get_benchmark_export_endpoint(self):
        resp = self.client.get("/api/benchmark/export")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("text/csv", resp.headers.get("content-type", ""))
        self.assertIn("Question ID", resp.text)
        self.assertIn("Q01", resp.text)
        self.assertIn("Q20", resp.text)


if __name__ == "__main__":
    unittest.main()
