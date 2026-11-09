## scip benchmark: `8748a50c1543ea8ebedd700a7550657952976c8c` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `8748a50c1543ea8ebedd700a7550657952976c8c` = `8748a50c15`, options `{'presolving/finitelog/enabled': 'TRUE'}`
- Test set `scip-finite-log-images-step2`: 2 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 187.79 s → 141.44 s, ratio **0.766**
- Finished by both (1): 54.13 s → 27.60 s, ratio **0.586**
- Largest speedups: tls4 (54.1 → 27.6 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 1.2, median 3.1, max 3.3 on 96 CPUs, from 21 samples; runnable processes min 4, median 4, max 5

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.9477 | 0.8067 |
| Mean primal gap to reference | 0.2063 | 0.2574 |
| Mean dual gap to reference | 0.9341 | 0.7398 |

Candidate against base: incumbent better on 0, worse on 1, same on 0, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 2 instances at 600 s (shift 10 s): 1 finished by both, 1 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.586 (band 0.029), nodes 0.187, LP iterations 0.491, seconds saved 26.5
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 1 (tls7), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.714 on 2 instances
- Without a paired result in this run: nvs09, spring, tls2, tls5, tls6, windfac

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| tls4 | solved | solved | 54.13 | 27.6 | 8.3 | 8.3 |
| tls7 | limit | limit | 600.51 | 600.23 | 18.9 | 20.2 |

</details>
