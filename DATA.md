# Certificate data

All rational numbers are stored as integers or explicit fractions. Verification uses exact arithmetic. Decimal values in status output are descriptive only.

## Current randomized algorithm: 1.469308

`python/profile_certificate.json` supplies the 16 density charges and 48 probability vectors used by `python/verify_main_profiles.py`. Here `K=49`, `B=16`, and `denominator=1000000`. The integer `density_numerators[b]` divided by this denominator is the density charge on the half-open block `[b/16,(b+1)/16)`.

For category `q=2,...,49`, consisting of durations `1/(q+1) < w <= 1/q`, `half_probabilities[q-2]` contains the first `ceil(q/2)` probability numerators. Reflection completes the vector, counting the center once when `q` is odd. Divide each entry by the common denominator. With the resulting probability, choose anchor `a` and place the job at `a*(1-w)/(q-1)`.

The JSON field `ratio=146929/100000` is the bound in the finite core profile criterion, not the final coefficient of the current algorithm. Its historical field `Q=899` is not used by the current verifier. The current parameters are `Q=400`, `B=16`, `c=21/20`, and tiny-duration threshold `1/401`.

For categories `q=50,...,400`, divide the horizon into cells `[a/q,(a+1)/q)`. On each cell take the minimum density charge over blocks with positive-length intersection, then normalize these minima by their sum. This formula supplies all remaining probability vectors. The function `equal_cell_minima` returns their integer weights; divide each weight by the sum of the returned weights to obtain its probability. No additional probability table or bounding-interval family is required.

The verifier checks all 8,519 finite core inequalities and all 351 extension categories. It also checks the constants in the paper's shorter extension argument: total variation `38071/20000`, the sufficient threshold `q>=59`, the positive margin `32741/125000` for categories 51 through 58, and the category-50 sum `12749819/250000`. The extra profile charge is less than `9/500000`, so the final coefficient is exactly `146929/100000 + 9/500000 = 1.469308`. With `Q=400`, the remainder is `2 sqrt(802 OPT) + 3243177/26065`.

`python/verify_upper_bounds_independently.py` checks the core inequalities with a separate knapsack implementation. It computes the exceptional extension categories by explicit rational intersections and checks the total-variation bound for every remaining category through 400.

## Historical randomized upper bounds

`python/verify_randomized_profiles.py` contains both data and verifier for the earlier 1.47 construction. Its density and probability numerators have denominator `10^9`, its table covers categories 2 through 50, and its equal-cell extension covers categories 51 through 400.

`python/verify_profile_improvement.py` uses the shared `profile_certificate.json` with the historical value `Q=899` and `python/density_partitions.json`. The latter stores two variants under keys `50` and `35`, identifying their initial inverse interval lengths. Each class records its rational width, listed starts, and total minimum density `M`. The verifiers recompute positive-length intersections with density blocks, the minimum density per interval, disjointness, coverage, and the recurrence between successive classes. There are 71 and 86 classes, respectively. These data are retained for reproducibility and are optional (`python verify_all.py --historical`).

## Deterministic marker certificates

Each `lower*.json` file specifies the target ratio `r`, marker horizon, nominal widths, rational batch masses, and a partition tree. Every internal node chooses a type and split point and has both children. Each leaf lists weighted marker tests and their rational corner witnesses. For each witness the verifier checks available certified-shorter jobs, ordinary and residual row capacities, special row patterns, and the resulting affine load bound. It then computes the weighted coefficient of every allowed marker block and checks a positive contradiction margin throughout the box.

The independent geometric argument justifying these tests is given in `best-deterministic-bound/main.pdf`. The historical `lower4_3.json` certificate is distinct from the current paper's self-contained 4/3 hand proof.

## Randomized lower certificate

`randomized_lower_certificate.json` contains the horizon and the list `data`. Each record specifies the parent, duration, rational batch mass, and weights on the left half of the horizon. An entry `(t,w)` assigns weight `w` to one cell; `(a,b,w)` assigns it to cells from `a` through `b-1`. Reflection assigns the same weight to cell `K-1-t`; unlisted cells have zero weight.

The verifier checks the rooted input tree and constructs the offline packings from the formulas proved in the paper. It sums descendant weights, minimizes their window sums over integer starts, and computes the exact quotient. The proof in the paper extends that integer-start minimum to arbitrary real starts.
