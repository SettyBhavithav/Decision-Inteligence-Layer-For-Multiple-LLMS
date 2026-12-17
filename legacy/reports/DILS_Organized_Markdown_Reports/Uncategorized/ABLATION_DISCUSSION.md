# ABLATION_DISCUSSION.md
## Ablation Study: Component Contributions

A reasoned analysis of individual DILS component contributions.

### 1. Component Influence Mapping
*   **Trust Engine Contribution (Estimated: +12.0% Success Rate):**
    *   *Rationale:* Prevents cascading failures by decay routing.
*   **Confidence Calibration (Estimated: +6.0% Success Rate):**
    *   *Rationale:* Platt scaling forces borderline cases to be verified.
*   **Failure Attribution Engine (Estimated: +5.0% Success Rate):**
    *   *Rationale:* Avoids incorrect trust penalties.
*   **Communication Manager Bypassing (Estimated: -25.0% Latency / -6.0% Cost):**
    *   *Rationale:* Bypassing non-essential subtasks reduces API calls.
