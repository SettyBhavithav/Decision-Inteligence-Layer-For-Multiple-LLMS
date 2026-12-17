# PAPER_RESULTS_SECTION.md
## Manuscript Section: Evaluation Results

The performance of the Decision Intelligence Layer (DILS) was evaluated across three execution modes: Simulation, Hybrid, and Real. In Real Mode, DILS achieved a **100.0% success rate** across Llama-8B (Config 3), Nemotron-550B (Config 6), and GPT-OSS-120b (Config 7) over 3 random seed seeds. 

The average end-to-end latency was **173.89s** for Config 3, **532.26s** for Config 6, and **191.95s** for Config 7. Nemotron-550B suffered from severe queue delays, resulting in a latency spike during Seed 0. 

Dynamic communication bypassing allowed Config 3 to bypass non-essential roles (Reviewer and Citation) in **8.5%** of subtask executions, reducing overall API call volume and saving cost.
