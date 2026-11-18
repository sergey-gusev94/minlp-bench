## discopt benchmark: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` vs `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06`

- Base: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` = `4f9e3f0eb1`, options `{'DISCOPT_PEDIGREE_LIFTING': '0', 'DISCOPT_PEDIGREE_DEEP': '0'}`
- Candidate: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` = `4f9e3f0eb1`, options `{'DISCOPT_PEDIGREE_LIFTING': '1', 'DISCOPT_PEDIGREE_DEEP': '0'}`
- Test set `affected/discopt-pedigree-lifting`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 5 |
| unverified | 0 | 0 |
| limit | 8 | 3 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (5): pedigree_ex485, pedigree_ex485_2, pedigree_sp_top4_250, pedigree_sp_top4_300, pedigree_sp_top4_350tr  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 7.69 s, ratio **0.142**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.0, median 9.5, max 10.3 on 96 CPUs, from 3 samples; runnable processes min 8, median 12, max 12

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

3 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 3 |
| Mean final gap | 0.6132 | 0.0001 |
| Mean primal gap to reference | 0.6084 | 0.0000 |
| Mean dual gap to reference | 0.0169 | 0.0001 |

Candidate against base: incumbent better on 3, worse on 0, same on 0, missing in both on 0; bound better on 3, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 8 instances at 60 s (shift 1 s): 0 finished by both, 3 unfinished by both
- Clear gains: 5 (pedigree_ex485, pedigree_ex485_2, pedigree_sp_top4_250, pedigree_sp_top4_300, pedigree_sp_top4_350tr)
- Clear gains by family: pedigree 5; seconds saved on them: at least 291.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 3 (pedigree_ex1058, pedigree_sp_top5_200, pedigree_sp_top5_250), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| pedigree_ex1058 | limit | limit | 60.69 | 6.72 | None | -21944.87 |
| pedigree_ex485 | limit | solved | 61.14 | 1.37 | None | -21931.57 |
| pedigree_ex485_2 | limit | solved | 61.09 | 1.37 | -25689.58 | -25766.82 |
| pedigree_sp_top4_250 | limit | solved | 61.39 | 2.22 | -13628.5 | -23176.19 |
| pedigree_sp_top4_300 | limit | solved | 60.59 | 1.92 | -14573.44 | -23176.19 |
| pedigree_sp_top4_350tr | limit | solved | 60.75 | 1.72 | -17911.670000000002 | -23003.31 |
| pedigree_sp_top5_200 | limit | limit | 61.34 | 4.57 | -13599.5 | -23176.19 |
| pedigree_sp_top5_250 | limit | limit | 70.05 | 6.22 | -13628.5 | -23176.19 |

</details>
