## discopt benchmark: `39b9ab561b9c39d8eae9696d908f5a785a7524bd` vs `39b9ab561b9c39d8eae9696d908f5a785a7524bd`

- Base: `39b9ab561b9c39d8eae9696d908f5a785a7524bd` = `39b9ab561b`, options `{'DISCOPT_LOCATION_ALLOCATION': '0'}`
- Candidate: `39b9ab561b9c39d8eae9696d908f5a785a7524bd` = `39b9ab561b`, options `{'DISCOPT_LOCATION_ALLOCATION': '1'}`
- Test set `affected/discopt-location-allocation`: 18 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 8 |
| unverified | 0 | 0 |
| limit | 16 | 10 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (6): sfacloc2_2_80, sfacloc2_3_90, sfacloc2_3_95, sfacloc2_4_80, sfacloc2_4_90, sfacloc2_4_95  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 48.77 s → 15.18 s, ratio **0.325**
- Finished by both (2): 8.77 s → 0.82 s, ratio **0.186**
- Largest speedups: sfacloc2_2_90 (11.3 → 0.9 s), sfacloc2_2_95 (6.8 → 0.8 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 7.3, median 14.6, max 20.4 on 96 CPUs, from 5 samples; runnable processes min 6, median 7, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

10 instances, 10 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.8832 | 0.2706 |
| Mean primal gap to reference | 0.1156 | 0.1168 |
| Mean dual gap to reference | 0.8817 | 0.2564 |

Candidate against base: incumbent better on 0, worse on 1, same on 8, missing in both on 1; bound better on 10, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 18 instances at 60 s (shift 1 s): 2 finished by both, 10 unfinished by both
- Clear gains: 6 (sfacloc2_2_80, sfacloc2_3_90, sfacloc2_3_95, sfacloc2_4_80, sfacloc2_4_90, sfacloc2_4_95)
- Clear gains by family: sfacloc 6; seconds saved on them: at least 343.7
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.186 (band 0.049), nodes 0.002, LP iterations unknown, seconds saved 16.4
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 9 (sfacloc1_2_80, sfacloc1_2_90, sfacloc1_2_95, sfacloc1_3_80, sfacloc1_3_90, sfacloc1_3_95, sfacloc1_4_80, sfacloc1_4_90, sfacloc1_4_95), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sfacloc1_2_80 | limit | limit | 60.74 | 60.85 | 12.85060329845079 | 12.85060329845079 |
| sfacloc1_2_90 | limit | limit | 60.44 | 60.45 | 17.891554625404524 | 17.891554625404524 |
| sfacloc1_2_95 | limit | limit | 60.44 | 60.49 | 18.85008278970909 | 18.85008278970909 |
| sfacloc1_3_80 | limit | limit | 60.75 | 60.84 | 8.980041920536008 | 9.101704496173845 |
| sfacloc1_3_90 | limit | limit | 60.49 | 60.49 | 11.712084771722637 | 11.712084771722637 |
| sfacloc1_3_95 | limit | limit | 60.5 | 60.5 | 12.456732324113338 | 12.456732324113338 |
| sfacloc1_4_80 | limit | limit | 60.84 | 60.89 | 8.43491566689057 | 8.43491566689057 |
| sfacloc1_4_90 | limit | limit | 60.5 | 60.5 | 10.572584835585271 | 10.572584835585271 |
| sfacloc1_4_95 | limit | limit | 60.45 | 60.5 | 11.187341856963457 | 11.187341856963457 |
| sfacloc2_2_80 | limit | solved | 60.65 | 2.57 | None | 13.279507357600009 |
| sfacloc2_2_90 | solved | solved | 11.28 | 0.87 | 18.59410919413333 | 18.594109194133335 |
| sfacloc2_2_95 | solved | solved | 6.77 | 0.77 | 19.57755165419995 | 19.577551654199993 |
| sfacloc2_3_80 | limit | limit | 60.69 | 60.69 | None | None |
| sfacloc2_3_90 | limit | solved | 60.39 | 2.42 | None | 15.094501048333322 |
| sfacloc2_3_95 | limit | solved | 60.44 | 2.37 | None | 16.151120123666665 |
| sfacloc2_4_80 | limit | solved | 60.7 | 4.12 | None | 9.95307141266667 |
| sfacloc2_4_90 | limit | solved | 60.44 | 2.42 | None | 13.411503349266663 |
| sfacloc2_4_95 | limit | solved | 60.49 | 2.42 | None | 14.299177327399994 |

</details>
