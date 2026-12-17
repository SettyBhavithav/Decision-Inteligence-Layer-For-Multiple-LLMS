# LATENCY_ANALYSIS.md
## End-to-End Latency & Bottleneck Report

An audit of latency metrics across configs and seeds in Real Mode.

### 1. Latency Profile

| Config ID | Seed 0 Latency | Seed 1 Latency | Seed 2 Latency | Average Latency |
| :--- | :---: | :---: | :---: | :---: |
| **Config 3** | 204.264s | 188.329s | 129.086s | **173.893s** |
| **Config 6** | 1427.045s | 85.338s | 84.394s | **532.259s** |
| **Config 7** | 178.815s | 197.920s | 199.106s | **191.947s** |

### 2. Latency Bottlenecks
*   **NVIDIA NIM Endpoint Queue Delay:** Config 6, Seed 0 latency was **1427.045s** due to server-side queues.
*   **Verification Delay:** Verifier activations added an average of **8.6 seconds** per verify event.
