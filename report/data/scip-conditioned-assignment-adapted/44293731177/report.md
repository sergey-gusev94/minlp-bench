## scip benchmark: `a457d0bfb94891993ebdea9c94b9b45cde830c51` vs `a457d0bfb94891993ebdea9c94b9b45cde830c51`

- Base: `a457d0bfb94891993ebdea9c94b9b45cde830c51` = `a457d0bfb9`, options `{'presolving/onehotfloor/enabled': 'FALSE'}`
- Candidate: `a457d0bfb94891993ebdea9c94b9b45cde830c51` = `a457d0bfb9`, options `{'presolving/onehotfloor/enabled': 'TRUE'}`
- Test set `affected/scip-onehot-transport-floor`: 17 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 6 |
| unverified | 0 | 0 |
| limit | 17 | 11 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (6): qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 17.59 s, ratio **0.305**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.3, median 15.3, max 20.6 on 96 CPUs, from 5 samples; runnable processes min 8, median 11, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

11 instances, 11 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 11 | 11 |
| Mean final gap | 0.7220 | 0.7220 |
| Mean primal gap to reference | 0.0915 | 0.0915 |
| Mean dual gap to reference | 0.7053 | 0.7053 |

Candidate against base: incumbent better on 0, worse on 0, same on 11, missing in both on 0; bound better on 1, worse on 1, same on 9, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 17 instances at 60 s (shift 1 s): 0 finished by both, 11 unfinished by both
- Clear gains: 6 (qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1)
- Clear gains by family: qspp 6; seconds saved on them: at least 353.1
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.322 on 17 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 17 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| crossdock_15x7 | limit | limit | 60.09 | 60.09 | 14576.0 | 14576.0 |
| crossdock_15x8 | limit | limit | 60.09 | 60.07 | 16181.0 | 16181.0 |
| pb302035 | limit | limit | 61.24 | 61.25 | 3990197.0 | 3990197.0 |
| pb302055 | limit | limit | 61.2 | 61.25 | 4101020.0 | 4101020.0 |
| pb302075 | limit | limit | 60.94 | 60.95 | 4629786.0 | 4629786.0 |
| pb302095 | limit | limit | 61.0 | 61.0 | 5973778.0 | 5973778.0 |
| pb351535 | limit | limit | 61.0 | 61.01 | 5051522.0 | 5051522.0 |
| pb351555 | limit | limit | 60.85 | 60.85 | 5894746.0 | 5894746.0 |
| pb351575 | limit | limit | 60.69 | 60.7 | 6562944.0 | 6562944.0 |
| pb351595 | limit | limit | 60.84 | 60.85 | 7028647.0 | 7028647.0 |
| qap | limit | limit | 60.24 | 60.25 | 427236.0 | 427236.0 |
| qspp_0_10_0_1_10_1 | limit | solved | 60.15 | 0.62 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | limit | solved | 60.14 | 0.82 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | limit | solved | 60.19 | 0.97 | 1017.0 | 959.0 |
| qspp_0_13_0_1_10_1 | limit | solved | 60.25 | 1.17 | 1176.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | limit | solved | 60.25 | 1.47 | 1426.0 | 1363.0 |
| qspp_0_15_0_1_10_1 | limit | solved | 60.32 | 1.82 | 1595.0 | 1551.0 |

</details>
