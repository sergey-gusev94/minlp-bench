## scip benchmark: `1587d3773f74b3f63c074183e07f715cd7649ba8` vs `baseline`

- Base: `baseline` = `481940617f`
- Candidate: `1587d3773f74b3f63c074183e07f715cd7649ba8` = `1587d3773f`, options `{'presolving/exclusiveregions/enabled': 'TRUE'}`
- Test set `scip-exclusive-region-points-step3`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 5 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 412.75 s → 412.33 s, ratio **0.999**
- Finished by both (1): 57.58 s → 57.18 s, ratio **0.994**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.5, median 14.0, max 14.1 on 96 CPUs, from 21 samples; runnable processes min 8, median 15, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 3 |
| Mean final gap | 0.8881 | 0.8881 |
| Mean primal gap to reference | 0.0001 | 0.0001 |
| Mean dual gap to reference | 0.8134 | 0.8134 |

Candidate against base: incumbent better on 0, worse on 0, same on 3, missing in both on 2; bound better on 0, worse on 1, same on 4, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: p_ball_10b_5p_2d_h, p_ball_10b_5p_2d_m, p_ball_10b_5p_3d_h, p_ball_10b_5p_3d_m, p_ball_10b_5p_4d_h, p_ball_10b_5p_4d_m, p_ball_10b_7p_3d_h, p_ball_10b_7p_3d_m, p_ball_15b_5p_2d_h, p_ball_15b_5p_2d_m, p_ball_20b_5p_2d_h, p_ball_20b_5p_2d_m, p_ball_20b_5p_3d_h, p_ball_20b_5p_3d_m, p_ball_30b_10p_2d_h, p_ball_30b_10p_2d_m, p_ball_30b_5p_2d_h, p_ball_30b_5p_2d_m, p_ball_30b_5p_3d_h, p_ball_30b_5p_3d_m, p_ball_30b_7p_2d_h, p_ball_30b_7p_2d_m, p_ball_40b_5p_3d_h, p_ball_40b_5p_3d_m, p_ball_40b_5p_4d_h, p_ball_40b_5p_4d_m

### Outside A

- 6 instances at 600 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.999; finished by both 0.994 (band 0.036)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 6 of 6 instances; small cost: yes

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ball_mk4_10 | limit | limit | 601.05 | 601.12 | None | None |
| cesam2log | limit | limit | 600.99 | 601.0 | 0.507960353178554 | 0.507960353178554 |
| chain50 | limit | limit | 600.95 | 601.0 | 5.07226148142917 | 5.07226148142917 |
| elec50 | limit | limit | 600.2 | 600.19 | 1055.54045249601 | 1055.54045249601 |
| gams05 | limit | limit | 600.22 | 600.24 | None | None |
| syn30m03hfsg | solved | solved | 57.58 | 57.18 | 654.155536886163 | 654.155536886163 |

</details>
