## discopt benchmark: `bbce921aaa82abbcb4ad740663d5656c175641db` vs `bbce921aaa82abbcb4ad740663d5656c175641db`

- Base: `bbce921aaa82abbcb4ad740663d5656c175641db` = `bbce921aaa`, options `{'DISCOPT_TERMWISE_CONVEXITY': '0'}`
- Candidate: `bbce921aaa82abbcb4ad740663d5656c175641db` = `bbce921aaa`, options `{'DISCOPT_TERMWISE_CONVEXITY': '1'}`
- Test set `affected/discopt-termwise-convexity`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 3 |
| unverified | 0 | 0 |
| limit | 8 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): arki0019, arki0020, arki0021  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 39.76 s, ratio **0.668**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 6.6, median 11.6, max 14.0 on 96 CPUs, from 3 samples; runnable processes min 6, median 18, max 19

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.8202 | 0.8198 |
| Mean primal gap to reference | 0.8000 | 0.8000 |
| Mean dual gap to reference | 0.8202 | 0.8198 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 4; bound better on 1, worse on 0, same on 0, missing in both on 4.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 8 instances at 60 s (shift 1 s): 0 finished by both, 5 unfinished by both
- Clear gains: 3 (arki0019, arki0020, arki0021)
- Clear gains by family: arki 3; seconds saved on them: at least 101.2
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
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
| arki0011 | limit | limit | 62.25 | 63.4 | None | None |
| arki0012 | limit | limit | 62.34 | 62.14 | None | None |
| arki0013 | limit | limit | 63.59 | 62.54 | None | None |
| arki0014 | limit | limit | 63.04 | 63.64 | None | None |
| arki0019 | limit | solved | 60.75 | 7.17 | -17.545327790627248 | -17.545327790627223 |
| arki0020 | limit | solved | 61.19 | 19.99 | None | -41.07495435888573 |
| arki0021 | limit | solved | 61.49 | 51.63 | None | -72.58210091300674 |
| chem | limit | limit | 60.34 | 60.44 | -47.70651482174134 | -47.70651482174134 |

</details>
