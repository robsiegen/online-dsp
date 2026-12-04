# Online demand strip packing: computational supplement

Exact data and reproducible calculations accompanying **Algorithms and Lower Bounds for Online Demand Strip Packing**, by Paul Hesse, Klaus Jansen, Rob van Stee, and Corinna Wambsganz.

The [repository documentation](best-deterministic-bound/main.pdf), with its [LaTeX source](best-deterministic-bound/main.tex), explains all current results, their assumptions, the supporting data and verifiers, and their relationship to the paper. It also gives the detailed proof of the stronger deterministic lower bound **1.3445154**. That proof is additional to the paper, which contains a self-contained **4/3** proof. Earlier constructions remain here as historical calculations.

## Reproduce the calculations

Use Python 3.9 or later, without `-O`. Only the standard library is needed; no optimizer or third-party package is required. From the repository root:

```text
python verify_all.py
```

The runner stops if any verification fails. It verifies the current **1.469308** randomized upper bound, all lower-bound certificates, and the independent arithmetic/profile checks. Add `--historical` to also verify the earlier upper-bound constructions.

| Calculation | Exact data and verifier | Verified result |
| --- | --- | --- |
| Current randomized upper bound | `python/profile_certificate.json`, `python/verify_main_profiles.py` | Ratio 1.469308; 8,519 core checks and 351 equal-cell extension categories |
| Deterministic marker bounds | `python/lower_check.py` and `python/lower*.json` | Best ratio 6722577/5000000; 24 cases, 2,035 tests |
| Randomized asymptotic lower bound | `python/randomized_lower_certificate.json`, `python/verify_randomized_lower.py` | 926 nodes, 3,099 offline row configurations; ratio strictly between 1.315072694203 and 1.315072694204 |
| Independent arithmetic and profile checks | `python/verify_upper_bounds_independently.py` | Rational logarithm enclosures, affine envelopes, deterministic remainder constants, and separate exact checks of the core profiles and equal-cell extension |

For only the strongest deterministic lower bound:

```text
python python/lower_check.py python/lower_seven_refined.json
```

Add `--cases` to print the individual boxes and their contradiction margins. The code recomputes feasible corner packings, covers every branch of the partition, and checks strict positive rational margins. Numerical search output is not accepted as a proof.

## Data and scope

[DATA.md](DATA.md) explains the record formats and their relation to the mathematical proof. [VERIFICATION.md](VERIFICATION.md) records the verified counts and constants. `MANIFEST.sha256` identifies the exact files in this snapshot.

The current randomized algorithm gives an asymptotic guarantee for demands in `(0,1]`, against an oblivious adversary:

```text
E ALG <= 1.469308 OPT + 2 sqrt(802 OPT) + 3243177/26065.
```

It uses independent random placements for durations greater than `1/401` and deterministic shelves for shorter jobs. The 48 stored probability vectors cover categories `q=2,...,49`; categories `q=50,...,400` use one formula based on minimum density charges in equal cells. The current algorithm does not use the historical bounding-interval families.

The probability data are unchanged. The new verifier checks the equal-cell extension and uses `Q=400`. The `ratio` field in the shared JSON file is the **core profile bound** `146929/100000`; adding the extension allowance `9/500000` gives the current algorithm's coefficient `1.469308`. The JSON field `Q=899` belongs to the historical construction and is not used by the current verifier.

To check just this result, run:

```text
python python/verify_main_profiles.py
```

The deterministic lower-bound certificates concern unit demands and adaptive adversaries. The randomized lower-bound certificate is a fixed input family for an oblivious adversary. These are different competitive measures.

The programs check finite arithmetic claims. The reductions from online algorithms or adversaries to those claims are proved in the paper and the standalone lower-bound note; running the programs does not replace those analytical arguments.

## Historical upper-bound constructions

`python/verify_randomized_profiles.py` retains the earlier 1.47 construction, with error `2 sqrt(802 OPT) + 3243177/26065`. `python/verify_profile_improvement.py` and `python/density_partitions.json` retain the 1.46929 constructions using 71 or 86 bounding-interval families, with errors `20 sqrt(OPT) + 104` and `2 sqrt(70 OPT) + 119`, respectively. These constructions are not needed to reproduce the current paper's randomized algorithm. To verify them as well as the current results, run `python verify_all.py --historical`.

## Historical marker certificates

`lower4_3.json` records an earlier computer-assisted 4/3 construction. The paper now gives a different, self-contained hand proof that does not depend on this certificate. `lower43_32.json` and `lower255.json` record earlier four- and seven-batch certificates. `lower_three_refined.json`, `lower_four_refined.json`, and `lower_seven_refined.json` give ratios 1.335, 1.34378, and 1.3445154. The default marker verifier checks all six. Only the best computer-assisted bound is developed in the separate note.

## Building the repository documentation

From `best-deterministic-bound`, run `tectonic -X compile main.tex --outdir .`, or use the standard LaTeX/BibTeX sequence. The document gives an overview of the repository's results and verification procedures, followed by the full marker framework and seven-batch lower-bound proof.

## Citation

Use [CITATION.bib](CITATION.bib) for an authorless `@misc` reference compatible with standard BibTeX styles such as `plain`. It cites the fixed repository version [0eb5cae](https://github.com/robsiegen/online-dsp/tree/0eb5cae974c361ddeb59b76f68f664c7f95cfae7), which contains the revised documentation, code, and data. The later citation-metadata commit does not change those results.

`CITATION.cff` supplies the same commit, version, date, and URL for citation tools; Paul Hesse's given name is corrected there. GitHub's generated software entry may use `@software`; use `CITATION.bib` with styles that do not define that entry type.
