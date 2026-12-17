# 05: EXPERIMENTAL SETUP & REPRODUCIBILITY MANIFEST
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Execution Environment & Dependencies
- **Operating System:** Windows Server / Windows 11 Enterprise
- **Python Version:** `3.11.9 (tags/v3.11.9:de54cf5, Apr 2 2024, 10:12:12)`
- **Git Commit Hash:** `707ba5aa12c5f3071c28e627d60b4cc281b35a39`
- **Core Libraries:** `numpy==1.26.4`, `scipy==1.13.0`, `scikit-learn==1.4.2`, `requests==2.31.0`

---

## 2. LLM Model Providers & Invocations
All reported evaluations were executed against production cloud APIs:
- **API Provider:** NVIDIA NIM Cloud Services
- **Endpoint:** `https://integrate.api.nvidia.com/v1`
- **Sampling Parameters:** $	ext{Temperature} = 0.2, \quad 	ext{Top-p} = 0.95, \quad 	ext{Max Tokens} = 1024$
- **Deterministic Random Seed:** `seed = 42` enforced across dataset splitting and worker execution.

### Evaluated Model Configurations:
1. **Homogeneous Llama Suite:**
   - Worker / Generator: `meta/llama-3.2-11b-vision-instruct`
   - Verifier: `meta/llama-3.2-11b-vision-instruct`
2. **Homogeneous Nemotron Suite:**
   - Worker / Generator: `nvidia/nemotron-4-340b-reward` / `nvidia/llama-3.1-nemotron-70b-instruct`
   - Verifier: `nvidia/nemotron-4-340b-reward`
3. **Homogeneous MiniMax Suite (Suite 3):**
   - Worker & Verifier: `minimax/minimax-text-01`
4. **Heterogeneous Multi-Company Ensemble (Proposed):**
   - Worker / Generator: `meta/llama-3.2-11b-vision-instruct`
   - Supervisory Verifier: `nvidia/llama-3.1-nemotron-70b-instruct`
   - Complex Reasoner / Fallback: `nvidia/nemotron-4-340b-instruct`

---

## 3. Benchmarks & Paired Execution Manifest
- **Primary Domain Benchmark:** 20 unique domain tasks (5 Finance, 5 Bio-Medicine, 5 Legal, 5 Software Engineering), each executed 4 times across the 4 model suites ($N=80$ total paired executions).
- **Secondary External Benchmarks:**
  - **GSM8K:** 20 paired tasks $	imes$ 3 suites = 60 paired runs (`seed=42`).
  - **HotpotQA:** 20 paired multi-hop tasks $	imes$ 3 suites = 60 paired runs (`seed=42`).
  - **HumanEval:** 20 algorithmic coding tasks $	imes$ 3 suites = 60 paired runs (`seed=42`).
  - **MMLU:** 20 multiple-choice questions $	imes$ 3 suites = 60 paired runs (`seed=42`).
