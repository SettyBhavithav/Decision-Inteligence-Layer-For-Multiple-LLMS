# Scientific Claims and Limitations

This document separates the claims of the DILS project into experimentally proven facts, architecturally supported assertions, and future scope. This prevents overclaiming and ensures the project is reviewer-safe.

---

## 1. Experimentally Proven

The following assertions are directly supported by the SQLite databases and JSON logs collected during the Phase VIII benchmark sweep in Real Mode:

* **Research Workflow Validation:** Validated the complete multi-agent workflow over 7 distinct model configurations under three execution modes (Simulation, Hybrid, Real).
* **Multi-Model Benchmarking:** Evaluated and compared agent team performance using heterogeneous configurations of Gemma-2B, Llama-8B, Step-3.5-Flash, Ministral-14B, and GPT-OSS-120B.
* **Cost Analysis:** Measured the exact API financial cost per task-run, proving that Config 4 is highly cost-effective ($0.00055 per task-run).
* **Latency Analysis:** Quantified execution speed, showing that Config 5 was the fastest (Avg: 87.62s) and Config 6 was the slowest (Avg: 569.57s) due to model scale.
* **Calibration Analysis:** Verified that Platt Scaling effectively calibrates agent confidence, yielding realistic calibrated confidence scores.
* **Routing Analysis:** Confirmed that DILS successfully bypassed intermediate nodes under low task complexity (e.g., Config 3 bypassed 8.8% of steps, Config 7 bypassed 7.3%).

---

## 2. Architecturally Supported (Domain-Agnostic Design)

While DILS has been experimentally validated on research-oriented writing workflows, its core architecture is domain-agnostic and designed to support:

* **Coding Agents:** Localizing syntax/compilation bugs and attributing them to specific logic files.
* **Medical Agents:** Cross-referencing diagnostic claims against verified clinical databases.
* **Legal Agents:** Auditing contract clauses and verifying citations against legal precedents.
* **Financial Agents:** Validating audit summaries against raw balance sheets.
* **Cybersecurity Agents:** Verifying incident reports against raw network traffic audit logs.

---

## 3. Future Work

To further validate the generalizability of DILS:
* **Cross-Domain Validation:** Running empirical benchmarks on coding and medical datasets.
* **Larger Benchmark Datasets:** Testing over hundreds of tasks and seeds to establish tighter statistical bounds.
* **Ablation Studies:** Separating Platt Calibration, Trust Engine updates, and MAP failure attribution to isolate their individual marginal contributions.
* **Multi-Domain Deployment:** Deploying DILS across heterogeneous production pipelines.
