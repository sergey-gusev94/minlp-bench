## discopt benchmark: `42893dac6107115e3b2d16a4f68a15fd6df71454` vs `42893dac6107115e3b2d16a4f68a15fd6df71454`

- Base: `42893dac6107115e3b2d16a4f68a15fd6df71454` = `42893dac61`, options `{'DISCOPT_ALLOCATION_PROJECTION_MASTER': '0'}`
- Candidate: `42893dac6107115e3b2d16a4f68a15fd6df71454` = `42893dac61`, options `{'DISCOPT_ALLOCATION_PROJECTION_MASTER': '1'}`
- Test set `affected/discopt-allocation-projection-master`: 28 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 60 s): shifted geometric mean 43.52 s → 44.64 s, ratio **1.025**
- Finished by both (8): 19.26 s → 21.10 s, ratio **1.091**
- Largest speedups: none
- Largest slowdowns: squfl010-025 (2.4 → 3.1 s), squfl010-080 (15.9 → 18.8 s), squfl010-040 (5.4 → 6.2 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 8 instances with an identical search, median 1.007, p10 0.974, p90 1.043 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 3.8, median 18.4, max 21.8 on 96 CPUs, from 5 samples; runnable processes min 12, median 18, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

20 instances, 20 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 14 | 14 |
| Mean final gap | 0.5437 | 0.3287 |
| Mean primal gap to reference | 0.3247 | 0.3247 |
| Mean dual gap to reference | 0.2672 | 0.0071 |

Candidate against base: incumbent better on 0, worse on 0, same on 14, missing in both on 6; bound better on 12, worse on 0, same on 8, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 28 instances at 60 s (shift 1 s): 8 finished by both, 20 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.091 (band 0.024), nodes 1.000, LP iterations unknown, seconds saved -13.8
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 9 (squfl020-050, squfl020-150, squfl025-025persp, squfl025-040, squfl025-040persp, squfl030-100, squfl030-150, squfl040-080, squfl040-080persp), materially worse 0 (none); better where the feature did not act, not counted: none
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
| squfl010-025 | solved | solved | 2.42 | 3.07 | 214.110952549573 | 214.110952549573 |
| squfl010-025persp | limit | limit | 60.54 | 60.55 | 220.67549855058394 | 220.67549855058394 |
| squfl010-040 | solved | solved | 5.37 | 6.17 | 240.59852616778502 | 240.59852616778502 |
| squfl010-040persp | limit | limit | 15.39 | 16.49 | 240.59852616782862 | 240.59852616782862 |
| squfl010-080 | solved | solved | 15.94 | 18.84 | 509.7060215732179 | 509.7060215732179 |
| squfl010-080persp | limit | limit | 7.17 | 11.18 | 509.706021732953 | 509.706021732953 |
| squfl015-060 | solved | solved | 46.23 | 50.18 | 366.62181673996474 | 366.62181673996474 |
| squfl015-060persp | limit | limit | 18.99 | 25.65 | 366.6218175503006 | 366.6218175503006 |
| squfl015-080 | solved | solved | 39.62 | 43.12 | 402.48853098721884 | 402.48853098721884 |
| squfl015-080persp | limit | limit | 10.13 | 13.99 | 402.4883181495142 | 402.4883181495142 |
| squfl020-040 | solved | solved | 19.74 | 21.24 | 209.25489015450196 | 209.25489015450196 |
| squfl020-040persp | limit | limit | 60.6 | 60.6 | None | None |
| squfl020-050 | limit | limit | 62.04 | 63.85 | 230.2021495400441 | 230.2021495400441 |
| squfl020-050persp | limit | limit | 60.64 | 60.7 | None | None |
| squfl020-150 | limit | limit | 61.96 | 62.2 | 562.0690570124159 | 562.0690570124159 |
| squfl020-150persp | limit | limit | 38.42 | 42.58 | None | None |
| squfl025-025 | solved | solved | 36.21 | 36.47 | 168.80722610311994 | 168.80722610311994 |
| squfl025-025persp | limit | limit | 60.55 | 60.51 | None | None |
| squfl025-030 | solved | solved | 50.98 | 51.24 | 205.50165509911253 | 205.50165509911253 |
| squfl025-030persp | limit | limit | 60.61 | 60.6 | None | None |
| squfl025-040 | limit | limit | 61.25 | 61.2 | 220.52479474442768 | 220.52479474442768 |
| squfl025-040persp | limit | limit | 60.61 | 60.65 | None | None |
| squfl030-100 | limit | limit | 68.81 | 72.82 | 363.09384831999535 | 363.09384831999535 |
| squfl030-100persp | limit | limit | 34.21 | 38.57 | 363.09344570030146 | 363.09344570030146 |
| squfl030-150 | limit | limit | 61.14 | 61.19 | 550.109416139717 | 550.109416139717 |
| squfl030-150persp | limit | limit | 58.44 | 61.95 | 430.5758462769395 | 430.5758462769395 |
| squfl040-080 | limit | limit | 65.25 | 70.02 | 304.9108407290503 | 304.9108407290503 |
| squfl040-080persp | limit | limit | 33.96 | 37.21 | 263.8987604378152 | 263.8987604378152 |

</details>
