import unittest
import os
import json

import agents.base_agent as ba
from agents.base_agent import (
    client, 
    CachedCompletionResponse
)

class TestInfrastructureHardening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Enforce real execution mode for hardening tests
        ba.CURRENT_EXECUTION_MODE = "real"

    def test_01_genuine_model_response_flags(self):
        """Test that a live request returns is_genuine_model_response=True and fallback_served=False."""
        messages = [
            {"role": "system", "content": "You are a scientific test agent."},
            {"role": "user", "content": "Output a JSON with key test: true."}
        ]
        
        # Execute chat completion via hardened client
        response = client.chat.completions.create(
            model="meta/llama-3.1-8b-instruct",
            messages=messages,
            temperature=0.1
        )
        
        self.assertIsInstance(response, CachedCompletionResponse)
        self.assertTrue(hasattr(response, "is_genuine_model_response"))
        self.assertTrue(response.is_genuine_model_response)
        self.assertFalse(response.fallback_served)
        self.assertIn(response.key_alias, ["primary", "secondary", "failed"])
        self.assertGreaterEqual(response.attempt_count, 1)

    def test_02_cache_v2_logging(self):
        """Test that clean cache v2 persists genuine response metadata."""
        cache_path = "experiments/llm_cache_v2.json"
        self.assertTrue(os.path.exists(cache_path))
        
        with open(cache_path, "r", encoding="utf-8") as f:
            cache_data = json.load(f)
            
        self.assertGreater(len(cache_data), 0)
        sample_key = list(cache_data.keys())[-1]
        sample_entry = cache_data[sample_key]
        
        self.assertIn("is_genuine_model_response", sample_entry)
        self.assertIn("fallback_served", sample_entry)
        self.assertIn("key_alias", sample_entry)
        self.assertIn("attempt_count", sample_entry)
        self.assertTrue(sample_entry["is_genuine_model_response"])
        self.assertFalse(sample_entry["fallback_served"])

    def test_03_telemetry_ledger_entry(self):
        """Test that api_telemetry_ledger.json records provider and key details."""
        telemetry_path = "experiments/api_telemetry_ledger.json"
        self.assertTrue(os.path.exists(telemetry_path))
        
        with open(telemetry_path, "r", encoding="utf-8") as f:
            ledger = json.load(f)
            
        self.assertGreater(len(ledger), 0)
        latest = ledger[-1]
        self.assertIn("timestamp", latest)
        self.assertIn("model", latest)
        self.assertIn("provider", latest)
        self.assertIn("key_alias", latest)
        self.assertIn("attempt_count", latest)

if __name__ == "__main__":
    unittest.main()
