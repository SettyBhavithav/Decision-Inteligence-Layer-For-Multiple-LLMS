Tokens are prompt + completion as reported by the API. Latency assumes independent samples run in parallel and dependent steps run in sequence.

| group | method | calls/item | tokens/item | latency s/item | acc % |
|---|---|---|---|---|---|
| minimax-m3.1-flash | single | 1.000 | 903 | 8.570 | 100.000 |
| minimax-m3.1-flash | cot | 1.000 | 1199 | 12.570 | 83.300 |
| minimax-m3.1-flash | self_consistency | 5.000 | 5904 | 18.960 | 100.000 |
| minimax-m3.1-flash | debate | 4.000 | 5183 | 37.050 | 91.700 |
| minimax-m3.1-flash | worker_reviewer | 2.000 | 2529 | 23.770 | 100.000 |
| minimax-m3.1-flash | DILS | 6.250 | 7504 | 39.590 | 75.000 |
| mistral-large-4 | single | 1.000 | 1059 | 46.540 | 83.300 |
| mistral-large-4 | cot | 1.000 | 1173 | 48.810 | 75.000 |
| mistral-large-4 | self_consistency | 5.000 | 5528 | 60.490 | 100.000 |
| mistral-large-4 | debate | 4.000 | 5020 | 101.260 | 66.700 |
| mistral-large-4 | worker_reviewer | 2.000 | 2561 | 105.070 | 75.000 |
| mistral-large-4 | DILS | 6.580 | 7300 | 139.970 | 75.000 |
| nemotron-3-ultra | single | 1.000 | 737 | 6.540 | 100.000 |
| nemotron-3-ultra | cot | 1.000 | 913 | 10.050 | 100.000 |
| nemotron-3-ultra | self_consistency | 5.000 | 4803 | 16.460 | 100.000 |
| nemotron-3-ultra | debate | 4.000 | 4107 | 27.840 | 91.700 |
| nemotron-3-ultra | worker_reviewer | 2.000 | 2145 | 31.090 | 100.000 |
| nemotron-3-ultra | DILS | 6.170 | 5995 | 32.370 | 91.700 |
| nemotron-3.5-lightning-30b | single | 1.000 | 1006 | 5.970 | 83.300 |
| nemotron-3.5-lightning-30b | cot | 1.000 | 1244 | 7.280 | 66.700 |
| nemotron-3.5-lightning-30b | self_consistency | 5.000 | 6176 | 17.710 | 91.700 |
| nemotron-3.5-lightning-30b | debate | 4.000 | 5629 | 32.490 | 75.000 |
| nemotron-3.5-lightning-30b | worker_reviewer | 2.000 | 2892 | 17.900 | 66.700 |
| nemotron-3.5-lightning-30b | DILS | 6.580 | 8221 | 31.230 | 75.000 |
| ALL | single | 1.000 | 926 | 16.910 | 91.700 |
| ALL | cot | 1.000 | 1132 | 19.680 | 81.200 |
| ALL | self_consistency | 5.000 | 5603 | 28.410 | 97.900 |
| ALL | debate | 4.000 | 4985 | 49.660 | 81.200 |
| ALL | worker_reviewer | 2.000 | 2532 | 44.460 | 85.400 |
| ALL | DILS | 6.400 | 7255 | 60.790 | 79.200 |
