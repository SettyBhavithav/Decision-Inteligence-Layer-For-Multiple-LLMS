How the real decision engine routed test items, and how accurate the final answer was in each route.

| group | decision | n | share % | final acc % in this bucket |
|---|---|---|---|---|
| minimax-m3.1-flash | ACCEPT | 8 | 66.700 | 100.000 |
| minimax-m3.1-flash | REGENERATE | 3 | 25.000 | 0.000 |
| minimax-m3.1-flash | REJECT | 1 | 8.300 | 100.000 |
| mistral-large-4 | ACCEPT | 5 | 41.700 | 100.000 |
| mistral-large-4 | REGENERATE | 3 | 25.000 | 33.300 |
| mistral-large-4 | RETRY | 1 | 8.300 | 0.000 |
| mistral-large-4 | VERIFY | 3 | 25.000 | 100.000 |
| nemotron-3-ultra | ACCEPT | 10 | 83.300 | 100.000 |
| nemotron-3-ultra | REGENERATE | 1 | 8.300 | 0.000 |
| nemotron-3-ultra | VERIFY | 1 | 8.300 | 100.000 |
| nemotron-3.5-lightning-30b | ACCEPT | 5 | 41.700 | 100.000 |
| nemotron-3.5-lightning-30b | REGENERATE | 4 | 33.300 | 25.000 |
| nemotron-3.5-lightning-30b | VERIFY | 3 | 25.000 | 100.000 |
| ALL | ACCEPT | 28 | 58.300 | 100.000 |
| ALL | REGENERATE | 11 | 22.900 | 18.200 |
| ALL | REJECT | 1 | 2.100 | 100.000 |
| ALL | RETRY | 1 | 2.100 | 0.000 |
| ALL | VERIFY | 7 | 14.600 | 100.000 |
