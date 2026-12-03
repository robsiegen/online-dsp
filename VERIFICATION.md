# Verification record

All checks passed on 3 December 2026. Verification uses exact arithmetic and no optimizer.

| Certificate | Cases | Tests / row configurations | Guarantee |
| --- | ---: | ---: | --- |
| Main profile | 8,867 | 347,297 search nodes | 147/100 |
| Refined profile | 8,519 | 369,238 search nodes | 146929/100000 |
| Marker 4/3 | 1 | 9 | Margin 389/19845 |
| Marker 43/32 | 5 | 79 | Margin > 47/10000 |
| Earlier seven-batch marker | 24 | 2,035 | Ratio 268903/200000; margin > 1/5000 |
| Refined three-batch marker | 1 | 9 | Ratio 267/200; margin > 1/50000 |
| Refined four-batch marker | 5 | 79 | Ratio 67189/50000; margin > 1/1250 |
| Refined seven-batch marker | 24 | 2,035 | Ratio 6722577/5000000; margin > 1/100000 |
| Randomized lower | 926 input nodes | 3,099 rows | 1.315072694203 < ratio < 1.315072694204 |

The deterministic profile extensions have exact additive errors 1831829/17625 < 104 (71 families) and 2096204/17625 < 119 (86 families). The independent checker separately verifies refined profile cases, interval families, logarithmic bounds, affine envelopes, and nested-grid constants.
