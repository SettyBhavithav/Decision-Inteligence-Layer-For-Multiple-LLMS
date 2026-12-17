# LIMITATIONS_AND_FUTURE_WORK.md
## Limitations & Future Benchmark Roadmap

An honest assessment of benchmark scope and our future roadmap.

### 1. Current Limitations
*   **Small Benchmark Size:** The dataset contains 8 scientific tasks.
*   **Provider Dependency:** Heavily reliant on NVIDIA NIM and OpenAI API availability.
*   **Model Exclusions:** Endpoints for Configs 1, 2, 4, and 5 were unreachable during execution.

### 2. Future Benchmark Roadmap

| Timeline | Action Item | Expected Impact |
| :--- | :--- | :---: |
| **Immediate** (1-3 months) | Add new live endpoints (Claude, Gemini) to model connectivity. | Increase baseline breadth. |
| **Medium-term** (3-6 months) | Scale dataset to 100+ tasks covering coding and translation. | Improve statistical power. |
| **Long-term** (6-12 months) | Integrate human-in-the-loop verification trials. | Validate verifier alignment. |
