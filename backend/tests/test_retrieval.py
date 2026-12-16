import asyncio
import unittest
from unittest.mock import patch

from app.retrieval import load_records, search


class RetrievalSmokeTests(unittest.TestCase):
    def test_catalogue_has_source_links(self):
        records = load_records()
        self.assertGreaterEqual(len(records), 8)
        self.assertTrue(all(item.get("source_url", "").startswith("https://") for item in records))

    def test_demo_search_returns_relevant_opportunity(self):
        with patch("app.retrieval.param2.configured", return_value=False):
            result = asyncio.run(search("college scholarship support", limit=5))
        self.assertEqual(result["mode"], "demo")
        self.assertTrue(any(item["id"] in {"nsp", "csss", "nsp-post-matric"} for item in result["results"]))

    def test_category_filter_is_applied(self):
        with patch("app.retrieval.param2.configured", return_value=False):
            result = asyncio.run(search("skill training certification", category="Skills & Training"))
        self.assertTrue(all(item["category"] == "Skills & Training" for item in result["results"]))


if __name__ == "__main__":
    unittest.main()
