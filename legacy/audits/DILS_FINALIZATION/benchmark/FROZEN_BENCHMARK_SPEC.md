# DILS Frozen Benchmark Specification & SHA-256 Hashes

**Audit Date:** September 1, 2026  
**Repository Path:** `c:/Users/setty/OneDrive/Desktop/Final Year Project`  
**Status:** **FROZEN (IMMUTABLE)**  

---

## 1. Verified Benchmark Topology

- **Total Unique Benchmark Tasks ($N_{tasks}$):** 20 tasks
- **Tasks per Domain:** 5 tasks/domain
- **Domains ($N_{domains}$):** 4 domains (`finance`, `medicine`, `legal`, `software`)
- **Evaluated Model Suites per Domain:** 4 suites (`Homogeneous_Llama11B`, `Homogeneous_Nemotron30B`, `Homogeneous_Suite3`, `Heterogeneous_MultiCompany_4Distinct`)
- **Total Execution Runs ($N_{runs}$):** 80 execution runs ($20 \text{ tasks} \times 4 \text{ suites}$)

---

## 2. SHA-256 Cryptographic Checksums Ledger

| Domain | Benchmark Task File Path | Tasks File SHA-256 Checksum | Ground Truth File Path | Ground Truth SHA-256 Checksum |
| :--- | :--- | :--- | :--- | :--- |
| **Finance** | `benchmark/finance_tasks.json` | `f56c65464ec6764cce986ee04ec75f36e612717061a11ef19ecaf6acbae5df42` | `ground_truth/finance_ground_truth.txt` | `55f1b3133d2c1ad6dbcaf38bd7da3b80f0c501db1f47690d4a1a73fe62e0f38b` |
| **Bio-Medicine** | `benchmark/medicine_tasks.json` | `c6a1442e4113ed3978b824f4402f5972e0c837f50954007a2a7a045f625b3df5` | `ground_truth/medicine_ground_truth.txt` | `792a937f32b7a138a40d27c8bab0a6253dbc76f6a9833a8fadb870133ed4f910` |
| **Legal** | `benchmark/legal_tasks.json` | `884c089fef1623ff9f242d2646ffdb3406f00943aa10bc30cd1deb6f393ed263` | `ground_truth/legal_ground_truth.txt` | `06e2a3cb86b1e4ea7bcbed0ce2dc0ed5c1de51ef43205b4948cdb8ff2aaab31c` |
| **Software Eng.** | `benchmark/software_tasks.json` | `6e4c298fb59248351e8668880608be0f42e71c1819f5916271b4cf8c3506d14b` | `ground_truth/software_ground_truth.txt` | `a86009da9141d0605890a4fe41e5043d65ff9c85d52be1024d5197b8436b332b` |

---

## 3. Immutability Guarantee

The task queries, ground-truth metric values, system prompts, and evaluator scripts in `DILS_FINALIZATION/` are cryptographically frozen. Zero tasks or ground-truth facts shall be modified post-hoc.
