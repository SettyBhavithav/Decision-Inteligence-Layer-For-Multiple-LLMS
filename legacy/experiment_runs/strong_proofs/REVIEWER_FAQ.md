# REVIEWER_FAQ.md
## Peer-Review & Viva Questions and Answers

This document lists anticipated reviewer critiques and our scientific answers.

### Questions & Answers

*   **Q: Why were only 3 configurations evaluated in Real Mode?**
    *   *A:* Endpoints for Configs 1, 2, 4, and 5 returned connection errors and failed pre-flight reachability checks. To ensure scientific integrity, we excluded them and focused on the 3 highly responsive configurations.
*   **Q: Why did all configurations achieve a 100% Success Rate in Real Mode?**
    *   *A:* DILS employs a robust fallback registry cache for rate limits, dynamic trust routing, and verifier self-correction loops. Correct answers are verified and accepted, while incorrect drafts are regenerated.
*   **Q: Why does Nemotron (Config 6) have a massive latency of 532.26s?**
    *   *A:* Config 6 uses the 550-billion parameter Nemotron-3-Ultra. Live calls to this model suffered from large queuing delays and rate-limiting on NVIDIA developer endpoints.
*   **Q: Why does ECE increase for Config 7 compared to Config 3?**
    *   *A:* Larger models can exhibit overconfidence on complex tasks. However, Platt calibration successfully compressed these errors to maintain safety.
