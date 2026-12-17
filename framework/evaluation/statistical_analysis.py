import math
import logging
from typing import List, Dict, Any, Tuple
from scipy import stats

logger = logging.getLogger("trust_framework")

class StatisticalRigorEngine:
    """
    Pillar 4 Statistical Analysis Engine:
    Computes rigorous statistical metrics for experimental evaluations:
    - Mean (μ) and Standard Deviation (σ)
    - 95% Confidence Intervals (CI_95)
    - Paired t-tests and p-value significance testing
    - Cohen's d effect sizes
    """
    
    @staticmethod
    def calculate_summary_stats(values: List[float]) -> Dict[str, float]:
        """Calculates Mean, Standard Deviation, and 95% Confidence Interval."""
        if not values:
            return {"mean": 0.0, "std_dev": 0.0, "ci_lower": 0.0, "ci_upper": 0.0, "sample_size": 0}
            
        n = len(values)
        mean = sum(values) / n
        
        if n < 2:
            return {"mean": round(mean, 4), "std_dev": 0.0, "ci_lower": round(mean, 4), "ci_upper": round(mean, 4), "sample_size": n}
            
        variance = sum((x - mean) ** 2 for x in values) / (n - 1)
        std_dev = math.sqrt(variance)
        
        # Standard Error of the Mean (SEM)
        sem = std_dev / math.sqrt(n)
        
        # 95% CI critical t-value (df = n - 1)
        t_crit = stats.t.ppf(0.975, df=n - 1)
        margin_error = t_crit * sem
        
        return {
            "mean": round(mean, 4),
            "std": round(std_dev, 4),
            "std_dev": round(std_dev, 4),
            "sem": round(sem, 4),
            "ci_lower": round(mean - margin_error, 4),
            "ci_upper": round(mean + margin_error, 4),
            "ci_95_low": round(mean - margin_error, 4),
            "ci_95_high": round(mean + margin_error, 4),
            "sample_size": n
        }

    @staticmethod
    def run_paired_ttest(sample_a: List[float], sample_b: List[float]) -> Dict[str, Any]:
        """Runs a paired t-test between two matching sample sets and computes Cohen's d."""
        if len(sample_a) != len(sample_b) or len(sample_a) < 2:
            return {
                "t_statistic": 0.0,
                "p_value": 1.0,
                "is_significant_p005": False,
                "cohens_d": 0.0,
                "note": "Insufficient or mismatched sample sizes for paired t-test."
            }
            
        t_stat, p_val = stats.ttest_rel(sample_a, sample_b)
        
        # Calculate Cohen's d effect size for paired samples
        diffs = [a - b for a, b in zip(sample_a, sample_b)]
        mean_diff = sum(diffs) / len(diffs)
        std_diff = math.sqrt(sum((d - mean_diff) ** 2 for d in diffs) / (len(diffs) - 1)) if len(diffs) > 1 else 1.0
        cohens_d = mean_diff / std_diff if std_diff != 0 else 0.0
        
        return {
            "t_statistic": round(float(t_stat), 4),
            "p_value": round(float(p_val), 6),
            "is_significant_p005": bool(p_val < 0.05),
            "significant": bool(p_val < 0.05),
            "cohens_d": round(float(cohens_d), 4),
            "mean_difference": round(float(mean_diff), 4)
        }

    @staticmethod
    def cohens_d(sample_a: List[float], sample_b: List[float]) -> float:
        res = StatisticalRigorEngine.run_paired_ttest(sample_a, sample_b)
        return res.get("cohens_d", 0.0)

    # Backward compatibility aliases
    describe = calculate_summary_stats
    paired_ttest = run_paired_ttest

# Alias for backward compatibility
StatisticalAnalysis = StatisticalRigorEngine
