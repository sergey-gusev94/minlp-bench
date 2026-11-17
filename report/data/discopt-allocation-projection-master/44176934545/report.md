## discopt benchmark: `cd917894c95226b10436187dd5abba754bc9987b` vs `cd917894c95226b10436187dd5abba754bc9987b`

- Base: `cd917894c95226b10436187dd5abba754bc9987b` = `cd917894c9`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Candidate: `cd917894c95226b10436187dd5abba754bc9987b` = `cd917894c9`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1', 'DISCOPT_ALLOCATION_PROJECTION_MASTER': '1'}`
- Test set `discopt-allocation-projection-master-step2`: 9 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 7 | 7 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 449.47 s → 453.45 s, ratio **1.009**
- Finished by both (2): 160.41 s → 167.17 s, ratio **1.040**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 0.999, p10 0.993, p90 1.005 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.2, median 17.0, max 18.2 on 96 CPUs, from 21 samples; runnable processes min 10, median 19, max 23

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

7 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.6625 | 0.2907 |
| Mean primal gap to reference | 0.2857 | 0.2857 |
| Mean dual gap to reference | 0.4681 | 0.0080 |

Candidate against base: incumbent better on 0, worse on 0, same on 5, missing in both on 2; bound better on 5, worse on 2, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 9 instances at 600 s (shift 10 s): 2 finished by both, 7 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.040 (band 0.017), nodes 1.000, LP iterations unknown, seconds saved -10.3
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 5 (squfl020-050, squfl025-025persp, squfl025-040, squfl025-040persp, squfl040-080persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: squfl010-025, squfl010-025persp, squfl010-040, squfl010-040persp, squfl010-080, squfl010-080persp, squfl015-060, squfl015-060persp, squfl015-080, squfl015-080persp, squfl020-040, squfl020-040persp, squfl020-050persp, squfl020-150persp, squfl025-025, squfl025-030, squfl025-030persp, squfl030-100persp, squfl030-150persp

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 9 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| squfl020-050 | limit | limit | 601.64 | 603.39 | 230.2021495400441 | 230.2021495400441 |
| squfl020-150 | solved | solved | 348.7 | 353.65 | 557.8486499733871 | 557.8486499733871 |
| squfl025-025persp | limit | limit | 600.42 | 600.44 | None | None |
| squfl025-040 | limit | limit | 601.72 | 604.1 | 197.33388124194352 | 197.33388124194352 |
| squfl025-040persp | limit | limit | 600.49 | 600.48 | None | None |
| squfl030-100 | solved | solved | 70.96 | 76.31 | 363.09384831999535 | 363.09384831999535 |
| squfl030-150 | limit | limit | 616.38 | 626.94 | 430.5765521404233 | 430.5765521404233 |
| squfl040-080 | limit | limit | 608.17 | 612.25 | 263.89916131127245 | 263.89916131127245 |
| squfl040-080persp | limit | limit | 33.46 | 38.57 | 263.8987604378152 | 263.8987604378152 |

</details>
