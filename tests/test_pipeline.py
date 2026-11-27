import os
import sys
import unittest
import torch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.preprocessing.tokenizer import CharacterTokenizer
from src.models.cnn_bilstm import CNNBiLSTM
from src.pipeline.predictor import MaliciousURLPredictor

class TestMaliciousURLPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tok_path = "models/tokenizer.json"
        cls.model_path = "models/cnn_bilstm_best.pt"
        cls.tokenizer = CharacterTokenizer.load(cls.tok_path)
        cls.predictor = MaliciousURLPredictor(
            model_path=cls.model_path,
            tokenizer_path=cls.tok_path
        )

    def test_tokenizer_encoding(self):
        url = "https://example.com/test?q=123"
        encoded = self.tokenizer.encode(url)
        self.assertEqual(len(encoded), 200)
        self.assertNotEqual(encoded[0], 0)
        # Pad tokens at end
        self.assertEqual(encoded[-1], 0)

    def test_model_forward_shape(self):
        model = CNNBiLSTM(vocab_size=self.tokenizer.vocab_size)
        x = torch.randint(0, self.tokenizer.vocab_size, (2, 200))
        out = model(x)
        self.assertEqual(out.shape, torch.Size([2]))

    def test_legitimate_prediction(self):
        legit_url = "https://en.wikipedia.org/wiki/Computer_science"
        result = self.predictor.predict_one(legit_url)
        self.assertTrue(result["valid"])
        self.assertEqual(result["prediction"], "Legitimate")
        self.assertLess(result["probability_malicious"], 0.50)

    def test_malicious_prediction(self):
        mal_url = "http://104.168.198.194/arm7"
        result = self.predictor.predict_one(mal_url)
        self.assertTrue(result["valid"])
        self.assertEqual(result["prediction"], "Malicious")
        self.assertGreaterEqual(result["probability_malicious"], 0.50)

    def test_empty_input_handling(self):
        result = self.predictor.predict_one("")
        self.assertFalse(result["valid"])
        self.assertIn("error", result)

    def test_batch_prediction(self):
        urls = [
            "https://github.com",
            "http://192.168.1.100/malware.exe"
        ]
        results = self.predictor.predict_batch(urls)
        self.assertEqual(len(results), 2)
        self.assertTrue(results[0]["valid"])
        self.assertTrue(results[1]["valid"])

if __name__ == "__main__":
    unittest.main()
