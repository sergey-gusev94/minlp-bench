## discopt benchmark: `7468228d7b3754e6566d2eeca4ac30e217fb1324` vs `7468228d7b3754e6566d2eeca4ac30e217fb1324`

- Base: `7468228d7b3754e6566d2eeca4ac30e217fb1324` = `7468228d7b`, options `{'DISCOPT_PUMP_FLOORS': '0'}`
- Candidate: `7468228d7b3754e6566d2eeca4ac30e217fb1324` = `7468228d7b`, options `{'DISCOPT_PUMP_FLOORS': '1'}`
- Test set `affected/discopt-pump-floors`: 9 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 7 | 7 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 48.34 s → 47.61 s, ratio **0.985**
- Finished by both (2): 22.48 s → 20.97 s, ratio **0.935**
- Largest speedups: waterno2_02 (26.8 → 23.7 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 11.2, median 15.0, max 16.2 on 96 CPUs, from 3 samples; runnable processes min 6, median 19, max 19

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

7 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 2 |
| Mean final gap | 0.9594 | 0.7790 |
| Mean primal gap to reference | 0.8774 | 0.7324 |
| Mean dual gap to reference | 0.9307 | 0.3453 |

Candidate against base: incumbent better on 2, worse on 0, same on 0, missing in both on 5; bound better on 6, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 9 instances at 60 s (shift 1 s): 2 finished by both, 7 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.935 (band 0.049), nodes 0.405, LP iterations unknown, seconds saved 3.4
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 6 (waterno2_03, waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 9 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| waterno2_01 | solved | solved | 18.84 | 18.54 | 19.45668048829694 | 19.456680507094468 |
| waterno2_02 | solved | solved | 26.8 | 23.69 | 39.57142195468846 | 39.57142192628027 |
| waterno2_03 | limit | limit | 60.99 | 60.99 | 134.01341066479608 | 118.88312319884324 |
| waterno2_04 | limit | limit | 60.64 | 60.89 | None | 160.5712841546586 |
| waterno2_06 | limit | limit | 60.71 | 60.74 | None | None |
| waterno2_09 | limit | limit | 60.8 | 60.8 | None | None |
| waterno2_12 | limit | limit | 60.89 | 60.9 | None | None |
| waterno2_18 | limit | limit | 60.99 | 61.04 | None | None |
| waterno2_24 | limit | limit | 61.09 | 64.9 | None | None |

</details>
