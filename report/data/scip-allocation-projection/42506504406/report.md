## scip benchmark: `1bbf8944eb297d75826822c2ed21047e03ab4952` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `1bbf8944eb297d75826822c2ed21047e03ab4952` = `1bbf8944eb`, options `{'nlhdlr/perspective/separateonly': 'TRUE'}`
- Test set `scip-allocation-projection-step2`: 14 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 3 |
| unverified | 0 | 0 |
| limit | 12 | 11 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): squfl010-025, squfl025-025  
Finished only by the base (1): squfl015-060

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 477.57 s → 321.80 s, ratio **0.681**
- Finished by both (1): 46.33 s → 152.91 s, ratio **2.892**
- Largest speedups: none
- Largest slowdowns: squfl025-030 (46.3 → 152.9 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 11.0, median 31.1, max 31.9 on 96 CPUs, from 26 samples; runnable processes min 10, median 32, max 34

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

10 instances, 10 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 10 | 10 |
| Mean final gap | 0.0002 | 0.0000 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.0002 | 0.0000 |

Candidate against base: incumbent better on 0, worse on 0, same on 10, missing in both on 0; bound better on 2, worse on 0, same on 8, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 14 instances at 600 s (shift 10 s): 1 finished by both, 10 unfinished by both
- Clear gains: 2 (squfl010-025, squfl025-025)
- Clear gains by family: squfl 2; seconds saved on them: at least 1185.9
- Clear losses: 1 (squfl015-060)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 2.892 (band 0.029), nodes 4.419, LP iterations 1.674, seconds saved -106.6
- Slowdowns over 2x costing more than 50 s: squfl025-030
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.051 on 14 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 14 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| squfl010-025 | limit | solved | 600.46 | 3.27 | 214.110952537513 | 214.110951539511 |
| squfl010-040 | limit | limit | 600.28 | 600.27 | 240.598526157762 | 240.59852515662 |
| squfl010-080 | limit | limit | 600.18 | 600.2 | 509.706020559799 | 509.706020559769 |
| squfl015-060 | solved | limit | 276.99 | 600.17 | 366.621814346923 | 366.621816729014 |
| squfl015-080 | limit | limit | 600.12 | 600.19 | 402.488528961027 | 402.488527969932 |
| squfl020-040 | limit | limit | 600.26 | 600.32 | 209.254890144454 | 209.254890144501 |
| squfl020-050 | limit | limit | 600.15 | 600.12 | 230.202149527634 | 230.202149530006 |
| squfl020-150 | limit | limit | 600.15 | 600.2 | 557.848649963393 | 557.848649963393 |
| squfl025-025 | limit | solved | 600.22 | 10.84 | 168.807225402181 | 168.807225372884 |
| squfl025-030 | solved | solved | 46.33 | 152.91 | 205.501654089036 | 205.50165419547 |
| squfl025-040 | limit | limit | 600.17 | 600.15 | 197.333880230424 | 197.333880231948 |
| squfl030-100 | limit | limit | 600.2 | 600.17 | 363.093848309393 | 363.093848309994 |
| squfl030-150 | limit | limit | 600.38 | 600.22 | 430.576552127244 | 430.576551130433 |
| squfl040-080 | limit | limit | 600.12 | 600.1 | 263.899161300252 | 263.899160299499 |

</details>
