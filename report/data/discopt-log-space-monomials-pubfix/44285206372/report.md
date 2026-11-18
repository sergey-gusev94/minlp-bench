## discopt benchmark: `a9cb8a6a193734dbca183d32bffc8316575d4309` vs `a9cb8a6a193734dbca183d32bffc8316575d4309`

- Base: `a9cb8a6a193734dbca183d32bffc8316575d4309` = `a9cb8a6a19`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '0'}`
- Candidate: `a9cb8a6a193734dbca183d32bffc8316575d4309` = `a9cb8a6a19`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '1'}`
- Test set `affected/discopt-log-space-monomials`: 7 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 4 |
| unverified | 0 | 0 |
| limit | 4 | 3 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): prob07  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 49.13 s → 18.39 s, ratio **0.387**
- Finished by both (3): 37.58 s → 6.66 s, ratio **0.199**
- Largest speedups: cvxnonsep_nsig20 (33.3 → 3.8 s), cvxnonsep_nsig30 (38.5 → 8.1 s), cvxnonsep_nsig40 (41.4 → 9.2 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.8, median 7.7, max 9.1 on 96 CPUs, from 3 samples; runnable processes min 11, median 14, max 15

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

3 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.5056 | 0.5487 |
| Mean primal gap to reference | 0.3498 | 0.3503 |
| Mean dual gap to reference | 0.1622 | 0.2111 |

Candidate against base: incumbent better on 0, worse on 1, same on 1, missing in both on 1; bound better on 1, worse on 2, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 7 instances at 60 s (shift 1 s): 3 finished by both, 3 unfinished by both
- Clear gains: 1 (prob07)
- Clear gains by family: prob 1; seconds saved on them: at least 50.9
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.199 (band 0.040), nodes 0.042, LP iterations unknown, seconds saved 92.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 1 (batch_nc), materially worse 2 (batch0812_nc, ex7_2_4); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 7 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| batch0812_nc | limit | limit | 60.44 | 60.64 | None | None |
| batch_nc | limit | limit | 60.59 | 60.74 | 300301.81804587523 | 300804.89510491875 |
| cvxnonsep_nsig20 | solved | solved | 33.31 | 3.82 | 80.94929546167123 | 80.94929547803558 |
| cvxnonsep_nsig30 | solved | solved | 38.52 | 8.13 | 130.62871265397885 | 130.62871268918622 |
| cvxnonsep_nsig40 | solved | solved | 41.37 | 9.23 | 133.9613304865691 | 133.9613304715894 |
| ex7_2_4 | limit | limit | 60.39 | 60.54 | 3.9180102647940194 | 3.9180102617087567 |
| prob07 | limit | solved | 60.44 | 9.08 | 154990.22940047283 | 154990.2294225265 |

</details>
