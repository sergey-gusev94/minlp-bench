## discopt benchmark: `2768f6454defd3ffab055bfe4dbc9ea1962bfb93` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `2768f6454defd3ffab055bfe4dbc9ea1962bfb93` = `2768f6454d`, options `{'DISCOPT_LOCATION_ALLOCATION': '1'}`
- Test set `discopt-location-allocation-step3`: 12 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 10 | 10 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 550.91 s → 552.54 s, ratio **1.003**
- Finished by both (2): 358.75 s → 365.22 s, ratio **1.018**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.5, median 26.1, max 27.7 on 96 CPUs, from 21 samples; runnable processes min 9, median 27, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

10 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 7 | 7 |
| Mean final gap | 0.5331 | 0.5332 |
| Mean primal gap to reference | 0.0019 | 0.0019 |
| Mean dual gap to reference | 0.3321 | 0.3322 |

Candidate against base: incumbent better on 0, worse on 0, same on 7, missing in both on 3; bound better on 2, worse on 3, same on 5, missing in both on 0.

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
- Without a paired result in this run: sfacloc1_2_80, sfacloc1_2_90, sfacloc1_2_95, sfacloc1_3_80, sfacloc1_3_90, sfacloc1_3_95, sfacloc1_4_80, sfacloc1_4_90, sfacloc1_4_95, sfacloc2_2_80, sfacloc2_2_90, sfacloc2_2_95, sfacloc2_3_80, sfacloc2_3_90, sfacloc2_3_95, sfacloc2_4_80, sfacloc2_4_90, sfacloc2_4_95

### Outside A

- 12 instances at 600 s, 2 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 1 of 2 differ (crudeoil_pooling_ct2); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.003; finished by both 1.018 (band 0.017)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.001 s in total, 0.0000% of solve time; known on 12 of 12 instances; small cost: yes

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| chain200 | limit | limit | 600.48 | 601.69 | 5.068917341837985 | 5.0689173417935445 |
| clay0204hfsg | solved | solved | 245.43 | 245.56 | 6545.000001526237 | 6545.000001526237 |
| crudeoil_pooling_ct2 | solved | solved | 522.35 | 540.9 | 10246.219956219056 | 10246.219956097659 |
| ex6_2_11 | limit | limit | 600.49 | 600.68 | -2.6724077602097163e-06 | -2.6724077602097163e-06 |
| mpbp_06 | limit | limit | 600.38 | 600.56 | None | None |
| mpbp_47 | limit | limit | 600.58 | 600.69 | None | None |
| mpbp_48 | limit | limit | 601.32 | 601.31 | None | None |
| parallel | limit | limit | 600.94 | 601.24 | 924.295583553327 | 924.295583553327 |
| rsyn0820m02m | limit | limit | 601.15 | 601.24 | 1092.091100337763 | 1092.091100337763 |
| sssd18-08 | limit | limit | 600.88 | 601.07 | 832802.2901945736 | 832802.2901945736 |
| syn40m04hfsg | limit | limit | 601.23 | 601.37 | 901.7536978790456 | 901.7536978790456 |
| waterno2_03 | limit | limit | 600.63 | 600.78 | 116.59422569649284 | 116.59422569649284 |

</details>
