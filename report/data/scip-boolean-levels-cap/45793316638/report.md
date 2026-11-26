## scip benchmark: `8dcecee372d58f6c070535a71a696f98b065bdfc` vs `007e12e8c50dc67ee09ba7da09c04ac5fd5d9580`

- Base: `007e12e8c50dc67ee09ba7da09c04ac5fd5d9580` = `007e12e8c5`
- Candidate: `8dcecee372d58f6c070535a71a696f98b065bdfc` = `8dcecee372`, options `{'presolving/booleanlowreach/largelevelcap': 'TRUE'}`
- Test set `scip-boolean-levels-cap-step`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 4 |
| unverified | 0 | 0 |
| limit | 3 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sporttournament46  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 179.52 s → 150.72 s, ratio **0.848**
- Finished by both (3): 48.88 s → 48.81 s, ratio **0.999**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 10.2, median 10.7, max 13.8 on 96 CPUs, from 21 samples; runnable processes min 12, median 12, max 16

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.1054 | 0.1054 |
| Mean primal gap to reference | 0.0376 | 0.0376 |
| Mean dual gap to reference | 0.0704 | 0.0704 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 0; bound better on 0, worse on 0, same on 2, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 1 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
- Clear gains: 1 (sporttournament46)
- Clear gains by family: sporttournament 1; seconds saved on them: at least 382.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 2.377 on 1 instances

### Outside A

- 5 instances at 600 s, 3 finished by both
- Identity on nodes and LP iterations: 0 of 3 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.999; finished by both 0.999 (band 0.021)
- Clear losses: none
- Gate overhead: at most 104.161 s on an instance, 172.238 s in total, 12.5459% of solve time; known on 5 of 5 instances; small cost: no

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sporttournament40 | solved | solved | 21.1 | 21.09 | 746.0 | 746.0 |
| sporttournament42 | solved | solved | 47.23 | 47.23 | 850.0 | 850.0 |
| sporttournament44 | solved | solved | 104.7 | 104.34 | 922.0 | 922.0 |
| sporttournament46 | limit | solved | 600.11 | 217.64 | 1014.0 | 1034.0 |
| sporttournament48 | limit | limit | 600.1 | 600.1 | 1102.0 | 1102.0 |
| sporttournament50 | limit | limit | 600.1 | 600.11 | 1162.0 | 1162.0 |

</details>
