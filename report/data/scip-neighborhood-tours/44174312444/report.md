## scip benchmark: `9829ed993c00eeb1af7b40abbe7da03f9ee7008d` vs `baseline`

- Base: `baseline` = `481940617f`
- Candidate: `9829ed993c00eeb1af7b40abbe7da03f9ee7008d` = `9829ed993c`, options `{'presolving/neighborhoodtours/enabled': 'TRUE'}`
- Test set `scip-neighborhood-tours-step3`: 7 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 274.49 s → 274.25 s, ratio **0.999**
- Finished by both (3): 92.90 s → 92.69 s, ratio **0.998**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 3 instances with an identical search, median 1.002, p10 0.991, p90 1.003 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 5.9, median 12.1, max 14.2 on 96 CPUs, from 21 samples; runnable processes min 9, median 13, max 19

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 3 |
| Mean final gap | 0.9149 | 0.9152 |
| Mean primal gap to reference | 0.0092 | 0.0092 |
| Mean dual gap to reference | 0.8834 | 0.8837 |

Candidate against base: incumbent better on 0, worse on 0, same on 3, missing in both on 1; bound better on 2, worse on 1, same on 1, missing in both on 0.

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
- Without a paired result in this run: tspn05, tspn08, tspn10, tspn12, tspn15

### Outside A

- 7 instances at 600 s, 3 finished by both
- Identity on nodes and LP iterations: 0 of 3 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.999; finished by both 0.998 (band 0.021)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.001 s in total, 0.0000% of solve time; known on 7 of 7 instances; small cost: yes

<details><summary>All 7 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ball_mk4_10 | limit | limit | 601.1 | 601.17 | None | None |
| cesam2log | limit | limit | 601.14 | 600.99 | 0.507960353178554 | 0.507960353178554 |
| chain50 | limit | limit | 601.06 | 600.94 | 5.07226148142917 | 5.07226148142917 |
| no7_ar3_1 | solved | solved | 78.51 | 77.61 | 107.815297586227 | 107.815297586227 |
| qspp_0_15_0_1_10_1 | limit | limit | 600.5 | 600.49 | 1595.0 | 1595.0 |
| rsyn0840m04m | solved | solved | 161.81 | 162.06 | 2564.50274715635 | 2564.50274715635 |
| sfacloc2_3_80 | solved | solved | 61.64 | 61.84 | 11.0585180573333 | 11.0585180573333 |

</details>
