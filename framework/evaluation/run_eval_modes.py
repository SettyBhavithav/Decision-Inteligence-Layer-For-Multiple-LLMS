import os
import sys
import json
import time
import logging
import math
from typing import Dict, Any, List

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from workflows.graph import FrameworkOrchestrator
import agents.base_agent

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("evaluation_suite")

class MultiModeEvaluator:
    """
    Final Research-Grade Evaluator supporting Simulation, Hybrid, Real LLM,
    and Robustness modes with statistical auditing.
    """
    def __init__(self, dataset_path: str = "evaluation/benchmark_dataset.json"):
        self.dataset_path = dataset_path
        with open(dataset_path, "r", encoding="utf-8") as f:
            self.tasks = json.load(f)

    def run_evaluation(self, mode: str = "simulation", config_options: dict = None) -> Dict[str, Any]:
        """
        Runs the benchmark dataset under the specified execution mode.
        """
        logger.info(f"Starting MultiModeEvaluator run in mode: '{mode.upper()}'")
        
        # Configure robustness fault injection if requested
        if mode == "robustness" and config_options and "fault" in config_options:
            agents.base_agent.ROBUSTNESS_FAULT_TYPE = config_options["fault"]
        else:
            agents.base_agent.ROBUSTNESS_FAULT_TYPE = None

        # Setup configuration
        static_trust = config_options.get("static_trust", False) if config_options else False
        calibration = config_options.get("calibration", True) if config_options else True
        use_fae = config_options.get("use_fae", True) if config_options else True

        use_sim = (mode == "simulation")
        db_path = f"experiments/eval_{mode}.db"
        orchestrator = FrameworkOrchestrator(use_simulation=use_sim, db_path=db_path)
        orchestrator.execution_mode = mode
        orchestrator.static_trust = static_trust
        orchestrator.use_calibration = calibration
        orchestrator.use_fae = use_fae
        
        # Clear database to isolate this evaluation run
        orchestrator.db_conn.clear_database()
        
        success_count = 0
        total_prompt_tokens = 0
        total_completion_tokens = 0
        total_latency = 0.0
        run_records = []
        
        for task in self.tasks:
            query = task["query"]
            complexity = task.get("complexity", "medium")
            task_id = task["id"]
            
            logger.info(f"Executing task {task_id} ({task['category']}) in {mode} mode...")
            
            start_time = time.time()
            res = orchestrator.run_task(query, complexity=complexity, bypass_comm=True)
            elapsed = time.time() - start_time
            
            result = res.get("result", {})
            metrics = res.get("metrics", {})
            
            run_succeeded = (result.get("status") == "success")
            trajectory = res.get("trajectory", [])
            has_accepted_hallucination = False
            
            # Check for hallucination
            for step in trajectory:
                if step.get("decision") == "ACCEPT" and not step.get("simulated_success", True):
                    run_succeeded = False
                    has_accepted_hallucination = True
                    break
                    
            if run_succeeded:
                success_count += 1
                
            prompt_tokens = metrics.get("token_usage", {}).get("prompt", 0)
            completion_tokens = metrics.get("token_usage", {}).get("completion", 0)
            total_prompt_tokens += prompt_tokens
            total_completion_tokens += completion_tokens
            total_latency += elapsed
            
            # Cost estimation ($0.15/1M prompt, $0.60/1M completion)
            cost = (prompt_tokens * 0.00000015) + (completion_tokens * 0.00000060)
            
            run_records.append({
                "task_id": task_id,
                "category": task["category"],
                "success": run_succeeded,
                "has_accepted_hallucination": has_accepted_hallucination,
                "latency_seconds": elapsed,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "token_usage": metrics.get("token_usage", {}),
                "estimated_cost": cost,
                "trust_scores": orchestrator.trust_engine.get_all_trust_scores(),
                "decisions": [step.get("decision") for step in trajectory]
            })

        avg_ece = orchestrator.logger_layer.calculate_ece()
        success_rate = success_count / len(self.tasks)
        
        # Aggregate totals
        avg_tokens = (total_prompt_tokens + total_completion_tokens) / len(self.tasks)
        avg_cost = ((total_prompt_tokens * 0.00000015) + (total_completion_tokens * 0.00000060)) / len(self.tasks)
        
        summary = {
            "execution_mode": mode,
            "success_rate": success_rate,
            "average_ece": avg_ece,
            "average_latency": total_latency / len(self.tasks),
            "average_tokens": avg_tokens,
            "average_cost": avg_cost,
            "runs": run_records
        }
        
        log_path = f"experiments/eval_logs_{mode}.json"
        os.makedirs("experiments", exist_ok=True)
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
            
        logger.info(f"Evaluation complete for {mode} mode. Logs saved to {log_path}")
        return summary

