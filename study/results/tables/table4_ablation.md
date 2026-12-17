Each variant replays the same logged outputs through the real trust and decision engines with one part removed or swapped.

| variant | group | n | acc % | vs full (pp) | McNemar p vs full | calls/item | tokens/item | flagged % |
|---|---|---|---|---|---|---|---|---|
| dils_full | minimax-m3.1-flash | 549 | 80.900 | 0.000 | 1.000 | 6.690 | 5428 | 1.100 |
| dils_full | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.440 | 4641 | 2.000 |
| dils_full | nemotron-3.5-lightning-30b | 549 | 82.000 | 0.000 | 1.000 | 6.620 | 5286 | 4.700 |
| dils_full | step-5-preview | 549 | 86.000 | 0.000 | 1.000 | 6.480 | 8946 | 1.300 |
| dils_full | ALL | 2196 | 84.000 | 0.000 | 1.000 | 6.560 | 6075 | 2.300 |
| no_trust | minimax-m3.1-flash | 549 | 80.900 | 0.000 | 1.000 | 6.740 | 5450 | 1.500 |
| no_trust | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.640 | 4763 | 0.000 |
| no_trust | nemotron-3.5-lightning-30b | 549 | 82.000 | 0.000 | 1.000 | 6.750 | 5502 | 0.000 |
| no_trust | step-5-preview | 549 | 86.200 | 0.200 | 1.000 | 6.640 | 9077 | 1.300 |
| no_trust | ALL | 2196 | 84.000 | 0.000 | 1.000 | 6.690 | 6198 | 0.700 |
| no_confidence | minimax-m3.1-flash | 549 | 80.700 | -0.200 | 1.000 | 6.740 | 5478 | 0.000 |
| no_confidence | nemotron-3-ultra | 549 | 86.500 | -0.500 | 0.508 | 6.360 | 4563 | 0.000 |
| no_confidence | nemotron-3.5-lightning-30b | 549 | 81.800 | -0.200 | 1.000 | 6.630 | 5296 | 0.000 |
| no_confidence | step-5-preview | 549 | 86.700 | 0.700 | 0.424 | 6.420 | 8582 | 0.000 |
| no_confidence | ALL | 2196 | 83.900 | -0.000 | 1.000 | 6.540 | 5980 | 0.000 |
| no_verification | minimax-m3.1-flash | 549 | 80.900 | 0.000 | 1.000 | 6.280 | 4989 | 1.100 |
| no_verification | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.170 | 4311 | 2.000 |
| no_verification | nemotron-3.5-lightning-30b | 549 | 82.100 | 0.200 | 1.000 | 6.280 | 4896 | 2.200 |
| no_verification | step-5-preview | 549 | 86.200 | 0.200 | 1.000 | 6.220 | 8531 | 1.300 |
| no_verification | ALL | 2196 | 84.100 | 0.100 | 0.625 | 6.240 | 5682 | 1.600 |
| no_retry | minimax-m3.1-flash | 549 | 80.100 | -0.700 | 0.289 | 6.410 | 5130 | 1.100 |
| no_retry | nemotron-3-ultra | 549 | 86.000 | -1.100 | 0.146 | 6.250 | 4359 | 2.000 |
| no_retry | nemotron-3.5-lightning-30b | 549 | 81.600 | -0.400 | 0.815 | 6.240 | 4793 | 4.700 |
| no_retry | step-5-preview | 549 | 87.100 | 1.100 | 0.238 | 6.260 | 8021 | 1.300 |
| no_retry | ALL | 2196 | 83.700 | -0.300 | 0.504 | 6.290 | 5576 | 2.300 |
| decision_rule_based | minimax-m3.1-flash | 549 | 80.900 | 0.000 | 1.000 | 6.750 | 5475 | 0.000 |
| decision_rule_based | nemotron-3-ultra | 549 | 87.100 | 0.000 | 1.000 | 6.440 | 4646 | 0.000 |
| decision_rule_based | nemotron-3.5-lightning-30b | 549 | 82.000 | 0.000 | 1.000 | 6.670 | 5446 | 0.000 |
| decision_rule_based | step-5-preview | 549 | 86.300 | 0.400 | 0.688 | 6.730 | 9304 | 0.000 |
| decision_rule_based | ALL | 2196 | 84.100 | 0.100 | 0.727 | 6.650 | 6218 | 0.000 |
| decision_weighted | minimax-m3.1-flash | 549 | 80.900 | 0.000 | 1.000 | 6.220 | 4950 | 0.000 |
| decision_weighted | nemotron-3-ultra | 549 | 87.200 | 0.200 | 1.000 | 6.150 | 4251 | 0.000 |
| decision_weighted | nemotron-3.5-lightning-30b | 549 | 82.000 | 0.000 | 1.000 | 6.410 | 5201 | 0.000 |
| decision_weighted | step-5-preview | 549 | 86.300 | 0.400 | 0.727 | 6.200 | 8499 | 0.000 |
| decision_weighted | ALL | 2196 | 84.100 | 0.100 | 0.629 | 6.250 | 5725 | 0.000 |
| trust_bayesian | minimax-m3.1-flash | 549 | 81.100 | 0.200 | 1.000 | 6.640 | 5408 | 0.200 |
| trust_bayesian | nemotron-3-ultra | 549 | 87.200 | 0.200 | 1.000 | 6.440 | 4655 | 0.400 |
| trust_bayesian | nemotron-3.5-lightning-30b | 549 | 82.000 | 0.000 | 1.000 | 6.600 | 5321 | 1.800 |
| trust_bayesian | step-5-preview | 549 | 86.200 | 0.200 | 1.000 | 6.470 | 8916 | 0.700 |
| trust_bayesian | ALL | 2196 | 84.100 | 0.100 | 0.250 | 6.540 | 6075 | 0.800 |
