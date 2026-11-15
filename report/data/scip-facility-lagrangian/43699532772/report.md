## scip benchmark: `5d7c0df9da89f2343becd2f14d52ddc64bc9b6b0` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`
- Candidate: `5d7c0df9da89f2343becd2f14d52ddc64bc9b6b0` = `5d7c0df9da`, options `{'relaxing/facilitylagrangian/enabled': 'TRUE'}`
- Test set `scip-facility-lagrangian-epoch3-step3`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 6 | 6 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 600.00 s, ratio **1.000**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.2, median 26.0, max 26.2 on 96 CPUs, from 21 samples; runnable processes min 18, median 27, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.6529 | 0.6533 |
| Mean primal gap to reference | 0.3663 | 0.3663 |
| Mean dual gap to reference | 0.7218 | 0.7222 |

Candidate against base: incumbent better on 0, worse on 0, same on 5, missing in both on 1; bound better on 2, worse on 1, same on 3, missing in both on 0.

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
- Without a paired result in this run: supplychainp1_020306, supplychainp1_022020, supplychainp1_030510, supplychainp1_053050, supplychainr1_020306, supplychainr1_022020, supplychainr1_030510, supplychainr1_053050

### Outside A

- 6 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.141 s on an instance, 0.163 s in total, 0.0045% of solve time; known on 6 of 6 instances; small cost: yes

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| acopf_case6468rte_qcqp | limit | limit | 601.33 | 601.42 | None | None |
| cesam2cent | limit | limit | 601.17 | 601.15 | -535.94200959685 | -535.94200959685 |
| cesam2log | limit | limit | 601.12 | 601.13 | 0.507960353178554 | 0.507960353178554 |
| color_lab2_4x0 | limit | limit | 600.4 | 600.41 | 50.72499999875 | 50.72499999875 |
| kriging_peaks-red050 | limit | limit | 600.13 | 600.18 | -1.15659084571144 | -1.15659057863612 |
| pb302095 | limit | limit | 601.09 | 601.04 | 5973778.0 | 5973778.0 |

</details>
