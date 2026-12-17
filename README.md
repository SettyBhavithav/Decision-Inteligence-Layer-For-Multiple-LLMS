<div align="center">

# DILS: Decision Intelligence Layer for Multi-LLM Systems

### Knowing which answers to release: calibrated, trust-gated supervision for multi-agent LLM pipelines

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-lightgrey.svg)](LICENSE)
[![Models](https://img.shields.io/badge/Evaluated%20on-4%20LLMs%20%C2%B7%203%20developers-8A2BE2)](#evaluation-at-a-glance)
[![Test items](https://img.shields.io/badge/Paired%20test%20items-2%2C196%20per%20method-orange)](#key-results)
[![Model calls](https://img.shields.io/badge/Logged%20model%20calls-40%2C216-blue)](study/)
[![Paper](https://img.shields.io/badge/Paper-manuscript-red)](paper/DILS_Journal_Paper_v2.pdf)

**Setty Bhavithav** (lead) · Kudupudi Sriharshini · Mamillapalli Srujana · Pole Umesh Reddy · Advisor: **Dr. Chaitanya Bathina**
<br>Department of Computer Science, Amrita Vishwa Vidyapeetham, Amaravati, India

</div>

---

Multi-agent LLM pipelines usually pass on whatever the last agent produces, so an early mistake can travel all the way to the user looking like a confident answer. **DILS** is a supervision layer that sits exactly where an agent's answer would be accepted. For every answer it combines a **trust score for the agent's role** with a **calibrated confidence for the answer**, and decides to **release it, send it to a reviewer, have it solved again, or flag it for a person**.

DILS does not replace your agents or your orchestration framework. It wraps the acceptance step.

<p align="center">
  <img src="paper/latex/figures/fig_architecture_compact.png" alt="DILS architecture overview" width="100%">
  <br><em>Overview of one subtask passing through DILS. The full project flowchart (every module, file and API route) is in <a href="paper/architecture/">paper/architecture/</a>.</em>
</p>

## Key results

Evaluated on **GSM8K, HotpotQA, MMLU and HumanEval** with **four current LLMs from three developers**: 2,196 held-out test items per method, every method run on **identical model outputs**, paired statistical tests throughout.

| What we measured | Result |
|---|---|
| **Selective release** (release only the most confident half of the answers) | **94.7%** correct with DILS confidence vs **89.9%** with self-consistency's vote: **+4.8 points** (95% CI 3.3 to 6.3), significant for **each of the four models** |
| **Calibration** (expected calibration error, pooled) | **0.140 → 0.022** after a Platt fit on a separate calibration split |
| **Routing** | The 43.9% of answers DILS accepts outright are **95.6% correct**; the ones it regenerates are 59.9% correct |
| **Robustness to the reviewer** (reviewer swapped for a model from another developer) | DILS moves by **at most 0.2 points**; a plain worker-reviewer pipeline moves by **+2.4 to −7.7 points** |
| **Accuracy** | **84.0%**, 9.8 points above a single answer (p < 0.001) and statistically level with chain-of-thought, self-consistency, debate and worker-reviewer |
| **Cost** | With 3 samples instead of 5, DILS keeps 84.0 to 84.1% accuracy at **4.4 to 4.6 calls per item**, fewer than self-consistency's 5 |

> **The honest headline:** DILS does not make the pipeline more accurate than strong baselines. What it adds is the thing those baselines lack: it knows **which answers can be trusted**, and it does not break when the reviewer is weak.

<table>
<tr>
<td width="50%"><img src="paper/latex/figures/fig_v2_selective.png" alt="Selective accuracy"><br><sub><b>Selective release.</b> Self-consistency's vote is unanimous on 79% of items, so it cannot rank them; calibrated confidence can.</sub></td>
<td width="50%"><img src="paper/latex/figures/fig_v2_hetero.png" alt="Heterogeneous reviewers"><br><sub><b>Reviewer swap.</b> A weak cross-developer reviewer costs the plain pipeline 7.7 points; DILS barely moves.</sub></td>
</tr>
<tr>
<td width="50%"><img src="paper/latex/figures/fig_v2_reliability.png" alt="Reliability diagram"><br><sub><b>Calibration.</b> Raw sample agreement vs Platt-calibrated confidence.</sub></td>
<td width="50%"><img src="paper/latex/figures/fig_v2_routing.png" alt="Routing"><br><sub><b>Routing.</b> Share of items per route and accuracy within it.</sub></td>
</tr>
</table>

## How DILS decides

For an answer from role *r* with calibrated confidence *ĉ* and risk *ρ* (share of sampled solutions that disagree):

```text
if ρ ≥ 0.5                         → REGENERATE      (at most 2 of 5 samples agree)
U = T_r · ĉ · (1 − ρ)²             (risk-discounted utility)
if U ≥ 0.75                        → ACCEPT          release unchanged
elif U ≥ 0.50 or (ρ ≥ 0.10 and U ≥ 0.40) → VERIFY    send to a reviewer
elif U ≥ 0.30 and ρ < 0.30         → RETRY           solve again with feedback
elif ρ ≥ 0.30                      → REGENERATE
else                               → REJECT          flag for a human
```

Trust is updated after every item from the system's own signals (reviewer verdict, agreement, risk). **Ground truth is never used inside the policy**; it is only used afterwards to score the released answers.

| Module | What it does | Code |
|---|---|---|
| Trust engine | Per-role trust with asymmetric reward/penalty; Bayesian, rule-based and EMA calculators | [`framework/decision_layer/trust_engine`](framework/decision_layer/trust_engine) |
| Confidence engine | Calibrated confidence (Platt scaling) from self-reports, structure and sample agreement | [`framework/decision_layer/confidence_engine`](framework/decision_layer/confidence_engine) |
| Decision engine | Rule layer + utility policy: ACCEPT / VERIFY / RETRY / REGENERATE / REJECT | [`framework/decision_layer/decision_engine`](framework/decision_layer/decision_engine) |
| Communication manager | Skips review steps for roles that have earned enough trust | [`framework/decision_layer/communication_manager`](framework/decision_layer/communication_manager) |
| Failure attribution | An LLM auditor finds the earliest decisive error and blames the right role | [`framework/decision_layer/failure_attribution`](framework/decision_layer/failure_attribution) |

## Evaluation at a glance

| | |
|---|---|
| **Benchmarks** | GSM8K (250), HotpotQA (250), MMLU (250), HumanEval (all 164); 40% calibration / 60% test split |
| **Models** (NVIDIA NIM) | Nemotron 3.5 Lightning 30B-A3B, Nemotron 3 Ultra 550B-A55B (NVIDIA) · MiniMax M3.1 Flash (MiniMax) · Step 5 Preview (StepFun) |
| **Baselines** | Single answer · chain-of-thought · self-consistency (5 samples) · two-agent debate · worker-reviewer |
| **Calls per item** | 11 per model (direct, CoT, 5 samples, 2 debate turns, review, re-solve); each method is charged only for the calls its policy uses |
| **Statistics** | Exact McNemar, paired bootstrap (10,000 resamples), Holm correction, Wilson intervals, ECE / Brier / AUROC, AURC |
| **Engines** | The project's own trust and decision engines, copied **byte for byte** into the harness with a SHA-256 manifest |
| **Scale** | 40,216 model calls in the main run, **0 failed**; every prompt and response is logged |

## Repository structure

```text
.
├── framework/            The complete DILS framework (the system itself)
│   ├── agents/             Planner, scheduler and specialist agents (research, writing, citation, reviewer, verification)
│   ├── decision_layer/     Trust, confidence, decision, communication and failure-attribution engines
│   ├── workflows/          The orchestrator (graph.py)
│   ├── memory/ database/   Short- and long-term memory, SQLite store
│   ├── backend/ app/       FastAPI service (port 8000) and Streamlit dashboard (port 8501)
│   ├── domains/            Finance, medicine, law, software and research agents
│   ├── evaluation/ experiments/ baselines/   Development evaluation, ablations, AutoGen/MetaGPT baselines
│   ├── trust_collaboration/  Compact prototype used for the first version of the paper
│   ├── tests/              19 test files
│   └── Dockerfile, docker-compose.yml, requirements.txt
│
├── study/                The large-scale evaluation behind the paper (self-contained, reproducible)
│   ├── src/                Data collection (rate-limited NVIDIA NIM client, call cache), DILS replay
│   ├── vendor/             Byte-identical copies of the trust and decision engines + hash manifest
│   ├── analysis/           Every table: paired tests, calibration, routing, ablation, cost, hetero, selective
│   ├── results/tables/     All result tables (CSV + Markdown)
│   ├── data/               Benchmark samples and splits
│   ├── logs/               Every model call (gzip) and per-item records
│   └── archive/            Pilots, retired models and earlier code, kept for transparency
│
├── paper/                The journal manuscript
│   ├── DILS_Journal_Paper_v2.pdf / .docx / _LaTeX.zip
│   ├── source/             paper.md + build scripts (Markdown → LaTeX and Word)
│   ├── latex/              main.tex, references.bib, figures
│   └── architecture/       Full project flowchart (PNG / PDF / SVG) and the compact Figure 1
│
├── docs/design/          Original design specifications (SRS, DILS, TSS, CSAS, ...)
│
├── legacy/               Everything from earlier phases, kept as a record (see legacy/README.md)
│   ├── paper_v1/           First version of the paper (20 items per benchmark, 2 models)
│   ├── previous_paper_code_and_data/
│   ├── domain_runs/        Finance, medicine, law, software and research runs
│   ├── experiment_runs/    Development results, visualisations, run summaries
│   ├── audits/ reports/ presentations/ scripts/ scratch/
│
├── .env.example          Template for your own API keys (no real keys anywhere in this repo)
└── LICENSE
```

Design specifications written at the start of the project (SRS, DILS, TSS and nine more) are in [`docs/design/`](docs/design/).

## Quick start

### 1. Run the framework (dashboard + API)

```bash
git clone https://github.com/SettyBhavithav/Decision-Inteligence-Layer-For-Multiple-LLMS.git
cd Decision-Inteligence-Layer-For-Multiple-LLMS/framework

python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                   # add your own keys; set USE_SIMULATION=true to run without any

streamlit run app/main.py                              # dashboard → http://localhost:8501
uvicorn backend.app:app --port 8000                    # API       → http://localhost:8000/api/health
```

Or with Docker (Redis + API + dashboard):

```bash
cd framework && cp .env.example .env && docker compose up --build
```

### 2. Reproduce every number in the paper (no API calls needed)

```bash
cd study
pip install -r requirements.txt
python analysis/build_tables.py          # main tables from the per-item logs
python analysis/build_hetero.py          # heterogeneous-reviewer table
python analysis/extra_analyses.py archive/humaneval_k3_texts.jsonl   # tuning + 3-sample analysis
python analysis/selective_bootstrap.py archive/humaneval_k3_texts.jsonl  # selective release + bootstrap
```

To re-run data collection, unpack the call cache first (`python scripts/unpack_logs.py`); cached calls are reused for free and only missing calls hit the API. You need your own NVIDIA NIM keys in `study/.env` (see `study/.env.example`).

### 3. Rebuild the paper

```bash
cd paper
python source/build_paper.py .                                  # → latex/main.tex
node source/build_docx.js . DILS_Journal_Paper_v2.docx          # → Word (npm install docx)
```

## Project history

| Phase | What happened | Status |
|---|---|---|
| **Framework** | Full multi-agent system with planner, scheduler, five specialist agents, the five DILS modules, memory, API, dashboard, Docker | [`framework/`](framework/) |
| **Domain runs** | Specialist suites on finance, medicine, law, software and research, homogeneous and mixed-developer role assignments | [`legacy/domain_runs/`](legacy/domain_runs/) |
| **Version 1** | Compact prototype on 4 benchmarks, 20 items each, 2 models, 1 baseline | [`legacy/paper_v1/`](legacy/paper_v1/) |
| **Version 2** | Re-evaluation at scale: 4 models, 5 baselines, calibrated confidence, paired tests, the project's real engines | [`study/`](study/) · [`paper/`](paper/) |

Version 2 was designed to remove every weakness of the earlier evaluations, and the paper (Section VII) explains openly why their numbers are not used as evidence. Across all phases the project called **22 hosted language models from 10 providers**.

## Reproducibility and transparency

- **Every number is computed, never typed.** Tables are rebuilt from raw logs by one script per table, and the paper reads them from CSV.
- **Every call is logged**: prompt, response, token counts, latency and the model id the server says it served.
- **Every incident is documented**: a model retired by the provider mid-run, a model that was blocked, and an output-budget rule added after the main run, applied uniformly. See [`study/README.md`](study/README.md).
- **No credentials in this repository.** All keys are read from environment variables; copy `.env.example` to `.env` and add your own.

## Citation

```bibtex
@misc{bhavithav2026dils,
  title  = {Knowing Which Answers to Release: Calibrated, Trust-Gated Supervision
            for Multi-Agent LLM Pipelines},
  author = {Bhavithav, Setty and Sriharshini, Kudupudi and Srujana, Mamillapalli
            and Reddy, Pole Umesh and Bathina, Chaitanya},
  year   = {2026},
  note   = {Manuscript. Amrita Vishwa Vidyapeetham, Amaravati},
  url    = {https://github.com/SettyBhavithav/Decision-Inteligence-Layer-For-Multiple-LLMS}
}
```

## Team

| Member | Contribution |
|---|---|
| **Setty Bhavithav** (lead, first author) | Conceived DILS and its architecture; designed and implemented the trust and decision mechanisms; integrated the system; designed the evaluation; statistical analysis; wrote the manuscript |
| Pole Umesh Reddy | Domain agents, verification and debate workflows, inter-agent communication |
| Kudupudi Sriharshini | Benchmark scenarios, ground-truth protocols, comparative trials |
| Mamillapalli Srujana | Calibration methods, failure-mode analysis, figures |
| Dr. Chaitanya Bathina | Supervision and review |

## License

**Copyright © 2026 Setty Bhavithav. All Rights Reserved.** See [LICENSE](LICENSE). Viewing the code and reproducing the published results for academic peer review is permitted; any other copying, modification or distribution requires written consent. Benchmark datasets keep their original licenses (GSM8K, HotpotQA, MMLU, HumanEval).
