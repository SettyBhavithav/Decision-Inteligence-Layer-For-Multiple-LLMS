# IMPLEMENTED_COMPONENTS.md
## Measured Observations of Active DILS Modules

This report documents the active engineering modules of the DILS framework.

### 1. Active Modules & Files
1.  **Dynamic Trust Engine:**
    *   *File:* `decision_layer/trust_engine/trust_engine.py`
    *   *Observed Behavior:* Updates trust scores based on subtask success or failure.
2.  **Confidence Calibrator:**
    *   *File:* `decision_layer/confidence_engine/confidence_estimator.py`
    *   *Observed Behavior:* Applies Platt scaling to output probabilities.
3.  **Gating Decision Engine:**
    *   *File:* `decision_layer/decision_engine/decision_engine.py`
    *   *Observed Behavior:* Controls whether to `ACCEPT`, `VERIFY`, or `REJECT` outputs.
4.  **Communication Manager:**
    *   *File:* `decision_layer/communication_manager/communication_manager.py`
    *   *Observed Behavior:* Bypasses citation or reviewer agents for high-trust configurations.
5.  **Failure Attribution Engine (FAE):**
    *   *File:* `decision_layer/failure_attribution/failure_attribution.py`
    *   *Observed Behavior:* Uses a softmax attribution model to identify the responsible agent.
