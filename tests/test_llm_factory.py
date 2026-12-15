import unittest
from Pipeline.llm import LLMFactory, MissingAPIKeyError, GeminiProvider

class TestLLMFactory(unittest.TestCase):
    def test_factory_returns_gemini_provider(self):
        provider = LLMFactory.get_provider("gemini", override_api_key="TEST_KEY")
        self.assertIsInstance(provider, GeminiProvider)
        self.assertEqual(provider.api_key, "TEST_KEY")

    def test_missing_api_key_raises_error(self):
        provider = LLMFactory.get_provider("gemini", override_api_key="")
        with self.assertRaises(MissingAPIKeyError):
            provider.generate_response("What is cervical cancer?", [])

if __name__ == "__main__":
    unittest.main()
