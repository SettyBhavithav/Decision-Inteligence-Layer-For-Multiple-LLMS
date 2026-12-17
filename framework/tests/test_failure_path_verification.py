import unittest
import os
import json
from unittest.mock import patch

import agents.base_agent as ba
from agents.base_agent import CachingCompletions, CachedCompletionResponse

class TestFailurePathVerification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ba.CURRENT_EXECUTION_MODE = "real"

    def test_01_key_failover_to_secondary(self):
        """Force primary key to fail and verify switch to secondary key."""
        original_primary = ba.PRIMARY_NIM_KEY
        original_secondary = ba.SECONDARY_NIM_KEY

        # Set primary to invalid key, secondary to valid key
        ba.MODEL_KEYS["meta/llama-3.1-8b-instruct"] = "invalid_nvapi_primary_key_test_12345"
        ba.SECONDARY_NIM_KEY = original_primary  # Use valid key as secondary

        try:
            messages = [
                {"role": "system", "content": "You are a test agent."},
                {"role": "user", "content": "Return key status: ok"}
            ]

            comp = ba.client.chat.completions.create(
                model="meta/llama-3.1-8b-instruct",
                messages=messages,
                temperature=0.1
            )

            self.assertTrue(comp.is_genuine_model_response)
            self.assertFalse(comp.fallback_served)
            self.assertEqual(comp.key_alias, "secondary")
            self.assertGreater(comp.attempt_count, 2)
            print(f"\n[PASSED] Key Failover Verified: Primary failed -> Switched to Key '{comp.key_alias}' (Attempts: {comp.attempt_count})")

        finally:
            ba.MODEL_KEYS["meta/llama-3.1-8b-instruct"] = original_primary
            ba.SECONDARY_NIM_KEY = original_secondary

    def test_02_total_exhaustion_no_mock_fallback(self):
        """Force both primary and secondary keys to fail and verify total exhaustion payload (no mock data)."""
        original_primary = ba.PRIMARY_NIM_KEY
        original_secondary = ba.SECONDARY_NIM_KEY

        # Set both keys to invalid values
        ba.MODEL_KEYS["meta/llama-3.1-8b-instruct"] = "invalid_nvapi_primary_999"
        ba.SECONDARY_NIM_KEY = "invalid_nvapi_secondary_999"

        try:
            messages = [
                {"role": "system", "content": "You are a test agent."},
                {"role": "user", "content": "Return failure test"}
            ]

            comp = ba.client.chat.completions.create(
                model="meta/llama-3.1-8b-instruct",
                messages=messages,
                temperature=0.1
            )

            # Parse returned content
            payload = json.loads(comp.choices[0].message.content)

            self.assertTrue(comp.is_genuine_model_response)
            self.assertFalse(comp.fallback_served)
            self.assertEqual(comp.key_alias, "failed")
            self.assertFalse(payload.get("is_valid", True))
            self.assertTrue(payload.get("is_failed_api_call", False))
            self.assertIn("API Exhaustion", payload.get("reason", ""))
            print(f"\n[PASSED] Total Exhaustion Verified: is_valid=False, is_failed_api_call=True, fallback_served=False (No Mock Data)")

        finally:
            ba.MODEL_KEYS["meta/llama-3.1-8b-instruct"] = original_primary
            ba.SECONDARY_NIM_KEY = original_secondary

if __name__ == "__main__":
    unittest.main()
