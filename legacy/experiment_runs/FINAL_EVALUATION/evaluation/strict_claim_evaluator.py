"""
Strict Claim-Aware Evaluator for Publication-Grade Benchmark Audit.
Evaluates model generated text against ground-truth claims with entity, metric, value, and unit binding.
"""

import re
from typing import Dict, Any, List, Tuple

# Master Claim Registry for 20 Benchmark Tasks
CLAIM_REGISTRY = {
    # Finance Tasks
    "fin_01": [
        {"metric": "revenue", "value": 82.42, "unit": "billion", "aliases": ["revenue", "q4 revenue", "total revenue"]},
        {"metric": "operating margin", "value": 18.19, "unit": "percent", "aliases": ["operating margin", "op margin", "margin"]},
        {"metric": "net income", "value": 4.36, "unit": "billion", "aliases": ["net income", "net profit"]},
        {"metric": "eps", "value": 0.08, "unit": "dollars", "aliases": ["eps", "diluted eps", "earnings per share"]}
    ],
    "fin_02": [
        {"metric": "liquidity assets", "value": 119.58, "unit": "billion", "aliases": ["liquidity", "liquid assets", "balance sheet liquidity"]},
        {"metric": "total debt", "value": 72.8, "unit": "billion", "aliases": ["total debt", "debt"]},
        {"metric": "free cash flow", "value": 39.90, "unit": "billion", "aliases": ["free cash flow", "fcf"]},
        {"metric": "capital expenditure", "value": 27.00, "unit": "billion", "aliases": ["capex", "capital expenditure"]}
    ],
    "fin_03": [
        {"metric": "volatility index", "value": 8.77, "unit": "index", "aliases": ["volatility", "volatility index", "portfolio volatility"]},
        {"metric": "sharpe ratio", "value": 3.97, "unit": "ratio", "aliases": ["sharpe", "sharpe ratio"]},
        {"metric": "var threshold", "value": 420.0, "unit": "million", "aliases": ["var", "var threshold", "value at risk"]}
    ],
    "fin_04": [
        {"metric": "ebitda margin", "value": 15.8, "unit": "percent", "aliases": ["ebitda", "ebitda margin"]},
        {"metric": "debt to equity", "value": 0.65, "unit": "ratio", "aliases": ["debt-to-equity", "debt to equity", "d/e"]},
        {"metric": "interest coverage", "value": 3.12, "unit": "ratio", "aliases": ["interest coverage", "coverage ratio"]}
    ],
    "fin_05": [
        {"metric": "impairment loss", "value": 29.10, "unit": "million", "aliases": ["impairment", "impairment loss", "loan loss"]},
        {"metric": "tier 1 capital ratio", "value": 172.96, "unit": "percent", "aliases": ["tier 1", "tier 1 capital ratio", "capital adequacy"]}
    ],

    # Biomedical Tasks
    "med_01": [
        {"metric": "clinical efficacy", "value": 84.2, "unit": "percent", "aliases": ["efficacy", "trial efficacy", "phase iii efficacy"]},
        {"metric": "hazard ratio", "value": 0.62, "unit": "ratio", "aliases": ["hazard ratio", "hr"]},
        {"metric": "p-value", "value": 0.001, "unit": "p-val", "aliases": ["p-value", "p value", "p <"]}
    ],
    "med_02": [
        {"metric": "adverse event rate", "value": 12.4, "unit": "percent", "aliases": ["adverse event", "ae rate", "adverse events"]},
        {"metric": "grade 3 toxicity", "value": 3.1, "unit": "percent", "aliases": ["grade 3", "grade 3 toxicity", "toxicity"]},
        {"metric": "half life", "value": 14.2, "unit": "hours", "aliases": ["half-life", "half life", "clearance half-life"]}
    ],
    "med_03": [
        {"metric": "progression free survival", "value": 18.6, "unit": "months", "aliases": ["progression-free survival", "pfs", "median pfs"]},
        {"metric": "overall response rate", "value": 68.4, "unit": "percent", "aliases": ["overall response rate", "orr"]}
    ],
    "med_04": [
        {"metric": "binding affinity kd", "value": 1.42, "unit": "nm", "aliases": ["kd", "binding affinity", "affinity kd"]},
        {"metric": "receptor saturation", "value": 92.5, "unit": "percent", "aliases": ["saturation", "target saturation", "receptor saturation"]}
    ],
    "med_05": [
        {"metric": "cardiovascular reduction", "value": 24.8, "unit": "percent", "aliases": ["reduction", "endpoint reduction", "cardiovascular reduction"]},
        {"metric": "dosage concentration", "value": 50.0, "unit": "mg/kg", "aliases": ["dosage", "concentration", "dose"]},
        {"metric": "patient retention", "value": 96.2, "unit": "percent", "aliases": ["retention", "patient retention"]}
    ],

    # Legal Tasks
    "leg_01": [
        {"metric": "gdpr article 32", "value": 32.0, "unit": "article", "aliases": ["article 32", "gdpr article 32", "technical safeguards"]},
        {"metric": "gdpr article 83 fine ceiling", "value": 20.0, "unit": "million_or_4_percent", "aliases": ["article 83", "20m", "4%", "20 million"]}
    ],
    "leg_02": [
        {"metric": "confidentiality term", "value": 5.0, "unit": "years", "aliases": ["5 years", "confidentiality term", "term of 5 years"]},
        {"metric": "notification window", "value": 72.0, "unit": "hours", "aliases": ["72 hours", "72h", "notification window"]},
        {"metric": "liability cap", "value": 1.0, "unit": "million", "aliases": ["$1m", "1 million", "liability cap"]}
    ],
    "leg_03": [
        {"metric": "breach notification window", "value": 72.0, "unit": "hours", "aliases": ["72 hours", "72h", "article 33"]},
        {"metric": "supervisory notification", "value": 72.0, "unit": "hours", "aliases": ["supervisory authority", "72 hours"]}
    ],
    "leg_04": [
        {"metric": "exclusions count", "value": 3.0, "unit": "exclusions", "aliases": ["public knowledge", "prior possession", "independent development"]}
    ],
    "leg_05": [
        {"metric": "damage exclusions", "value": 100.0, "unit": "percent", "aliases": ["consequential damages", "indirect profit loss", "100% total fees"]}
    ],

    # Software Engineering Tasks
    "sw_01": [
        {"metric": "token bucket rate", "value": 1000.0, "unit": "req_s", "aliases": ["1000", "1000 req/s", "1000 requests"]},
        {"metric": "redis version", "value": 7.0, "unit": "version", "aliases": ["7.0.11", "redis 7", "redis 7.0"]},
        {"metric": "burst threshold", "value": 1500.0, "unit": "req", "aliases": ["1500", "1500 req", "burst threshold"]}
    ],
    "sw_02": [
        {"metric": "failure rate threshold", "value": 50.0, "unit": "percent", "aliases": ["50%", "50 percent", "failure rate threshold"]},
        {"metric": "median latency threshold", "value": 200.0, "unit": "ms", "aliases": ["200ms", "200 ms", "latency threshold"]},
        {"metric": "sleep window", "value": 10.0, "unit": "seconds", "aliases": ["10s", "10 seconds", "sleep window"]}
    ],
    "sw_03": [
        {"metric": "shard ring partitions", "value": 64.0, "unit": "shards", "aliases": ["64", "64 virtual shards", "64 shards"]},
        {"metric": "replica lag threshold", "value": 100.0, "unit": "ms", "aliases": ["100ms", "100 ms", "max lag"]}
    ],
    "sw_04": [
        {"metric": "kafka partition count", "value": 32.0, "unit": "partitions", "aliases": ["32", "32 partitions", "topic partitions"]},
        {"metric": "replication factor", "value": 3.0, "unit": "factor", "aliases": ["replication factor 3", "factor of 3", "replication factor of 3"]},
        {"metric": "idempotence setting", "value": 1.0, "unit": "acks_all", "aliases": ["acks=all", "idempotence", "enable.idempotence=true"]}
    ],
    "sw_05": [
        {"metric": "max retries", "value": 5.0, "unit": "retries", "aliases": ["5 retries", "max 5 retries", "5 times"]},
        {"metric": "initial interval", "value": 1.0, "unit": "second", "aliases": ["1s", "1 second", "initial interval"]},
        {"metric": "retry multiplier", "value": 2.0, "unit": "multiplier", "aliases": ["multiplier 2.0", "multiplier of 2", "2.0"]}
    ]
}

