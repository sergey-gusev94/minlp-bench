## discopt benchmark: `main` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `main` = `34169c9586`
- Test set `open-2h-discopt-core`: 12 instances, time limit 7200 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 0 | 0 |
| minlplib | 8 | 8 |
| solver | 0 | 0 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| no_incumbent | 4 | 4 |
| check_error | 0 | 0 |

Exported 2 notable solution file(s) in `notable_solutions/`: cesam2cent.base.sol, cesam2cent.cand.sol

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 12 | 12 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 7200 s): shifted geometric mean 7200.00 s → 7200.00 s, ratio **1.000**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 20.8, median 42.2, max 43.7 on 96 CPUs, from 241 samples; runnable processes min 25, median 43, max 47

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 8 | 8 |
| Mean final gap | 0.8770 | 0.4826 |
| Mean primal gap to reference | 0.4569 | 0.4204 |
| Mean dual gap to reference | 0.8701 | 0.2386 |

Candidate against base: incumbent better on 1, worse on 0, same on 7, missing in both on 4; bound better on 11, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| cesam2cent | limit | limit | 7202.05 | 7201.11 | -179.05398116011204 | -179.05398116011204 |
| powerflow0014p | limit | limit | 7200.75 | 7200.2 | 8082.581691321572 | 8082.581691321573 |
| powerflow0030p | limit | limit | 7200.59 | 7199.63 | 576.8934135772834 | 576.8934135772869 |
| powerflow0039p | limit | limit | 7200.6 | 7199.37 | 41869.051513103885 | 41869.051513103885 |
| powerflow0039r | limit | limit | 7200.61 | 7202.58 | 41869.05151310478 | 41869.05151310476 |
| transswitch0039p | limit | limit | 7200.7 | 7206.22 | 41866.12319405519 | 41866.12319405518 |
| transswitch0039r | limit | limit | 7200.87 | 7201.0 | 41866.12319226662 | 41866.12318966813 |
| waterno2_06 | limit | limit | 7201.58 | 7202.08 | 546.3455432821754 | 296.28871652265684 |
| waterno2_09 | limit | limit | 7200.55 | 7201.02 | None | None |
| waterno2_12 | limit | limit | 7200.74 | 7201.3 | None | None |
| waterno2_18 | limit | limit | 7200.77 | 7201.46 | None | None |
| waterno2_24 | limit | limit | 7201.0 | 7201.71 | None | None |

</details>
