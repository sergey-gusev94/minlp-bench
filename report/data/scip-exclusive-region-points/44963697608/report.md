## scip benchmark: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` vs `32a2dd86eb2a0c0723d800300ad0c7e88682e314`

- Base: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` = `32a2dd86eb`, options `{'presolving/exclusiveregions/enabled': 'FALSE'}`
- Candidate: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` = `32a2dd86eb`, options `{'presolving/exclusiveregions/enabled': 'TRUE'}`
- Test set `affected/scip-exclusive-region-points`: 26 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 10 | 10 |
| unverified | 0 | 0 |
| limit | 16 | 16 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 34.56 s → 33.15 s, ratio **0.960**
- Finished by both (10): 14.00 s → 12.50 s, ratio **0.900**
- Largest speedups: p_ball_20b_5p_2d_m (12.1 → 5.1 s), p_ball_10b_5p_2d_m (2.9 → 2.0 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 5 instances with an identical search, median 1.004, p10 0.996, p90 1.006 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 9.3, median 18.8, max 21.1 on 96 CPUs, from 5 samples; runnable processes min 13, median 20, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

16 instances, 16 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 15 | 15 |
| Mean final gap | 0.9705 | 0.5545 |
| Mean primal gap to reference | 0.3613 | 0.2493 |
| Mean dual gap to reference | 0.9705 | 0.4422 |

Candidate against base: incumbent better on 10, worse on 0, same on 5, missing in both on 1; bound better on 16, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 26 instances at 60 s (shift 1 s): 10 finished by both, 16 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.900 (band 0.010), nodes 0.970, LP iterations 0.957, seconds saved 10.2
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 16 (p_ball_10b_5p_3d_h, p_ball_10b_5p_4d_h, p_ball_10b_7p_3d_h, p_ball_15b_5p_2d_h, p_ball_20b_5p_2d_h, p_ball_20b_5p_3d_h, p_ball_30b_10p_2d_h, p_ball_30b_10p_2d_m, p_ball_30b_5p_2d_h, p_ball_30b_5p_3d_h, p_ball_30b_7p_2d_h, p_ball_30b_7p_2d_m, p_ball_40b_5p_3d_h, p_ball_40b_5p_3d_m, p_ball_40b_5p_4d_h, p_ball_40b_5p_4d_m), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.660 on 26 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 5 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 26 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| p_ball_10b_5p_2d_h | solved | solved | 26.61 | 25.65 | 18.7185755267186 | 18.7185736495422 |
| p_ball_10b_5p_2d_m | solved | solved | 2.94 | 2.05 | 18.7185747588031 | 18.7185735119298 |
| p_ball_10b_5p_3d_h | limit | limit | 60.1 | 60.06 | 44.0063735846955 | 44.0042102413648 |
| p_ball_10b_5p_3d_m | solved | solved | 5.42 | 5.47 | 44.0042124047695 | 44.0042124047695 |
| p_ball_10b_5p_4d_h | limit | limit | 60.1 | 60.07 | 71.4361229242249 | 71.3719436541795 |
| p_ball_10b_5p_4d_m | solved | solved | 9.08 | 9.13 | 71.3719442095149 | 71.3719442095149 |
| p_ball_10b_7p_3d_h | limit | limit | 60.12 | 60.1 | 117.862765417198 | 112.490150354372 |
| p_ball_10b_7p_3d_m | solved | solved | 26.7 | 26.55 | 109.803206853681 | 109.803206853681 |
| p_ball_15b_5p_2d_h | limit | limit | 60.08 | 60.05 | 6.59986322315283 | 6.59986197935701 |
| p_ball_15b_5p_2d_m | solved | solved | 5.27 | 5.27 | 6.59986243261431 | 6.59986243261431 |
| p_ball_20b_5p_2d_h | limit | limit | 60.05 | 60.07 | 6.78914818733201 | 6.17735651911618 |
| p_ball_20b_5p_2d_m | solved | solved | 12.08 | 5.07 | 2.4371719305763 | 2.43717247558884 |
| p_ball_20b_5p_3d_h | limit | limit | 60.1 | 60.09 | 24.6556271446964 | 19.9323939576337 |
| p_ball_20b_5p_3d_m | solved | solved | 30.91 | 31.06 | 19.7364651826871 | 19.7364651826871 |
| p_ball_30b_10p_2d_h | limit | limit | 60.14 | 60.12 | None | None |
| p_ball_30b_10p_2d_m | limit | limit | 60.05 | 60.1 | 49.3483455622982 | 43.7001537075384 |
| p_ball_30b_5p_2d_h | limit | limit | 60.06 | 60.1 | 1.17335213122241 | 1.17335213122241 |
| p_ball_30b_5p_2d_m | solved | solved | 20.55 | 21.24 | 0.291626496911114 | 0.291626632778106 |
| p_ball_30b_5p_3d_h | limit | limit | 60.16 | 60.1 | 36.8053831610405 | 9.14018727297354 |
| p_ball_30b_5p_3d_m | solved | solved | 51.49 | 49.39 | 8.218287544216 | 8.21828522789517 |
| p_ball_30b_7p_2d_h | limit | limit | 60.11 | 60.13 | 71.0526008228752 | 17.711980176556 |
| p_ball_30b_7p_2d_m | limit | limit | 60.07 | 60.06 | 13.9337661593572 | 13.9337685142738 |
| p_ball_40b_5p_3d_h | limit | limit | 60.15 | 60.11 | 43.8275752646287 | 34.0418025560336 |
| p_ball_40b_5p_3d_m | limit | limit | 60.05 | 60.04 | 9.77717109357375 | 9.77716834621558 |
| p_ball_40b_5p_4d_h | limit | limit | 60.1 | 60.1 | 65.0247252161856 | 64.2095976242658 |
| p_ball_40b_5p_4d_m | limit | limit | 60.06 | 60.09 | 32.5702071965297 | 30.1327158436139 |

</details>
