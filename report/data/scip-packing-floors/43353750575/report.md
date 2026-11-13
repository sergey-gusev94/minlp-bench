## scip benchmark: `6780ce03296fb07964eafd41373435f49d39f067` vs `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4`

- Base: `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4` = `1f1bdda0b4`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `6780ce03296fb07964eafd41373435f49d39f067` = `6780ce0329`, options `{'constraints/packingfloors/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-packing-floors-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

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
- Server load: 1-minute load average min 6.2, median 6.9, max 7.5 on 96 CPUs, from 3 samples; runnable processes min 9, median 9, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.0529 | 0.0529 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.0529 | 0.0529 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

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
- Without a paired result in this run: kall_circles_c6a, kall_circles_c6b, kall_circles_c6c, kall_circles_c7a, kall_circles_c8a, kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, kall_congruentcircles_c31, kall_congruentcircles_c32, kall_congruentcircles_c41, kall_congruentcircles_c42, kall_congruentcircles_c51, kall_congruentcircles_c52, kall_congruentcircles_c61, kall_congruentcircles_c62, kall_congruentcircles_c63, kall_congruentcircles_c71, kall_congruentcircles_c72, kall_diffcircles_10, kall_diffcircles_5a, kall_diffcircles_5b, kall_diffcircles_6, kall_diffcircles_7, kall_diffcircles_8, kall_diffcircles_9, maxmin, pointpack04, pointpack06, pointpack08, pointpack10, pointpack12, pointpack14

### Outside A

- 1 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.002 s on an instance, 0.002 s in total, 0.0027% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| syn30m03hfsg | limit | limit | 60.09 | 60.09 | 654.154241794528 | 654.154241794528 |

</details>
