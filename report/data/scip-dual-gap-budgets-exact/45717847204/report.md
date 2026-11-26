## scip benchmark: `29c20bfdb89702541b4cd61d8077189c47b4a49a` vs `007e12e8c50dc67ee09ba7da09c04ac5fd5d9580`

- Base: `007e12e8c50dc67ee09ba7da09c04ac5fd5d9580` = `007e12e8c5`
- Candidate: `29c20bfdb89702541b4cd61d8077189c47b4a49a` = `29c20bfdb8`, options `{'constraints/dualgap/enabled': 'TRUE', 'constraints/dualgap/completion': 'TRUE'}`
- Test set `affected/scip-dual-gap-budgets`: 47 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 47 | 47 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 6.60 s → 1.50 s, ratio **0.693**
- Finished by both (47): 6.60 s → 1.50 s, ratio **0.693**
- Largest speedups: smallinvDAXr1b200-220 (472.2 → 9.4 s), smallinvDAXr1b150-165 (345.5 → 7.0 s), smallinvDAXr3b150-165 (130.5 → 5.5 s), smallinvDAXr3b100-110 (45.5 → 5.7 s), smallinvDAXr5b150-165 (38.6 → 5.2 s), smallinvDAXr2b050-055 (18.8 → 0.7 s), smallinvDAXr2b150-165 (20.4 → 4.7 s), smallinvDAXr2b100-110 (18.0 → 4.3 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 4 instances with an identical search, median 0.994, p10 0.972, p90 1.015 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 6.4, median 7.6, max 15.8 on 96 CPUs, from 16 samples; runnable processes min 7, median 8, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 47 instances at 600 s (shift 10 s): 47 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.693 (band 0.010), nodes 0.067, LP iterations 0.095, seconds saved 1111.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.992 on 47 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 19 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 47 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| nvs03 | solved | solved | 0.04 | 0.04 | 16.0 | 16.0 |
| nvs10 | solved | solved | 0.04 | 0.03 | -310.8 | -310.8 |
| nvs11 | solved | solved | 0.03 | 0.03 | -431.0 | -431.0 |
| nvs12 | solved | solved | 0.03 | 0.03 | -481.2 | -481.2 |
| nvs13 | solved | solved | 0.04 | 0.03 | -585.2 | -585.2 |
| nvs15 | solved | solved | 0.04 | 0.04 | 1.0 | 1.0 |
| nvs17 | solved | solved | 0.03 | 0.06 | -1100.4 | -1100.4 |
| nvs18 | solved | solved | 0.04 | 0.04 | -778.4 | -778.4 |
| nvs19 | solved | solved | 0.06 | 0.06 | -1098.4 | -1098.4 |
| nvs23 | solved | solved | 0.07 | 0.07 | -1125.2 | -1125.2 |
| nvs24 | solved | solved | 0.07 | 0.07 | -1033.2 | -1033.2 |
| smallinvDAXr1b010-011 | solved | solved | 0.98 | 0.73 | 0.398797498 | 0.398797498 |
| smallinvDAXr1b020-022 | solved | solved | 1.87 | 0.77 | 1.571527982 | 1.571527982 |
| smallinvDAXr1b050-055 | solved | solved | 4.03 | 0.72 | 9.797143454 | 9.797143454 |
| smallinvDAXr1b100-110 | solved | solved | 10.94 | 5.13 | 39.1621418599999 | 39.16214186 |
| smallinvDAXr1b150-165 | solved | solved | 345.5 | 7.03 | 88.10493476 | 88.10493476 |
| smallinvDAXr1b200-220 | solved | solved | 472.21 | 9.44 | 156.604267884 | 156.604267884 |
| smallinvDAXr2b010-011 | solved | solved | 0.97 | 0.71 | 0.398797498 | 0.398797498 |
| smallinvDAXr2b020-022 | solved | solved | 1.57 | 0.82 | 1.571527982 | 1.571527982 |
| smallinvDAXr2b050-055 | solved | solved | 18.79 | 0.71 | 9.797143454 | 9.797143454 |
| smallinvDAXr2b100-110 | solved | solved | 17.97 | 4.29 | 39.16214186 | 39.16214186 |
| smallinvDAXr2b150-165 | solved | solved | 20.42 | 4.68 | 88.10493476 | 88.10493476 |
| smallinvDAXr2b200-220 | solved | solved | 1.17 | 1.22 | 156.604267842946 | 156.604267842946 |
| smallinvDAXr3b010-011 | solved | solved | 0.97 | 0.67 | 0.398797498 | 0.398797498 |
| smallinvDAXr3b020-022 | solved | solved | 1.72 | 0.82 | 1.571527982 | 1.571527982 |
| smallinvDAXr3b050-055 | solved | solved | 5.88 | 0.72 | 9.797143454 | 9.797143454 |
| smallinvDAXr3b100-110 | solved | solved | 45.47 | 5.67 | 39.16214186 | 39.16214186 |
| smallinvDAXr3b150-165 | solved | solved | 130.5 | 5.54 | 88.1049347599999 | 88.10493476 |
| smallinvDAXr3b200-220 | solved | solved | 1.23 | 1.28 | 156.604267884 | 156.604267884 |
| smallinvDAXr4b010-011 | solved | solved | 0.97 | 0.67 | 0.398797498 | 0.398797498 |
| smallinvDAXr4b020-022 | solved | solved | 1.67 | 0.82 | 1.571527982 | 1.571527982 |
| smallinvDAXr4b050-055 | solved | solved | 6.03 | 0.72 | 9.797143454 | 9.797143454 |
| smallinvDAXr4b100-110 | solved | solved | 13.45 | 6.07 | 39.16214186 | 39.16214186 |
| smallinvDAXr4b150-165 | solved | solved | 16.77 | 3.94 | 88.1049347599999 | 88.10493476 |
| smallinvDAXr4b200-220 | solved | solved | 1.17 | 1.27 | 156.60426783729 | 156.60426783729 |
| smallinvDAXr5b010-011 | solved | solved | 1.02 | 0.72 | 0.398797498 | 0.398797498 |
| smallinvDAXr5b020-022 | solved | solved | 1.83 | 0.83 | 1.571527982 | 1.571527982 |
| smallinvDAXr5b050-055 | solved | solved | 6.29 | 0.71 | 9.797143454 | 9.797143454 |
| smallinvDAXr5b100-110 | solved | solved | 19.52 | 5.59 | 39.16214186 | 39.16214186 |
| smallinvDAXr5b150-165 | solved | solved | 38.58 | 5.23 | 88.10493476 | 88.10493476 |
| smallinvDAXr5b200-220 | solved | solved | 1.27 | 1.37 | 156.604267858701 | 156.604267858701 |
| st_miqp1 | solved | solved | 0.04 | 0.04 | 281.0 | 281.0 |
| st_test6 | solved | solved | 0.03 | 0.03 | 471.0 | 471.0 |
| st_test8 | solved | solved | 0.04 | 0.08 | -29605.0 | -29605.0 |
| st_testgr1 | solved | solved | 0.11 | 0.12 | -12.8116 | -12.8116 |
| st_testgr3 | solved | solved | 0.12 | 0.17 | -20.59 | -20.59 |
| st_testph4 | solved | solved | 0.05 | 0.04 | -80.5 | -80.5 |

</details>
