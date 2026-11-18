## discopt benchmark: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` vs `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06`

- Base: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` = `4f9e3f0eb1`, options `{'DISCOPT_PEDIGREE_LIFTING': '1', 'DISCOPT_PEDIGREE_DEEP': '0'}`
- Candidate: `4f9e3f0eb190d59f62efc5ac7e6655af8ece6c06` = `4f9e3f0eb1`, options `{'DISCOPT_PEDIGREE_LIFTING': '1', 'DISCOPT_PEDIGREE_DEEP': '1'}`
- Test set `affected/discopt-pedigree-deep`: 2 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 2 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): pedigree_sim400  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 25.63 s, ratio **0.437**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.2, median 4.5, max 4.7 on 96 CPUs, from 4 samples; runnable processes min 5, median 7, max 10

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 0 | 1 |
| Mean final gap | 1.0000 | 0.0001 |
| Mean primal gap to reference | 1.0000 | 0.0000 |
| Mean dual gap to reference | 1.0000 | 0.0000 |

Candidate against base: incumbent better on 1, worse on 0, same on 0, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 2 instances at 60 s (shift 1 s): 0 finished by both, 1 unfinished by both
- Clear gains: 1 (pedigree_sim400)
- Clear gains by family: pedigree 1; seconds saved on them: at least 49.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 1 (pedigree_sim2000), materially worse 0 (none); better where the feature did not act, not counted: none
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
| pedigree_sim2000 | limit | limit | 93.58 | 31.4 | None | -9820.97 |
| pedigree_sim400 | limit | solved | 61.74 | 10.63 | -2152.0 | -2588.21 |

</details>
