## scip benchmark: `4566bd2ad99c4ea184e30408111c6ce6cb1ef9fd` vs `a12e4c56290fc581cea8f9d2c19ee91032d4d838`

- Base: `a12e4c56290fc581cea8f9d2c19ee91032d4d838` = `a12e4c5629`
- Candidate: `4566bd2ad99c4ea184e30408111c6ce6cb1ef9fd` = `4566bd2ad9`, options `{'constraints/dualgap/enabled': 'TRUE', 'constraints/dualgap/completion': 'TRUE'}`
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

- All instances (unfinished counted at 600 s): shifted geometric mean 6.60 s → 1.29 s, ratio **0.680**
- Finished by both (47): 6.60 s → 1.29 s, ratio **0.680**
- Largest speedups: smallinvDAXr1b200-220 (468.7 → 9.3 s), smallinvDAXr1b150-165 (346.0 → 6.9 s), smallinvDAXr3b150-165 (130.1 → 5.6 s), smallinvDAXr3b100-110 (45.5 → 5.7 s), smallinvDAXr5b150-165 (38.3 → 5.2 s), smallinvDAXr2b050-055 (19.2 → 0.2 s), smallinvDAXr2b150-165 (20.5 → 4.6 s), smallinvDAXr2b100-110 (17.8 → 4.3 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 4 instances with an identical search, median 0.975, p10 0.973, p90 1.013 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.1, median 6.2, max 8.9 on 96 CPUs, from 16 samples; runnable processes min 6, median 7, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 47 instances at 600 s (shift 10 s): 47 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.680 (band 0.010), nodes 0.067, LP iterations 0.016, seconds saved 1117.5
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.011 on 47 instances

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
| nvs10 | solved | solved | 0.03 | 0.04 | -310.8 | -310.8 |
| nvs11 | solved | solved | 0.03 | 0.03 | -431.0 | -431.0 |
| nvs12 | solved | solved | 0.03 | 0.03 | -481.2 | -481.2 |
| nvs13 | solved | solved | 0.04 | 0.03 | -585.2 | -585.2 |
| nvs15 | solved | solved | 0.04 | 0.03 | 1.0 | 1.0 |
| nvs17 | solved | solved | 0.06 | 0.06 | -1100.4 | -1100.4 |
| nvs18 | solved | solved | 0.04 | 0.04 | -778.4 | -778.4 |
| nvs19 | solved | solved | 0.06 | 0.06 | -1098.4 | -1098.4 |
| nvs23 | solved | solved | 0.07 | 0.07 | -1125.2 | -1125.2 |
| nvs24 | solved | solved | 0.07 | 0.12 | -1033.2 | -1033.2 |
| smallinvDAXr1b010-011 | solved | solved | 1.02 | 0.17 | 0.398797498 | 0.398797498 |
| smallinvDAXr1b020-022 | solved | solved | 1.87 | 0.17 | 1.571527982 | 1.571527982 |
| smallinvDAXr1b050-055 | solved | solved | 4.07 | 0.16 | 9.797143454 | 9.797143454 |
| smallinvDAXr1b100-110 | solved | solved | 10.9 | 5.13 | 39.1621418599999 | 39.16214186 |
| smallinvDAXr1b150-165 | solved | solved | 345.99 | 6.93 | 88.10493476 | 88.10493476 |
| smallinvDAXr1b200-220 | solved | solved | 468.74 | 9.34 | 156.604267884 | 156.604267884 |
| smallinvDAXr2b010-011 | solved | solved | 0.97 | 0.16 | 0.398797498 | 0.398797498 |
| smallinvDAXr2b020-022 | solved | solved | 1.57 | 0.16 | 1.571527982 | 1.571527982 |
| smallinvDAXr2b050-055 | solved | solved | 19.19 | 0.16 | 9.797143454 | 9.797143454 |
| smallinvDAXr2b100-110 | solved | solved | 17.8 | 4.28 | 39.16214186 | 39.16214186 |
| smallinvDAXr2b150-165 | solved | solved | 20.53 | 4.64 | 88.10493476 | 88.10493476 |
| smallinvDAXr2b200-220 | solved | solved | 1.17 | 1.22 | 156.604267842946 | 156.604267842946 |
| smallinvDAXr3b010-011 | solved | solved | 0.97 | 0.17 | 0.398797498 | 0.398797498 |
| smallinvDAXr3b020-022 | solved | solved | 1.72 | 0.16 | 1.571527982 | 1.571527982 |
| smallinvDAXr3b050-055 | solved | solved | 5.83 | 0.17 | 9.797143454 | 9.797143454 |
| smallinvDAXr3b100-110 | solved | solved | 45.52 | 5.68 | 39.16214186 | 39.16214186 |
| smallinvDAXr3b150-165 | solved | solved | 130.1 | 5.59 | 88.1049347599999 | 88.10493476 |
| smallinvDAXr3b200-220 | solved | solved | 1.21 | 1.33 | 156.604267884 | 156.604267884 |
| smallinvDAXr4b010-011 | solved | solved | 0.97 | 0.16 | 0.398797498 | 0.398797498 |
| smallinvDAXr4b020-022 | solved | solved | 1.68 | 0.16 | 1.571527982 | 1.571527982 |
| smallinvDAXr4b050-055 | solved | solved | 6.07 | 0.17 | 9.797143454 | 9.797143454 |
| smallinvDAXr4b100-110 | solved | solved | 13.43 | 6.03 | 39.16214186 | 39.16214186 |
| smallinvDAXr4b150-165 | solved | solved | 16.8 | 3.93 | 88.1049347599999 | 88.10493476 |
| smallinvDAXr4b200-220 | solved | solved | 1.22 | 1.27 | 156.60426783729 | 156.60426783729 |
| smallinvDAXr5b010-011 | solved | solved | 1.02 | 0.17 | 0.398797498 | 0.398797498 |
| smallinvDAXr5b020-022 | solved | solved | 1.82 | 0.17 | 1.571527982 | 1.571527982 |
| smallinvDAXr5b050-055 | solved | solved | 6.24 | 0.16 | 9.797143454 | 9.797143454 |
| smallinvDAXr5b100-110 | solved | solved | 19.45 | 5.52 | 39.16214186 | 39.16214186 |
| smallinvDAXr5b150-165 | solved | solved | 38.27 | 5.23 | 88.10493476 | 88.10493476 |
| smallinvDAXr5b200-220 | solved | solved | 1.27 | 1.32 | 156.604267858701 | 156.604267858701 |
| st_miqp1 | solved | solved | 0.04 | 0.03 | 281.0 | 281.0 |
| st_test6 | solved | solved | 0.03 | 0.03 | 471.0 | 471.0 |
| st_test8 | solved | solved | 0.04 | 0.05 | -29605.0 | -29605.0 |
| st_testgr1 | solved | solved | 0.13 | 0.07 | -12.8116 | -12.8116 |
| st_testgr3 | solved | solved | 0.12 | 0.17 | -20.59 | -20.59 |
| st_testph4 | solved | solved | 0.05 | 0.04 | -80.5 | -80.5 |

</details>
