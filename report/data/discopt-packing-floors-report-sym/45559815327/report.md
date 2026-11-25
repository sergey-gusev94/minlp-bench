## discopt benchmark: `90d151597ed3392202282b7a6d6097c6b2832701` vs `90d151597ed3392202282b7a6d6097c6b2832701`

- Base: `90d151597ed3392202282b7a6d6097c6b2832701` = `90d151597e`, options `{'DISCOPT_PACKING_FLOORS': '0'}`
- Candidate: `90d151597ed3392202282b7a6d6097c6b2832701` = `90d151597e`, options `{'DISCOPT_PACKING_FLOORS': 'report'}`
- Test set `discopt-packing-floors-report-step3`: 11 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 9 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 449.20 s → 448.82 s, ratio **0.999**
- Finished by both (2): 117.95 s → 117.37 s, ratio **0.995**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.5, median 22.1, max 23.6 on 96 CPUs, from 23 samples; runnable processes min 7, median 23, max 27

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.9199 | 0.9199 |
| Mean primal gap to reference | 0.2877 | 0.2877 |
| Mean dual gap to reference | 0.7638 | 0.7646 |

Candidate against base: incumbent better on 0, worse on 0, same on 5, missing in both on 4; bound better on 0, worse on 3, same on 4, missing in both on 2.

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
- Without a paired result in this run: kall_circles_c6a, kall_circles_c6b, kall_circles_c6c, kall_circles_c7a, kall_circles_c8a, kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, kall_congruentcircles_c31, kall_congruentcircles_c32, kall_congruentcircles_c41, kall_congruentcircles_c42, kall_congruentcircles_c51, kall_congruentcircles_c52, kall_congruentcircles_c61, kall_congruentcircles_c62, kall_congruentcircles_c63, kall_congruentcircles_c71, kall_congruentcircles_c72, kall_diffcircles_10, kall_diffcircles_5a, kall_diffcircles_5b, kall_diffcircles_6, kall_diffcircles_7, kall_diffcircles_8, kall_diffcircles_9, maxmin, pointpack04, pointpack06, pointpack08, pointpack10, pointpack12, pointpack14

### Outside A

- 11 instances at 600 s, 2 finished by both
- Identity on nodes and LP iterations (reported only: this solver's runs are not deterministic): 0 of 2 differ (none); exempt as nondeterministic 1
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.999; finished by both 0.995 (band 0.017)
- Clear losses: none
- Gate overhead: at most 0.601 s on an instance, 1.190 s in total, 0.0206% of solve time; known on 11 of 11 instances; small cost: yes

<details><summary>All 11 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| blend480 | limit | limit | 600.91 | 600.91 | None | None |
| chain100 | limit | limit | 600.92 | 600.64 | 5.069784610741411 | 5.0697846108374565 |
| chain200 | limit | limit | 600.68 | 600.91 | 5.06891734193072 | 5.068917341793413 |
| chain400 | limit | limit | 602.94 | 602.82 | 5.068621695044866 | 5.068621695044866 |
| clay0204hfsg | solved | solved | 227.65 | 226.02 | 6545.000001526237 | 6545.000001526237 |
| graphpart_3g-0444-0444 | solved | solved | 58.89 | 58.74 | -7603756.0 | -7603756.0 |
| hvb11 | limit | limit | 678.14 | 675.07 | None | None |
| mpbp_47 | limit | limit | 601.46 | 601.53 | None | None |
| optmass | limit | limit | 606.58 | 606.48 | -0.03154386488351816 | -0.03154386488351816 |
| transswitch0300r | limit | limit | 605.16 | 605.3 | None | None |
| waterno2_03 | limit | limit | 600.93 | 600.86 | 116.59422569649284 | 116.59422569649284 |

</details>
