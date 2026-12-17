# DILS Version 4: Dependency Graph & Influence Flows

This report provides a structural mapping of module dependencies and details how each module propagates influence to the final benchmark metrics.

---

## 1. System Dependency Graph

The Mermaid diagram below shows the sequential pipeline flow and the pluggable DILS interfaces:

```mermaid
graph TD
    %% Specialized Agent Pipeline
    Research[Research Agent] -->|Context & Evidence| Writing[Writing Agent]
    Writing -->|Draft Document| Citation[Citation Agent]
    Citation -->|Formatted Citations| Reviewer[Reviewer Agent]
    Reviewer -->|Final Summary| Verification[Verification Agent]
    
    %% Gating and Decision Control
    Verification -->|Output & Self-Conf| DecLayer[DILS Decision Layer]
    DecLayer -->|Trust updates| Trust[Trust Engine]
    DecLayer -->|Calibrated conf| Conf[Confidence Engine]
    DecLayer -->|Attribution analysis| FAE[Failure Attribution Engine]
    DecLayer -->|Node bypass| Comm[Communication Manager]
    DecLayer -->|Corrective feedback| Retry[Retry Engine]

    %% Metrics Mapping
    Trust -->|Influences| G_SuccessRate[Success Rate / False Rejects]
    Conf -->|Directly Determines| G_ECE[Expected Calibration Error]
    FAE -->|Directly Determines| G_Attribution[Attribution Accuracy]
    Comm -->|Directly Determines| G_FilterRatio[Filter Ratio / Bypass Savings]
    Retry -->|Influences| G_Latency[Average E2E Latency]
```

---

## 2. Metric Mapping Matrix

| Pipeline Component | Active Module | Influenced Metrics |
| :--- | :--- | :--- |
| **Research / Ingestion** | Research Agent | None (Bypassed in simulation) |
| **Draft / Formatting** | Writing & Citation Agents | None (Bypassed in simulation) |
| **Verification Gate** | Verification Agent | None (Bypassed in simulation) |
| **Dynamic Trust** | Trust Engine | Success Rate, False Rejects |
| **Platt Calibration** | Confidence Engine | ECE, F1 Score |
| **Bypass Routing** | Communication Manager | Filter Ratio, Latency, Token Usage |
| **Corrective Loops** | Retry Engine | Average Retry Count, Latency |
| **Blame Assignment** | Failure Attribution Engine | Top-1 & Top-2 Attribution Accuracy |
