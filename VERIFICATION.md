# Verification record

The current checks and optional historical checks passed on 4 December 2026 (`python verify_all.py --historical`). Verification uses exact arithmetic and no optimizer.

| Certificate | Cases | Tests / row configurations | Guarantee |
| --- | ---: | ---: | --- |
| Current core profile | 8,519 | 369,238 search nodes | Core bound 146929/100000 |
| Current equal-cell extension | 351 categories (50 through 400) | Exact cell minima and normalized probabilities | Extra coefficient at most 9/500000; final coefficient 1.469308 |
| Historical 1.47 profile | 8,867 | 347,297 search nodes | 147/100 |
| Marker 4/3 | 1 | 9 | Margin 389/19845 |
| Marker 43/32 | 5 | 79 | Margin > 47/10000 |
| Earlier seven-batch marker | 24 | 2,035 | Ratio 268903/200000; margin > 1/5000 |
| Refined three-batch marker | 1 | 9 | Ratio 267/200; margin > 1/50000 |
| Refined four-batch marker | 5 | 79 | Ratio 67189/50000; margin > 1/1250 |
| Refined seven-batch marker | 24 | 2,035 | Ratio 6722577/5000000; margin > 1/100000 |
| Randomized lower | 926 input nodes | 3,099 rows | 1.315072694203 < ratio < 1.315072694204 |

For the current algorithm, `eta=1604/1617` and the tiny-job additive constant is `3243177/26065`. The expected-deviation term is `2 sqrt(802 OPT)`. The category-50 excess is exactly `226505753/12749819000000 < 9/500000`. Categories 51 through 400 require no extra profile charge. The independent checker separately verifies the 8,519 core cases, the equal-cell extension, the final coefficient, and the remainder constants.

The historical deterministic profile extensions have exact additive errors 1831829/17625 < 104 (71 families) and 2096204/17625 < 119 (86 families). With `--historical`, the independent checker also verifies these interval families. Logarithmic bounds, affine envelopes, and nested-grid constants remain part of its default checks.
