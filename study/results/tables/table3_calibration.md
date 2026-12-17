Confidence = share of 5 sampled solutions that agree with the worker's answer. Calibrator (Platt) fitted on the separate calibration split. AUROC is unchanged by a monotone calibrator.

| model | dataset | n | CoT acc % | ECE raw | ECE calibrated | Brier raw | Brier calibrated | AUROC |
|---|---|---|---|---|---|---|---|---|
| minimax-m3.1-flash | gsm8k | 150 | 94.700 | 0.056 | 0.026 | 0.057 | 0.051 | 0.721 |
| minimax-m3.1-flash | hotpotqa | 150 | 64.000 | 0.292 | 0.078 | 0.286 | 0.206 | 0.638 |
| minimax-m3.1-flash | mmlu | 150 | 77.300 | 0.091 | 0.058 | 0.093 | 0.090 | 0.840 |
| minimax-m3.1-flash | humaneval | 99 | 85.900 | 0.309 | 0.070 | 0.315 | 0.126 | 0.663 |
| nemotron-3-ultra | gsm8k | 150 | 95.300 | 0.041 | 0.007 | 0.041 | 0.042 | 0.633 |
| nemotron-3-ultra | hotpotqa | 150 | 68.700 | 0.164 | 0.087 | 0.179 | 0.160 | 0.745 |
| nemotron-3-ultra | mmlu | 150 | 89.300 | 0.081 | 0.033 | 0.079 | 0.081 | 0.676 |
| nemotron-3-ultra | humaneval | 99 | 94.900 | 0.253 | 0.012 | 0.227 | 0.048 | 0.670 |
| nemotron-3.5-lightning-30b | gsm8k | 150 | 92.700 | 0.036 | 0.011 | 0.042 | 0.041 | 0.799 |
| nemotron-3.5-lightning-30b | hotpotqa | 150 | 64.700 | 0.231 | 0.046 | 0.280 | 0.222 | 0.604 |
| nemotron-3.5-lightning-30b | mmlu | 150 | 84.000 | 0.105 | 0.057 | 0.125 | 0.119 | 0.759 |
| nemotron-3.5-lightning-30b | humaneval | 99 | 87.900 | 0.295 | 0.075 | 0.286 | 0.105 | 0.756 |
| step-5-preview | gsm8k | 150 | 96.000 | 0.027 | 0.000 | 0.027 | 0.038 | 0.827 |
| step-5-preview | hotpotqa | 150 | 66.000 | 0.261 | 0.084 | 0.269 | 0.211 | 0.641 |
| step-5-preview | mmlu | 150 | 93.300 | 0.064 | 0.079 | 0.061 | 0.060 | 0.683 |
| step-5-preview | humaneval | 99 | 97.000 | 0.404 | 0.001 | 0.364 | 0.029 | 0.597 |
