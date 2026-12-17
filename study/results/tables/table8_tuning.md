Decision thresholds tuned on the calibration split (pooled over models) and evaluated on the test split.

| method | n | acc % | calls/item | tokens/item | accepted % | acc. of accepted % | vs default (pp) | p vs default | vs SC-5 (pp) | 95% CI vs SC-5 | p vs SC-5 | vs SC-3 (pp) | p vs SC-3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DILS (5 samples, default thresholds) | 2196 | 84.000 | 6.560 | 6075 | 43.900 | 95.600 | 0.000 | 1.000 | -0.100 | [-1.0, 0.7] | 0.841 | 0.300 | 0.621 |
| DILS (5 samples, tuned thresholds) | 2196 | 84.100 | 6.370 | 5880 | 62.400 | 93.900 | 0.100 | 0.375 | 0.000 | [-0.9, 0.9] | 1.000 | 0.400 | 0.426 |
| DILS (5 samples, tuned for cost) | 2196 | 84.100 | 6.370 | 5867 | 62.100 | 94.000 | 0.100 | 0.500 | -0.000 | [-0.9, 0.8] | 1.000 | 0.400 | 0.484 |
| Self-consistency, 5 samples | 2196 | 84.100 | 5.000 | 4355 |  |  |  |  |  |  |  |  |  |
