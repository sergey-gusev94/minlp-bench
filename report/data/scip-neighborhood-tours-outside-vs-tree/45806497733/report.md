## scip benchmark: `b886315336c708763a1709f3328baae341fb1201` vs `b886315336c708763a1709f3328baae341fb1201`

- Base: `b886315336c708763a1709f3328baae341fb1201` = `b886315336`
- Candidate: `b886315336c708763a1709f3328baae341fb1201` = `b886315336`, options `{'presolving/neighborhoodtours/outsidetree': 'TRUE'}`
- Test set `affected/scip-neighborhood-tours`: 5 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 5 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 600.00 s, ratio **1.000**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.4, median 15.2, max 15.4 on 96 CPUs, from 21 samples; runnable processes min 9, median 16, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.0152 | 0.0026 |
| Mean primal gap to reference | 0.0129 | 0.0003 |
| Mean dual gap to reference | 0.0023 | 0.0023 |

Candidate against base: incumbent better on 3, worse on 0, same on 2, missing in both on 0; bound better on 0, worse on 0, same on 5, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 5 instances at 600 s (shift 10 s): 0 finished by both, 5 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.517 on 5 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| tspn05 | limit | limit | 601.3 | 603.36 | 193.118813874583 | 191.255193418767 |
| tspn08 | limit | limit | 600.7 | 601.9 | 305.18761726823 | 290.566839904821 |
| tspn10 | limit | limit | 600.5 | 601.86 | 225.473711552453 | 225.473711552449 |
| tspn12 | limit | limit | 600.25 | 601.51 | 262.647352708131 | 262.647352708125 |
| tspn15 | limit | limit | 600.14 | 601.21 | 328.906939214274 | 327.139038097827 |

</details>
