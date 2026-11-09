## discopt benchmark: `cb257d3bd3b21cbbb355373b3088762de3d29fe5` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `cb257d3bd3b21cbbb355373b3088762de3d29fe5` = `cb257d3bd3`, options `{'DISCOPT_ONEHOT_RLT': '1'}`
- Test set `discopt-onehot-rlt-step2`: 2 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 2 | 2 |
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
- Server load: 1-minute load average min 0.3, median 4.0, max 4.1 on 96 CPUs, from 21 samples; runnable processes min 5, median 5, max 7

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.8581 | 0.3121 |
| Mean primal gap to reference | 0.0038 | 0.0038 |
| Mean dual gap to reference | 0.8576 | 0.3096 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 0; bound better on 2, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 2 instances at 600 s (shift 10 s): 0 finished by both, 2 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 2 (color_lab3_3x0, color_lab3_4x0), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: color_lab6b_4x20, crossdock_15x7, crossdock_15x8, ghg_1veh, ghg_2veh, ghg_3veh, mbtd, qap, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, wager

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| color_lab3_3x0 | limit | limit | 600.62 | 600.52 | 79.944 | 79.944 |
| color_lab3_4x0 | limit | limit | 601.02 | 600.67 | 64.575 | 64.575 |

</details>
