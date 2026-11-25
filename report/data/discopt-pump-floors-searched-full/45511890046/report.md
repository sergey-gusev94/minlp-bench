## discopt benchmark: `7468228d7b3754e6566d2eeca4ac30e217fb1324` vs `7468228d7b3754e6566d2eeca4ac30e217fb1324`

- Base: `7468228d7b3754e6566d2eeca4ac30e217fb1324` = `7468228d7b`, options `{'DISCOPT_PUMP_FLOORS': '0'}`
- Candidate: `7468228d7b3754e6566d2eeca4ac30e217fb1324` = `7468228d7b`, options `{'DISCOPT_PUMP_FLOORS': '1'}`
- Test set `affected/discopt-pump-floors`: 9 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 600 s): shifted geometric mean 313.83 s → 310.96 s, ratio **0.991**
- Finished by both (2): 25.30 s → 23.91 s, ratio **0.961**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.3, median 18.0, max 18.2 on 96 CPUs, from 21 samples; runnable processes min 8, median 19, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

7 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.8863 | 0.7651 |
| Mean primal gap to reference | 0.7236 | 0.7229 |
| Mean dual gap to reference | 0.8654 | 0.2300 |

Candidate against base: incumbent better on 1, worse on 1, same on 0, missing in both on 5; bound better on 7, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 9 instances at 600 s (shift 10 s): 2 finished by both, 7 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.961 (band 0.017), nodes 0.375, LP iterations unknown, seconds saved 3.3
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 7 (waterno2_03, waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 9 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| waterno2_01 | solved | solved | 18.74 | 18.54 | 19.45668048829694 | 19.456680507094468 |
| waterno2_02 | solved | solved | 33.36 | 30.3 | 39.571422006823234 | 39.57142192597275 |
| waterno2_03 | limit | limit | 600.85 | 600.89 | 116.59422569649284 | 119.13440397466917 |
| waterno2_04 | limit | limit | 601.1 | 601.22 | 153.35195640235145 | 149.23908358383363 |
| waterno2_06 | limit | limit | 600.77 | 600.69 | None | None |
| waterno2_09 | limit | limit | 600.84 | 600.82 | None | None |
| waterno2_12 | limit | limit | 600.93 | 600.93 | None | None |
| waterno2_18 | limit | limit | 601.02 | 601.08 | None | None |
| waterno2_24 | limit | limit | 601.23 | 601.28 | None | None |

</details>
