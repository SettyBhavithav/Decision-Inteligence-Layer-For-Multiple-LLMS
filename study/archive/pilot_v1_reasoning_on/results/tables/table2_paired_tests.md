Paired comparison on identical test items. Bootstrap CI of the accuracy difference; exact McNemar test.

| group | baseline | n | DILS % | baseline % | diff (pp) | 95% CI (pp) | DILS-only right | baseline-only right | McNemar p | Holm p |
|---|---|---|---|---|---|---|---|---|---|---|
| minimax-m3.1-flash | single | 12 | 75.000 | 100.000 | -25.000 | [-50.0, 0.0] | 0 | 3 | 0.250 | 1.000 |
| minimax-m3.1-flash | cot | 12 | 75.000 | 83.300 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| minimax-m3.1-flash | self_consistency | 12 | 75.000 | 100.000 | -25.000 | [-50.0, 0.0] | 0 | 3 | 0.250 | 1.000 |
| minimax-m3.1-flash | debate | 12 | 75.000 | 91.700 | -16.700 | [-41.7, 0.0] | 0 | 2 | 0.500 | 1.000 |
| minimax-m3.1-flash | worker_reviewer | 12 | 75.000 | 100.000 | -25.000 | [-50.0, 0.0] | 0 | 3 | 0.250 | 1.000 |
| mistral-large-4 | single | 12 | 75.000 | 83.300 | -8.300 | [-41.7, 25.0] | 2 | 3 | 1.000 | 1.000 |
| mistral-large-4 | cot | 12 | 75.000 | 75.000 | 0.000 | [-25.0, 25.0] | 1 | 1 | 1.000 | 1.000 |
| mistral-large-4 | self_consistency | 12 | 75.000 | 100.000 | -25.000 | [-50.0, 0.0] | 0 | 3 | 0.250 | 1.000 |
| mistral-large-4 | debate | 12 | 75.000 | 66.700 | 8.300 | [0.0, 25.0] | 1 | 0 | 1.000 | 1.000 |
| mistral-large-4 | worker_reviewer | 12 | 75.000 | 75.000 | 0.000 | [-25.0, 25.0] | 1 | 1 | 1.000 | 1.000 |
| nemotron-3-ultra | single | 12 | 91.700 | 100.000 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| nemotron-3-ultra | cot | 12 | 91.700 | 100.000 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| nemotron-3-ultra | self_consistency | 12 | 91.700 | 100.000 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| nemotron-3-ultra | debate | 12 | 91.700 | 91.700 | 0.000 | [0.0, 0.0] | 0 | 0 | 1.000 | 1.000 |
| nemotron-3-ultra | worker_reviewer | 12 | 91.700 | 100.000 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b | single | 12 | 75.000 | 83.300 | -8.300 | [-25.0, 0.0] | 0 | 1 | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b | cot | 12 | 75.000 | 66.700 | 8.300 | [0.0, 25.0] | 1 | 0 | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b | self_consistency | 12 | 75.000 | 91.700 | -16.700 | [-41.7, 0.0] | 0 | 2 | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b | debate | 12 | 75.000 | 75.000 | 0.000 | [0.0, 0.0] | 0 | 0 | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b | worker_reviewer | 12 | 75.000 | 66.700 | 8.300 | [0.0, 25.0] | 1 | 0 | 1.000 | 1.000 |
| ALL | single | 48 | 79.200 | 91.700 | -12.500 | [-25.0, 0.0] | 2 | 8 | 0.109 | 1.000 |
| ALL | cot | 48 | 79.200 | 81.200 | -2.100 | [-10.4, 6.2] | 2 | 3 | 1.000 | 1.000 |
| ALL | self_consistency | 48 | 79.200 | 97.900 | -18.800 | [-31.2, -8.3] | 0 | 9 | 0.004 | 0.098 |
| ALL | debate | 48 | 79.200 | 81.200 | -2.100 | [-8.3, 4.2] | 1 | 2 | 1.000 | 1.000 |
| ALL | worker_reviewer | 48 | 79.200 | 85.400 | -6.200 | [-16.7, 4.2] | 2 | 5 | 0.453 | 1.000 |
