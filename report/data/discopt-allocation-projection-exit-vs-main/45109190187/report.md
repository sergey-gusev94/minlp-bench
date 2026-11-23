## discopt benchmark: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` vs `9b2f4180f90196ca6a49d731072fe1fdf533b647`

- Base: `9b2f4180f90196ca6a49d731072fe1fdf533b647` = `9b2f4180f9`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Candidate: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` = `ea32a0595c`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Test set `affected/discopt-allocation-projection`: 28 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 8 | 8 |
| unverified | 0 | 0 |
| limit | 20 | 20 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 43.76 s → 43.83 s, ratio **1.002**
- Finished by both (8): 19.65 s → 19.76 s, ratio **1.005**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 8 instances with an identical search, median 1.006, p10 0.998, p90 1.013 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 10.2, median 18.8, max 22.9 on 96 CPUs, from 5 samples; runnable processes min 6, median 18, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

20 instances, 20 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 14 | 14 |
| Mean final gap | 0.5428 | 0.5417 |
| Mean primal gap to reference | 0.3243 | 0.3232 |
| Mean dual gap to reference | 0.2831 | 0.2830 |

Candidate against base: incumbent better on 1, worse on 1, same on 13, missing in both on 5; bound better on 1, worse on 1, same on 16, missing in both on 2.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 28 instances at 60 s (shift 1 s): 8 finished by both, 20 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.005 (band 0.024), nodes 1.000, LP iterations unknown, seconds saved -1.1
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 8 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 28 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| squfl010-025 | solved | solved | 2.42 | 2.42 | 214.110952549573 | 214.110952549573 |
| squfl010-025persp | limit | limit | 60.69 | 60.65 | None | None |
| squfl010-040 | solved | solved | 5.57 | 5.62 | 240.59852616778502 | 240.59852616778502 |
| squfl010-040persp | limit | limit | 25.35 | 20.35 | 240.59852616780069 | 240.59852616780069 |
| squfl010-080 | solved | solved | 16.74 | 16.94 | 509.7060215732179 | 509.7060215732179 |
| squfl010-080persp | limit | limit | 11.88 | 6.87 | 509.706021732953 | 509.706021732953 |
| squfl015-060 | solved | solved | 47.24 | 47.13 | 366.62181673996474 | 366.62181673996474 |
| squfl015-060persp | limit | limit | 19.54 | 9.88 | 366.6218175503006 | 366.6218175503006 |
| squfl015-080 | solved | solved | 40.77 | 41.42 | 402.48853098721884 | 402.48853098721884 |
| squfl015-080persp | limit | limit | 10.58 | 5.62 | 402.4883181495142 | 402.4883181495142 |
| squfl020-040 | solved | solved | 20.34 | 20.44 | 209.25489015450196 | 209.25489015450196 |
| squfl020-040persp | limit | limit | 61.01 | 61.0 | None | None |
| squfl020-050 | limit | limit | 62.4 | 62.45 | 230.2021495400441 | 230.2021495400441 |
| squfl020-050persp | limit | limit | 62.64 | 60.94 | 235.46097244597127 | None |
| squfl020-150 | limit | limit | 62.61 | 62.56 | 562.0690570124159 | 562.0690570124159 |
| squfl020-150persp | limit | limit | 40.97 | 27.2 | None | 557.8486772459693 |
| squfl025-025 | solved | solved | 36.17 | 36.47 | 168.80722610311994 | 168.80722610311994 |
| squfl025-025persp | limit | limit | 60.81 | 60.85 | None | None |
| squfl025-030 | solved | solved | 50.85 | 50.74 | 205.50165509911253 | 205.50165509911253 |
| squfl025-030persp | limit | limit | 60.95 | 60.9 | None | None |
| squfl025-040 | limit | limit | 61.6 | 61.5 | 220.52479474442768 | 220.52479474442768 |
| squfl025-040persp | limit | limit | 61.0 | 61.01 | None | None |
| squfl030-100 | limit | limit | 69.71 | 69.46 | 363.09384831999535 | 363.09384831999535 |
| squfl030-100persp | limit | limit | 34.21 | 24.65 | 363.0934457003014 | 363.0934457003014 |
| squfl030-150 | limit | limit | 62.0 | 61.99 | 550.109416139717 | 550.109416139717 |
| squfl030-150persp | limit | limit | 56.1 | 47.03 | 430.57584627693933 | 430.57584627693933 |
| squfl040-080 | limit | limit | 66.41 | 66.75 | 304.9108407290503 | 304.9108407290503 |
| squfl040-080persp | limit | limit | 32.56 | 24.45 | 263.8987604378152 | 263.8987604378152 |

</details>
