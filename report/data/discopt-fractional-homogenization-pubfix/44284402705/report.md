## discopt benchmark: `7358dbaba5a1e6e789640595cc89d0d12ad22e13` vs `7358dbaba5a1e6e789640595cc89d0d12ad22e13`

- Base: `7358dbaba5a1e6e789640595cc89d0d12ad22e13` = `7358dbaba5`, options `{'DISCOPT_FRACTIONAL_HOMOGENIZATION': '0'}`
- Candidate: `7358dbaba5a1e6e789640595cc89d0d12ad22e13` = `7358dbaba5`, options `{'DISCOPT_FRACTIONAL_HOMOGENIZATION': '1'}`
- Test set `affected/discopt-fractional-homogenization`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 8 | 7 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): csched1  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.09 s, ratio **1.002**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.6, median 9.6, max 13.4 on 96 CPUs, from 3 samples; runnable processes min 8, median 20, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

7 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 4 | 4 |
| Mean final gap | 0.7897 | 0.5391 |
| Mean primal gap to reference | 0.4507 | 0.4509 |
| Mean dual gap to reference | 0.6838 | 0.2874 |

Candidate against base: incumbent better on 0, worse on 1, same on 3, missing in both on 3; bound better on 4, worse on 0, same on 3, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 8 instances at 60 s (shift 1 s): 0 finished by both, 7 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains csched1; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 4 (csched1a, csched2, csched2a, milinfract), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| csched1 | limit | solved | 60.69 | 60.75 | -30639.257844976215 | -30639.257844976215 |
| csched1a | limit | limit | 60.39 | 60.45 | -30430.176817181327 | -30430.176817181327 |
| csched2 | limit | limit | 60.8 | 60.5 | -164830.31979182147 | -164650.40343650166 |
| csched2a | limit | limit | 60.49 | 60.79 | -162969.5165883619 | -162969.5165883619 |
| milinfract | limit | limit | 64.2 | 65.6 | None | None |
| primary | limit | limit | 60.69 | 60.7 | None | None |
| st_e32 | limit | limit | 60.44 | 60.54 | -1.2403600540604285 | -1.2403600540604285 |
| super3t | limit | limit | 60.84 | 61.89 | None | None |

</details>
