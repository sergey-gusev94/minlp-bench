## discopt benchmark: `b11c206726e91b5ff81177e0198e513ee93d1393` vs `a81e2eb4d64ed5253357d3e4cae6382a894867fb`

- Base: `a81e2eb4d64ed5253357d3e4cae6382a894867fb` = `a81e2eb4d6`
- Candidate: `b11c206726e91b5ff81177e0198e513ee93d1393` = `b11c206726`, options `{'DISCOPT_PEDIGREE_DEEP_BEST_CHECKED': '1'}`
- Test set `affected/discopt-pedigree-deep`: 2 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 2 |
| unverified | 0 | 0 |
| limit | 1 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): pedigree_sim2000  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 26.09 s → 24.08 s, ratio **0.926**
- Finished by both (1): 11.03 s → 11.03 s, ratio **1.000**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 12.1, median 13.8, max 15.5 on 96 CPUs, from 2 samples; runnable processes min 7, median 9, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 2 instances at 60 s (shift 1 s): 1 finished by both, 0 unfinished by both
- Clear gains: 1 (pedigree_sim2000)
- Clear gains by family: pedigree 1; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.000 (band 0.069), nodes 1.000, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| pedigree_sim2000 | limit | solved | 37.06 | 51.28 | -9820.97 | -9820.97 |
| pedigree_sim400 | solved | solved | 11.03 | 11.03 | -2588.21 | -2588.21 |

</details>
