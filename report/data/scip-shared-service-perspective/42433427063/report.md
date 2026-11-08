## scip benchmark: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` = `7e487d66d2`, options `{'separating/sharedservice/enabled': 'TRUE'}`
- Test set `scip-shared-service-perspective-step2`: 11 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 3 |
| unverified | 0 | 0 |
| limit | 11 | 8 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): sssd12-05persp, sssd15-06persp, sssd15-08persp  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 356.92 s, ratio **0.602**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.0, median 19.1, max 19.2 on 96 CPUs, from 21 samples; runnable processes min 4, median 20, max 23

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

8 instances, 8 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 8 | 8 |
| Mean final gap | 0.1900 | 0.0040 |
| Mean primal gap to reference | 0.0018 | 0.0013 |
| Mean dual gap to reference | 0.1885 | 0.0027 |

Candidate against base: incumbent better on 3, worse on 2, same on 3, missing in both on 0; bound better on 8, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 11 instances at 600 s (shift 10 s): 0 finished by both, 8 unfinished by both
- Clear gains: 3 (sssd12-05persp, sssd15-06persp, sssd15-08persp)
- Clear gains by family: sssd 3; seconds saved on them: at least 1545.2
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 8 (sssd15-04persp, sssd16-07persp, sssd18-06persp, sssd18-08persp, sssd20-04persp, sssd20-08persp, sssd22-08persp, sssd25-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.039 on 11 instances
- Without a paired result in this run: sssd08-04, sssd08-04persp, sssd12-05, sssd15-04, sssd15-06, sssd15-08, sssd16-07, sssd18-06, sssd18-08, sssd20-04, sssd20-08, sssd22-08, sssd25-04, sssd25-04persp, sssd25-08

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 11 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd12-05persp | limit | solved | 601.9 | 92.79 | 281589.568069277 | 281408.635045275 |
| sssd15-04persp | limit | limit | 602.72 | 600.06 | 205054.453517566 | 205054.458531809 |
| sssd15-06persp | limit | solved | 601.54 | 74.41 | 542223.38245095 | 539635.469266425 |
| sssd15-08persp | limit | solved | 601.4 | 87.57 | 563278.587655497 | 562617.802967712 |
| sssd16-07persp | limit | limit | 601.75 | 600.15 | 417732.957267806 | 417735.256077115 |
| sssd18-06persp | limit | limit | 602.0 | 600.42 | 398768.439704341 | 399025.355028192 |
| sssd18-08persp | limit | limit | 601.44 | 600.29 | 833949.641387807 | 837104.852055683 |
| sssd20-04persp | limit | limit | 602.3 | 600.67 | 348118.034774723 | 348150.476953799 |
| sssd20-08persp | limit | limit | 601.52 | 600.93 | 471031.646573953 | 469654.619703294 |
| sssd22-08persp | limit | limit | 601.73 | 600.93 | 510741.158260065 | 508764.445301964 |
| sssd25-08persp | limit | limit | 601.52 | 601.22 | 472961.739183101 | 472181.096981106 |

</details>
