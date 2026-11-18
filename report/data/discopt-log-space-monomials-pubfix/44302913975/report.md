## discopt benchmark: `a9cb8a6a193734dbca183d32bffc8316575d4309` vs `a9cb8a6a193734dbca183d32bffc8316575d4309`

- Base: `a9cb8a6a193734dbca183d32bffc8316575d4309` = `a9cb8a6a19`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '0'}`
- Candidate: `a9cb8a6a193734dbca183d32bffc8316575d4309` = `a9cb8a6a19`, options `{'DISCOPT_LOG_SPACE_MONOMIALS': '1'}`
- Test set `discopt-log-space-monomials-step2`: 3 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 2 |
| unverified | 0 | 0 |
| limit | 2 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): batch0812_nc  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 364.07 s → 246.24 s, ratio **0.685**
- Finished by both (1): 130.67 s → 76.71 s, ratio **0.616**
- Largest speedups: batch_nc (130.7 → 76.7 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.1, median 6.5, max 7.7 on 96 CPUs, from 21 samples; runnable processes min 7, median 8, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.3770 | 0.4977 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.3770 | 0.4977 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 3 instances at 600 s (shift 10 s): 1 finished by both, 1 unfinished by both
- Clear gains: 1 (batch0812_nc)
- Clear gains by family: batch 1; seconds saved on them: at least 291.9
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.616 (band 0.025), nodes 0.205, LP iterations unknown, seconds saved 54.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 1 (ex7_2_4); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: cvxnonsep_nsig20, cvxnonsep_nsig30, cvxnonsep_nsig40, prob07

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 3 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| batch0812_nc | limit | solved | 600.5 | 308.09 | 2687026.78424754 | 2687026.78424754 |
| batch_nc | solved | solved | 130.67 | 76.71 | 285506.5082441075 | 285506.50824410055 |
| ex7_2_4 | limit | limit | 600.42 | 600.55 | 3.9180102647940194 | 3.9180102617087567 |

</details>
