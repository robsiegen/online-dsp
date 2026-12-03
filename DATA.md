# Certificate data

All rational numbers are stored as integers or explicit fractions. Verification uses exact arithmetic. Decimal values in status output are descriptive only.

## Main randomized profile certificate

`verify_randomized_profiles.py` contains both data and verifier. `CHARGE[b]` is the numerator of the density charge in block `b`, with denominator 10^9. For category `q=2,...,50`, `HALF[q-2]` contains the first `ceil(q/2)` probability numerators. Reflection completes the vector, counting the center once when `q` is odd. The extension to categories 51 through 400 is defined by the minima of the density charges on equal cells. The verifier checks the finite extension inequalities and the integer knapsack conditions proved in the paper.

## Refined randomized profile certificate

`profile_certificate.json` records `K`, `B`, `denominator`, `ratio`, `density_numerators`, and `half_probabilities`. Here K=49, B=16, the denominator is 10^6, and the ratio is 146929/100000. The reflection convention is the same as above.

`density_partitions.json` stores two variants under keys `50` and `35`, identifying their initial inverse interval lengths. Each class records its rational width, listed starts, and total minimum density `M`. The verifiers recompute positive-length intersections with density blocks, the minimum density per interval, disjointness, coverage, and the recurrence between successive classes. There are 71 and 86 classes, respectively.

## Deterministic marker certificates

Each `lower*.json` file specifies the target ratio `r`, marker horizon, nominal widths, rational batch masses, and a partition tree. Every internal node chooses a type and split point and has both children. Each leaf lists weighted marker tests and their rational corner witnesses. For each witness the verifier checks available certified-shorter jobs, ordinary and residual row capacities, special row patterns, and the resulting affine load bound. It then computes the weighted coefficient of every allowed marker block and checks a positive contradiction margin throughout the box.

The independent geometric argument justifying these tests is given in `best-deterministic-bound/main.pdf`. The 4/3 certificate is also fully expanded in the paper.

## Randomized lower certificate

`randomized_lower_certificate.json` contains the horizon and the list `data`. Each record specifies the parent, duration, rational batch mass, and weights on the left half of the horizon. An entry `(t,w)` assigns weight `w` to one cell; `(a,b,w)` assigns it to cells from `a` through `b-1`. Reflection assigns the same weight to cell `K-1-t`; unlisted cells have zero weight.

The verifier checks the rooted input tree and constructs the offline packings from the formulas proved in the paper. It sums descendant weights, minimizes their window sums over integer starts, and computes the exact quotient. The proof in the paper extends that integer-start minimum to arbitrary real starts.
