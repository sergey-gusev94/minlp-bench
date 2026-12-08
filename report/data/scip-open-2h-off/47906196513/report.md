## scip benchmark: `main` vs `main`

- Base: `main` = `206c28f5d0`
- Candidate: `main` = `206c28f5d0`, options `{'separating/sharedscalar/enabled': 'TRUE', 'separating/frustratedcycles/cuts': 'TRUE'}`
- Test set `open-2h-scip-off`: 12 instances, time limit 7200 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 5 | 5 |
| minlplib | 2 | 2 |
| solver | 5 | 5 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| check_error | 0 | 0 |

Exported 8 notable solution file(s) in `notable_solutions/`: waterno2_09.base.sol, waterno2_09.cand.sol, waterno2_12.base.sol, waterno2_12.cand.sol, waterno2_18.base.sol, waterno2_18.cand.sol, waterno2_24.base.sol, waterno2_24.cand.sol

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
- Server load: 1-minute load average min 5.4, median 29.1, max 29.4 on 96 CPUs, from 241 samples; runnable processes min 13, median 30, max 39

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.1542 | 0.1351 |
| Mean primal gap to reference | 0.0381 | 0.0247 |
| Mean dual gap to reference | 0.1351 | 0.1292 |

Candidate against base: incumbent better on 6, worse on 3, same on 3, missing in both on 0; bound better on 9, worse on 3, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| btest14 | limit | limit | 7216.4 | 7219.78 | -59.8174982378294 | -59.8174982378379 |
| chimera_selby-c16-02 | limit | limit | 7200.24 | 7200.23 | 519.000000000001 | 657.800000000002 |
| chimera_selby-c8-onc8-01 | limit | limit | 7200.12 | 7200.18 | 177.2 | 174.9 |
| chimera_selby-c8-onc8-02 | limit | limit | 7200.14 | 7200.12 | 169.0 | 169.7 |
| ex8_4_2 | limit | limit | 7206.98 | 7212.39 | 0.485151581232568 | 0.485151584956162 |
| sporttournament48 | limit | limit | 7200.13 | 7200.11 | 1142.0 | 1132.0 |
| sporttournament50 | limit | limit | 7200.17 | 7200.12 | 1174.0 | 1174.0 |
| waterno2_06 | limit | limit | 7218.91 | 7220.38 | 285.019619579181 | 283.251490414008 |
| waterno2_09 | limit | limit | 7209.91 | 7211.72 | 910.76026959085 | 906.231376416093 |
| waterno2_12 | limit | limit | 7206.85 | 7205.65 | 2200.90936581409 | 2218.65200215149 |
| waterno2_18 | limit | limit | 7203.67 | 7203.24 | 5131.21680129201 | 5063.27184246111 |
| waterno2_24 | limit | limit | 7202.43 | 7202.39 | 7065.37076643056 | 7029.31707360463 |

</details>
