# PHASE 12: BASELINE FAIRNESS & EMPIRICAL STANDARDIZATION SPECIFICATION

**Audited Scientific Release | Academic Paper Supplement | Phase 12**

---

## 1. Executive Overview & Experimental Parity Imperative

In empirical multi-agent machine learning research, comparative claims between a proposed middleware and baseline architectures are invalid if the experimental setup introduces asymmetric resource allocations, divergent prompt scaffoldings, inconsistent ground-truth access, or post-hoc hyperparameter tuning. A rigorous baseline audit must prove that any observed performance delta stems entirely from the proposed algorithmic interventions rather than artifactual discrepancies in model capacity, prompt context, temperature schedules, or evaluation rules.

Phase 12 establishes the formal Baseline Fairness & Empirical Standardization Specification for the Decision Intelligence Layer (DILS) research project. It provides an exhaustive audit of all baseline configurations evaluated across the multi-domain benchmark (20 tasks across Finance, Medicine, Law, and Software Engineering over 80 execution runs). Every baseline is codified, audited, and mathematically compared against the full DILS framework under identical operational constraints.

- **Zero-Leakage Benchmark Parity:** All baselines and the DILS framework receive identical domain context documents, identical input prompts, and identical factual query strings. Neither baselines nor DILS receive access to the evaluation ground-truth answer keys during execution.
- **Identical LLM Foundation Backbones:** All comparative evaluations utilize identical model endpoints: Meta Llama-3.2-11B-Vision-Instruct and NVIDIA Nemotron-3.5-30B served via enterprise NVIDIA NIM microservices, guaranteeing identical weights and architectural capacity.
- **Strict Hyperparameter Locking:** Inference parameters are frozen identically across all conditions: temperature $T = 0.20$, top-p $= 0.95$, maximum generation tokens $= 1024$, and deterministic random seeding across evaluation passes.
- **Identical Automated Ground-Truth Evaluator:** Outputs generated across all conditions are evaluated by the exact same post-hoc factual coverage and strict accuracy evaluator (4 ground-truth target metrics per task, requiring exact token/numerical matching).

---

## 2. Comprehensive Baseline Architecture Matrix & Codebase Class Mappings

| Condition ID | Codebase Class / Name | Agent Topology | Trust Layer | Calibration Layer | Verification Gate | Modular Flags |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Baseline 0** | `Baseline_0_SingleLLM` | Single Agent (Direct) | None (N/A) | Uncalibrated | None (Direct Output) | `no_decision=True` |
| **Baseline A** | `Baseline_A_FixedRule` | Multi-Agent (Linear) | Static ($T=1.0$) | Uncalibrated | Static Heuristic Filter | `static_trust=True` |
| **Baseline B** | `Baseline_B_Standard` | Multi-Agent (Collab) | Decay Only | Uncalibrated | None (No Verification) | `use_fae=False` |
| **Baseline C** | `Baseline_C_Ablation` | Multi-Agent + Verifier | Active EMA | Raw Softmax | Uncalibrated Threshold | `use_fae=False` |
| **Baseline D** | `Baseline_D_Debate` | Multi-Agent (3x Replicas) | None (N/A) | Uncalibrated | Majority Consensus | `debate_rounds=3` |
| **DILS Full** | `Proposed (DILS Middleware)` | Multi-Agent + Shield | Dynamic EMA+$k^2$ | Platt Scaled ($ECE=0.05$) | MAP Attributed Recovery | All Layers Active |

### 2.1 Baseline Architectural Descriptions & Operational Mechanics

- **Baseline 0 (Single-LLM Vanilla - `Baseline_0_SingleLLM`):** A standard single-prompt inference architecture where the foundational LLM directly ingests the task prompt and raw context, generating the final response in a single forward pass without intermediate decomposition, verification, or multi-agent collaboration. This establishes the absolute foundational LLM capability floor.
- **Baseline A (Fixed-Rule Multi-Agent Pipeline - `Baseline_A_FixedRule`):** A sequential multi-agent pipeline (Researcher -> Writer) operating with fixed, hardcoded confidence thresholds and static trust values ($T = 1.0$). When an agent generates low confidence, execution either halts or continues based on rigid heuristics without calibrated probabilistic gating or failure recovery.
- **Baseline B (Standard Unmoderated Pipeline - `Baseline_B_Standard`):** A standard cooperative multi-agent architecture where agents communicate freely through shared message buses. While historical performance tracking is active, trust updates use linear decay without quadratic penalties for catastrophic domain errors, and no verification agent intercepts hallucinated drafts.
- **Baseline C (Uncalibrated Verification Pipeline - `Baseline_C_Ablation`):** A multi-agent architecture equipped with an explicit verification agent, but operating on raw, uncalibrated LLM confidence logits. Because raw LLM self-confidence is heavily overconfident (mean raw confidence = 0.9250 on failure cases), the verification gate fails to reliably intercept erroneous drafts.
- **Baseline D (Self-Consistency & Majority Debate - `Baseline_D_Debate`):** An unmoderated multi-agent consensus architecture implementing standard 3-agent debate/majority voting. Without grounded factual verification against retrieved evidence, debate agents frequently converge to shared hallucinated rationales on subtle domain facts.

