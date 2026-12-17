Confidence = share of 5 sampled solutions that agree with the worker's answer. Calibrator (Platt) fitted on the separate calibration split. AUROC is unchanged by a monotone calibrator.

| model | dataset | n | CoT acc % | ECE raw | ECE calibrated | Brier raw | Brier calibrated | AUROC |
|---|---|---|---|---|---|---|---|---|
| minimax-m3.1-flash | gsm8k | 150 | 94.700 | 0.055 | 0.038 | 0.057 | 0.059 | 0.719 |
| minimax-m3.1-flash | hotpotqa | 150 | 64.000 | 0.292 | 0.078 | 0.286 | 0.206 | 0.638 |
| minimax-m3.1-flash | mmlu | 150 | 77.300 | 0.084 | 0.044 | 0.090 | 0.087 | 0.854 |
| minimax-m3.1-flash | humaneval | 99 | 85.900 | 0.309 | 0.070 | 0.315 | 0.126 | 0.663 |
| nemotron-3-ultra | gsm8k | 150 | 95.300 | 0.041 | 0.007 | 0.041 | 0.042 | 0.633 |
| nemotron-3-ultra | hotpotqa | 150 | 68.700 | 0.164 | 0.087 | 0.179 | 0.160 | 0.745 |
| nemotron-3-ultra | mmlu | 150 | 89.300 | 0.081 | 0.033 | 0.079 | 0.081 | 0.676 |
| nemotron-3-ultra | humaneval | 99 | 94.900 | 0.253 | 0.012 | 0.227 | 0.048 | 0.670 |
| nemotron-3.5-lightning-30b | gsm8k | 150 | 92.000 | 0.035 | 0.010 | 0.042 | 0.041 | 0.817 |
| nemotron-3.5-lightning-30b | hotpotqa | 150 | 64.700 | 0.231 | 0.046 | 0.280 | 0.222 | 0.604 |
| nemotron-3.5-lightning-30b | mmlu | 150 | 82.700 | 0.099 | 0.043 | 0.121 | 0.117 | 0.779 |
| nemotron-3.5-lightning-30b | humaneval | 99 | 87.900 | 0.295 | 0.075 | 0.286 | 0.105 | 0.756 |
| step-5-preview | gsm8k | 150 | 96.000 | 0.033 | 0.025 | 0.026 | 0.035 | 0.824 |
| step-5-preview | hotpotqa | 150 | 65.300 | 0.245 | 0.079 | 0.260 | 0.208 | 0.646 |
| step-5-preview | mmlu | 150 | 88.700 | 0.061 | 0.032 | 0.056 | 0.059 | 0.836 |
| step-5-preview | humaneval | 99 | 91.900 | 0.378 | 0.029 | 0.338 | 0.069 | 0.768 |
