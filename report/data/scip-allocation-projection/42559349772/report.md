## scip benchmark: `1bbf8944eb297d75826822c2ed21047e03ab4952` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `1bbf8944eb297d75826822c2ed21047e03ab4952` = `1bbf8944eb`, options `{'nlhdlr/perspective/separateonly': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-allocation-projection-step4`: 2 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 418.06 s → 212.99 s, ratio **0.521**
- Finished by both (1): 290.39 s → 71.52 s, ratio **0.271**
- Largest speedups: squfl025-030 (290.4 → 71.5 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 2.0, median 2.9, max 3.7 on 96 CPUs, from 21 samples; runnable processes min 3, median 3, max 6

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.0000 | 0.0000 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.0000 | 0.0000 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 2 instances at 600 s (shift 10 s): 1 finished by both, 1 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.271 (band 0.029), nodes 0.218, LP iterations 0.394, seconds saved 218.9
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.322 on 2 instances
- Without a paired result in this run: squfl010-025, squfl010-040, squfl010-080, squfl015-080, squfl020-040, squfl020-050, squfl020-150, squfl025-025, squfl025-040, squfl030-100, squfl030-150, squfl040-080

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| squfl015-060 | limit | limit | 600.14 | 600.12 | 366.621816729809 | 366.62181572997 |
| squfl025-030 | solved | solved | 290.39 | 71.52 | 205.501654087914 | 205.501654104021 |

</details>
