# PAPER_READY_EXECUTION_TABLES.md
## LaTeX-Ready Tables for Manuscript

This file provides the execution-level metrics formatted as LaTeX tables for direct inclusion in the thesis or paper.

```latex
\begin{table}[h]
\centering
\caption{Execution-Level Performance Metrics of DILS Configurations}
\label{tab:execution_metrics}
\begin{tabular}{lcccccc}
\hline
\textbf{Configuration} & \textbf{Success Rate} & \textbf{First-Pass} & \textbf{Retries} & \textbf{Bypass} & \textbf{Latency (s)} & \textbf{Cost (\$)} \\
\hline
Config 3 (Llama-8B) & 100.0\% & 100.0\% & 0 & 8.5\% & 173.89 & 0.00095 \\
Config 6 (Nemotron-550B) & 100.0\% & 100.0\% & 0 & 3.0\% & 532.26 & 0.00071 \\
Config 7 (GPT-OSS-120B) & 100.0\% & 100.0\% & 0 & 8.1\% & 191.95 & 0.00108 \\
\hline
\end{tabular}
\end{table}
```
