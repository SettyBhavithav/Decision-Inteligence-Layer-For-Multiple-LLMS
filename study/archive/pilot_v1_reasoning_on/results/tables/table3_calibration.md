Confidence = share of 5 sampled solutions that agree with the worker's answer. Calibrator (Platt) fitted on the separate calibration split. AUROC is unchanged by a monotone calibrator.

| model | dataset | n | CoT acc % | ECE raw | ECE calibrated | Brier raw | Brier calibrated | AUROC |
|---|---|---|---|---|---|---|---|---|
| minimax-m3.1-flash | gsm8k | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| minimax-m3.1-flash | hotpotqa | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| minimax-m3.1-flash | mmlu | 3 | 33.300 | 0.067 | 0.067 | 0.013 | 0.013 | 1.000 |
| minimax-m3.1-flash | humaneval | 3 | 100.000 | 0.200 | 0.200 | 0.120 | 0.120 | nan |
| mistral-large-4 | gsm8k | 3 | 66.700 | 0.067 | 0.067 | 0.013 | 0.013 | 1.000 |
| mistral-large-4 | hotpotqa | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| mistral-large-4 | mmlu | 3 | 66.700 | 0.067 | 0.067 | 0.013 | 0.013 | 1.000 |
| mistral-large-4 | humaneval | 3 | 66.700 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| nemotron-3-ultra | gsm8k | 3 | 100.000 | 0.133 | 0.133 | 0.053 | 0.053 | nan |
| nemotron-3-ultra | hotpotqa | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| nemotron-3-ultra | mmlu | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| nemotron-3-ultra | humaneval | 3 | 100.000 | 0.067 | 0.067 | 0.013 | 0.013 | nan |
| nemotron-3.5-lightning-30b | gsm8k | 3 | 66.700 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| nemotron-3.5-lightning-30b | hotpotqa | 3 | 100.000 | 0.000 | 0.000 | 0.000 | 0.000 | nan |
| nemotron-3.5-lightning-30b | mmlu | 3 | 66.700 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| nemotron-3.5-lightning-30b | humaneval | 3 | 33.300 | 0.067 | 0.067 | 0.013 | 0.013 | 1.000 |
