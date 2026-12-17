# DILS: Live LLM Evaluation Reproducibility Protocol
## Phase I — Design Specification (Research-Grade)

This document provides environment, seed, and step-by-step setup specifications to ensure 100% reproducibility of the live LLM evaluation trials.

---

## 1. Environment & API Setup
* **Python Version:** Python 3.11.x (tested on 3.11.9)
* **Virtual Environment:** Active `.venv` in the project root containing all project dependencies.
* **OpenAI Client:** OpenAI Python library ($\ge 1.0.0$) configured to communicate with the NVIDIA NIM endpoints:
  * Base URL: `https://integrate.api.nvidia.com/v1`
* **API Credentials:**
  * To run live evaluations, the runner requires a valid API key. Set it in the environment prior to launch:
    * PowerShell: `$env:NVIDIA_API_KEY="your_api_key_here"`
    * Bash: `export NVIDIA_API_KEY="your_api_key_here"`

---

## 2. Seed Policy
* **Live Call Temperature Settings:**
  * For deterministic model outputs, temperature settings are set low (e.g., $0.3$ for Verification, $0.5$ for Research/Citation, $0.7$ for Writing).
* **System Seeds:**
  * Set `numpy.random.seed(seed)` and `random.seed(seed)` for the evaluation runner itself.
  * Sweep across 10 designated integer seeds $[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]$ to ensure reproducibility of dataset splits, task difficulties, and fault injection schedules.

---

## 3. Step-by-Step Reproducibility Execution Instructions

1. **Active Environment:** Ensure the Python virtual environment is loaded and dependencies are synchronized:
   ```powershell
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Environment Key Verification:** Ensure your key is exported and active:
   ```powershell
   # PowerShell check
   $env:NVIDIA_API_KEY
   ```
3. **Execution Script:** Run the benchmark suite (designed for Phase J execution):
   ```powershell
   # Run the designed real-world sweep over all 7 model configurations and 10 seeds
   python real_life_evaluation/runner.py --seeds 10 --api live
   ```
4. **Data Verification:**
   * Verify that log outputs are saved to `real_life_evaluation/results/`.
   * Cross-reference metrics with the comparative template in `real_life_evaluation/results/final_comparative_table.md`.
5. **Rate-Limit Mitigation:**
   * The runner implements an automatic sleep delay of $2.0$ seconds between consecutive API queries to avoid rate-limiting penalties, preserving latency and throughput consistency across configurations.
