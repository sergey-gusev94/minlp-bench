## scip benchmark: `59fc52c59f767f3ac3b7cd1bb901e51be51c48ff` vs `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4`

- Base: `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4` = `1f1bdda0b4`, options `{'randomization/randomseedshift': '3'}`
- Candidate: `59fc52c59f767f3ac3b7cd1bb901e51be51c48ff` = `59fc52c59f`, options `{'presolving/mixfix/enabled': 'TRUE', 'randomization/randomseedshift': '3'}`
- Test set `scip-mixfix-step4`: 5 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 2 |
| unverified | 0 | 2 |
| limit | 4 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): blend718, gabriel05, gabriel07  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 34.05 s → 2.47 s, ratio **0.099**
- Finished by both (1): 2.82 s → 1.83 s, ratio **0.739**
- Largest speedups: blend029 (2.8 → 1.8 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.2, median 6.1, max 7.3 on 96 CPUs, from 3 samples; runnable processes min 9, median 10, max 10

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.4853 | 0.4333 |
| Mean primal gap to reference | 0.3926 | 0.3387 |
| Mean dual gap to reference | 0.1526 | 0.1430 |

Candidate against base: incumbent better on 1, worse on 0, same on 0, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 5 instances at 60 s (shift 1 s): 1 finished by both, 1 unfinished by both
- Clear gains: 3 (blend718, gabriel05, gabriel07)
- Clear gains by family: blend 1, gabriel 2; seconds saved on them: at least 178.6
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.741 (band 0.031), nodes 1.093, LP iterations 0.809, seconds saved 1.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.095 on 5 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| blend029 | solved | solved | 2.82 | 1.83 | 13.3594 | 13.3594 |
| blend718 | limit | solved | 60.09 | 0.27 | 7.3936 | 7.39360001917981 |
| gabriel02 | limit | limit | 60.09 | 60.1 | 24.0598262960945 | 26.1940818007063 |
| gabriel05 | limit | unverified | 60.09 | 0.27 | None | None |
| gabriel07 | limit | unverified | 60.19 | 0.82 | None | None |

</details>
