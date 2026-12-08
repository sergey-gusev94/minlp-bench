## scip benchmark: `main` vs `main`

- Base: `main` = `206c28f5d0`
- Candidate: `main` = `206c28f5d0`, options `{'presolving/locationallocation/enabled': 'TRUE', 'presolving/booleanlowreach/largelevelcap': 'TRUE'}`
- Test set `open-600s-scip-off`: 10 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 1 | 1 |
| minlplib | 0 | 0 |
| solver | 9 | 9 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| check_error | 0 | 0 |

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 10 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sporttournament46  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 543.48 s, ratio **0.907**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.3, median 24.1, max 24.5 on 96 CPUs, from 21 samples; runnable processes min 10, median 25, max 27

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 9 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.7453 | 0.1631 |
| Mean primal gap to reference | 0.0034 | 0.0102 |
| Mean dual gap to reference | 0.7449 | 0.1551 |

Candidate against base: incumbent better on 1, worse on 6, same on 2, missing in both on 0; bound better on 9, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

<details><summary>All 10 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sfacloc1_2_80 | limit | limit | 601.05 | 601.19 | 12.7747953915117 | 13.0590303826621 |
| sfacloc1_2_90 | limit | limit | 601.67 | 601.3 | 17.96141328132 | 17.9967499878925 |
| sfacloc1_2_95 | limit | limit | 603.16 | 601.51 | 18.8500700342628 | 18.8500698815178 |
| sfacloc1_3_80 | limit | limit | 600.83 | 600.74 | 8.52305791714805 | 8.64363361702271 |
| sfacloc1_3_90 | limit | limit | 601.14 | 600.91 | 11.6436961402568 | 11.712072233571 |
| sfacloc1_3_95 | limit | limit | 601.34 | 600.96 | 12.3024940455053 | 12.3024938961813 |
| sfacloc1_4_80 | limit | limit | 600.84 | 600.86 | 7.93943900839076 | 8.15524324184599 |
| sfacloc1_4_90 | limit | limit | 601.06 | 601.14 | 10.6177296574255 | 10.485043593301 |
| sfacloc1_4_95 | limit | limit | 601.44 | 601.06 | 11.184110574947 | 11.2293144233439 |
| sporttournament46 | limit | solved | 600.12 | 220.69 | 1014.0 | 1034.0 |

</details>
