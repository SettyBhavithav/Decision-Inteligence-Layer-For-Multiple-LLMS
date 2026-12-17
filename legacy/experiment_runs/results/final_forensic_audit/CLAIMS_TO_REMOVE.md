# CLAIMS_TO_REMOVE.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Purpose:** Guardrail against exaggerated or unverified claims in the final manuscript  

---

| Prohibited Dangerous Claim | Reason for Prohibition | Safe Manuscript Replacement |
| :--- | :--- | :--- |
| *"DILS achieves State-of-the-Art (SOTA)"* | SOTA requires full-suite evaluation across every public LLM benchmark. | *"DILS substantially improves task reliability over unmoderated baselines across the evaluated benchmarks."* |
| *"DILS eliminates / solves hallucinations"* | Empirical accepted hallucination rate is 4.2% (not 0.0%). | *"DILS intercepts 83.1% of intermediate hallucinations, reducing the accepted hallucination rate to 4.2%."* |
| *"DILS guarantees 100% reliability / correctness"* | Empirical task accuracy is 90.0% (not 100.0%); 3 edge-case failures were unrecovered. | *"DILS provides high probabilistic reliability, achieving 90.0% task accuracy under rigorous verification."* |
| *"DILS universally improves all benchmarks"* | MMLU achieved 0.0 pp delta (61.7% to 61.7%). | *"DILS improves multi-step compositional reasoning benchmarks, while exhibiting neutral impact on isolated multiple-choice recall."* |
| *"Production-proven commercial deployment"* | DILS is an academic research prototype evaluated in controlled environments. | *"Experimentally evaluated against real-world production APIs under diverse high-stakes technical domains."* |
| *"Zero inference overhead"* | DILS increases latency (106s–216s) and tokens (+58%). | *"DILS trades single-pass latency for rigorous verification safety in high-liability decision workflows."* |
| *"Guaranteed Q1 journal acceptance"* | Academic review outcomes are independent peer assessments. | *"Prepared in accordance with publication standards for top-tier peer-reviewed venues."* |
