## discopt benchmark: `d03c2655801c9cad32b102273965d05e5cff9ca0` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `d03c2655801c9cad32b102273965d05e5cff9ca0` = `d03c265580`, options `{'DISCOPT_FINITE_LOG_IMAGES': '1'}`
- Test set `discopt-finite-log-images-step2`: 5 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 292.27 s → 422.46 s, ratio **1.431**
- Finished by both (1): 8.23 s → 99.25 s, ratio **5.994**
- Largest speedups: none
- Largest slowdowns: nvs09 (8.2 → 99.3 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 1.2, median 9.2, max 9.5 on 96 CPUs, from 21 samples; runnable processes min 6, median 10, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 4 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 0 |
| Mean final gap | 0.7804 | 1.0000 |
| Mean primal gap to reference | 0.5699 | 1.0000 |
| Mean dual gap to reference | 0.6457 | 0.6179 |

Candidate against base: incumbent better on 0, worse on 2, same on 0, missing in both on 2; bound better on 4, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 5 instances at 600 s (shift 10 s): 1 finished by both, 4 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 5.993 (band 0.025), nodes 3.250, LP iterations unknown, seconds saved -91.0
- Slowdowns over 2x costing more than 50 s: nvs09
- Unfinished by both: materially better 1 (tls4), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: p_ball_20b_5p_2d_h, p_ball_30b_7p_2d_h, p_ball_40b_5p_3d_h, spring, tls12, windfac

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| nvs09 | solved | solved | 8.23 | 99.25 | -43.134336918035466 | -43.1343369180353 |
| tls4 | limit | limit | 600.5 | 600.66 | 8.3 | None |
| tls5 | limit | limit | 600.71 | 601.94 | 14.3 | None |
| tls6 | limit | limit | 601.05 | 600.6 | None | None |
| tls7 | limit | limit | 600.5 | 600.45 | None | None |

</details>
