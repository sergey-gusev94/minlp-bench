## scip benchmark: `bf55bc6892001582fb502fd4977980782c2e111c` vs `bf55bc6892001582fb502fd4977980782c2e111c`

- Base: `bf55bc6892001582fb502fd4977980782c2e111c` = `bf55bc6892`, options `{'presolving/locationallocation/enabled': 'FALSE'}`
- Candidate: `bf55bc6892001582fb502fd4977980782c2e111c` = `bf55bc6892`, options `{'presolving/locationallocation/enabled': 'TRUE'}`
- Test set `affected/scip-location-allocation`: 18 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 7 | 8 |
| unverified | 0 | 0 |
| limit | 11 | 10 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): sfacloc2_3_80, sfacloc2_4_80  
Finished only by the base (1): sfacloc2_2_80

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 30.27 s → 12.31 s, ratio **0.426**
- Finished by both (6): 8.22 s → 0.15 s, ratio **0.125**
- Largest speedups: sfacloc2_3_90 (19.5 → 0.2 s), sfacloc2_4_90 (14.5 → 0.2 s), sfacloc2_4_95 (8.6 → 0.2 s), sfacloc2_3_95 (8.6 → 0.2 s), sfacloc2_2_90 (5.3 → 0.1 s), sfacloc2_2_95 (2.3 → 0.1 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.2, median 21.3, max 25.6 on 96 CPUs, from 3 samples; runnable processes min 16, median 32, max 32

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 9 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.8891 | 0.1662 |
| Mean primal gap to reference | 0.0111 | 0.0138 |
| Mean dual gap to reference | 0.8889 | 0.1551 |

Candidate against base: incumbent better on 1, worse on 6, same on 2, missing in both on 0; bound better on 9, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 18 instances at 60 s (shift 1 s): 6 finished by both, 9 unfinished by both
- Clear gains: 1 (sfacloc2_4_80)
- Clear gains by family: sfacloc 1; seconds saved on them: at least 59.2
- Clear losses: 1 (sfacloc2_2_80)
- Finished after 11/12 of the limit, not counted: gains sfacloc2_3_80; losses none
- Finished by both: SGM ratio 0.125 (band 0.012), nodes 0.001, LP iterations 0.000, seconds saved 57.9
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 9 (sfacloc1_2_80, sfacloc1_2_90, sfacloc1_2_95, sfacloc1_3_80, sfacloc1_3_90, sfacloc1_3_95, sfacloc1_4_80, sfacloc1_4_90, sfacloc1_4_95), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.177 on 18 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sfacloc1_2_80 | limit | limit | 60.1 | 60.1 | 12.8954269814337 | 13.1036797851526 |
| sfacloc1_2_90 | limit | limit | 60.15 | 60.1 | 17.9749585973185 | 17.9967499878925 |
| sfacloc1_2_95 | limit | limit | 60.21 | 60.16 | 18.8500700342628 | 18.8500698822662 |
| sfacloc1_3_80 | limit | limit | 60.07 | 60.07 | 8.52305797486209 | 8.87935825376602 |
| sfacloc1_3_90 | limit | limit | 60.09 | 60.05 | 11.6688364149794 | 11.7337918958097 |
| sfacloc1_3_95 | limit | limit | 60.12 | 60.11 | 12.3024940522625 | 12.3024938961813 |
| sfacloc1_4_80 | limit | limit | 60.05 | 60.04 | 7.93943900839076 | 8.15524324184599 |
| sfacloc1_4_90 | limit | limit | 60.1 | 60.1 | 11.2769144948068 | 10.485043593301 |
| sfacloc1_4_95 | limit | limit | 60.1 | 60.11 | 11.184110574947 | 11.2444523006692 |
| sfacloc2_2_80 | solved | limit | 29.51 | 60.09 | 13.2795073576 | 14.7959926563 |
| sfacloc2_2_90 | solved | solved | 5.33 | 0.12 | 18.5941091941333 | 18.5941091941333 |
| sfacloc2_2_95 | solved | solved | 2.32 | 0.07 | 19.5775398528364 | 19.5775516542 |
| sfacloc2_3_80 | limit | solved | 60.05 | 55.6 | 11.0585180573333 | 11.0585180573333 |
| sfacloc2_3_90 | solved | solved | 19.49 | 0.21 | 15.0945010483333 | 15.0945010483333 |
| sfacloc2_3_95 | solved | solved | 8.58 | 0.17 | 16.1511201236667 | 16.1511201236667 |
| sfacloc2_4_80 | limit | solved | 60.06 | 0.82 | 9.95358173563334 | 9.95307141266667 |
| sfacloc2_4_90 | solved | solved | 14.45 | 0.18 | 13.4115033481667 | 13.4115033492667 |
| sfacloc2_4_95 | solved | solved | 8.63 | 0.17 | 14.2991773274 | 14.2991773274 |

</details>
