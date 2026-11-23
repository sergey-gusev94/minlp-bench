## discopt benchmark: `1dd53d5d0f331112c228d01c1be14e9b23d16966` vs `1dd53d5d0f331112c228d01c1be14e9b23d16966`

- Base: `1dd53d5d0f331112c228d01c1be14e9b23d16966` = `1dd53d5d0f`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '0'}`
- Candidate: `1dd53d5d0f331112c228d01c1be14e9b23d16966` = `1dd53d5d0f`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '1'}`
- Test set `affected/discopt-log-space-monomials`: 7 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 4 | 6 |
| unverified | 0 | 0 |
| limit | 3 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): batch0812_nc, prob07  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 272.72 s → 47.12 s, ratio **0.202**
- Finished by both (4): 148.81 s → 15.80 s, ratio **0.162**
- Largest speedups: cvxnonsep_nsig30 (309.0 → 8.3 s), cvxnonsep_nsig40 (311.5 → 9.2 s), cvxnonsep_nsig20 (33.5 → 3.8 s), batch_nc (132.7 → 81.3 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.3, median 9.7, max 11.6 on 96 CPUs, from 21 samples; runnable processes min 9, median 10, max 15

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.3770 | 0.3770 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.3770 | 0.3770 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 7 instances at 600 s (shift 10 s): 4 finished by both, 1 unfinished by both
- Clear gains: 2 (batch0812_nc, prob07)
- Clear gains by family: batch 1, prob 1; seconds saved on them: at least 847.8
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.162 (band 0.012), nodes 0.020, LP iterations unknown, seconds saved 684.1
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 7 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| batch0812_nc | limit | solved | 600.84 | 341.35 | 2687026.78424754 | 2687026.7842475004 |
| batch_nc | solved | solved | 132.73 | 81.26 | 285506.5082441075 | 285506.50829671934 |
| cvxnonsep_nsig20 | solved | solved | 33.46 | 3.82 | 80.94929546167123 | 80.94929547803558 |
| cvxnonsep_nsig30 | solved | solved | 309.04 | 8.28 | 130.62871265397885 | 130.62871268918622 |
| cvxnonsep_nsig40 | solved | solved | 311.45 | 9.23 | 133.9613304865691 | 133.9613304715894 |
| ex7_2_4 | limit | limit | 600.61 | 600.55 | 3.9180102647940194 | 3.9180102647940194 |
| prob07 | limit | solved | 600.69 | 10.88 | 154990.22940047283 | 154990.22942167506 |

</details>
