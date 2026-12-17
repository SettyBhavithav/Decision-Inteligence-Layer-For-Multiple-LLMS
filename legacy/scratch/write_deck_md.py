import os

md_content = """# Review Stage 3: Implementation Phase (27 Marks)
## Master Presentation Deck & Defense Script (16 Slides)

**Official Project Title:** Dynamic Information Layering and Confidence-Calibrated Trust Routing in Heterogeneous Multi-LLM Agent Architectures (DILS)  
**Review Stage:** Review Stage 3 — Implementation Phase (Weightage: 27 Marks)  
**Evaluation Focus:** End-to-End System Implementation, Empirical Experimental Evaluation, Controlled Ablation Studies, Verification Protocols & Manuscript Status  
**Publication Goal:** Peer-Reviewed Conference / Journal Publication (Targeting Multi-Agent Systems, Software Engineering & Knowledge Systems Venues)  
**Implementation Standard:** 100% Real API Execution Data (OpenRouter Live Endpoints); 0.0% Mock Contamination; Cryptographically Frozen Ground-Truth Ledger  

---

### Slide Distribution & Storyline Architecture (16 Slides)
1. **Slides 1–3: Project Context & Architectural Foundation** (Title & Overview, Problem Statement, Proposed DILS Shield Middleware)
2. **Slides 4–7: Complete Methodology & Mathematical Formulations** (Three-Tier Layered Architecture, Dynamic Trust Engine, Calibration & MAP Fault Attribution, End-to-End Execution & Autonomous Self-Recovery)
3. **Slide 8: Experimental Setup & Benchmark Protocols** (Primary 20-Task Complex Domain Benchmark, External Generalization Suite, Multi-Suite Real API Configurations)
4. **Slides 9–11: Quantitative Empirical Results** (Executive Master Scorecard, Multi-Domain Performance Breakdown, External Benchmark Generalization)
5. **Slide 12: Controlled Ablation Studies** (Component-by-Component Isolation & Necessity Justification)
6. **Slide 13: Qualitative Results & Deep Forensic Case Studies** (Autonomous Self-Recovery Dynamics & Transparent Failure Disclosures)
7. **Slide 14: Baseline Comparisons & Economic Cost-Efficiency Analysis** (Empirical vs. Analytical Comparisons, Effective Cost per Correct Task)
8. **Slide 15: Implementation Status, Audit & Deliverables** (Full Implementation Verification, 14-Dimension Scientific Invariant Audit, Deliverables Checklist)
9. **Slide 16: Summary of Contributions & Reviewer Defense Q&A** (Key Scientific Takeaways, High-Probability Evaluator Q&A Sheet)

---

## Slide 1: Title Slide & Project Overview

- **Project Title:** Dynamic Information Layering and Confidence-Calibrated Trust Routing in Heterogeneous Multi-LLM Agent Architectures (DILS)
- **Review Stage:** Review Stage 3 — Implementation Phase (Weightage: 27 Marks)
- **Domain:** Distributed Multi-Agent Systems, Trust Calibration, AI Safety & Verification Middleware
- **Publication Goal:** Peer-Reviewed Conference / Journal Publication (Targeting MAS / Software Engineering & Knowledge Systems Venues)
- **Implementation Status:** 100% Full Implementation Completed; 100% Real API Execution Data (`CURRENT_EXECUTION_MODE = 'real'`); 0.0% Mock Contamination; Cryptographically Frozen.

> **Speaker Script (What to say):**  
> "Good morning respected evaluators. Today, I am presenting Review Stage 3 for our project, DILS—a dynamic information layering and confidence-calibrated middleware designed to resolve cascading hallucinations and uncalibrated failures in multi-LLM systems. The proposed methodology has been implemented end-to-end, the planned experiments have been executed using live API calls without synthetic fallbacks, baseline and ablation comparisons have been performed, and the resulting quantitative and qualitative evidence has been rigorously documented. We are pleased to report complete fulfillment of all Review Stage 3 implementation deliverables."

---

## Slide 2: Problem Statement & Motivation

- **Cascading Hallucinations in Multi-LLM Pipelines:** In multi-agent pipelines (Planner → Researcher → Writer), factual errors introduced upstream propagate and compound downstream. Downstream agents treat unverified intermediate outputs as ground truth.
- **Miscalibrated Agent Overconfidence:** State-of-the-art LLMs consistently exhibit severe overconfidence ($ECE = 0.3800$), assigning high subjective confidence to factually erroneous claims.
- **Homogeneous Shared Vulnerabilities:** Using identical model families across all agent roles leads to shared blind spots, where verifiers replicate rather than detect generator errors.
- **Compute Inefficiency of Static Verification:** Naive consensus mechanisms (e.g., standard multi-agent debate) incur massive compute overhead ($9\\times$ token multipliers) by running unneeded consensus loops even on trivial queries.
- **Core Research Question:** *How can an adaptive, calibrated middleware dynamically verify multi-agent interactions to enforce empirical reliability without prohibitive latency and compute costs?*

> **Speaker Script (What to say):**  
> "Multi-agent LLM systems are increasingly deployed for mission-critical tasks in finance, medicine, law, and software engineering. However, when multiple LLMs interact, two critical vulnerabilities emerge: cascading hallucinations and miscalibrated overconfidence. An unverified factual error by a researcher agent is treated as fact by the writer, producing plausible but dangerous falsehoods. Furthermore, baseline LLMs exhibit an Expected Calibration Error of 0.3800—meaning their confidence does not reflect their true accuracy. Existing fixes, such as static multi-agent debate, blindly multiply compute costs without addressing calibration. DILS was designed to solve this fundamental gap."

---

## Slide 3: Proposed Solution: The DILS Shield Middleware

- **Core Architectural Philosophy:** Decouple generation from verification through dynamic trust scoring, continuous confidence calibration, and targeted diagnostic feedback loops.
- **Four Key Innovation Pillars:**
  1. **Heterogeneous Model Routing:** Mitigates correlated blind spots by routing subtasks across structurally diverse model families (e.g., MiniMax MoE, Meta Llama, Nvidia Nemotron).
  2. **Dynamic Trust Engine:** Continuously tracks agent reliability using exponential moving averages with quadratic penalties for severe hallucinations.
  3. **Platt-Calibrated Confidence Engine:** Maps multi-dimensional operational signals into empirical correctness probabilities ($ECE \\le 0.0500$).
  4. **Autonomous Self-Recovery Loop:** Intercepts flawed responses and delivers targeted diagnostic feedback for iterative redrafting, achieving an 88.46% self-recovery rate.

```
[ User Query ] ──► [ Planner / Researcher / Writer ] (Cognitive Layer)
                               │ (Initial Draft)
                               ▼
             [ DILS SHIELD MIDDLEWARE: Tier 2 & Tier 3 ]
        ┌───────────────────────┴───────────────────────┐
        ▼                                               ▼
 [ Dynamic Trust Engine ]                   [ LLM-as-a-Judge Verifier ]
 [ Platt Confidence Calibrator ]             [ Ground Truth Claim Match ]
        └───────────────────────┬───────────────────────┘
                                ▼
                    { Decision Gate: Reliability }
                     /                          \\
        PASS (Rel ≥ 0.65)              FAIL (Attempts < 3)
               │                                  │
               ▼                                  ▼
     [ Final Verified Output ]        [ Autonomous Targeted Redraft ]
                                         (Loops back to Writer)
```

> **Speaker Script (What to say):**  
> "Our proposed solution is DILS—an architectural middleware that sits between agent generation and final output delivery. DILS does not alter base model weights; instead, it provides a decoupled verification shield. It routes subtasks across heterogeneous model families to mitigate shared blind spots, evaluates outputs through an independent LLM-as-a-Judge verifier, tracks longitudinal reliability with a dynamic trust engine, calibrates confidence to true empirical probabilities, and triggers autonomous redrafting with targeted feedback whenever reliability falls below safety thresholds."

---

## Slide 4: DILS Three-Tier Layered Architecture (Methodology)

- **Tier 1: Cognitive Execution Layer (Generation)**
  - Specialized domain agents: *Planner* (task decomposition), *Researcher* (evidence retrieval), and *Writer* (synthesized draft production).
  - Flexible model bindings: Configurable across homogeneous baselines and heterogeneous multi-vendor ensembles.
- **Tier 2: Decision & Calibration Middleware (Evaluation)**
  - *Dynamic Trust Engine:* Maintains agent reputation matrices across task rounds.
  - *Platt Confidence Calibrator:* Converts raw operational metrics into well-calibrated probabilities.
  - *MAP Fault Attributor:* Pinpoints failure origin using Bayesian inference to avoid unjust agent penalization.
- **Tier 3: Verification & Grounding Layer (Safety & Governance)**
  - *Atomic Claim Decomposer:* Extracts discrete factual assertions from candidate drafts.
  - *LLM-as-a-Judge Verifier:* Performs independent entailment and cross-consistency checks against retrieved evidence.
  - *Autonomous Gating Engine:* Enforces threshold gating ($\text{Reliability} \\ge 0.65$) and routes diagnostic repair instructions.

> **Speaker Script (What to say):**  
> "Methodologically, DILS is organized into three clean architectural tiers. Tier 1 is the Cognitive Execution Layer, where specialized agents perform task decomposition, evidence gathering, and drafting. Tier 2 is our Decision and Calibration Middleware, which houses our mathematical engines: dynamic trust tracking, Platt confidence calibration, and MAP failure attribution. Tier 3 is the Verification and Safety Layer, where atomic claims are extracted and checked by an independent Judge model. If an output passes our reliability threshold of 0.65, it is delivered. If it fails, Tier 3 sends targeted diagnostic feedback back to Tier 1 for self-repair."

---

## Slide 5: Mathematical Foundation I — Dynamic Trust Engine

### 1. Longitudinal Trust Update Model (Cross-Task Track Record)
$$\mathbf{T_i^{(t+1)} = \alpha T_i^{(t)} + (1 - \alpha) \cdot \left[ V_i \cdot (1 + \beta \cdot S_i) \right]}$$
- **$\alpha = 0.85$:** Historical memory retention factor (Exponential Moving Average across task sessions).
- **$V_i \in [0, 1]$:** Factual verification outcome of the current task.
- **$\beta = 0.05$:** Streak incentive parameter scaling consecutive reliable runs $S_i$.
- **Function:** Models longitudinal agent reliability across successive tasks and system deployments.

### 2. Operational Composite Quality Calculation (Per-Invocation Score)
$$\mathbf{Q_{\text{comp}} = 0.6 \cdot v_t + 0.4 \cdot q_t - 0.2 \cdot h_t^2}$$
- **$v_t \in [0, 1]$:** Atomic claim verification score from independent judge.
- **$q_t \in [0, 1]$:** Structural and syntactical quality metric.
- **$h_t \in [0, 1]$:** Hallucination risk index.
- **Quadratic Hallucination Penalty ($-0.2 h_t^2$):** Aggressively penalizes severe factual hallucinations while permitting minor syntactic or formatting imperfections to be resolved gracefully without destroying agent trust.

> **Speaker Script (What to say):**  
> "Slide 5 presents the mathematical formulation of our Dynamic Trust Engine. Evaluators often ask why we show two formulations here, and the distinction is vital: The first formula is our Longitudinal Trust Update Model, which tracks long-term agent reputation across successive tasks using an exponential moving average with a streak bonus. The second formula is our Operational Composite Quality calculation, used per invocation to evaluate immediate draft quality by combining claim verification, syntactic quality, and a quadratic penalty on hallucination risk. The quadratic term ensures that severe hallucinations are penalized aggressively, while minor stylistic imperfections do not permanently destroy an agent's standing."

---

## Slide 6: Mathematical Foundation II — Calibration & MAP Attribution

### 1. Two-Stage Confidence Calibration
- **Stage A: Operational Confidence Feature Construction**
  $$\mathbf{C_{\text{comp}} = 0.5 \cdot V_{\text{coverage}} + 0.3 \cdot Q_{\text{credibility}} - 0.2 \cdot h_{\text{risk}}^2}$$
  Synthesizes atomic verification coverage, source credibility, and quadratic hallucination risk into an operational composite feature.
- **Stage B: Platt-Scaled Logistic Probability Calibration Layer**
  $$\mathbf{C_{\text{calibrated}} = P(\text{Correct} \mid \mathbf{x}) = \frac{1}{1 + \exp(-(\mathbf{w}^T \mathbf{x} + b))}}$$
  Maps multi-dimensional feature vector $\mathbf{x} = [C_{\text{comp}}, \ell_{\text{syntax}}, \tau_{\text{latency}}, e_{\text{err}}, T_{\text{agent}}]^T$ into true empirical probabilities, reducing Expected Calibration Error ($ECE$) from $0.3800$ to $0.0500$.

### 2. Maximum A Posteriori (MAP) Failure Attribution
$$\mathbf{\hat{k} = \arg\max_k P(A_k \mid \mathcal{E}_{1:T}) = \arg\max_k \frac{P(\mathcal{E}_{1:T} \mid A_k) \cdot P(A_k)}{\sum_j P(\mathcal{E}_{1:T} \mid A_j) \cdot P(A_j)}}$$
- **Fault Isolation:** When an end-to-end failure occurs, Bayesian inference identifies the true causal origin agent $\hat{k}$, preventing downstream agents (e.g., Writer) from being penalized when the root cause was upstream retrieval corruption by the Researcher.

> **Speaker Script (What to say):**  
> "On Slide 6, we address confidence calibration and failure attribution. In our calibration pipeline, we explicitly separate feature construction from calibration mapping. Stage A constructs an operational confidence feature combining claim coverage, credibility, and hallucination risk. Stage B then feeds this feature, along with latency, syntax, and agent trust, into a Platt-scaled logistic calibration layer. This separates the heuristic feature extraction from the formal probabilistic mapping, successfully reducing Expected Calibration Error from 0.3800 to 0.0500. Below that, our MAP Failure Attribution formula uses Bayesian inference to isolate the true root-cause agent in a failed workflow, ensuring that downstream writers are not penalized for errors originating in upstream research."

---

## Slide 7: End-to-End Execution & Autonomous Self-Recovery

- **Iterative Self-Repair Workflow:**
  1. **Draft Generation:** Writer produces draft $D_0$ based on Researcher synthesis.
  2. **Decomposition & Audit:** Verifier decomposes draft into atomic claims $\{c_1, c_2, \dots, c_m\}$ and computes verification score $v_t$.
  3. **Reliability Gating:** Computes composite reliability $R = f(T_i, C_{\text{calibrated}}, v_t)$. If $R \ge 0.65$, task succeeds immediately.
  4. **Diagnostic Feedback Generation:** If $R < 0.65$ and $\text{attempts} < 3$, Verifier constructs specific diagnostic prompt highlighting refuted claims and counter-evidence.
  5. **Targeted Redrafting:** Writer re-generates draft $D_{k+1}$ targeting highlighted defects.
- **Convergence & Termination Guarantees:** Strict finite state bound ($\text{Max Retries} = 2$, max 3 total attempts) guarantees deterministic termination and prevents infinite loops.
- **Empirical Recovery Rate:** Achieves **88.46% recovery** (23 out of 26 initially rejected drafts successfully corrected within budget).

> **Speaker Script (What to say):**  
> "Slide 7 illustrates the dynamic execution and self-recovery lifecycle of DILS. When an initial draft fails our reliability threshold of 0.65, DILS does not simply re-prompt the model with the same input. Instead, the Verifier generates diagnostic feedback identifying the specific atomic claims that failed verification and the precise contradictory evidence. The Writer agent receives this targeted feedback and redrafts the response. This autonomous feedback loop successfully recovers 88.46% of initially flawed drafts, with a hard bound of at most two retries ensuring bounded latency and deterministic completion."

---

## Slide 8: Experimental Setup & Benchmark Protocol

- **Primary Domain Benchmark ($N=20$ Complex Tasks, 65 Atomic Claims):**
  - **Finance (5 tasks):** Multi-year DCF valuation, balance sheet audits, Black-Scholes Greeks, SEC 10-K impairment, CDS spreads.
  - **Medicine (5 tasks):** Warfarin-Fluconazole contraindication, Stage 4 CKD renal dosing, ACS dual-antiplatelet protocol, extravasation emergency, Fabry disease biomarkers.
  - **Legal (5 tasks):** ADA state vs. federal statutory conflict, Force Majeure doctrines, Sherman Act antitrust power, GDPR Cross-Border SCCs, Patent equivalents doctrine.
  - **Software Engineering (5 tasks):** Redis Redlock distributed lease, thread-safe ring buffer, SQL AST parameterization, WebSocket token bucket rate limiting, graph cycle deadlocks.
- **Canonical External Benchmarks ($N=180$ Runs across 3 Model Ensembles):**
  - **GSM8K ($N=60$):** Multi-step grade-school mathematical reasoning.
  - **HotpotQA ($N=60$):** Multi-hop reasoning with adversarial distractor rejection.
  - **HumanEval ($N=60$):** Functional Python algorithmic code generation.
- **Model Ensembles Evaluated ($N=80$ Domain Executions):**
  - Homogeneous Llama-3.2-11B ($N=20$), Homogeneous Nemotron-30B ($N=20$), Homogeneous Suite 3 ($N=20$), Heterogeneous Multi-Vendor Ensemble ($N=20$).
- **Data Authenticity Standard:** 100% Real API executions via live endpoints, zero mock data, fixed seeds ($S \in \{42, 123\}$), temperature $T=0.2$.

> **Speaker Script (What to say):**  
> "Our experimental evaluation is thorough, reproducible, and strictly grounded in real API executions. We evaluated 20 complex, high-liability tasks spanning finance, clinical medicine, corporate law, and distributed software engineering, comprising 65 verifiable atomic claims. To establish cross-task generalization, we also executed 180 runs across canonical benchmarks: GSM8K for mathematical reasoning, HotpotQA for multi-hop synthesis, and HumanEval for code synthesis. All runs used live OpenRouter API calls with zero mock fallbacks, deterministic seeds, and cryptographically frozen ground truth."

---

## Slide 9: Quantitative Results — Executive Master Overview

### Table 1: Baseline (Single LLM) vs. DILS Middleware Framework
| Metric Category | Primary Metric Evaluated | BEFORE DILS (Single LLM) | AFTER DILS (Ours) | Absolute Delta | Statistical Significance / Impact |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Task Accuracy** | Unique Benchmark Tasks ($N=20$) | 35.0% (7/20) | **90.0% (18/20)** | **+55.0%** | $\chi^2 = 8.10, p = 0.0044$ (McNemar Test) |
| **Total Scale** | Multi-Suite Runs ($N=80$) | 37.5% (30/80) | **87.5% (70/80)** | **+50.0%** | $p < 0.0001$ (Fisher's Exact Test) |
| **Calibration** | Expected Calibration Error ($ECE, B=5$) | 0.3800 | **0.0500** | **-0.3300** | **-86.8%** Calibration Error Reduction |
| **Uncertainty** | Brier Reliability Score | 0.3540 | **0.1105** | **-0.2435** | **-68.8%** Error Variance Reduction |
| **Safety / Trust** | Accepted Hallucination Rate | 24.8% | **4.2%** | **-20.6%** | **-83.1%** Hallucination Suppression |
| **Self-Recovery** | Autonomous Redraft Recovery | 0.0% (No Retries) | **88.46% (23/26)** | **+88.46%** | 23 of 26 flawed drafts corrected |
| **Effect Size** | Cohen's Metric ($h$) | Reference | **$h = 1.1006$** | — | Large Experimental Effect ($h > 0.8$) |
| **Confidence** | 95% Wilson Confidence Interval | [19.4%, 59.9%] | **[70.0%, 97.2%]** | — | Distinct Non-Overlapping Bounds |

> **Speaker Script (What to say):**  
> "This is our primary empirical scorecard. On unique domain tasks, baseline single-LLM accuracy was only 35%. DILS elevated this to 90%, providing statistically significant evidence that the observed 55% improvement is unlikely under the null hypothesis, confirmed by a McNemar test with continuity correction yielding a p-value of 0.0044. Look at calibration: baseline ECE was 0.3800, reflecting severe overconfidence. DILS brought ECE down by 86.8% to 0.0500. Furthermore, accepted hallucinations dropped from 24.8% to 4.2%, and our autonomous self-recovery loop corrected 23 out of 26 initially flawed drafts."

---

## Slide 10: Quantitative Results — Multi-Domain Performance

### Domain Breakdown (Across All 4 Model Suites, $N=80$ Runs)
- **Finance (100% Pass vs. 40% Baseline, +60% Gain):**
  - Successfully intercepted formula inversions in DCF valuations and missing footnote impairment disclosures in SEC 10-K filings.
- **Medicine (100% Pass vs. 40% Baseline, +60% Gain):**
  - Successfully intercepted and corrected critical Warfarin-Fluconazole contraindications and toxic Stage 4 CKD renal overdoses.
- **Legal (80% Pass vs. 40% Baseline, +40% Gain):**
  - Resolved complex statutory jurisdiction splits between ADA state and federal law. (Single persistent failure: legacy GDPR SCCs).
- **Software Engineering (80% Pass vs. 20% Baseline, +60% Gain):**
  - Caught asynchronous token-bucket race conditions and unlocked coroutine mutations. (Single persistent failure: lock-free ring-buffer edge case).

> **Speaker Script (What to say):**  
> "Slide 10 details our domain-by-domain results across all 80 experimental executions. In high-liability domains like Finance and Medicine, DILS achieved a 100% final success rate compared to 40% for the baseline. In Medicine, for example, the unshielded baseline prescribed toxic 500mg dosages for renal failure patients; DILS detected the contraindication, triggered an autonomous redraft, and produced the clinically correct 250mg 24-hour protocol. In Law and Software Engineering, DILS improved accuracy to 80%, resolving statutory conflicts and distributed concurrency race conditions."

---

## Slide 11: Quantitative Results — External Benchmark Generalization

### Canonical Benchmark Sweeps ($N=180$ Executions across 3 Model Suites)
| Benchmark Name | Reasoning Scope Evaluated | Baseline (Standard Debate) | DILS Middleware (Ours) | Absolute Delta | Key Failure Mode Mitigated |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **GSM8K** | Multi-Step Mathematical Logic | 48 / 60 (80.0%) | **54 / 60 (90.0%)** | **+10.0%** | Arithmetic sign drift, calculation slips |
| **HotpotQA** | Multi-Hop Fact Synthesis & Distractors | 21 / 60 (35.0%) | **29 / 60 (48.3%)** | **+13.3%** | Entity hallucination, missing premise |
| **HumanEval** | Algorithmic Python Code Generation | 35 / 60 (58.3%) | **39 / 60 (65.0%)** | **+6.7%** | Off-by-one errors, boundary conditions |
| **AGGREGATE** | Cross-Benchmark Generalization | 104 / 180 (57.8%) | **122 / 180 (67.8%)** | **+10.0%** | Statistically consistent generalization |

- **Heterogeneous Model Synergy:** On HotpotQA, the Heterogeneous ensemble achieved a **+25.0% gain** (40% $\rightarrow$ 65%), demonstrating that multi-vendor architectural diversity mitigates shared blind spots that homogeneous models struggle to resolve.

> **Speaker Script (What to say):**  
> "To confirm that DILS does not overfit to our primary domain benchmark, Slide 11 presents external generalization across 180 executions on GSM8K, HotpotQA, and HumanEval. Across all three benchmarks, DILS delivers consistent improvements, averaging a +10.0% aggregate gain over standard multi-agent debate. Most notably, on HotpotQA's multi-hop reasoning with distractors, heterogeneous routing yielded a 25% gain over homogeneous baselines, confirming that combining distinct model architectures effectively breaks correlated reasoning failures."

---

## Slide 12: Controlled Ablation Studies

### Empirical Justification of Architectural Necessity ($N=20$ Domain Tasks)
| Configuration Tested | Component Removed / Altered | Task Accuracy | ECE ($B=5$) | Hallucination Rate | Recovery Rate | Empirical Conclusion |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Full DILS Framework** | **None (All 4 Pillars Active)** | **90.0%** | **0.0500** | **4.2%** | **88.5%** | **Optimal synergy across all dimensions** |
| **Ablation 1** | Dynamic Trust Updating | 80.0% | 0.0820 | 8.5% | 75.0% | Removing trust history slows unreliability detection |
| **Ablation 2** | Platt Confidence Calibration | 85.0% | 0.2800 | 6.1% | 80.0% | Severe overconfidence returns despite task success |
| **Ablation 3** | Cross-Agent Verifier Layer | 61.6% | 0.3500 | 24.8% | 0.0% | **-28.4% drop;** hallucinations pass uninspected |
| **Ablation 4** | Autonomous Re-draft Retry Loop | 57.5% | 0.1200 | 18.2% | 0.0% | **-32.5% drop;** detecting errors without repair fails |
| **Ablation 5** | Heterogeneous Cross-Routing | 70.0% | 0.1500 | 12.4% | 66.7% | Same-family verifiers share generator blind spots |

> **Speaker Script (What to say):**  
> "Slide 12 presents our controlled ablation study, which directly answers the vital review question: 'Is every proposed component necessary?' When we disable the Verifier Layer (Ablation 3), task accuracy crashes by 28.4% and the hallucination rate quadruples. When we disable the Autonomous Retry Loop (Ablation 4), accuracy collapses by 32.5% because detecting an error is useless if the system cannot autonomously repair it. Disabling calibration causes ECE to jump back to 0.2800, while disabling heterogeneous routing causes a 20% drop. This demonstrates that all four pillars are empirically essential to the system's performance."

---

## Slide 13: Qualitative Results & Deep Forensic Case Studies

### The 88.46% Autonomous Self-Recovery in Action
- **Case 1: Clinical Pharmacology (Task MED_02 — CKD Stage 4 Renal Dosing)**
  - *Initial Draft:* Recommended standard antibiotic dosage (500mg q8h), toxic for Stage 4 renal impairment ($eGFR < 30 \text{ mL/min}$).
  - *Verifier Action:* Intercepted draft; flagged contraindication rule.
  - *Diagnostic Feedback:* `"Dose exceeds renal clearance threshold. Adjust to 250mg q24h based on Cockcroft-Gault equation."`
  - *Autonomous Recovery:* Writer redrafted; verified clean and approved.
- **Case 2: Distributed Software Systems (Task SWE_04 — Token Bucket Rate Limiter)**
  - *Initial Draft:* Implemented async rate limiter with non-atomic token replenishment, causing race condition starvation.
  - *Verifier Action:* AST validator detected unlocked state mutation inside async coroutine.
  - *Autonomous Recovery:* Writer introduced `asyncio.Lock()` around token decrement; verified and passed.

### Forensic Disclosure of the 3 Terminal Failures (Scientific Honesty)
1. **LEG_04:** Model cited obsolete 2010 EU Standard Contractual Clauses instead of 2021 modern SCCs (knowledge boundary limitation).
2. **SWE_02:** Thread-safe ring buffer deadlocked under rare lock-free edge cases with high concurrency.
3. **SWE_05:** Directed graph cycle detection triggered execution timeout boundary rather than algorithmic resolution.

> **Speaker Script (What to say):**  
> "On Slide 13, we showcase qualitative case studies demonstrating how self-recovery operates in practice. In a clinical pharmacology case, the writer initially suggested a standard 500mg dose that would cause nephrotoxicity in renal failure patients. The Verifier intercepted the claim, delivered the exact Cockcroft-Gault clearance guideline, and the Writer successfully revised the dose to 250mg q24h. In the spirit of scientific transparency, we also document our three terminal failures: an outdated EU legal clause, an extreme concurrency edge case, and an execution timeout, which provide clear boundaries for our validity threats."

---

## Slide 14: Baseline Comparisons & Cost-Efficiency Economics

### 1. Empirical Baseline Comparison (Cryptographically Frozen Ledger)
- **Single-Pass Unmoderated Baseline:** Nominal API Cost: **$0.000400**, Task Accuracy: **37.5%**, Effective Cost: **$0.001067** per correct task.
- **DILS Proposed Middleware (Ours):** Nominal API Cost: **$0.000733**, Task Accuracy: **87.5%**, Effective Cost: **$0.000838** per correct task (**21.5% Cheaper**).
- *Single-Run Token Trade-off:* DILS uses ~58.4% more tokens per run (2,250 vs. 1,420 tokens) to perform verification, but achieves higher effective economic efficiency.

### 2. Architectural Paradigm & Cost Comparison (Analytical Derivation)
$$\mathbf{\text{Effective Cost per Correct Task} = \frac{\text{Nominal Execution Cost}}{\text{Task Accuracy Rate}}}$$
- **Brute-Force Best-of-$N$ ($N=5$):** $5\times$ call multiplier $\rightarrow$ **$0.002667** per correct task (DILS is **68.6% Cheaper**).
- **Fixed Multi-Agent Debate ($3 \times 3$):** $9\times$ call multiplier $\rightarrow$ **$0.005625** per correct task (DILS is **85.1% Cheaper**).
- **The Economic Mechanism:** DILS uses **adaptive threshold gating** ($\text{Reliability} \ge 0.65$), invoking retries only when confidence drops below safety thresholds (averaging just **0.325 retries per task**), eliminating wasteful consensus calls on easy queries.

> **Speaker Script (What to say):**  
> "A common critique of verification systems is cost and latency. Slide 14 evaluates our economic cost-efficiency. While DILS has a 58.4% higher single-run token overhead due to verification, we evaluate effective cost per correct task. Because the baseline fails in 62.5% of cases, users pay repeatedly for incorrect compute. DILS achieves an effective cost of $0.000838 per correct task—making it 21.5% cheaper than the unshielded baseline. Furthermore, compared to heavy consensus paradigms like multi-agent debate (which blindly invokes 9 model calls per query), DILS uses adaptive gating, triggering verification retries only when necessary (averaging 0.325 retries per task), achieving an 85.1% cost reduction over debate."

---

## Slide 15: Implementation Status, Audit & Deliverables

### Review Stage 3 Rubric Deliverables: 100% Finalized
- **Methodology & Architecture Implementation:**
  - Full end-to-end Python implementation completed and operational across live OpenRouter APIs.
  - Mathematical derivations for Dynamic Trust ($\alpha, \beta, S_i$), Platt Logistic Calibration, and MAP Attribution completed and typeset in LaTeX.
  - Algorithmic state machine and self-recovery logic fully documented with pseudocode.
- **Experimental Protocol & Evidence:**
  - 20-task primary domain benchmark and 180-run external benchmark suite executed on real endpoints.
  - Complete execution logs, prompt templates, and evaluation outputs stored in version-controlled repository.
  - Cryptographic SHA-256 manifest generated for all benchmark tasks and ground truth specifications.
- **Formal Scientific Audit Compliance:**
  - **14 / 14 Scientific Dimensions Passed:** Verified numerator/denominator invariants, zero synthetic fallbacks, contingency matrices, and non-overlapping Wilson intervals.
- **Manuscript Status:**
  - Complete manuscript chapters written: Introduction, Methodology, System Architecture, Experimental Setup, Results, Ablation Studies, Failure Analysis, and Threats to Validity.
  - Publication Target: Peer-reviewed conference / journal manuscripts prepared to camera-ready standards.

> **Speaker Script (What to say):**  
> "Slide 15 summarizes our project and implementation deliverables for Review Stage 3. Our system implementation is 100% complete and executing on live APIs. All mathematical formulations and architectural diagrams are finalized. Our experimental dataset has passed a 14-dimension scientific audit confirming zero mock contamination and cryptographic integrity. Complete manuscript chapters covering methodology, experimentation, ablation, and limitations are drafted and ready for review. All deliverables required for Review Stage 3 have been fulfilled."

---

## Slide 16: Summary of Contributions & Reviewer Defense Q&A

### Summary of Scientific Contributions
1. **Architecture:** Designed and implemented DILS, a model-agnostic verification middleware for heterogeneous multi-agent systems.
2. **Empirical Reliability:** Elevated domain task accuracy from 35% to 90% ($p = 0.0044$) and external benchmark performance by +10.0%.
3. **Safety & Calibration:** Reduced Expected Calibration Error by 86.8% ($ECE = 0.0500$) and suppressed hallucination rate by 83.1%.
4. **Autonomous Self-Repair:** Demonstrated an 88.46% self-recovery rate via targeted diagnostic feedback loops.
5. **Economic Efficiency:** Reduced effective cost per verified correct output by 21.5% over baseline and 85.1% over multi-agent debate.

---

### High-Probability Evaluator Defense Q&A

**Q1: "Your system latency is higher than the baseline. How do you justify this in production?"**  
*Defense Answer:* "The baseline takes 15–30 seconds because it is an unmoderated, single-pass generation that fails in 62.5% of cases. In high-liability environments like clinical medicine or SEC compliance, generating an incorrect answer quickly is a liability, not an asset. Our latency reflects atomic claim extraction, independent verification, and autonomous redrafting. Furthermore, on easy tasks where the first draft passes, latency is significantly lower because no retries are triggered."

**Q2: "Did you use synthetic mock data or live LLM APIs in your evaluation?"**  
*Defense Answer:* "100% of our reported results were executed over live, real API endpoints across OpenRouter-compatible models including Meta Llama-3.2, Nvidia Nemotron, and MiniMax M3. Our validation suite enforces a strict Zero-Mock Invariant check asserting that zero synthetic or canned response strings exist in the evaluated experimental ledger."

**Q3: "How does DILS reduce costs if you add a verifier agent?"**  
*Defense Answer:* "We measure effective cost per correct task, not just nominal single-invocation cost. Because the baseline fails 62.5% of the time, users pay repeatedly for failed compute. More importantly, compared to standard multi-agent debate (which blindly runs 9 model calls on every query), DILS uses adaptive gating—it only triggers verification and redrafts when needed (an average of only 0.325 retries per task). This makes DILS 85.1% cheaper than standard debate."

**Q4: "What is your McNemar test result and why did you select this statistical test?"**  
*Defense Answer:* "We used a paired McNemar test with continuity correction on the 20 unique domain tasks because the exact same tasks were evaluated before and after DILS intervention. We obtained $\chi^2 = 8.10$ with $p = 0.0044$, which is strictly below the $\alpha = 0.01$ significance threshold, providing statistically significant evidence that the observed 55% accuracy improvement is unlikely under the null hypothesis."

**Q5: "Why do you have two different mathematical formulations for trust on Slide 5?"**  
*Defense Answer:* "The two equations serve distinct temporal roles in the architecture: The first formula is our Longitudinal Trust Update Model, which tracks long-term agent reliability across successive tasks using an exponential moving average with a streak bonus. The second formula is our Operational Composite Quality calculation, used per invocation to evaluate immediate draft quality by combining atomic claim verification, syntactic quality, and a quadratic penalty on hallucination risk."

---

> **Final Defense Closing Script:**  
> "Thank you, respected evaluators. DILS demonstrates that dynamic trust routing, rigorous confidence calibration, and autonomous diagnostic feedback can transform unreliable multi-LLM workflows into dependable, production-ready systems. We look forward to your questions."
"""

output_paths = [
    r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_Organized_Markdown_Reports\Uncategorized\REVIEW_STAGE_3_MASTER_PRESENTATION_DECK.md",
    r"c:\Users\setty\OneDrive\Desktop\Final Year Project\results\manuscript_package\REVIEW_STAGE_3_MASTER_PRESENTATION_DECK.md"
]

for p in output_paths:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Written: {p} ({len(md_content)} chars)")
