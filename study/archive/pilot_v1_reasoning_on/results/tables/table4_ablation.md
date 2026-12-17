Each variant replays the same logged outputs through the real trust and decision engines with one part removed or swapped.

| variant | group | n | acc % | vs full (pp) | McNemar p vs full | calls/item | tokens/item | flagged % |
|---|---|---|---|---|---|---|---|---|
| dils_full | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.250 | 7504 | 8.300 |
| dils_full | mistral-large-4 | 12 | 75.000 | 0.000 | 1.000 | 6.580 | 7300 | 0.000 |
| dils_full | nemotron-3-ultra | 12 | 91.700 | 0.000 | 1.000 | 6.170 | 5995 | 0.000 |
| dils_full | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.580 | 8221 | 0.000 |
| dils_full | ALL | 48 | 79.200 | 0.000 | 1.000 | 6.400 | 7255 | 2.100 |
| no_trust | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.330 | 7571 | 0.000 |
| no_trust | mistral-large-4 | 12 | 83.300 | 8.300 | 1.000 | 6.420 | 7199 | 0.000 |
| no_trust | nemotron-3-ultra | 12 | 91.700 | 0.000 | 1.000 | 6.170 | 5995 | 0.000 |
| no_trust | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.330 | 7883 | 0.000 |
| no_trust | ALL | 48 | 81.200 | 2.100 | 1.000 | 6.310 | 7162 | 0.000 |
| no_confidence | minimax-m3.1-flash | 12 | 50.000 | -25.000 | 0.250 | 6.920 | 8455 | 8.300 |
| no_confidence | mistral-large-4 | 12 | 25.000 | -50.000 | 0.031 | 7.000 | 8229 | 0.000 |
| no_confidence | nemotron-3-ultra | 12 | 66.700 | -25.000 | 0.250 | 7.000 | 7121 | 0.000 |
| no_confidence | nemotron-3.5-lightning-30b | 12 | 33.300 | -41.700 | 0.062 | 7.000 | 8942 | 0.000 |
| no_confidence | ALL | 48 | 43.800 | -35.400 | 0.000 | 6.980 | 8187 | 2.100 |
| no_verification | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.250 | 7504 | 8.300 |
| no_verification | mistral-large-4 | 12 | 75.000 | 0.000 | 1.000 | 6.330 | 7111 | 0.000 |
| no_verification | nemotron-3-ultra | 12 | 91.700 | 0.000 | 1.000 | 6.080 | 5827 | 0.000 |
| no_verification | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.330 | 7883 | 0.000 |
| no_verification | ALL | 48 | 79.200 | 0.000 | 1.000 | 6.250 | 7082 | 2.100 |
| no_retry | minimax-m3.1-flash | 12 | 83.300 | 8.300 | 1.000 | 6.000 | 7103 | 8.300 |
| no_retry | mistral-large-4 | 12 | 75.000 | 0.000 | 1.000 | 6.250 | 6890 | 0.000 |
| no_retry | nemotron-3-ultra | 12 | 100.000 | 8.300 | 1.000 | 6.080 | 5884 | 0.000 |
| no_retry | nemotron-3.5-lightning-30b | 12 | 66.700 | -8.300 | 1.000 | 6.250 | 7758 | 0.000 |
| no_retry | ALL | 48 | 81.200 | 2.100 | 1.000 | 6.150 | 6909 | 2.100 |
| decision_rule_based | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.420 | 7713 | 0.000 |
| decision_rule_based | mistral-large-4 | 12 | 83.300 | 8.300 | 1.000 | 6.580 | 7303 | 0.000 |
| decision_rule_based | nemotron-3-ultra | 12 | 100.000 | 8.300 | 1.000 | 6.170 | 5998 | 0.000 |
| decision_rule_based | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.580 | 8177 | 0.000 |
| decision_rule_based | ALL | 48 | 83.300 | 4.200 | 0.500 | 6.440 | 7298 | 0.000 |
| decision_weighted | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.250 | 7504 | 0.000 |
| decision_weighted | mistral-large-4 | 12 | 83.300 | 8.300 | 1.000 | 6.250 | 7008 | 0.000 |
| decision_weighted | nemotron-3-ultra | 12 | 100.000 | 8.300 | 1.000 | 6.000 | 5716 | 0.000 |
| decision_weighted | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.330 | 7883 | 0.000 |
| decision_weighted | ALL | 48 | 83.300 | 4.200 | 0.500 | 6.210 | 7028 | 0.000 |
| trust_bayesian | minimax-m3.1-flash | 12 | 75.000 | 0.000 | 1.000 | 6.250 | 7504 | 8.300 |
| trust_bayesian | mistral-large-4 | 12 | 75.000 | 0.000 | 1.000 | 6.580 | 7300 | 0.000 |
| trust_bayesian | nemotron-3-ultra | 12 | 91.700 | 0.000 | 1.000 | 6.170 | 5995 | 0.000 |
| trust_bayesian | nemotron-3.5-lightning-30b | 12 | 75.000 | 0.000 | 1.000 | 6.580 | 8221 | 0.000 |
| trust_bayesian | ALL | 48 | 79.200 | 0.000 | 1.000 | 6.400 | 7255 | 2.100 |
