Same worker answers, confidence samples and retries; only the reviewer differs (homogeneous = the worker reviews itself, heterogeneous = a model from another company reviews it).

| worker | reviewer (hetero) | method | n test | homogeneous % | heterogeneous % | diff (pp) | 95% CI (pp) | hetero-only right | homo-only right | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| minimax-m3.1-flash | nemotron-3-ultra | DILS | 549 | 80.900 | 81.100 | 0.200 | [-0.4, 0.9] | 2 | 1 | 1.000 |
| minimax-m3.1-flash | nemotron-3-ultra | worker_reviewer | 549 | 82.100 | 84.500 | 2.400 | [0.4, 4.4] | 21 | 8 | 0.024 |
| nemotron-3-ultra | step-5-preview | DILS | 549 | 87.100 | 86.900 | -0.200 | [-0.9, 0.5] | 2 | 3 | 1.000 |
| nemotron-3-ultra | step-5-preview | worker_reviewer | 549 | 86.000 | 86.300 | 0.400 | [-1.3, 2.0] | 12 | 10 | 0.832 |
| nemotron-3.5-lightning-30b | minimax-m3.1-flash | DILS | 549 | 82.000 | 82.000 | 0.000 | [0.0, 0.0] | 0 | 0 | 1.000 |
| nemotron-3.5-lightning-30b | minimax-m3.1-flash | worker_reviewer | 549 | 81.400 | 82.300 | 0.900 | [-1.5, 3.3] | 25 | 20 | 0.551 |
| step-5-preview | nemotron-3.5-lightning-30b | DILS | 548 | 85.900 | 86.100 | 0.200 | [0.0, 0.5] | 1 | 0 | 1.000 |
| step-5-preview | nemotron-3.5-lightning-30b | worker_reviewer | 548 | 86.100 | 78.500 | -7.700 | [-10.4, -5.1] | 9 | 51 | 0.000 |
