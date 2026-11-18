## scip benchmark: `7e40510324cbb9dd8518332df9b56271c8630c98` vs `7e40510324cbb9dd8518332df9b56271c8630c98`

- Base: `7e40510324cbb9dd8518332df9b56271c8630c98` = `7e40510324`, options `{'relaxing/facilitylagrangian/enabled': 'FALSE'}`
- Candidate: `7e40510324cbb9dd8518332df9b56271c8630c98` = `7e40510324`, options `{'relaxing/facilitylagrangian/enabled': 'TRUE'}`
- Test set `affected/scip-facility-lagrangian`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 5 | 6 |
| unverified | 0 | 0 |
| limit | 3 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): supplychainp1_022020  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 7.87 s → 2.47 s, ratio **0.391**
- Finished by both (5): 1.79 s → 0.17 s, ratio **0.419**
- Largest speedups: supplychainr1_022020 (23.2 → 0.5 s), supplychainp1_030510 (4.0 → 0.2 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.7, median 8.8, max 9.2 on 96 CPUs, from 3 samples; runnable processes min 9, median 10, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.4898 | 0.2404 |
| Mean primal gap to reference | 0.2320 | 0.2328 |
| Mean dual gap to reference | 0.3357 | 0.0100 |

Candidate against base: incumbent better on 0, worse on 1, same on 1, missing in both on 0; bound better on 2, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 8 instances at 60 s (shift 1 s): 5 finished by both, 2 unfinished by both
- Clear gains: 1 (supplychainp1_022020)
- Clear gains by family: supplychainp 1; seconds saved on them: at least 58.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.419 (band 0.014), nodes 0.062, LP iterations 0.009, seconds saved 26.7
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 2 (supplychainp1_053050, supplychainr1_053050), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.634 on 8 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| supplychainp1_020306 | solved | solved | 0.12 | 0.07 | 437551.676304164 | 437551.676406165 |
| supplychainp1_022020 | limit | solved | 60.09 | 1.57 | 1776977.12175901 | 1776977.12175901 |
| supplychainp1_030510 | solved | solved | 4.02 | 0.17 | 860440.919492279 | 860440.919492279 |
| supplychainp1_053050 | limit | limit | 60.29 | 60.4 | 4478995.7429128 | 4478995.7429128 |
| supplychainr1_020306 | solved | solved | 0.07 | 0.07 | 437551.18266417 | 437551.182971959 |
| supplychainr1_022020 | solved | solved | 23.19 | 0.47 | 1776970.20147377 | 1776970.20177371 |
| supplychainr1_030510 | solved | solved | 0.17 | 0.12 | 860440.157027529 | 860440.157809981 |
| supplychainr1_053050 | limit | limit | 62.5 | 61.24 | 5298361.58299343 | 5310493.49351992 |

</details>
