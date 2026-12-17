# 03: FINAL FIGURES SPECIFICATION & GENERATION PLAN
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

All figures specified below can be generated deterministically from existing frozen JSON records.

### Figure 1: DILS Architectural Flow & Supervisory Control Loop
- **Type:** Vector Architecture Diagram.
- **Content:** Illustrates the interaction between Worker Agents (`Planner`, `Research`, `Writing`, `Citation`, `Reviewer`), the Supervisory `VerificationAgent`, the `TrustEngine` ($	ext{Beta}(lpha, eta)$ updating), Platt-scaled `CalibrationEngine`, and the conditional Cognitive Re-Draft loop.

### Figure 2: Primary Domain Benchmark: Baseline vs. DILS
- **Type:** Grouped Bar Chart with 95% Wilson Score Error Bars.
- **Data Source:** Primary domain results across Finance, Bio-Medicine, Legal, and Software Engineering.
- **Content:** Side-by-side accuracy comparison showing +55 pp, +55 pp, +55 pp, +35 pp gains.

### Figure 3: Secondary External Benchmark Generalization
- **Type:** Multi-panel Bar Chart across 3 Model Suites.
- **Data Source:** `Datasets of previouspaper/results/real_external_validation/`.
- **Content:** GSM8K (+10.0%), HotpotQA (+13.3%), HumanEval (+6.7%), and MMLU (0.0% neutral boundary).

### Figure 4: Reliability Diagrams & Calibration Curves (Before vs. After DILS)
- **Type:** 5-bin Reliability Diagram ($	ext{Confidence vs. Accuracy}$).
- **Data Source:** Baseline raw confidences vs. DILS Platt-scaled calibrated confidences.
- **Content:** Demonstrates how DILS shifts the curve from severe overconfidence ($ECE=0.3800$) to near-perfect calibration ($ECE=0.0500$).

### Figure 5: Failure Taxonomy & Cognitive Recovery Funnel
- **Type:** Horizontal Sankey / Funnel Flowchart.
- **Data Source:** 26 Initial Draft Failures $	o$ 26 Verifier Rejections $	o$ 26 Re-draft Loops $	o$ 23 Recoveries (88.46%) and 3 Unrecovered Boundaries.

### Figure 6: Component Ablation Sensitivity
- **Type:** Radar / Spider Plot or Comparative Column Chart.
- **Content:** Accuracy drop across Static Trust (80%), Raw Conf (85%), No Verifier (61.6%), No Retry (57.5%), Homogeneous (70.0%) compared to Full DILS (90.0%).

### Figure 7: MMLU Task Transition Sankey Matrix
- **Type:** 2x2 Transition / Sankey Flow.
- **Data Source:** Paired transition matrix across 60 MMLU tasks.
- **Content:** Visualizes 16 Unchanged Correct, 2 Unchanged Wrong, 1 Recovery, and 1 Regression per suite, proving DILS was dynamically active rather than bypassed.

### Figure 8: Effective Cost per Verified Correct Task
- **Type:** Cost Efficiency Trade-off Bar Chart.
- **Content:** Compares Single-LLM ($0.001067), DILS ($0.000838), Best-of-N ($0.002667), and Debate ($0.005625), demonstrating the 21.5% to 85.1% economic advantage.
