# Broad MINLP performance study, 9–10 October 2026

This record measures discopt on a broad MINLPLib panel, finds where time and
robustness are lost, and changes the solver where the losses are largest. It
also develops a theory of certified augmented-Lagrangian exclusion regions. The
earlier [8 October study](../research-20261008-discopt/README.md) concentrated
on a few small models; its results remain a resource.

The solver changes are on the discopt branch `perf/broad-20261009` (final
measured revision `78da2b55`; documentation `c69c6773`). The development report
is `discopt/docs/performance-research/developments.pdf`, built from the LaTeX
sources beside it. Part I covers this study; Part II keeps the earlier record.
The [stop checkpoint](STOP-CHECKPOINT.md) records the final state.

## Final result

Original discopt (`f19baae1`) against the final revision (`78da2b55`). The
panel has 692 models, the limit is 60 s, settings are defaults, and the two arms
ran at the same time with 8 workers each. Records are in `bench/runs/fin-{orig,final}`.

| | original | final |
| --- | ---: | ---: |
| Solved | 414 | **496** |
| Limit with a gap | 213 | 156 |
| No feasible point | 42 | 20 |
| No dual bound | 19 | 18 |
| Error or hard kill | 4 | 2 |
| Wrong results | 0 | 0 |
| Shifted geometric mean, 410 common solves | 2.61 s | 1.41 s |
| Shifted geometric mean, all models (unsolved at ≥ 60 s) | 10.56 s | 5.76 s |
| Total time (unsolved at 60 s) | 19,287 s | 13,978 s |
| Runs longer than 70 s | 20 | 2 |

The final revision gains 86 solves and loses 4:

- ex8_2_1b, waternd1 and clay0305m certify more slowly on the new routes.
- ex14_2_5 (optimum 0) misses the absolute tolerance after an incumbent repair,
  so the publication guard correctly withdraws its certificate.

## Benchmark

- **Panel:** every MINLPLib instance with at most 100 variables and an `.nl`
  file, 692 instances in total ([panel100.txt](bench/panel100.txt)). The files
  were downloaded from minlplib.org on 9 October 2026 with `instancedata.csv`.
- **Runs:** each instance runs in its own process with a 60 s limit and a hard
  kill ([run_panel.py](bench/run_panel.py)).
- **Classification** ([analyze.py](bench/analyze.py)):
  - `solved`: status `optimal` with an objective within `1e-6 + 1e-4|ref|` of
    the MINLPLib reference.
  - `WRONG`: a dual bound beyond the reference primal value, or a false claim of
    optimality.
- **Paired comparisons** ([compare.py](bench/compare.py)) report status flips,
  wrong results, and the shifted geometric mean time (shift 1 s).
- **Measurement code is frozen** before each A/B, so later rebuilds cannot
  change a running comparison. Timings are indicative because the machine was
  shared; solve counts are the primary evidence.

## Diagnosis of the baseline

From the profiled baseline ([base60-prof.csv](bench/base60-prof.csv)):

1. **The dual bound was the bottleneck.** 169 of 217 limit instances already
   had a near-optimal incumbent; 172 had a dual gap above 10 %.
2. **The native Rust kernel was about 200 times faster per node than the Python
   tree, but declined most unsolved models.** The Python tree spent about 90 %
   of its time rebuilding relaxations.
3. **On solved models, time went to work around the search:** NLP seeding and
   multistart, relaxation building, root OBBT.
4. **Inside the kernel, node LPs took over 90 % of the time.**

## Solver changes (all in `perf/broad-20261009`)

| Change | Default | Evidence (no wrong result anywhere) |
| --- | --- | --- |
| Close native nodes whose assembled bounds cross | on | 180 native: 142 → 146 solved |
| Probe the native tree 1 s before NLP seeding (`DISCOPT_NATIVE_PROBE_FIRST`) | on | 180 native: time ×0.59 |
| Native kernel uses the documented abs-OR-rel gap test (`DISCOPT_NATIVE_GAP_DISJUNCTION`) | on | 180 native: 145 → 147, time ×0.91 |
| Certified-pair publication fixes | on | [certification-fixes.md](certification-fixes.md): 84 → 93 |
| Convex-route fixes (three flags) | on | [convex-route.md](convex-route.md): 139 convex, 109 → 122 |
| HiGHS node LPs in the native kernel (`DISCOPT_NATIVE_LP`) | on | [highs-node-lp.md](highs-node-lp.md): 180 native 146 → 157, time ×0.55; 127 slow 2 → 21 |
| Binary polynomial route (`DISCOPT_BINARY_POLY`) | on | [binary-poly.md](binary-poly.md): 65 family 18 → 43, control unchanged |
| Wider native coverage and kernel cuts (`DISCOPT_NATIVE_EXT`) | on | [native-coverage.md](native-coverage.md): 692 panel 424 → 436, time ×0.80 |
| Certified AL exclusion regions (`DISCOPT_AL_BOUND`) | off (opt-in) | [al/implementation.md](al/implementation.md): neutral at default tolerance; tight tolerance hydro 46,011 → 6,271 nodes |

## Theory

[al/theory.md](al/theory.md) (revision 3) develops certified augmented-Lagrangian
exclusion regions. The PHR augmented Lagrangian lies below the objective on
feasible points. If it is certified convex on a region `N`, one tangent gives a
rigorous bound for every node box inside `N`. At a regular optimum (LICQ,
strict complementarity, SOSC) and for each fixed penalty, this bound is exact on
every box in a neighbourhood. Under explicit assumptions the endgame therefore
needs a number of nodes that does not grow as the tolerance shrinks. A
multiplier error costs only a quadratic amount of bound.

Independent adversarial review (GPT-6-Sol, maximum reasoning):

- **[Round 1](al/review-sol-r1.md):** two claims of the first draft were false
  (a ρ-uniform neighbourhood, and a `1/(2ρ)` multiplier loss). They are corrected.
- **[Round 2](al/review-sol-r2.md):** confirmed the corrected theory, and found
  two floating-point defects in the implementation.
- **[Round 3](al/review-sol-r3.md):** found one more defect (an overflowing
  penalty denominator).
- **[Round 4](al/review-sol-r4.md):** found three more (NaN masking, an
  overflowing curvature, a non-finite start).

All six defects are fixed, each with a regression test. Novelty is limited to
the node-level use inside LP-based spatial B&B, the corrected local statements,
and the measurement; the ingredients are due to Rockafellar (1974), Neumaier
(2004, Theorem 15.1) and Birgin, Floudas and Martínez (2010).

## Negative results

- An exhaustive split-point rule did not help; the native stalls were the
  crossed-bound defect.
- Reliability branching (raw or envelope-normalized pseudocosts) lost to the
  default largest-gap rule: 113 or 133 solved, against 142, on 180 native
  models.
- The AL bound is neutral at the default tolerance, because cluster nodes stay
  wide in some coordinates.

## Literature

All literature work used GPT Luna at maximum reasoning:

- [literature-dual-bound-survey.md](literature-dual-bound-survey.md): exclusion
  regions, the cluster problem, branching, node strengthening;
- [literature-binary-polynomial.md](literature-binary-polynomial.md): binary
  polynomial optimization and LABS.

New papers were added to the local knowledge base with `$lit`, for example
Crama, Hansen and Jaumard (1990).