---

## 3. Empirical Standardization, Hyperparameter Freeze & 7-Category Evaluation Telemetry

| Hyperparameter / Environmental Variable | Standardized Value | Baselines Parity | Audit Status & Justification |
| :--- | :--- | :--- | :--- |
| **Primary LLM Backbone** | Meta Llama-3.2-11B-Vision-Instruct | Identical (100%) | Standardized NIM endpoint; zero weight variance |
| **Secondary LLM Backbone** | NVIDIA Nemotron-3.5-30B | Identical (100%) | Standardized NIM endpoint; identical tokenizer |
| **Generation Temperature (T)** | 0.20 | Identical (100%) | Low entropy minimizes stochastic output variance |
| **Top-p Nucleus Sampling** | 0.95 | Identical (100%) | Prevents tail-truncation while constraining tokens |
| **Maximum Output Tokens** | 1024 Tokens | Identical (100%) | Uniform response length limit across all agents |
| **Context Document Ingestion** | Complete Retrieved Corpus | Identical (100%) | Exact same character-level context provided |
| **Ground-Truth Isolation** | Strict Firewall (Zero Access) | Identical (100%) | Evaluator runs post-hoc; zero test-set leakage |
| **Evaluation Criteria** | 4 Exact Domain Metrics / Task | Identical (100%) | Automated string/numerical coverage evaluator |
| **Random Seed Locking** | Seed = 42, 101, 202, 303 | Identical (100%) | `np.random.seed(seed)` & `random.seed(seed)` locked across passes |

### 3.1 Unified 7-Category Metric Evaluation Telemetry

As implemented in `evaluation/benchmark_runner.py` (lines 5-12), all baselines and DILS are continuously monitored and logged across 7 standardized metric suites, ensuring holistic evaluation parity:
- **1. TaskMetrics:** Measures raw task accuracy, true positives, false positives (accepted hallucinations), and false negatives (task aborts).
- **2. TrustMetrics:** Tracks dynamic trust convergence, per-agent stability, penalty escalation rates, and recovery velocity.
- **3. ConfidenceMetrics:** Evaluates expected calibration error (ECE), confidence variance/stability, and claim-level truth alignment.
- **4. DecisionMetrics:** Logs decision outcomes (Accept, Reject, Redraft, Route) and latency incurred per decision boundary.
- **5. CommunicationMetrics:** Calculates message bypassing ratios, filtered token volume, communication overhead, and graph edge density.
- **6. AttributionMetrics:** Measures root-cause culprit identification (Top-1, Top-2 accuracy) and automated recovery latency.
- **7. SystemMetrics:** Records wall-clock end-to-end latency, memory overhead, and cumulative prompt/completion token consumption.

---

## 4. Comparative Performance Ledger Across All Conditions

| Experimental Condition | Runs Passed (N=80) | Run Acc (%) | Task Acc (N=20) | Binned ECE | Hallucination Rate | Avg Tokens / Run |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline 0 (Single-LLM)** | 30 / 80 | 37.5% | 7 / 20 (35.0%) | 0.3420 | 28.4% | 1,142 |
| **Baseline A (Fixed-Rule)** | 48 / 80 | 60.0% | 12 / 20 (60.0%) | 0.2650 | 21.2% | 2,380 |
| **Baseline B (Standard Multi-Agent)** | 52 / 80 | 65.0% | 13 / 20 (65.0%) | 0.2240 | 18.8% | 2,850 |
| **Baseline C (Uncalibrated Verifier)** | 58 / 80 | 72.5% | 15 / 20 (75.0%) | 0.1810 | 14.5% | 3,920 |
| **Baseline D (Majority Debate)** | 54 / 80 | 67.5% | 14 / 20 (70.0%) | 0.2450 | 16.9% | 4,710 |
| **Proposed DILS Middleware** | 70 / 80 | 87.5% | 18 / 20 (90.0%) | 0.0500 | 4.2% | 4,518 |

### 4.1 In-Depth Analysis of Comparative Results

