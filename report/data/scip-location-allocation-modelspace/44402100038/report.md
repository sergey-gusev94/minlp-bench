## scip benchmark: `bf55bc6892001582fb502fd4977980782c2e111c` vs `bf55bc6892001582fb502fd4977980782c2e111c`

- Base: `bf55bc6892001582fb502fd4977980782c2e111c` = `bf55bc6892`, options `{'presolving/locationallocation/enabled': 'FALSE'}`
- Candidate: `bf55bc6892001582fb502fd4977980782c2e111c` = `bf55bc6892`, options `{'presolving/locationallocation/enabled': 'TRUE'}`
- Test set `scip-location-allocation-modelspace-step2`: 18 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 9 | 9 |
| unverified | 0 | 0 |
| limit | 9 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 121.53 s → 88.74 s, ratio **0.751**
- Finished by both (9): 18.36 s → 5.98 s, ratio **0.564**
- Largest speedups: sfacloc2_4_80 (81.9 → 0.8 s), sfacloc2_3_90 (17.9 → 0.2 s), sfacloc2_4_90 (14.3 → 0.2 s), sfacloc2_4_95 (9.0 → 0.2 s), sfacloc2_3_95 (8.1 → 0.2 s), sfacloc2_2_90 (5.4 → 0.1 s), sfacloc2_2_95 (2.4 → 0.1 s), sfacloc2_3_80 (63.1 → 54.8 s)
- Largest slowdowns: sfacloc2_2_80 (29.7 → 78.6 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.7, median 26.9, max 27.4 on 96 CPUs, from 21 samples; runnable processes min 14, median 28, max 35

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 9 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.7457 | 0.1631 |
| Mean primal gap to reference | 0.0034 | 0.0102 |
| Mean dual gap to reference | 0.7453 | 0.1551 |

Candidate against base: incumbent better on 1, worse on 6, same on 2, missing in both on 0; bound better on 9, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 18 instances at 600 s (shift 10 s): 9 finished by both, 9 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.564 (band 0.012), nodes 0.003, LP iterations 0.000, seconds saved 96.7
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 9 (sfacloc1_2_80, sfacloc1_2_90, sfacloc1_2_95, sfacloc1_3_80, sfacloc1_3_90, sfacloc1_3_95, sfacloc1_4_80, sfacloc1_4_90, sfacloc1_4_95), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.166 on 18 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sfacloc1_2_80 | limit | limit | 600.99 | 601.16 | 12.7747953915117 | 13.0590303826621 |
| sfacloc1_2_90 | limit | limit | 601.47 | 601.22 | 17.96141328132 | 17.9967499878925 |
| sfacloc1_2_95 | limit | limit | 603.15 | 601.47 | 18.8500700342628 | 18.8500698815178 |
| sfacloc1_3_80 | limit | limit | 600.85 | 600.73 | 8.52305791714805 | 8.64363361702271 |
| sfacloc1_3_90 | limit | limit | 601.01 | 600.78 | 11.6436961402568 | 11.712072233571 |
| sfacloc1_3_95 | limit | limit | 601.34 | 600.9 | 12.3024940455053 | 12.3024938961813 |
| sfacloc1_4_80 | limit | limit | 600.81 | 600.83 | 7.93943900839076 | 8.15524324184599 |
| sfacloc1_4_90 | limit | limit | 601.06 | 601.12 | 10.6177296574255 | 10.485043593301 |
| sfacloc1_4_95 | limit | limit | 601.4 | 600.98 | 11.184110574947 | 11.2293144233439 |
| sfacloc2_2_80 | solved | solved | 29.71 | 78.56 | 13.2795073576 | 13.2795073576 |
| sfacloc2_2_90 | solved | solved | 5.37 | 0.12 | 18.5941091941333 | 18.5941091941333 |
| sfacloc2_2_95 | solved | solved | 2.37 | 0.06 | 19.5775398528364 | 19.5775516542 |
| sfacloc2_3_80 | solved | solved | 63.08 | 54.78 | 11.0585180573333 | 11.0585180573333 |
| sfacloc2_3_90 | solved | solved | 17.94 | 0.21 | 15.0945010483333 | 15.0945010483333 |
| sfacloc2_3_95 | solved | solved | 8.12 | 0.16 | 16.1511201236667 | 16.1511201236667 |
| sfacloc2_4_80 | solved | solved | 81.88 | 0.82 | 9.95307140845722 | 9.95307141266667 |
| sfacloc2_4_90 | solved | solved | 14.29 | 0.21 | 13.4115033481667 | 13.4115033492667 |
| sfacloc2_4_95 | solved | solved | 9.04 | 0.16 | 14.2991773274 | 14.2991773274 |

</details>
