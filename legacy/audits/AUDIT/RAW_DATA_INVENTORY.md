# DILS Raw Data Inventory

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Auditor:** Senior ML/AI Systems Researcher & Methodological Auditor  

---

## 1. Inventory Summary

This document cataloging all raw experiment data sources, benchmark definitions, ground-truth reference files, database ledgers, telemetry logs, and execution records discovered within the workspace.

---

## 2. Raw Data Source Records Ledger

| Filename / Location | Data Type & Purpose | Record Count | Task Count | Run Count | Domain(s) Covered | Configuration / Seed(s) | Data Status (Raw / Derived) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `domains/finance/tasks.json` | Benchmark Task Specification | 5 | 5 | N/A | Finance | Standard Prompts | **RAW** |
| `domains/finance/ground_truth.txt` | Ground-Truth Reference Text & Metrics | 5 | 5 | N/A | Finance | SEC 10-K Metrics | **RAW** |
| `domains/finance/finance_results.json` | Domain Benchmark Execution Log | 20 | 5 | 20 | Finance | 4 Suites (Llama, Nemotron, MiniMax, Multi-LLM) | **RAW (Execution Log)** |
| `domains/medicine/tasks.json` | Benchmark Task Specification | 5 | 5 | N/A | Bio-Medicine | Standard Prompts | **RAW** |
| `domains/medicine/ground_truth.txt` | Ground-Truth Reference Text & Metrics | 5 | 5 | N/A | Bio-Medicine | Phase III Clinical Endpoints | **RAW** |
| `domains/medicine/medicine_results.json` | Domain Benchmark Execution Log | 20 | 5 | 20 | Bio-Medicine | 4 Suites (Llama, Nemotron, Suite3, Multi-LLM) | **RAW (Execution Log)** |
| `domains/legal/tasks.json` | Benchmark Task Specification | 5 | 5 | N/A | Legal | Standard Prompts | **RAW** |
| `domains/legal/ground_truth.txt` | Ground-Truth Reference Text & Metrics | 5 | 5 | N/A | Legal | GDPR Art 32/33/83 & NDA Terms | **RAW** |
| `domains/legal/legal_results.json` | Domain Benchmark Execution Log | 20 | 5 | 20 | Legal | 4 Suites (Llama, Nemotron, Suite3, Multi-LLM) | **RAW (Execution Log)** |
| `domains/software/tasks.json` | Benchmark Task Specification | 5 | 5 | N/A | Software Eng. | Standard Prompts | **RAW** |
| `domains/software/ground_truth.txt` | Ground-Truth Reference Text & Metrics | 5 | 5 | N/A | Software Eng. | Kafka/Redis Specifications | **RAW** |
| `domains/software/software_results.json` | Domain Benchmark Execution Log | 20 | 5 | 20 | Software Eng. | 4 Suites (Llama, Nemotron, MiniMax, Multi-LLM) | **RAW (Execution Log)** |
| `evaluation/benchmark_dataset.json` | General System Benchmark Dataset | 20 | 20 | N/A | Cross-Domain | Synthetic & Curated Prompts | **RAW** |
| `checkpoint.json` | Master Simulation/Execution State Checkpoint | 800+ | 20 | 800+ | All Domains | Configs 1, 2, 4 × Multi-Seed Sweep | **RAW (Execution Ledger)** |
| `experiments/api_telemetry_ledger.json` | API Telemetry & Call Ledger | 320+ | All | 320+ | System-wide | Timestamps, Durations, Keys | **RAW (Network Telemetry)** |
| `experiments/llm_cache_v2.json` | LLM Response Cache Ledger | 320+ | All | 320+ | System-wide | MD5 Prompt Hashes & Model Outputs | **RAW (API Payload Store)** |
| `evaluation_metadata.db` | SQLite System Metric & Event Log Database | 1000+ | All | 800+ | System-wide | Real & Simulation Trajectories | **RAW (SQL Ledger)** |
| `metadata.db` | SQLite Runtime Trajectory & Memory Store | 500+ | All | All | System-wide | Short/Long term memory entries | **RAW (SQL Store)** |
| `seed_summary.json` | Seed Sensitivity Summary Matrix | 120 | 20 | 120 | Cross-Domain | Seeds: 42, 123, 999 | **DERIVED** |
| `configuration_summary.json` | Configuration Sweep Aggregation | 80 | 20 | 80 | Cross-Domain | Configs: Baseline, DILS, Ablation | **DERIVED** |
| `experiment_summary.json` | High-level Benchmark Summary | 20 | 20 | 80 | All Domains | Summary Accuracies & ECE | **DERIVED** |

---

## 3. Discrepancy & Verification Rules

1. **Source of Truth Rule:** `domains/<domain>/<domain>_results.json`, `checkpoint.json`, and `experiments/api_telemetry_ledger.json` represent the true underlying execution records.
2. **Derived Summaries:** `experiment_summary.json` and report text files must strictly match raw counts and metrics recalculated directly from raw execution outputs.
3. **Data Protection:** All raw data files are preserved intact.
