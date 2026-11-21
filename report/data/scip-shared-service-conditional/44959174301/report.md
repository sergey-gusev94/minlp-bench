## scip benchmark: `7e615452fd7a8dbb058a5487feb0422b56390cd5` vs `7e615452fd7a8dbb058a5487feb0422b56390cd5`

- Base: `7e615452fd7a8dbb058a5487feb0422b56390cd5` = `7e615452fd`, options `{'separating/sharedservice/enabled': 'FALSE', 'separating/sharedservice/conditionalonly': 'TRUE'}`
- Candidate: `7e615452fd7a8dbb058a5487feb0422b56390cd5` = `7e615452fd`, options `{'separating/sharedservice/enabled': 'TRUE', 'separating/sharedservice/conditionalonly': 'TRUE'}`
- Test set `affected/scip-shared-service-conditional`: 13 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 6 | 7 |
| unverified | 0 | 0 |
| limit | 7 | 6 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sssd25-04persp  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 10.04 s → 8.01 s, ratio **0.816**
- Finished by both (6): 0.50 s → 0.50 s, ratio **1.000**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.6, median 10.2, max 12.9 on 96 CPUs, from 3 samples; runnable processes min 9, median 18, max 18

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.1790 | 0.0070 |
| Mean primal gap to reference | 0.0032 | 0.0028 |
| Mean dual gap to reference | 0.1764 | 0.0042 |

Candidate against base: incumbent better on 5, worse on 1, same on 0, missing in both on 0; bound better on 6, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 13 instances at 60 s (shift 1 s): 6 finished by both, 6 unfinished by both
- Clear gains: 1 (sssd25-04persp)
- Clear gains by family: sssd 1; seconds saved on them: at least 56.7
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.999 (band 0.012), nodes 1.000, LP iterations 1.000, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 6 (sssd15-08persp, sssd18-06persp, sssd20-04persp, sssd20-08persp, sssd22-08persp, sssd25-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.533 on 13 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 6 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 13 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd08-04persp | solved | solved | 0.06 | 0.06 | 182022.570297181 | 182022.570297181 |
| sssd12-05persp | solved | solved | 0.22 | 0.21 | 281408.63528996 | 281408.63528996 |
| sssd15-04persp | solved | solved | 0.87 | 0.87 | 205054.458531809 | 205054.458531809 |
| sssd15-06persp | solved | solved | 0.37 | 0.37 | 539635.469692766 | 539635.469692766 |
| sssd15-08persp | limit | limit | 60.2 | 60.05 | 564962.106278574 | 565979.527524347 |
| sssd16-07persp | solved | solved | 0.42 | 0.42 | 417188.810476082 | 417188.810476082 |
| sssd18-06persp | limit | limit | 60.19 | 60.11 | 399694.160523867 | 399555.596301194 |
| sssd18-08persp | solved | solved | 1.47 | 1.47 | 832795.585198651 | 832795.585198651 |
| sssd20-04persp | limit | limit | 60.21 | 60.1 | 348118.034774723 | 348067.037611599 |
| sssd20-08persp | limit | limit | 60.17 | 60.09 | 471031.646573953 | 470798.401414093 |
| sssd22-08persp | limit | limit | 60.14 | 60.14 | 510766.481460947 | 509549.845552877 |
| sssd25-04persp | limit | solved | 60.22 | 3.32 | 300519.329683514 | 300176.408990443 |
| sssd25-08persp | limit | limit | 60.16 | 60.16 | 473411.059210836 | 472937.118980227 |

</details>
