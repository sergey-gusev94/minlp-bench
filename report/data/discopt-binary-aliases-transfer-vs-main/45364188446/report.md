## discopt benchmark: `59ed3aa9904faf9c95c7979ab4d33cc631e01161` vs `a81e2eb4d64ed5253357d3e4cae6382a894867fb`

- Base: `a81e2eb4d64ed5253357d3e4cae6382a894867fb` = `a81e2eb4d6`, options `{'DISCOPT_BINARY_ALIASES': '1'}`
- Candidate: `59ed3aa9904faf9c95c7979ab4d33cc631e01161` = `59ed3aa990`, options `{'DISCOPT_BINARY_ALIASES': '1'}`
- Test set `affected/discopt-binary-aliases`: 13 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 10 | 11 |
| unverified | 0 | 0 |
| limit | 3 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): toroidal2g20_5555  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 6.51 s → 6.23 s, ratio **0.962**
- Finished by both (10): 3.01 s → 2.98 s, ratio **0.993**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 10.0, median 10.2, max 10.4 on 96 CPUs, from 3 samples; runnable processes min 10, median 11, max 15

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.2315 | 0.2313 |
| Mean primal gap to reference | 0.0227 | 0.0227 |
| Mean dual gap to reference | 0.2130 | 0.2127 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 0; bound better on 2, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 13 instances at 60 s (shift 1 s): 10 finished by both, 2 unfinished by both
- Clear gains: 1 (toroidal2g20_5555)
- Clear gains by family: toroidal 1; seconds saved on them: at least 21.7
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.994 (band 0.022), nodes 1.000, LP iterations unknown, seconds saved 0.2
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 13 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ising2_5-300_5555 | limit | limit | 62.69 | 62.69 | 8557730.0 | 8557730.0 |
| qspp_0_10_0_1_10_1 | solved | solved | 1.87 | 1.82 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | solved | solved | 2.37 | 2.37 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | solved | solved | 3.07 | 3.12 | 959.0 | 959.0 |
| qspp_0_13_0_1_10_1 | solved | solved | 4.57 | 4.52 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 7.02 | 6.98 | 1363.0 | 1363.0 |
| sonet22v5 | solved | solved | 1.97 | 1.97 | -22984.0 | -22984.0 |
| sonet23v4 | solved | solved | 7.37 | 7.32 | -22747.5 | -22747.5 |
| sonet24v5 | solved | solved | 2.22 | 2.17 | -34704.0 | -34704.0 |
| sonet25v6 | solved | solved | 2.37 | 2.37 | -30820.0 | -30820.0 |
| sonetgr17 | solved | solved | 1.27 | 1.22 | -9594.0 | -9594.0 |
| toroidal2g20_5555 | limit | solved | 60.79 | 38.31 | 24838942.0 | 24838942.0 |
| toroidal3g7_6666 | limit | limit | 60.89 | 60.89 | 32172583.0 | 32172583.0 |

</details>
