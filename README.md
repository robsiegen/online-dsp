# Online demand strip packing: computational supplement

Exact data and reproducible calculations accompanying **Algorithms and Lower Bounds for Online Demand Strip Packing**, by Paul H. Hesse, Klaus Jansen, Rob van Stee, and Corinna Wambsganz.

The paper contains the complete deterministic asymptotic lower-bound proof of **4/3**. The stronger computer-assisted bound **1.3445154** is documented separately in [the explanatory note](best-deterministic-bound/main.pdf), with its [LaTeX source](best-deterministic-bound/main.tex) and exact certificate below. The intermediate marker bounds remain here as historical calculations, rather than separate results in the paper.

## Reproduce the calculations

Use Python 3.9 or later, without `-O`. Only the standard library is needed; no optimizer or third-party package is required. From the repository root:

```text
python verify_all.py
```

The runner stops if any verification fails. It verifies all accepted profile and lower-bound certificates, then runs the independent arithmetic/profile checker.

| Calculation | Exact data and verifier | Verified result |
| --- | --- | --- |
| Main randomized profiles | `python/verify_randomized_profiles.py` (data included) | Ratio 147/100; 8,867 checks |
| Refined randomized profiles | `python/profile_certificate.json`, `python/verify_profile_improvement.py` | Ratio 146929/100000; 8,519 checks |
| Deterministic intermediate-duration placements | `python/density_partitions.json`, checked by the profile verifier | 71 families with deterministic error below 104; alternative 86 families below 119 |
| Deterministic marker bounds | `python/lower_check.py` and `python/lower*.json` | Best ratio 6722577/5000000; 24 cases, 2,035 tests |
| Randomized asymptotic lower bound | `python/randomized_lower_certificate.json`, `python/verify_randomized_lower.py` | 926 nodes, 3,099 offline row configurations; ratio strictly between 1.315072694203 and 1.315072694204 |
| Independent arithmetic and profile checks | `python/verify_upper_bounds_independently.py` | Rational logarithm enclosures, affine envelopes, deterministic remainder constants, and a separate exact profile verification |

For only the strongest deterministic lower bound:

```text
python python/lower_check.py python/lower_seven_refined.json
```

Add `--cases` to print the individual boxes and their contradiction margins. The code recomputes feasible corner packings, covers every branch of the partition, and checks strict positive rational margins. Numerical search output is not accepted as a proof.

## Data and scope

[DATA.md](DATA.md) explains the record formats and their relation to the mathematical proof. [VERIFICATION.md](VERIFICATION.md) records the verified counts and constants. `MANIFEST.sha256` identifies the exact files in this snapshot.

The two randomized upper bounds are asymptotic guarantees for demands in `(0,1]`, against an oblivious adversary. The 1.47 construction has error `2 sqrt(802 OPT) + 3243177/26065`. The 1.46929 refinement has error `20 sqrt(OPT) + 104`; its alternative has error `2 sqrt(70 OPT) + 119`.

The deterministic lower-bound certificates concern unit demands and adaptive adversaries. The randomized lower-bound certificate is a fixed input family for an oblivious adversary. These are different competitive measures.

The programs check finite arithmetic claims. The reductions from online algorithms or adversaries to those claims are proved in the paper and the standalone lower-bound note; running the programs does not replace those analytical arguments.

## Historical marker certificates

`lower4_3.json` is an optional check of the paper's hand proof. `lower43_32.json` and `lower255.json` record earlier four- and seven-batch certificates. `lower_three_refined.json`, `lower_four_refined.json`, and `lower_seven_refined.json` give ratios 1.335, 1.34378, and 1.3445154. The default marker verifier checks all six. Only the best computer-assisted bound is developed in the separate note.

## Building the explanatory note

From `best-deterministic-bound`, run `tectonic -X compile main.tex --outdir .`, or use the standard LaTeX/BibTeX sequence. The note includes the full marker framework, seven-batch parameters, and the exact verification procedure.

## Citation

The repository includes `CITATION.cff` metadata. When preparing a public citation, identify the exact commit or release used and provide an accessible archive or repository URL.
