## scip benchmark: `8748a50c1543ea8ebedd700a7550657952976c8c` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `8748a50c1543ea8ebedd700a7550657952976c8c` = `8748a50c15`, options `{'presolving/finitelog/enabled': 'TRUE'}`
- Test set `scip-finite-log-images-step2b`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 4 | 4 |
| unverified | 0 | 0 |
| limit | 2 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 29.96 s → 31.03 s, ratio **1.027**
- Finished by both (4): 0.23 s → 0.64 s, ratio **1.040**
- Largest speedups: none
- Largest slowdowns: tls2 (0.5 → 2.0 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.3, median 5.1, max 5.2 on 96 CPUs, from 21 samples; runnable processes min 6, median 6, max 8

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.4131 | 0.3860 |
| Mean primal gap to reference | 0.0238 | 0.0048 |
| Mean dual gap to reference | 0.3986 | 0.3825 |

Candidate against base: incumbent better on 2, worse on 0, same on 0, missing in both on 0; bound better on 1, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 6 instances at 600 s (shift 10 s): 4 finished by both, 2 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.040 (band 0.014), nodes 1.557, LP iterations 5.414, seconds saved -1.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 1 (tls5), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.181 on 6 instances
- Without a paired result in this run: tls4, tls7

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| nvs09 | solved | solved | 0.11 | 0.32 | -43.134337711686 | -43.1343369180353 |
| spring | solved | solved | 0.17 | 0.26 | 0.846245505984775 | 0.846245505751689 |
| tls2 | solved | solved | 0.52 | 1.97 | 5.3 | 5.3 |
| tls5 | limit | limit | 600.9 | 600.35 | 10.6 | 10.4 |
| tls6 | limit | limit | 600.63 | 600.35 | 15.6 | 15.3 |
| windfac | solved | solved | 0.12 | 0.12 | 0.254487295626093 | 0.254487298217254 |

</details>
