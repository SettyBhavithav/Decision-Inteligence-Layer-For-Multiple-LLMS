import unittest
from evaluation.statistical_analysis import StatisticalRigorEngine

class TestStatisticalRigorEngine(unittest.TestCase):
    def test_summary_stats(self):
        sample = [85.0, 88.0, 90.0, 92.0, 95.0, 87.0, 91.0, 89.0]
        stats_res = StatisticalRigorEngine.calculate_summary_stats(sample)
        
        self.assertIn("mean", stats_res)
        self.assertIn("std_dev", stats_res)
        self.assertIn("ci_lower", stats_res)
        self.assertIn("ci_upper", stats_res)
        self.assertGreater(stats_res["mean"], 85.0)
        self.assertLess(stats_res["ci_lower"], stats_res["mean"])
        self.assertGreater(stats_res["ci_upper"], stats_res["mean"])
        print(f"\n[PASSED] Summary Stats Verified: Mean={stats_res['mean']}, Std={stats_res['std_dev']}, 95% CI=[{stats_res['ci_lower']}, {stats_res['ci_upper']}]")

    def test_paired_ttest(self):
        # Config 4 (DILS) vs Baseline Control
        dils_scores = [95.0, 92.0, 94.0, 96.0, 98.0, 93.0, 95.0, 97.0]
        baseline_scores = [72.0, 70.0, 75.0, 68.0, 74.0, 71.0, 73.0, 69.0]
        
        ttest_res = StatisticalRigorEngine.run_paired_ttest(dils_scores, baseline_scores)
        
        self.assertTrue(ttest_res["is_significant_p005"])
        self.assertLess(ttest_res["p_value"], 0.05)
        self.assertGreater(ttest_res["cohens_d"], 1.0)
        print(f"[PASSED] Paired t-test Verified: t={ttest_res['t_statistic']}, p={ttest_res['p_value']}, Cohen's d={ttest_res['cohens_d']} (Statistically Significant)")

if __name__ == "__main__":
    unittest.main()
