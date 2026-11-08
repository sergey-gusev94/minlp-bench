## scip benchmark: `9013cf57db5f1f071edafb03fec0220430df3bec` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `9013cf57db5f1f071edafb03fec0220430df3bec` = `9013cf57db`, options `{'separating/rlt/onehot': 'TRUE'}`
- Test set `scip-onehot-rlt-step2`: 4 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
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
- Server load: 1-minute load average min 0.6, median 8.0, max 8.2 on 96 CPUs, from 21 samples; runnable processes min 5, median 9, max 10

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 4 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 4 | 4 |
| Mean final gap | 0.6369 | 0.3505 |
| Mean primal gap to reference | 0.1633 | 0.1365 |
| Mean dual gap to reference | 0.6266 | 0.3432 |

Candidate against base: incumbent better on 4, worse on 0, same on 0, missing in both on 0; bound better on 3, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 4 instances at 600 s (shift 10 s): 0 finished by both, 4 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 3 (color_lab3_3x0, color_lab3_4x0, crossdock_15x7), materially worse 1 (color_lab6b_4x20); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.317 on 4 instances
- Without a paired result in this run: crossdock_15x8, ghg_1veh, ghg_2veh, ghg_3veh, mbtd, qap, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 4 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| color_lab3_3x0 | limit | limit | 600.15 | 600.09 | 82.15 | 80.193 |
| color_lab3_4x0 | limit | limit | 600.15 | 600.1 | 67.725 | 66.475 |
| color_lab6b_4x20 | limit | limit | 600.25 | 600.25 | 14.3750000000002 | 12.8249999999999 |
| crossdock_15x7 | limit | limit | 600.19 | 600.1 | 14593.0 | 14409.0 |

</details>
