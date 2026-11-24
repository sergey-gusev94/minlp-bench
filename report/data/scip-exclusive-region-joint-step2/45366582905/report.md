## scip benchmark: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` vs `671d1cacf59fcc4cb87765e36ad1f6a889d53b74`

- Base: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` = `671d1cacf5`, options `{'presolving/exclusiveregions/joint': 'FALSE'}`
- Candidate: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` = `671d1cacf5`, options `{'presolving/exclusiveregions/joint': 'TRUE'}`
- Test set `affected/scip-exclusive-region-points`: 26 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 17 | 17 |
| unverified | 0 | 0 |
| limit | 9 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 117.00 s → 112.92 s, ratio **0.968**
- Finished by both (17): 45.33 s → 42.64 s, ratio **0.951**
- Largest speedups: p_ball_15b_5p_2d_h (125.7 → 84.6 s), p_ball_30b_5p_3d_m (49.8 → 35.4 s), p_ball_30b_5p_2d_m (21.3 → 17.0 s), p_ball_30b_7p_2d_m (365.4 → 319.4 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 5 instances with an identical search, median 1.000, p10 0.992, p90 1.007 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.1, median 22.3, max 27.5 on 96 CPUs, from 28 samples; runnable processes min 6, median 23, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 9 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.5197 | 0.1248 |
| Mean primal gap to reference | 0.0606 | 0.0226 |
| Mean dual gap to reference | 0.4872 | 0.1026 |

Candidate against base: incumbent better on 3, worse on 0, same on 6, missing in both on 0; bound better on 9, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 26 instances at 600 s (shift 10 s): 17 finished by both, 9 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.951 (band 0.010), nodes 0.992, LP iterations 0.997, seconds saved 109.5
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 8 (p_ball_10b_7p_3d_h, p_ball_20b_5p_3d_h, p_ball_30b_10p_2d_h, p_ball_30b_10p_2d_m, p_ball_30b_5p_3d_h, p_ball_30b_7p_2d_h, p_ball_40b_5p_3d_h, p_ball_40b_5p_4d_h), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.379 on 26 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 5 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 26 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| p_ball_10b_5p_2d_h | solved | solved | 25.7 | 28.41 | 18.7185736495422 | 18.7185741498323 |
| p_ball_10b_5p_2d_m | solved | solved | 2.07 | 2.37 | 18.7185735119298 | 18.7185744675305 |
| p_ball_10b_5p_3d_h | solved | solved | 76.47 | 76.83 | 44.0042102413648 | 44.0042121021401 |
| p_ball_10b_5p_3d_m | solved | solved | 5.48 | 5.52 | 44.0042124047695 | 44.0042124047695 |
| p_ball_10b_5p_4d_h | solved | solved | 162.92 | 155.12 | 71.3719429705537 | 71.3719440332249 |
| p_ball_10b_5p_4d_m | solved | solved | 9.18 | 9.13 | 71.3719442095149 | 71.3719442095149 |
| p_ball_10b_7p_3d_h | limit | limit | 600.25 | 600.1 | 109.803208550524 | 109.803209877957 |
| p_ball_10b_7p_3d_m | solved | solved | 26.5 | 26.65 | 109.803206853681 | 109.803206853681 |
| p_ball_15b_5p_2d_h | solved | solved | 125.74 | 84.57 | 6.59986135911596 | 6.59986261836457 |
| p_ball_15b_5p_2d_m | solved | solved | 5.22 | 5.17 | 6.59986243261431 | 6.59986243261431 |
| p_ball_20b_5p_2d_h | solved | solved | 221.44 | 211.4 | 2.4371713516833 | 2.43717288744648 |
| p_ball_20b_5p_2d_m | solved | solved | 5.07 | 5.77 | 2.43717247558884 | 2.4371713030092 |
| p_ball_20b_5p_3d_h | limit | limit | 600.17 | 600.08 | 19.7724667014624 | 19.7364663365873 |
| p_ball_20b_5p_3d_m | solved | solved | 31.56 | 31.55 | 19.7364651826871 | 19.7364651826871 |
| p_ball_30b_10p_2d_h | limit | limit | 600.17 | 600.19 | 48.9673024738884 | 48.9673094666842 |
| p_ball_30b_10p_2d_m | limit | limit | 600.28 | 600.06 | 43.7001464062309 | 41.9339319510953 |
| p_ball_30b_5p_2d_h | limit | limit | 600.09 | 600.13 | 0.291626525314605 | 0.29162677282353 |
| p_ball_30b_5p_2d_m | solved | solved | 21.3 | 17.04 | 0.291626632778106 | 0.291625641291192 |
| p_ball_30b_5p_3d_h | limit | limit | 600.19 | 600.13 | 8.21828115689894 | 8.21828651758671 |
| p_ball_30b_5p_3d_m | solved | solved | 49.84 | 35.37 | 8.21828522789517 | 8.21828427369005 |
| p_ball_30b_7p_2d_h | limit | limit | 600.19 | 600.17 | 13.9713288460956 | 13.9713225950687 |
| p_ball_30b_7p_2d_m | solved | solved | 365.39 | 319.36 | 13.9337673791742 | 13.9337662662166 |
| p_ball_40b_5p_3d_h | limit | limit | 600.18 | 600.14 | 14.1206882013791 | 9.8497889853016 |
| p_ball_40b_5p_3d_m | solved | solved | 104.82 | 99.17 | 9.77716834621558 | 9.77717101886489 |
| p_ball_40b_5p_4d_h | limit | limit | 600.12 | 600.12 | 31.7032729183998 | 31.7032743081554 |
| p_ball_40b_5p_4d_m | solved | solved | 243.34 | 259.14 | 30.1327158436139 | 30.1327162473493 |

</details>
