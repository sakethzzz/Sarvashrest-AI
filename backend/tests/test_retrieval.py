import asyncio
import math
import unittest
from unittest.mock import AsyncMock, patch

from app import param2
from app.retrieval import _cosine, load_records, search


class RetrievalTests(unittest.TestCase):
    def test_catalogue_has_unique_ids_and_source_links(self):
        records = load_records()
        self.assertGreaterEqual(len(records), 8)
        self.assertEqual(len({item["id"] for item in records}), len(records))
        self.assertTrue(all(item.get("source_url", "").startswith("https://") for item in records))

    def test_param2_configuration_requires_key_and_endpoint(self):
        with patch.dict("os.environ", {"PARAM2_API_KEY": "", "PARAM2_API_KEY_V2": "", "PARAM2_EMBEDDINGS_URL": ""}, clear=False):
            self.assertFalse(param2.configured())
        with patch.dict("os.environ", {"PARAM2_API_KEY_V2": "test-secret", "PARAM2_EMBEDDINGS_URL": "https://example.invalid/v1/embeddings"}, clear=False):
            self.assertTrue(param2.configured())

    def test_demo_search_returns_relevant_opportunity(self):
        with patch("app.retrieval.param2.configured", return_value=False):
            result = asyncio.run(search("college scholarship support", limit=5))
        self.assertEqual(result["mode"], "demo")
        self.assertTrue(any(item["id"] in {"nsp", "csss", "nsp-post-matric"} for item in result["results"]))
        self.assertEqual(result["ranking"], "lexical_overlap")

    def test_category_and_education_filters_are_applied(self):
        with patch("app.retrieval.param2.configured", return_value=False):
            result = asyncio.run(search("skill training certification", category="Skills & Training", education="Undergraduate"))
        self.assertTrue(all(item["category"] == "Skills & Training" for item in result["results"]))
        self.assertTrue(all("Undergraduate" in item["education_levels"] for item in result["results"]))

    def test_blank_query_is_rejected(self):
        with patch("app.retrieval.param2.configured", return_value=False):
            with self.assertRaises(ValueError):
                asyncio.run(search("   "))

    def test_cosine_rejects_dimension_mismatch(self):
        with self.assertRaises(ValueError):
            _cosine([1.0, 0.0], [1.0])

    def test_cosine_handles_orthogonal_vectors(self):
        self.assertAlmostEqual(_cosine([1.0, 0.0], [0.0, 1.0]), 0.0)

    def test_cross_language_query_is_sent_unchanged_to_embedding_model(self):
        query = "பெண்கள் பொறியியல் படிப்புக்கான உதவித்தொகை"
        vectors = [[1.0] + [0.0] * 1023]
        document_vectors = [[1.0] + [0.0] * 1023 for _ in load_records()]
        with patch("app.retrieval.param2.configured", return_value=True), \
             patch("app.retrieval.param2.embed", new=AsyncMock(side_effect=[vectors, document_vectors])) as embed_mock:
            result = asyncio.run(search(query, limit=3))
        self.assertEqual(embed_mock.await_args_list[0].args[0], [query])
        self.assertEqual(result["mode"], "param2")
        self.assertEqual(result["ranking"], "cosine_similarity")


if __name__ == "__main__":
    unittest.main()
