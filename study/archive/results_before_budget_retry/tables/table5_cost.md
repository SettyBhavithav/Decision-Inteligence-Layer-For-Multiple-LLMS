Tokens are prompt + completion as reported by the API. Latency assumes independent samples run in parallel and dependent steps run in sequence.

| group | method | calls/item | tokens/item | latency s/item | acc % |
|---|---|---|---|---|---|
| minimax-m3.1-flash | single | 1.000 | 657 | 2.820 | 67.400 |
| minimax-m3.1-flash | cot | 1.000 | 770 | 5.000 | 80.000 |
| minimax-m3.1-flash | self_consistency | 5.000 | 3917 | 10.730 | 80.000 |
| minimax-m3.1-flash | debate | 4.000 | 3674 | 12.010 | 80.700 |
| minimax-m3.1-flash | worker_reviewer | 2.000 | 1670 | 8.490 | 82.100 |
| minimax-m3.1-flash | DILS | 6.680 | 5413 | 18.470 | 81.100 |
| nemotron-3-ultra | single | 1.000 | 541 | 1.820 | 77.400 |
| nemotron-3-ultra | cot | 1.000 | 671 | 4.650 | 86.300 |
| nemotron-3-ultra | self_consistency | 5.000 | 3375 | 8.890 | 88.200 |
| nemotron-3-ultra | debate | 4.000 | 3366 | 11.010 | 86.700 |
| nemotron-3-ultra | worker_reviewer | 2.000 | 1478 | 7.680 | 86.000 |
| nemotron-3-ultra | DILS | 6.440 | 4633 | 16.090 | 87.100 |
| nemotron-3.5-lightning-30b | single | 1.000 | 541 | 0.890 | 63.900 |
| nemotron-3.5-lightning-30b | cot | 1.000 | 730 | 2.540 | 81.200 |
| nemotron-3.5-lightning-30b | self_consistency | 5.000 | 3656 | 4.910 | 81.600 |
| nemotron-3.5-lightning-30b | debate | 4.000 | 3726 | 5.870 | 80.900 |
| nemotron-3.5-lightning-30b | worker_reviewer | 2.000 | 1811 | 5.630 | 80.900 |
| nemotron-3.5-lightning-30b | DILS | 6.640 | 5163 | 9.190 | 81.600 |
| step-5-preview | single | 1.000 | 857 | 31.720 | 86.300 |
| step-5-preview | cot | 1.000 | 1100 | 37.140 | 84.900 |
| step-5-preview | self_consistency | 5.000 | 5497 | 49.100 | 86.300 |
| step-5-preview | debate | 4.000 | 5116 | 91.600 | 83.100 |
| step-5-preview | worker_reviewer | 2.000 | 2343 | 75.620 | 84.900 |
| step-5-preview | DILS | 6.520 | 7721 | 115.910 | 81.200 |
| ALL | single | 1.000 | 649 | 9.310 | 73.800 |
| ALL | cot | 1.000 | 818 | 12.330 | 83.100 |
| ALL | self_consistency | 5.000 | 4111 | 18.410 | 84.000 |
| ALL | debate | 4.000 | 3971 | 30.120 | 82.800 |
| ALL | worker_reviewer | 2.000 | 1825 | 24.360 | 83.500 |
| ALL | DILS | 6.570 | 5732 | 39.910 | 82.700 |