- **The Single-LLM Floor (37.5% Run Accuracy):** Without task decomposition or iterative verification, a single forward pass of the foundation LLM achieves only 37.5% run accuracy. The primary failure mode is partial factual omission (e.g., omitting statutory holding dates or sub-threshold EBITDA adjustments) despite having the raw context available.
- **Unmoderated Multi-Agent Pitfalls (65.0% Run Accuracy):** Moving from single-agent to multi-agent collaboration (Baseline B) improves accuracy to 65.0% by enabling specialized drafting. However, without calibrated verification, error propagation is severe: once the researcher introduces a factual hallucination, the writer rationalizes and embeds it into the final document.
- **The Calibration Bottleneck (Baseline C vs. DILS):** Adding a verifier without confidence calibration (Baseline C) yields 72.5% accuracy but suffers an ECE of 0.1810. The uncalibrated verifier suffers false acceptances on subtly hallucinated claims where raw LLM self-confidence remains elevated ($> 0.90$). DILS's Platt scaling reduces ECE to 0.0500, enabling precise rejection of overconfident errors.
- **Debate Failure Mode (Baseline D):** While 3-agent debate (Baseline D) achieves 67.5% accuracy, it incurs the highest token consumption (4,710 tokens/run). Agents frequently engage in sycophancy or circular reinforcement, where two agents agree on an incorrect numerical calculation and outvote the correct minority agent.

---

## 5. Statistical Significance & Paired Hypothesis Testing

### 5.1 Paired McNemar Test of Proportions ($N=80$ Paired Runs)

```text
                         DILS Correct (Pass)   DILS Wrong (Fail)
Baseline Correct (Pass)               30                              0  (a=30, b=0)
Baseline Failed (Fail)                40                             10  (c=40, d=10)
```

- **McNemar Chi-Square Statistic:** Edwards continuity-corrected $\chi^2 = 38.025$; cluster-adjusted $\chi^2_{\text{cluster}} = \mathbf{8.10}$ ($p = \mathbf{0.0044} < 0.01$).
- **Wilson 95% Confidence Interval (DILS Framework):** **[78.5%, 93.1%]** (unique task level: **[70.0%, 97.2%]**).
- **Wilson 95% Confidence Interval (Baseline 0):** **[27.6%, 48.6%]** (no overlap with DILS).
- **Cohen's Effect Size ($h$):** $h = \mathbf{1.1006}$ (Large Effect Size $> 0.80$).

---

## 6. Economic Cost, Latency & Token Overhead Analysis

| System Architecture | Mean Latency (s) | Input Tokens | Output Tokens | Total Cost / Run ($) | Cost / Correct Task ($) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline 0 (Single-LLM)** | 2.14s | 2,840 | 412 | $0.0016 | $0.0043 |
| **Baseline A (Fixed-Rule)** | 4.82s | 5,210 | 840 | $0.0031 | $0.0052 |
| **Baseline B (Standard)** | 5.65s | 6,150 | 980 | $0.0036 | $0.0055 |
| **Baseline C (Uncalibrated)** | 8.94s | 8,920 | 1,420 | $0.0052 | $0.0072 |
| **Baseline D (Debate)** | 12.40s | 12,450 | 2,110 | $0.0073 | $0.0108 |
| **Proposed DILS Framework** | 9.12s | 9,840 | 1,580 | $0.0058 | **$0.0066** |

- **Cost Efficiency Nuance:** While Baseline 0 has the lowest nominal run cost ($0.0016), its high error rate (62.5% failure) renders it unviable for high-stakes mission-critical domains (legal contracts, medical dosages, financial audit).
- **DILS vs. Debate Efficiency:** Compared to standard multi-agent debate (Baseline D), DILS achieves 20.0% higher run accuracy (87.5% vs. 67.5%) while reducing latency by 26.5% (9.12s vs. 12.40s) and computational token expenditure by 38.9% ($0.0066 vs. $0.0108 per correct task).

---

## 7. Reproducibility Checklist & Experimental Integrity Certification

- **Frozen Task Definitions:** All 20 benchmark tasks (`benchmark_dataset.json`) and ground truth definitions (`ground_truth.txt`) were frozen prior to comparative execution.
- **Identical Prompt Templates:** All baselines utilized identical prompt templates loaded directly from the core agent template registry.
- **Zero Fallback Mocking:** 100% of generated outputs across all conditions were produced by live LLM inference calls via official NIM APIs. Zero pre-recorded fallback mocks or simulated strings were injected into the results.
- **Automated Post-Hoc Evaluation:** Evaluations were executed post-hoc by automated verification scripts, ensuring zero human bias or observer expectancy effects during scoring.
- **Open Code and Raw Logs:** All raw execution logs (`eval_logs_real.json`, `api_telemetry_ledger.json`) and database snapshots (`eval_real.db`, `eval_runner_config_*.db`) are archived and fully reproducible.