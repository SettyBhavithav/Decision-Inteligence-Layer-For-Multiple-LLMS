Tokens are prompt + completion as reported by the API. Latency assumes independent samples run in parallel and dependent steps run in sequence.

| group | method | calls/item | tokens/item | latency s/item | acc % |
|---|---|---|---|---|---|
| minimax-m3.1-flash | single | 1.000 | 657 | 2.820 | 67.400 |
| minimax-m3.1-flash | cot | 1.000 | 770 | 5.000 | 80.000 |
| minimax-m3.1-flash | self_consistency | 5.000 | 3926 | 10.910 | 80.000 |
| minimax-m3.1-flash | debate | 4.000 | 3645 | 12.000 | 80.500 |
| minimax-m3.1-flash | worker_reviewer | 2.000 | 1670 | 8.490 | 82.100 |
| minimax-m3.1-flash | DILS | 6.690 | 5428 | 18.680 | 80.900 |
| nemotron-3-ultra | single | 1.000 | 541 | 1.820 | 77.400 |
| nemotron-3-ultra | cot | 1.000 | 671 | 4.650 | 86.300 |
| nemotron-3-ultra | self_consistency | 5.000 | 3375 | 8.890 | 88.200 |
| nemotron-3-ultra | debate | 4.000 | 3366 | 11.010 | 86.700 |
| nemotron-3-ultra | worker_reviewer | 2.000 | 1478 | 7.680 | 86.000 |
| nemotron-3-ultra | DILS | 6.440 | 4641 | 16.150 | 87.100 |
| nemotron-3.5-lightning-30b | single | 1.000 | 541 | 0.890 | 63.900 |
| nemotron-3.5-lightning-30b | cot | 1.000 | 752 | 2.870 | 81.800 |
| nemotron-3.5-lightning-30b | self_consistency | 5.000 | 3774 | 5.570 | 81.600 |
| nemotron-3.5-lightning-30b | debate | 4.000 | 3737 | 6.350 | 80.900 |
| nemotron-3.5-lightning-30b | worker_reviewer | 2.000 | 1894 | 6.750 | 81.400 |
| nemotron-3.5-lightning-30b | DILS | 6.620 | 5286 | 10.480 | 82.000 |
| step-5-preview | single | 1.000 | 957 | 34.700 | 87.800 |
| step-5-preview | cot | 1.000 | 1261 | 41.710 | 87.200 |
| step-5-preview | self_consistency | 5.000 | 6347 | 60.820 | 86.700 |
| step-5-preview | debate | 4.000 | 6012 | 112.270 | 86.200 |
| step-5-preview | worker_reviewer | 2.000 | 2667 | 85.800 | 86.000 |
| step-5-preview | DILS | 6.480 | 8946 | 137.700 | 86.000 |
| ALL | single | 1.000 | 674 | 10.060 | 74.100 |
| ALL | cot | 1.000 | 863 | 13.560 | 83.800 |
| ALL | self_consistency | 5.000 | 4355 | 21.550 | 84.100 |
| ALL | debate | 4.000 | 4190 | 35.410 | 83.600 |
| ALL | worker_reviewer | 2.000 | 1927 | 27.180 | 83.900 |
| ALL | DILS | 6.560 | 6075 | 45.750 | 84.000 |
