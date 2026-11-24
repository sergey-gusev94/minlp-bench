## scip benchmark: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` vs `671d1cacf59fcc4cb87765e36ad1f6a889d53b74`

- Base: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` = `671d1cacf5`, options `{'presolving/exclusiveregions/joint': 'FALSE', 'randomization/randomseedshift': '1'}`
- Candidate: `671d1cacf59fcc4cb87765e36ad1f6a889d53b74` = `671d1cacf5`, options `{'presolving/exclusiveregions/joint': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-exclusive-region-joint-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.1, median 4.9, max 5.3 on 96 CPUs, from 3 samples; runnable processes min 7, median 7, max 10

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.1051 | 0.1032 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.1051 | 0.1032 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: p_ball_10b_5p_2d_h, p_ball_10b_5p_2d_m, p_ball_10b_5p_3d_h, p_ball_10b_5p_3d_m, p_ball_10b_5p_4d_h, p_ball_10b_5p_4d_m, p_ball_10b_7p_3d_h, p_ball_10b_7p_3d_m, p_ball_15b_5p_2d_h, p_ball_15b_5p_2d_m, p_ball_20b_5p_2d_h, p_ball_20b_5p_2d_m, p_ball_20b_5p_3d_h, p_ball_20b_5p_3d_m, p_ball_30b_10p_2d_h, p_ball_30b_10p_2d_m, p_ball_30b_5p_2d_h, p_ball_30b_5p_2d_m, p_ball_30b_5p_3d_h, p_ball_30b_5p_3d_m, p_ball_30b_7p_2d_h, p_ball_30b_7p_2d_m, p_ball_40b_5p_3d_h, p_ball_40b_5p_3d_m, p_ball_40b_5p_4d_h, p_ball_40b_5p_4d_m

### Outside A

- 1 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| fo8 | limit | limit | 60.09 | 60.09 | 22.3818946120629 | 22.3818946120629 |

</details>
