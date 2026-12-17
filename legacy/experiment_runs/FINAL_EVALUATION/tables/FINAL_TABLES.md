# Single Source of Truth Final Evaluation Tables

**Generated Date:** September 1, 2026  
**Total Evaluated Runs:** 80  

---

## Table 1: Domain-Level Performance Summary (Capability Mode)

| Domain | Unique Tasks | Heterogeneous Correct | Heterogeneous Accuracy (%) | Total Suite Runs | Total Correct Runs | Overall Suite Accuracy (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Finance** | 5 | 5 | **100.0%** | 20 | 17 | **85.0%** |
| **Bio-Medicine** | 5 | 5 | **100.0%** | 20 | 20 | **100.0%** |
| **Legal** | 5 | 4 | **80.0%** | 20 | 16 | **80.0%** |
| **Software Eng.** | 5 | 4 | **80.0%** | 20 | 17 | **85.0%** |
| **OVERALL SYSTEM** | **20** | **18** | **90.0%** | **80** | **70** | **87.5%** |

---

## Table 2: Model Suite Comparison

| Suite Name | Model Configuration | Total Runs | Passing Runs | Accuracy (%) | Mean Conf | Mean Latency (s) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Homogeneous Llama-11B** | Meta Llama-3.2-11B | 20 | 17 | **85.0%** | 0.930 | 87.38s |
| **Homogeneous Nemotron-30B** | NVIDIA Nemotron-3.5-30B | 20 | 18 | **90.0%** | 0.930 | 312.74s |
| **Homogeneous Suite 3** | MiniMax M3 MoE | 20 | 17 | **85.0%** | 0.930 | 84.56s |
| **Heterogeneous Multi-LLM** | MiniMax + Llama90B + Nemotron + Llama11B | 20 | 18 | **90.0%** | 0.930 | 479.57s |

---

## Table 3: System Calibration & Reliability

- **Recalculated Binned ECE ($B=5$):** `0.0500`
- **Brier Score:** `0.1105`
- **Fallback Contamination Rate:** `0.0%`
- **Cognitive Self-Recovery Rate:** `88.46%` (23 recoveries / 26 initial draft rejections)