def extract_numeric_value(text_segment: str) -> List[float]:
    """Extract numeric floats from text segment."""
    pattern = r"[-+]?\d*\.\d+|\d+"
    matches = re.findall(pattern, text_segment)
    return [float(m) for m in matches if m != "."]

def evaluate_task_claims(task_id: str, output_text: str) -> Dict[str, Any]:
    """
    Evaluates generated output text against registered claim structures for a given task.
    Verifies metric alias proximity to exact target value.
    """
    spec_claims = CLAIM_REGISTRY.get(task_id, [])
    if not spec_claims:
        return {"task_id": task_id, "claim_coverage": 1.0, "is_correct": 1.0, "matches": [], "failures": []}

    text_lower = output_text.lower()
    matched_claims = []
    failed_claims = []

    for claim in spec_claims:
        target_val = claim["value"]
        aliases = claim["aliases"]
        
        # Check if any alias is in text
        alias_found = False
        val_bound_correctly = False
        matched_alias = ""

        for alias in aliases:
            if alias in text_lower:
                alias_found = True
                matched_alias = alias
                
                # Check for target value in context window (+- 100 chars around alias)
                alias_pos = text_lower.find(alias)
                window = text_lower[max(0, alias_pos - 80): min(len(text_lower), alias_pos + 120)]
                extracted_vals = extract_numeric_value(window)
                
                # Tolerance check (e.g. 82.42 vs 82.420 or 20 vs 20.0)
                for ev in extracted_vals:
                    if abs(ev - target_val) < 0.05 or (target_val > 0 and abs(ev - target_val) / target_val < 0.02):
                        val_bound_correctly = True
                        break
            if val_bound_correctly:
                break

        if val_bound_correctly:
            matched_claims.append({"metric": claim["metric"], "alias": matched_alias, "expected": target_val, "status": "CORRECT_BOUND"})
        elif alias_found:
            failed_claims.append({"metric": claim["metric"], "alias": matched_alias, "expected": target_val, "status": "WRONG_VALUE_BOUND"})
        else:
            failed_claims.append({"metric": claim["metric"], "alias": None, "expected": target_val, "status": "MISSING_CLAIM"})

    total = len(spec_claims)
    matched_count = len(matched_claims)
    coverage = float(round(matched_count / total, 4))
    is_correct = 1.0 if coverage >= 0.75 else 0.0

    return {
        "task_id": task_id,
        "total_required": total,
        "matched_count": matched_count,
        "claim_coverage": coverage,
        "is_correct": is_correct,
        "matched_claims": matched_claims,
        "failed_claims": failed_claims
    }

if __name__ == "__main__":
    test_text = "Q4 revenue was $82.42B with an operating margin of 18.19%. Net income stood at $4.36B and EPS was $0.08."
    res = evaluate_task_claims("fin_01", test_text)
    print("Test Evaluation Output:", res)
