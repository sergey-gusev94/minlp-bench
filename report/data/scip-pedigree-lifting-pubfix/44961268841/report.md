## scip benchmark: `0d91a627dd8dd76321e616ec1ec9f1ad9b9ab9e4` vs `0d91a627dd8dd76321e616ec1ec9f1ad9b9ab9e4`

- Base: `0d91a627dd8dd76321e616ec1ec9f1ad9b9ab9e4` = `0d91a627dd`, options `{'presolving/pedigreelift/enabled': 'FALSE', 'presolving/pedigreedeep/enabled': 'FALSE'}`
- Candidate: `0d91a627dd8dd76321e616ec1ec9f1ad9b9ab9e4` = `0d91a627dd`, options `{'presolving/pedigreelift/enabled': 'TRUE', 'presolving/pedigreedeep/enabled': 'FALSE'}`
- Test set `affected/scip-pedigree-lifting`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 4 | 8 |
| unverified | 0 | 0 |
| limit | 4 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (4): pedigree_ex1058, pedigree_sp_top4_250, pedigree_sp_top5_200, pedigree_sp_top5_250  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 43.31 s → 6.95 s, ratio **0.179**
- Finished by both (4): 31.18 s → 3.00 s, ratio **0.124**
- Largest speedups: pedigree_ex485 (50.2 → 3.1 s), pedigree_ex485_2 (24.7 → 2.1 s), pedigree_sp_top4_350tr (25.6 → 2.5 s), pedigree_sp_top4_300 (29.7 → 4.8 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 9.9, median 10.4, max 11.5 on 96 CPUs, from 3 samples; runnable processes min 9, median 11, max 14

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 8 instances at 60 s (shift 1 s): 4 finished by both, 0 unfinished by both
- Clear gains: 4 (pedigree_ex1058, pedigree_sp_top4_250, pedigree_sp_top5_200, pedigree_sp_top5_250)
- Clear gains by family: pedigree 4; seconds saved on them: at least 173.5
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.124 (band 0.015), nodes 0.009, LP iterations 0.036, seconds saved 117.7
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.604 on 8 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| pedigree_ex1058 | limit | solved | 60.24 | 29.21 | -21652.5 | -21944.87 |
| pedigree_ex485 | solved | solved | 50.18 | 3.08 | -21931.57 | -21931.57 |
| pedigree_ex485_2 | solved | solved | 24.7 | 2.07 | -25766.82 | -25766.82 |
| pedigree_sp_top4_250 | limit | solved | 60.15 | 6.93 | -23141.94 | -23176.19 |
| pedigree_sp_top4_300 | solved | solved | 29.71 | 4.82 | -23176.19 | -23176.19 |
| pedigree_sp_top4_350tr | solved | solved | 25.55 | 2.52 | -23003.31 | -23003.31 |
| pedigree_sp_top5_200 | limit | solved | 60.2 | 16.69 | -22466.54 | -23176.19 |
| pedigree_sp_top5_250 | limit | solved | 60.16 | 13.69 | -22978.18 | -23176.19 |

</details>
