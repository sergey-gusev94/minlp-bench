## discopt benchmark: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` vs `9b2f4180f90196ca6a49d731072fe1fdf533b647`

- Base: `9b2f4180f90196ca6a49d731072fe1fdf533b647` = `9b2f4180f9`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Candidate: `ea32a0595c90b684f5ae1c5af319a1319e957bcb` = `ea32a0595c`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Test set `affected/discopt-allocation-projection`: 28 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 10 | 10 |
| unverified | 0 | 0 |
| limit | 18 | 18 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 232.91 s → 232.69 s, ratio **0.999**
- Finished by both (10): 36.31 s → 36.19 s, ratio **0.998**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 10 instances with an identical search, median 0.989, p10 0.979, p90 1.025 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.8, median 23.3, max 26.3 on 96 CPUs, from 24 samples; runnable processes min 8, median 25.5, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

18 instances, 18 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 14 | 15 |
| Mean final gap | 0.3905 | 0.3354 |
| Mean primal gap to reference | 0.2316 | 0.1760 |
| Mean dual gap to reference | 0.1959 | 0.1959 |

Candidate against base: incumbent better on 1, worse on 0, same on 14, missing in both on 3; bound better on 0, worse on 0, same on 16, missing in both on 2.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 28 instances at 600 s (shift 10 s): 10 finished by both, 18 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.997 (band 0.010), nodes 1.000, LP iterations unknown, seconds saved 5.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 10 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 28 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| squfl010-025 | solved | solved | 2.47 | 2.42 | 214.110952549573 | 214.110952549573 |
| squfl010-025persp | limit | limit | 305.11 | 297.51 | 214.11095257222212 | 214.11095257222212 |
| squfl010-040 | solved | solved | 5.47 | 5.72 | 240.59852616778502 | 240.59852616778502 |
| squfl010-040persp | limit | limit | 25.0 | 21.0 | 240.59852616780069 | 240.59852616780069 |
| squfl010-080 | solved | solved | 16.99 | 16.64 | 509.7060215732179 | 509.7060215732179 |
| squfl010-080persp | limit | limit | 12.08 | 7.23 | 509.706021732953 | 509.706021732953 |
| squfl015-060 | solved | solved | 48.64 | 47.63 | 366.62181673996474 | 366.62181673996474 |
| squfl015-060persp | limit | limit | 19.29 | 9.68 | 366.6218175503006 | 366.6218175503006 |
| squfl015-080 | solved | solved | 40.87 | 41.02 | 402.48853098721884 | 402.48853098721884 |
| squfl015-080persp | limit | limit | 10.78 | 5.62 | 402.4883181495142 | 402.4883181495142 |
| squfl020-040 | solved | solved | 20.19 | 20.65 | 209.25489015450196 | 209.25489015450196 |
| squfl020-040persp | limit | limit | 601.95 | 602.05 | 251.5789782061579 | 251.5789782061579 |
| squfl020-050 | limit | limit | 602.62 | 602.33 | 230.2021495400441 | 230.2021495400441 |
| squfl020-050persp | limit | limit | 602.94 | 603.01 | 230.20214954004499 | 230.20214954004499 |
| squfl020-150 | solved | solved | 376.05 | 372.12 | 557.8486499733871 | 557.8486499733871 |
| squfl020-150persp | limit | limit | 39.78 | 26.95 | None | 557.8486772459693 |
| squfl025-025 | solved | solved | 36.47 | 36.82 | 168.80722610311994 | 168.80722610311994 |
| squfl025-025persp | limit | limit | 600.87 | 600.86 | None | None |
| squfl025-030 | solved | solved | 50.59 | 49.98 | 205.50165509911253 | 205.50165509911253 |
| squfl025-030persp | limit | limit | 600.92 | 600.91 | None | None |
| squfl025-040 | limit | limit | 602.49 | 602.41 | 197.33388124194352 | 197.33388124194352 |
| squfl025-040persp | limit | limit | 600.98 | 600.97 | None | None |
| squfl030-100 | solved | solved | 78.93 | 77.88 | 363.09384831999535 | 363.09384831999535 |
| squfl030-100persp | limit | limit | 33.76 | 24.5 | 363.0934457003014 | 363.0934457003014 |
| squfl030-150 | limit | limit | 617.93 | 618.29 | 430.5765521404233 | 430.5765521404233 |
| squfl030-150persp | limit | limit | 56.2 | 47.89 | 430.57584627693933 | 430.57584627693933 |
| squfl040-080 | limit | limit | 609.54 | 609.23 | 263.89916131127245 | 263.89916131127245 |
| squfl040-080persp | limit | limit | 33.21 | 23.65 | 263.8987604378152 | 263.8987604378152 |

</details>
