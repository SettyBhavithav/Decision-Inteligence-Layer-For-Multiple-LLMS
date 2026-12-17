import unittest
import os
import sys

sys.path.insert(0, os.path.abspath("."))

import agents.base_agent as ba
from baselines.unsupervised_control import UnsupervisedControlOrchestrator
from baselines.official_autogen_baseline import VanillaAutoGenOrchestrator
from baselines.vanilla_metagpt import VanillaMetaGPTOrchestrator

class TestBaselinesSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ba.CURRENT_EXECUTION_MODE = "real"

    def test_01_unsupervised_control(self):
        orch = UnsupervisedControlOrchestrator()
        res = orch.run({"id": "task_ctrl_1", "query": "Test query for lower bound control."})
        self.assertEqual(res["status"], "ACCEPTED_UNSUPERVISED")
        self.assertFalse(res["supervision_active"])
        print("\n[PASSED] Unsupervised Control Baseline Executed Cleanly.")

    def test_02_vanilla_autogen(self):
        orch = VanillaAutoGenOrchestrator(max_turns=3)
        res = orch.run({"id": "task_autogen_1", "query": "Test query for AutoGen groupchat."})
        self.assertTrue("final_output" in res or "response" in res or "paradigm" in res)
        print("[PASSED] Vanilla AutoGen Baseline Executed Cleanly.")

    def test_03_vanilla_metagpt(self):
        orch = VanillaMetaGPTOrchestrator()
        res = orch.run({"id": "task_metagpt_1", "query": "Test query for MetaGPT static SOP."})
        self.assertEqual(res["paradigm"], "Vanilla MetaGPT Static SOP")
        self.assertTrue(res["sop_completed"])
        print("[PASSED] Vanilla MetaGPT Baseline Executed Cleanly.")

if __name__ == "__main__":
    unittest.main()
