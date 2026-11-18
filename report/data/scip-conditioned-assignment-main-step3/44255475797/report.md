## scip benchmark: `8d8c6384b278b52e600f21c6211a8a3a2995aa71` vs `7e2d05da9e3f7c788a60db24fb98ed5e282434ba`

- Base: `7e2d05da9e3f7c788a60db24fb98ed5e282434ba` = `7e2d05da9e`
- Candidate: `8d8c6384b278b52e600f21c6211a8a3a2995aa71` = `8d8c6384b2`
- Test set `scip-conditioned-assignment-main-step3`: 5 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 3 | 3 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 264.04 s → 263.62 s, ratio **0.998**
- Finished by both (2): 72.52 s → 72.20 s, ratio **0.996**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 0.995, p10 0.993, p90 0.998 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.5, median 11.1, max 12.4 on 96 CPUs, from 21 samples; runnable processes min 10, median 12, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

3 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 3 |
| Mean final gap | 0.7742 | 0.7742 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.7742 | 0.7742 |

Candidate against base: incumbent better on 0, worse on 0, same on 3, missing in both on 0; bound better on 1, worse on 1, same on 1, missing in both on 0.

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
- Without a paired result in this run: crossdock_15x7, crossdock_15x8, pb302035, pb302055, pb302075, pb302095, pb351535, pb351555, pb351575, pb351595, qap, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1

### Outside A

- 5 instances at 600 s, 2 finished by both
- Identity on nodes and LP iterations: 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.998; finished by both 0.996 (band 0.025)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 5 of 5 instances; small cost: yes

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| arki0011 | limit | limit | 600.21 | 600.18 | -224086.460346173 | -224086.460346173 |
| casctanks | limit | limit | 601.14 | 601.15 | 9.16347696660401 | 9.16347696660401 |
| cesam2log | limit | limit | 601.09 | 600.94 | 0.507960353178554 | 0.507960353178554 |
| radar-2000-10-a-6_lat_7 | solved | solved | 84.12 | 83.97 | 2638.99999999146 | 2638.99999999146 |
| sfacloc2_3_80 | solved | solved | 62.35 | 61.9 | 11.0585180573333 | 11.0585180573333 |

</details>
