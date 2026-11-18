## scip benchmark: `c314e748b0b6614793a73b77509fa8f863aae71d` vs `c314e748b0b6614793a73b77509fa8f863aae71d`

- Base: `c314e748b0b6614793a73b77509fa8f863aae71d` = `c314e748b0`
- Candidate: `c314e748b0b6614793a73b77509fa8f863aae71d` = `c314e748b0`, options `{'separating/sharedservice/enabled': 'TRUE', 'separating/sharedservice/conditionalonly': 'TRUE'}`
- Test set `scip-shared-service-conditional-step2`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 6 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sssd15-08persp  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 466.32 s, ratio **0.781**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 10.1, median 19.9, max 20.3 on 96 CPUs, from 21 samples; runnable processes min 15, median 21, max 25

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.1557 | 0.0048 |
| Mean primal gap to reference | 0.0024 | 0.0011 |
| Mean dual gap to reference | 0.1537 | 0.0037 |

Candidate against base: incumbent better on 4, worse on 1, same on 0, missing in both on 0; bound better on 5, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 6 instances at 600 s (shift 10 s): 0 finished by both, 5 unfinished by both
- Clear gains: 1 (sssd15-08persp)
- Clear gains by family: sssd 1; seconds saved on them: at least 471.7
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 5 (sssd18-06persp, sssd20-04persp, sssd20-08persp, sssd22-08persp, sssd25-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.066 on 6 instances
- Without a paired result in this run: sssd08-04persp, sssd12-05persp, sssd15-04persp, sssd15-06persp, sssd16-07persp, sssd18-08persp, sssd25-04persp

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd15-08persp | limit | solved | 601.39 | 128.28 | 563278.587655497 | 562617.881798204 |
| sssd18-06persp | limit | limit | 602.04 | 600.29 | 398768.439704341 | 398613.033539755 |
| sssd20-04persp | limit | limit | 602.37 | 600.54 | 348118.034774723 | 348386.049874087 |
| sssd20-08persp | limit | limit | 601.53 | 600.92 | 471031.646573953 | 470517.331234336 |
| sssd22-08persp | limit | limit | 601.7 | 600.85 | 510741.158260065 | 508777.516798934 |
| sssd25-08persp | limit | limit | 601.44 | 601.32 | 472961.739183101 | 472104.950263559 |

</details>
