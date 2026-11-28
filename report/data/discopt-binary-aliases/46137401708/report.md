## discopt benchmark: `7df741c589d245ce68b84b9de50f10cfa48decae` vs `7df741c589d245ce68b84b9de50f10cfa48decae`

- Base: `7df741c589d245ce68b84b9de50f10cfa48decae` = `7df741c589`, options `{'DISCOPT_BINARY_ALIASES': '0'}`
- Candidate: `7df741c589d245ce68b84b9de50f10cfa48decae` = `7df741c589`, options `{'DISCOPT_BINARY_ALIASES': '1'}`
- Test set `affected/discopt-binary-aliases`: 13 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 11 | 12 |
| unverified | 0 | 0 |
| limit | 2 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): ising2_5-300_5555  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 17.16 s → 10.85 s, ratio **0.768**
- Finished by both (11): 5.43 s → 5.08 s, ratio **0.978**
- Largest speedups: toroidal2g20_5555 (46.7 → 34.3 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 7.8, median 8.1, max 9.3 on 96 CPUs, from 21 samples; runnable processes min 8, median 9, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.0475 | 0.0475 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.0475 | 0.0475 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 13 instances at 600 s (shift 10 s): 11 finished by both, 1 unfinished by both
- Clear gains: 1 (ising2_5-300_5555)
- Clear gains by family: ising 1; seconds saved on them: at least 584.9
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.978 (band 0.010), nodes 1.013, LP iterations 0.980, seconds saved 12.4
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 13 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ising2_5-300_5555 | limit | solved | 600.81 | 15.13 | 8204037.0 | 8579363.0 |
| qspp_0_10_0_1_10_1 | solved | solved | 1.92 | 1.92 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | solved | solved | 2.52 | 2.53 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | solved | solved | 3.28 | 3.22 | 959.0 | 959.0 |
| qspp_0_13_0_1_10_1 | solved | solved | 4.72 | 4.78 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 7.18 | 7.12 | 1363.0 | 1363.0 |
| sonet22v5 | solved | solved | 2.02 | 2.07 | -22984.0 | -22984.0 |
| sonet23v4 | solved | solved | 10.08 | 10.03 | -22747.5 | -22747.5 |
| sonet24v5 | solved | solved | 2.27 | 2.27 | -34704.0 | -34704.0 |
| sonet25v6 | solved | solved | 2.42 | 2.42 | -30820.0 | -30820.0 |
| sonetgr17 | solved | solved | 1.27 | 1.27 | -9594.0 | -9594.0 |
| toroidal2g20_5555 | solved | solved | 46.68 | 34.31 | 24838941.999999996 | 24838942.0 |
| toroidal3g7_6666 | limit | limit | 598.82 | 598.87 | 33611981.0 | 33611981.0 |

</details>
