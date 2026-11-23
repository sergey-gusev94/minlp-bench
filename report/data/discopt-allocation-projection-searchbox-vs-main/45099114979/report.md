## discopt benchmark: `7c86ff181e7e5db46dd01c6862c009cee87e68c9` vs `851b774c2081bd2ca7fad2b41875d02cbbc15029`

- Base: `851b774c2081bd2ca7fad2b41875d02cbbc15029` = `851b774c20`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
- Candidate: `7c86ff181e7e5db46dd01c6862c009cee87e68c9` = `7c86ff181e`, options `{'DISCOPT_ROTATED_CONE_ORACLE': '1'}`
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

- All instances (unfinished counted at 600 s): shifted geometric mean 233.04 s → 233.44 s, ratio **1.002**
- Finished by both (10): 36.38 s → 36.59 s, ratio **1.005**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 10 instances with an identical search, median 1.001, p10 0.986, p90 1.045 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 11.2, median 23.2, max 26.5 on 96 CPUs, from 24 samples; runnable processes min 9, median 24.5, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

18 instances, 18 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 14 | 14 |
| Mean final gap | 0.3905 | 0.3769 |
| Mean primal gap to reference | 0.2316 | 0.2275 |
| Mean dual gap to reference | 0.1959 | 0.1863 |

Candidate against base: incumbent better on 1, worse on 0, same on 13, missing in both on 4; bound better on 1, worse on 2, same on 13, missing in both on 2.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 28 instances at 600 s (shift 10 s): 10 finished by both, 18 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.005 (band 0.010), nodes 1.000, LP iterations unknown, seconds saved 6.6
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 1 (squfl020-040persp), materially worse 0 (none); better where the feature did not act, not counted: none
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
| squfl010-025 | solved | solved | 2.37 | 2.47 | 214.110952549573 | 214.110952549573 |
| squfl010-025persp | limit | limit | 306.54 | 133.19 | 214.11095257222212 | 214.11095257222212 |
| squfl010-040 | solved | solved | 5.77 | 5.77 | 240.59852616778502 | 240.59852616778502 |
| squfl010-040persp | limit | limit | 24.85 | 26.8 | 240.59852616780069 | 240.59852616782862 |
| squfl010-080 | solved | solved | 16.64 | 16.74 | 509.7060215732179 | 509.7060215732179 |
| squfl010-080persp | limit | limit | 12.28 | 11.38 | 509.706021732953 | 509.706021732953 |
| squfl015-060 | solved | solved | 47.94 | 47.34 | 366.62181673996474 | 366.62181673996474 |
| squfl015-060persp | limit | limit | 19.44 | 19.64 | 366.6218175503006 | 366.6218175503006 |
| squfl015-080 | solved | solved | 42.42 | 45.94 | 402.48853098721884 | 402.48853098721884 |
| squfl015-080persp | limit | limit | 10.78 | 10.63 | 402.4883181495142 | 402.4883181495142 |
| squfl020-040 | solved | solved | 20.94 | 21.2 | 209.25489015450196 | 209.25489015450196 |
| squfl020-040persp | limit | limit | 602.06 | 601.89 | 251.5789782061579 | 231.39104232743497 |
| squfl020-050 | limit | limit | 602.36 | 602.53 | 230.2021495400441 | 230.2021495400441 |
| squfl020-050persp | limit | limit | 603.02 | 602.05 | 230.20214954004499 | 230.2021495400443 |
| squfl020-150 | solved | solved | 378.3 | 368.42 | 557.8486499733871 | 557.8486499733871 |
| squfl020-150persp | limit | limit | 40.08 | 39.72 | None | None |
| squfl025-025 | solved | solved | 36.11 | 36.02 | 168.80722610311994 | 168.80722610311994 |
| squfl025-025persp | limit | limit | 600.86 | 600.83 | None | None |
| squfl025-030 | solved | solved | 49.89 | 49.69 | 205.50165509911253 | 205.50165509911253 |
| squfl025-030persp | limit | limit | 600.89 | 600.86 | None | None |
| squfl025-040 | limit | limit | 602.5 | 602.5 | 197.33388124194352 | 197.33388124194352 |
| squfl025-040persp | limit | limit | 600.95 | 600.94 | None | None |
| squfl030-100 | solved | solved | 77.88 | 78.08 | 363.09384831999535 | 363.09384831999535 |
| squfl030-100persp | limit | limit | 33.66 | 37.02 | 363.0934457003014 | 363.09344570030146 |
| squfl030-150 | limit | limit | 618.28 | 617.65 | 430.5765521404233 | 430.5765521404233 |
| squfl030-150persp | limit | limit | 56.1 | 60.71 | 430.57584627693933 | 430.5758462769395 |
| squfl040-080 | limit | limit | 609.17 | 609.18 | 263.89916131127245 | 263.89916131127245 |
| squfl040-080persp | limit | limit | 33.36 | 36.02 | 263.8987604378152 | 263.8987604378152 |

</details>
