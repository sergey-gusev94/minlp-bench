## scip benchmark: `27a7d4c9af8268272aee8e7a8a5fef9732953e48` vs `77cbc5a6c1d015c47746b03800b93de58be7cfa8`

- Base: `77cbc5a6c1d015c47746b03800b93de58be7cfa8` = `77cbc5a6c1`
- Candidate: `27a7d4c9af8268272aee8e7a8a5fef9732953e48` = `27a7d4c9af`, options `{'presolving/onehotfloor/gridbound': 'TRUE'}`
- Test set `affected/scip-onehot-transport-floor`: 17 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 6 | 6 |
| unverified | 0 | 0 |
| limit | 11 | 11 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 138.40 s → 138.55 s, ratio **1.001**
- Finished by both (6): 1.12 s → 1.15 s, ratio **1.003**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.2, median 25.9, max 26.0 on 96 CPUs, from 21 samples; runnable processes min 10, median 27, max 28

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

11 instances, 11 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 11 | 11 |
| Mean final gap | 0.6314 | 0.4330 |
| Mean primal gap to reference | 0.0479 | 0.0388 |
| Mean dual gap to reference | 0.6202 | 0.4154 |

Candidate against base: incumbent better on 7, worse on 1, same on 3, missing in both on 0; bound better on 11, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 17 instances at 600 s (shift 10 s): 6 finished by both, 11 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.003 (band 0.015), nodes 1.000, LP iterations 1.000, seconds saved -0.2
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 10 (crossdock_15x7, pb302035, pb302055, pb302075, pb302095, pb351535, pb351555, pb351575, pb351595, qap), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.788 on 17 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 17 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| crossdock_15x7 | limit | limit | 600.1 | 600.07 | 14409.0 | 14409.0 |
| crossdock_15x8 | limit | limit | 600.12 | 600.11 | 15610.0 | 15595.0 |
| pb302035 | limit | limit | 601.37 | 601.4 | 3902856.0 | 3902856.0 |
| pb302055 | limit | limit | 601.37 | 601.37 | 3883697.0 | 3715504.0 |
| pb302075 | limit | limit | 601.04 | 600.97 | 4304184.0 | 4210416.0 |
| pb302095 | limit | limit | 601.39 | 601.36 | 5973778.0 | 5973778.0 |
| pb351535 | limit | limit | 601.17 | 601.11 | 4809543.0 | 4913007.0 |
| pb351555 | limit | limit | 601.19 | 601.26 | 4731835.0 | 4657782.0 |
| pb351575 | limit | limit | 600.89 | 600.87 | 6412131.0 | 6405305.0 |
| pb351595 | limit | limit | 601.2 | 601.26 | 6849318.0 | 6750402.0 |
| qap | limit | limit | 600.47 | 600.31 | 420958.0 | 409892.0 |
| qspp_0_10_0_1_10_1 | solved | solved | 0.61 | 0.67 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | solved | solved | 0.71 | 0.76 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | solved | solved | 0.87 | 0.87 | 959.0 | 959.0 |
| qspp_0_13_0_1_10_1 | solved | solved | 1.22 | 1.22 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 1.47 | 1.52 | 1363.0 | 1363.0 |
| qspp_0_15_0_1_10_1 | solved | solved | 1.87 | 1.92 | 1551.0 | 1551.0 |

</details>