def run_statistical_analysis(sim: dict, hybrid: dict, real: dict) -> str:
    """Runs paired t-tests, ANOVA, and confidence intervals via scipy.stats."""
    import numpy as np
    import scipy.stats as stats
    
    sim_success = [1 if r["success"] else 0 for r in sim["runs"]]
    hybrid_success = [1 if r["success"] else 0 for r in hybrid["runs"]]
    real_success = [1 if r["success"] else 0 for r in real["runs"]]
    
    # Paired t-test
    t_stat_sh, p_val_sh = stats.ttest_rel(sim_success, hybrid_success)
    t_stat_hr, p_val_hr = stats.ttest_rel(hybrid_success, real_success)
    
    # ANOVA
    f_stat, p_val_anova = stats.f_oneway(sim_success, hybrid_success, real_success)
    
    # 95% Confidence Intervals
    def mean_confidence_interval(data, confidence=0.95):
        a = 1.0 * np.array(data)
        n = len(a)
        m, se = np.mean(a), stats.sem(a)
        h = se * stats.t.ppf((1 + confidence) / 2., n-1)
        return m, m-h, m+h
        
    m_s, ci_l_s, ci_h_s = mean_confidence_interval(sim_success)
    m_h, ci_l_h, ci_h_h = mean_confidence_interval(hybrid_success)
    m_r, ci_l_r, ci_h_r = mean_confidence_interval(real_success)
    
    # Effect sizes (Cohen's d)
    def cohens_d(x, y):
        nx = len(x)
        ny = len(y)
        dof = nx + ny - 2
        return (np.mean(x) - np.mean(y)) / np.sqrt(((nx-1)*np.std(x, ddof=1)**2 + (ny-1)*np.std(y, ddof=1)**2) / dof)
        
    d_sh = cohens_d(hybrid_success, sim_success)
    d_hr = cohens_d(real_success, hybrid_success)
    
    report = (
        "## Statistical Auditing Report\n\n"
        "### 1. 95% Confidence Intervals (CI) for Success Rates\n"
        f"* **Simulation Mode:** {m_s:.1%} (95% CI: [{ci_l_s:.1%}, {ci_h_s:.1%}])\n"
        f"* **Hybrid Mode:** {m_h:.1%} (95% CI: [{ci_l_h:.1%}, {ci_h_h:.1%}])\n"
        f"* **Real LLM Mode:** {m_r:.1%} (95% CI: [{ci_l_r:.1%}, {ci_h_r:.1%}])\n\n"
        "### 2. Paired t-tests (Two-Tailed)\n"
        f"* **Simulation vs. Hybrid:** t-statistic = {t_stat_sh:.3f}, p-value = {p_val_sh:.4f}\n"
        f"* **Hybrid vs. Real LLM:** t-statistic = {t_stat_hr:.3f}, p-value = {p_val_hr:.4f}\n\n"
        "### 3. One-way ANOVA\n"
        f"* **F-statistic:** {f_stat:.3f}, p-value = {p_val_anova:.4f}\n\n"
        "### 4. Effect Size (Cohen's d)\n"
        f"* **Simulation vs. Hybrid:** d = {d_sh:.3f}\n"
        f"* **Hybrid vs. Real LLM:** d = {d_hr:.3f}\n"
    )
    return report

