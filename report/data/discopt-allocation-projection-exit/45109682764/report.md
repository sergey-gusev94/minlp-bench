## discopt benchmark: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` vs `ea32a0595c90b684f5ae1c5af319a1319e957bcb`

- Base: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` = `ea32a0595c`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '0'}`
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

- All instances (unfinished counted at 60 s): shifted geometric mean 43.39 s → 43.45 s, ratio **1.001**
- Finished by both (8): 19.05 s → 19.15 s, ratio **1.005**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 8 instances with an identical search, median 1.001, p10 0.989, p90 1.022 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 5.7, median 20.6, max 23.1 on 96 CPUs, from 5 samples; runnable processes min 9, median 23, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

20 instances, 20 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 16 | 14 |
| Mean final gap | 0.8761 | 0.5416 |
| Mean primal gap to reference | 0.2232 | 0.3232 |
| Mean dual gap to reference | 0.8605 | 0.2830 |

Candidate against base: incumbent better on 4, worse on 6, same on 10, missing in both on 0; bound better on 15, worse on 1, same on 2, missing in both on 2.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 28 instances at 60 s (shift 1 s): 8 finished by both, 20 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.005 (band 0.024), nodes 1.000, LP iterations unknown, seconds saved -0.6
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 14 (squfl010-025persp, squfl010-040persp, squfl010-080persp, squfl015-060persp, squfl015-080persp, squfl020-040persp, squfl020-050persp, squfl020-150persp, squfl025-025persp, squfl025-030persp, squfl025-040persp, squfl030-100persp, squfl030-150persp, squfl040-080persp), materially worse 0 (none); better where the feature did not act, not counted: none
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
| squfl010-025 | solved | solved | 2.42 | 2.37 | 214.110952549573 | 214.110952549573 |
| squfl010-025persp | limit | limit | 60.8 | 60.69 | 214.11095344328228 | None |
| squfl010-040 | solved | solved | 5.17 | 5.47 | 240.59852616778502 | 240.59852616778502 |
| squfl010-040persp | limit | limit | 61.65 | 19.39 | 240.59852980414865 | 240.59852616780069 |
| squfl010-080 | solved | solved | 15.94 | 15.84 | 509.7060215732179 | 509.7060215732179 |
| squfl010-080persp | limit | limit | 63.51 | 6.87 | 509.70602157516225 | 509.706021732953 |
| squfl015-060 | solved | solved | 46.49 | 46.83 | 366.62181673996474 | 366.62181673996474 |
| squfl015-060persp | limit | limit | 63.5 | 9.53 | 366.62181687566226 | 366.6218175503006 |
| squfl015-080 | solved | solved | 40.17 | 40.07 | 402.48853098721884 | 402.48853098721884 |
| squfl015-080persp | limit | limit | 61.61 | 5.47 | 402.4885310716014 | 402.4883181495142 |
| squfl020-040 | solved | solved | 19.54 | 19.64 | 209.25489015450196 | 209.25489015450196 |
| squfl020-040persp | limit | limit | 62.7 | 60.95 | 209.2548901545004 | None |
| squfl020-050 | limit | limit | 62.4 | 62.4 | 230.2021495400441 | 230.2021495400441 |
| squfl020-050persp | limit | limit | 61.65 | 61.0 | 230.2021504491336 | None |
| squfl020-150 | limit | limit | 62.55 | 62.56 | 562.0690570124159 | 562.0690570124159 |
| squfl020-150persp | limit | limit | 62.1 | 27.0 | None | 557.8486772459693 |
| squfl025-025 | solved | solved | 35.41 | 35.37 | 168.80722610311994 | 168.80722610311994 |
| squfl025-025persp | limit | limit | 62.3 | 60.85 | 168.80722610311994 | None |
| squfl025-030 | solved | solved | 48.99 | 49.14 | 205.50165509911253 | 205.50165509911253 |
| squfl025-030persp | limit | limit | 63.6 | 60.9 | 205.50165514765249 | None |
| squfl025-040 | limit | limit | 61.55 | 61.45 | 220.52479474442768 | 220.52479474442768 |
| squfl025-040persp | limit | limit | 61.8 | 60.95 | 197.43359654786576 | None |
| squfl030-100 | limit | limit | 69.67 | 69.62 | 363.09384831999535 | 363.09384831999535 |
| squfl030-100persp | limit | limit | 62.41 | 24.4 | None | 363.0934457003014 |
| squfl030-150 | limit | limit | 61.91 | 61.95 | 550.109416139717 | 550.109416139717 |
| squfl030-150persp | limit | limit | 62.85 | 46.28 | None | 430.57584627693933 |
| squfl040-080 | limit | limit | 65.85 | 65.51 | 304.9108407290503 | 304.9108407290503 |
| squfl040-080persp | limit | limit | 62.05 | 22.54 | None | 263.8987604378152 |

</details>
