## scip benchmark: `de042f48c311ae9569328828c132d57d0dddab4c` vs `de042f48c311ae9569328828c132d57d0dddab4c`

- Base: `de042f48c311ae9569328828c132d57d0dddab4c` = `de042f48c3`, options `{'separating/rlt/onehot': 'FALSE'}`
- Candidate: `de042f48c311ae9569328828c132d57d0dddab4c` = `de042f48c3`, options `{'separating/rlt/onehot': 'TRUE'}`
- Test set `affected/scip-onehot-rlt`: 13 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 13 | 13 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.3, median 12.7, max 18.4 on 96 CPUs, from 5 samples; runnable processes min 6, median 7, max 28

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

13 instances, 13 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.6920 | 0.5137 |
| Mean primal gap to reference | 0.1610 | 0.1514 |
| Mean dual gap to reference | 0.6861 | 0.5030 |

Candidate against base: incumbent better on 4, worse on 2, same on 6, missing in both on 1; bound better on 7, worse on 2, same on 3, missing in both on 1.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 13 instances at 60 s (shift 1 s): 0 finished by both, 13 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 4 (color_lab3_3x0, color_lab3_4x0, crossdock_15x7, crossdock_15x8), materially worse 1 (color_lab6b_4x20); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.693 on 13 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 13 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| color_lab3_3x0 | limit | limit | 60.19 | 60.09 | 84.502 | 81.549 |
| color_lab3_4x0 | limit | limit | 60.21 | 60.09 | 68.875 | 69.75 |
| color_lab6b_4x20 | limit | limit | 60.21 | 60.22 | 24.1999999999953 | 19.0249999999997 |
| crossdock_15x7 | limit | limit | 60.2 | 60.12 | 15069.0 | 14576.0 |
| crossdock_15x8 | limit | limit | 60.15 | 60.12 | 16378.0 | 16181.0 |
| ghg_1veh | limit | limit | 60.09 | 60.09 | 7.78163481510771 | 7.78163481510771 |
| ghg_2veh | limit | limit | 60.12 | 60.09 | 7.77090449244796 | 7.77090449244796 |
| ghg_3veh | limit | limit | 60.12 | 60.12 | 7.78112476761226 | 7.78112476761226 |
| mbtd | limit | limit | 60.75 | 60.8 | None | None |
| qap | limit | limit | 60.25 | 60.22 | 421298.0 | 427236.0 |
| qspp_0_10_0_1_10_1 | limit | limit | 60.14 | 60.14 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | limit | limit | 60.21 | 60.16 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | limit | limit | 60.24 | 60.24 | 1017.0 | 1017.0 |

</details>
