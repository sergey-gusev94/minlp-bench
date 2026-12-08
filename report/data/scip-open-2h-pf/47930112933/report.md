## scip benchmark: `main` vs `main`

- Base: `main` = `206c28f5d0`
- Candidate: `main` = `206c28f5d0`, options `{'separating/frustratedcycles/cuts': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `open-2h-scip-pf`: 12 instances, time limit 7200 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 1 | 1 |
| minlplib | 0 | 0 |
| solver | 10 | 10 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| no_incumbent | 1 | 1 |
| check_error | 0 | 0 |

Unfinished solves with conservative reported objective (`obj_eval` strictly better than reported primal bound):

| Instance | Arm | Status | Tier | Reported obj | Evaluated obj |
|---|---|---|---|---:|---:|
| cesam2cent | base | time_limit | solver | -535.94200959685 | -599.9049299751946 |
| cesam2cent | cand | time_limit | solver | -82.6458028755933 | -108.90419695689631 |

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
- Server load: 1-minute load average min 5.2, median 30.1, max 43.2 on 96 CPUs, from 241 samples; runnable processes min 9, median 31, max 54

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 11 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 11 | 11 |
| Mean final gap | 0.1941 | 0.2939 |
| Mean primal gap to reference | 0.1010 | 0.1286 |
| Mean dual gap to reference | 0.1749 | 0.2072 |

Candidate against base: incumbent better on 0, worse on 4, same on 7, missing in both on 1; bound better on 7, worse on 4, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| cesam2cent | limit | limit | 7210.56 | 7212.52 | -535.94200959685 | -82.6458028755933 |
| chimera_selby-c16-01 | limit | limit | 7200.27 | 7200.54 | 664.5 | 443.1 |
| powerflow0014p | limit | limit | 7206.99 | 7207.87 | 8082.58168128224 | 8082.58168089794 |
| powerflow0030p | limit | limit | 7205.43 | 7205.72 | 576.893409348692 | 576.893409319271 |
| powerflow0039p | limit | limit | 7204.23 | 7203.4 | 41869.0514591932 | 41869.0514591932 |
| powerflow0039r | limit | limit | 7203.23 | 7204.01 | 41869.0514657623 | 41869.0514657624 |
| powerflow0118p | limit | limit | 7201.46 | 7201.47 | 129657.089779589 | 129657.089779589 |
| powerflow0118r | limit | limit | 7200.89 | 7200.85 | 129657.089810278 | 129657.089810281 |
| powerflow0300p | limit | limit | 7200.75 | 7200.74 | None | None |
| transswitch0014p | limit | limit | 7211.69 | 7219.94 | 8082.86735994733 | 8108.49447651535 |
| transswitch0039p | limit | limit | 7205.8 | 7207.11 | 41905.1987226131 | 42094.6780778051 |
| transswitch0039r | limit | limit | 7203.01 | 7201.78 | 41869.0514658356 | 41869.0514658259 |

</details>