def generate_comparison_reports(sim: dict, hybrid: dict, real: dict, stats_report: str):
    """Generates comparison markdown files."""
    # SIMULATION_VS_HYBRID
    sim_vs_hybrid = (
        "# Comparative Evaluation: Simulation vs Hybrid Mode\n\n"
        "| Metric | Simulation Mode | Hybrid Mode | Delta (Relative) |\n"
        "| :--- | :---: | :---: | :---: |\n"
        f"| **Success Rate** | {sim['success_rate']:.1%} | {hybrid['success_rate']:.1%} | {hybrid['success_rate'] - sim['success_rate']:+.1%} |\n"
        f"| **Average ECE** | {sim['average_ece']:.3f} | {hybrid['average_ece']:.3f} | {hybrid['average_ece'] - sim['average_ece']:+.3f} |\n"
        f"| **Average Latency** | {sim['average_latency']:.3f}s | {hybrid['average_latency']:.3f}s | {(hybrid['average_latency'] - sim['average_latency'])/max(0.01, sim['average_latency']):+.1%} |\n"
        f"| **Average Tokens** | {sim['average_tokens']:.1f} | {hybrid['average_tokens']:.1f} | {(hybrid['average_tokens'] - sim['average_tokens'])/max(1, sim['average_tokens']):+.1%} |\n"
        f"| **Estimated API Cost** | ${sim['average_cost']:.5f} | ${hybrid['average_cost']:.5f} | {(hybrid['average_cost'] - sim['average_cost'])/max(0.00001, sim['average_cost']):+.1%} |\n\n"
        + stats_report
    )
    
    with open("experiments/SIMULATION_VS_HYBRID.md", "w", encoding="utf-8") as f:
        f.write(sim_vs_hybrid)
    # Also write to root for Section 11 deliverables
    with open("SIMULATION_VS_HYBRID.md", "w", encoding="utf-8") as f:
        f.write(sim_vs_hybrid)

    # HYBRID_VS_REAL
    hybrid_vs_real = (
        "# Comparative Evaluation: Hybrid vs Real LLM Mode\n\n"
        "| Metric | Hybrid Mode | Real LLM Mode | Delta (Relative) |\n"
        "| :--- | :---: | :---: | :---: |\n"
        f"| **Success Rate** | {hybrid['success_rate']:.1%} | {real['success_rate']:.1%} | {real['success_rate'] - hybrid['success_rate']:+.1%} |\n"
        f"| **Average ECE** | {hybrid['average_ece']:.3f} | {real['average_ece']:.3f} | {real['average_ece'] - hybrid['average_ece']:+.3f} |\n"
        f"| **Average Latency** | {hybrid['average_latency']:.3f}s | {real['average_latency']:.3f}s | {(real['average_latency'] - hybrid['average_latency'])/max(0.01, hybrid['average_latency']):+.1%} |\n"
        f"| **Average Tokens** | {hybrid['average_tokens']:.1f} | {real['average_tokens']:.1f} | {(real['average_tokens'] - hybrid['average_tokens'])/max(1, hybrid['average_tokens']):+.1%} |\n"
        f"| **Estimated API Cost** | ${hybrid['average_cost']:.5f} | ${real['average_cost']:.5f} | {(real['average_cost'] - hybrid['average_cost'])/max(0.00001, hybrid['average_cost']):+.1%} |\n\n"
        + stats_report
    )
    
    with open("experiments/HYBRID_VS_REAL.md", "w", encoding="utf-8") as f:
        f.write(hybrid_vs_real)
    with open("HYBRID_VS_REAL.md", "w", encoding="utf-8") as f:
        f.write(hybrid_vs_real)

def generate_robustness_template(robustness: dict):
    """Generates the ROBUSTNESS_REPORT_TEMPLATE.md deliverable."""
    template = (
        "# Robustness Evaluation Report Template\n"
        "## Phase V — Hybrid & Real LLM Evaluation Framework\n\n"
        "This template is used to log structural performance metrics under active fault injections.\n\n"
        "### 1. Active Fault Profile\n"
        "* **API Timeout:** simulated delay or network exception.\n"
        "* **Rate Limiting:** HTTP 429 response simulation.\n"
        "* **Malformed Response:** incomplete or corrupted JSON strings.\n\n"
        "### 2. Measured Robustness Metrics\n"
        f"* **Success Rate under Faults:** {robustness['success_rate']:.1%}\n"
        f"* **ECE under Faults:** {robustness['average_ece']:.3f}\n"
        f"* **Average Latency under Faults:** {robustness['average_latency']:.3f}s\n"
        f"* **Estimated Token Cost under Faults:** {robustness['average_tokens']:.1f}\n"
    )
    with open("ROBUSTNESS_REPORT_TEMPLATE.md", "w", encoding="utf-8") as f:
        f.write(template)

if __name__ == "__main__":
    evaluator = MultiModeEvaluator()
    sim_summary = evaluator.run_evaluation(mode="simulation")
    hybrid_summary = evaluator.run_evaluation(mode="hybrid")
    real_summary = evaluator.run_evaluation(mode="real")
    robustness_summary = evaluator.run_evaluation(mode="robustness", config_options={"fault": "timeout"})
    
    stats_rep = run_statistical_analysis(sim_summary, hybrid_summary, real_summary)
    generate_comparison_reports(sim_summary, hybrid_summary, real_summary, stats_rep)
    generate_robustness_template(robustness_summary)
    
    print("All comparison reports and statistical audits complete!")
