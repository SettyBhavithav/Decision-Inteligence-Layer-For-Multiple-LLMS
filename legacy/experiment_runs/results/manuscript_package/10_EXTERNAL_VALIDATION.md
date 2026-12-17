# 10: SECONDARY EXTERNAL BENCHMARK VALIDATION
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Summary of External Generalization ($N=240$ Total Executions)

| Benchmark | Total Executions ($N$) | Baseline Acc (%) | DILS Acc (%) | Net Delta (pp) | Hypothesis Outcome |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **GSM8K** | 60 | 80.0% (48/60) | **90.0%** (54/60) | **+10.0 pp** | Improved multi-step arithmetic |
| **HotpotQA** | 60 | 35.0% (21/60) | **48.3%** (29/60) | **+13.3 pp** | Improved multi-hop synthesis |
| **HumanEval** | 60 | 58.3% (35/60) | **65.0%** (39/60) | **+6.7 pp** | Improved code syntax & invariants |
| **MMLU** | 60 | 61.7% (37/60) | **61.7%** (37/60) | **0.0 pp** | **Neutral Boundary Condition** |

---

## 2. The MMLU Transition Analysis (The Proof of Honesty)
MMLU is a multiple-choice benchmark evaluating isolated token retrieval without multi-step chains of thought. Across 60 paired executions, DILS achieved identical aggregate accuracy ($61.7\% 	o 61.7\%$).

### Microscopic 2x2 Contingency Matrix:
```
Heterogeneous Mixed:
                         DILS Correct   DILS Wrong
Baseline Correct              16              1  (Regression)
Baseline Wrong                 1              2  (Recovery)
Recovered = 1, Regressions = 1, Net Delta = 0.0 pp

Homogeneous Llama-11B:
                         DILS Correct   DILS Wrong
Baseline Correct               8              1  (Regression)
Baseline Wrong                 1             10  (Recovery)
Recovered = 1, Regressions = 1, Net Delta = 0.0 pp

Homogeneous Nemotron-30B:
                         DILS Correct   DILS Wrong
Baseline Correct              11              0
Baseline Wrong                 0              9
Recovered = 0, Regressions = 0, Net Delta = 0.0 pp
```

### Scientific Explanation for the Paper:
DILS was actively engaged on MMLU (recovering 2 errors and suffering 2 regressions). In isolated multiple-choice tasks with no multi-hop reasoning trace, verifier second-guessing can occasionally overturn a correct initial hunch. This establishes a valuable scientific boundary condition: supervisory multi-agent gating is highly beneficial for complex, compositional tasks, but yields neutral results on single-token factual recall.
