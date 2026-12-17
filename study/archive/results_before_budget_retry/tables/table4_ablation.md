Each variant replays the same logged outputs through the real trust and decision engines with one part removed or swapped.

| variant | group | n | acc % | vs full (pp) | McNemar p vs full | calls/item | tokens/item | flagged % |
|---|---|---|---|---|---|---|---|---|
| dils_full | minimax-m3.1-flash | 549 | 81.100 | 0.000 | 1.000 | 6.680 | 5413 | 1.100 |
| dils_full | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.440 | 4633 | 2.000 |
| dils_full | nemotron-3.5-lightning-30b | 549 | 81.600 | 0.000 | 1.000 | 6.640 | 5163 | 4.700 |
| dils_full | step-5-preview | 549 | 81.200 | 0.000 | 1.000 | 6.520 | 7721 | 1.100 |
| dils_full | ALL | 2196 | 82.700 | 0.000 | 1.000 | 6.570 | 5732 | 2.200 |
| no_trust | minimax-m3.1-flash | 549 | 80.900 | -0.200 | 1.000 | 6.740 | 5442 | 1.500 |
| no_trust | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.640 | 4755 | 0.000 |
| no_trust | nemotron-3.5-lightning-30b | 549 | 81.600 | 0.000 | 1.000 | 6.750 | 5343 | 0.000 |
| no_trust | step-5-preview | 549 | 81.400 | 0.200 | 1.000 | 6.410 | 7581 | 1.100 |
| no_trust | ALL | 2196 | 82.700 | 0.000 | 1.000 | 6.640 | 5780 | 0.600 |
| no_confidence | minimax-m3.1-flash | 549 | 80.700 | -0.400 | 0.625 | 6.740 | 5472 | 0.000 |
| no_confidence | nemotron-3-ultra | 549 | 86.500 | -0.500 | 0.508 | 6.360 | 4563 | 0.000 |
| no_confidence | nemotron-3.5-lightning-30b | 549 | 81.200 | -0.400 | 0.500 | 6.670 | 5204 | 0.000 |
| no_confidence | step-5-preview | 549 | 84.300 | 3.100 | 0.001 | 6.700 | 7712 | 0.000 |
| no_confidence | ALL | 2196 | 83.200 | 0.500 | 0.154 | 6.620 | 5738 | 0.000 |
| no_verification | minimax-m3.1-flash | 549 | 80.900 | -0.200 | 1.000 | 6.280 | 4981 | 1.100 |
| no_verification | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.170 | 4303 | 2.000 |
| no_verification | nemotron-3.5-lightning-30b | 549 | 81.800 | 0.200 | 1.000 | 6.280 | 4763 | 2.200 |
| no_verification | step-5-preview | 549 | 81.400 | 0.200 | 1.000 | 6.290 | 7378 | 1.100 |
| no_verification | ALL | 2196 | 82.800 | 0.000 | 1.000 | 6.260 | 5356 | 1.600 |
| no_retry | minimax-m3.1-flash | 549 | 80.100 | -0.900 | 0.125 | 6.400 | 5116 | 1.100 |
| no_retry | nemotron-3-ultra | 549 | 86.000 | -1.100 | 0.146 | 6.250 | 4359 | 2.000 |
| no_retry | nemotron-3.5-lightning-30b | 549 | 80.900 | -0.700 | 0.481 | 6.260 | 4654 | 4.700 |
| no_retry | step-5-preview | 549 | 84.700 | 3.500 | 0.001 | 6.230 | 6937 | 1.100 |
| no_retry | ALL | 2196 | 82.900 | 0.200 | 0.712 | 6.280 | 5267 | 2.200 |
| decision_rule_based | minimax-m3.1-flash | 549 | 80.900 | -0.200 | 1.000 | 6.760 | 5473 | 0.000 |
| decision_rule_based | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.440 | 4638 | 0.000 |
| decision_rule_based | nemotron-3.5-lightning-30b | 549 | 81.600 | 0.000 | 1.000 | 6.690 | 5299 | 0.000 |
| decision_rule_based | step-5-preview | 549 | 81.100 | -0.200 | 1.000 | 6.540 | 7772 | 0.000 |
| decision_rule_based | ALL | 2196 | 82.700 | -0.100 | 0.727 | 6.610 | 5795 | 0.000 |
| decision_weighted | minimax-m3.1-flash | 549 | 80.900 | -0.200 | 1.000 | 6.220 | 4945 | 0.000 |
| decision_weighted | nemotron-3-ultra | 549 | 87.200 | 0.200 | 1.000 | 6.150 | 4251 | 0.000 |
| decision_weighted | nemotron-3.5-lightning-30b | 549 | 81.400 | -0.200 | 1.000 | 6.420 | 5057 | 0.000 |
| decision_weighted | step-5-preview | 549 | 82.300 | 1.100 | 0.031 | 6.250 | 7298 | 0.000 |
| decision_weighted | ALL | 2196 | 83.000 | 0.200 | 0.267 | 6.260 | 5388 | 0.000 |
| trust_bayesian | minimax-m3.1-flash | 549 | 81.100 | 0.000 | 1.000 | 6.640 | 5399 | 0.200 |
| trust_bayesian | nemotron-3-ultra | 549 | 87.200 | 0.200 | 1.000 | 6.440 | 4646 | 0.400 |
| trust_bayesian | nemotron-3.5-lightning-30b | 549 | 81.600 | 0.000 | 1.000 | 6.620 | 5189 | 1.800 |
| trust_bayesian | step-5-preview | 549 | 81.200 | 0.000 | 1.000 | 6.520 | 7718 | 0.200 |
| trust_bayesian | ALL | 2196 | 82.800 | 0.000 | 1.000 | 6.560 | 5738 | 0.600 |
