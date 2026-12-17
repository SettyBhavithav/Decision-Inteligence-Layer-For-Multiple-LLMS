Confidence from 3 samples instead of 5. DILS-3 has its own calibrators, fitted on the calibration split.

| method | n | acc % | calls/item | tokens/item | accepted % | acc. of accepted % | vs default (pp) | p vs default | vs SC-5 (pp) | 95% CI vs SC-5 | p vs SC-5 | vs SC-3 (pp) | p vs SC-3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DILS-3 (3 samples, default thresholds) | 2196 | 84.000 | 4.560 | 4367 | 45.100 | 95.200 | 0.000 | 1.000 | -0.100 | [-1.0, 0.7] | 0.842 | 0.300 | 0.624 |
| DILS-3 (3 samples, tuned thresholds) | 2196 | 84.100 | 4.390 | 4183 | 62.500 | 94.000 | 0.100 | 0.625 | -0.000 | [-0.9, 0.8] | 1.000 | 0.400 | 0.484 |
| Self-consistency, 5 samples | 2196 | 84.100 | 5.000 | 4355 |  |  |  |  |  |  |  |  |  |
| Self-consistency, 3 samples | 2196 | 83.700 | 3.000 | 2616 |  |  |  |  |  |  |  |  |  |
| CoT | 2196 | 83.800 | 1.000 |  |  |  |  |  |  |  |  |  |  |
