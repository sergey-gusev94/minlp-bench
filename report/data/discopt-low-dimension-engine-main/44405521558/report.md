## discopt benchmark: `d02386375b9f177e578c543e112fe47fa0497bfb` vs `d02386375b9f177e578c543e112fe47fa0497bfb`

- Base: `d02386375b9f177e578c543e112fe47fa0497bfb` = `d02386375b`, options `{'DISCOPT_LOW_DIMENSION_ENGINE': '0'}`
- Candidate: `d02386375b9f177e578c543e112fe47fa0497bfb` = `d02386375b`, options `{'DISCOPT_LOW_DIMENSION_ENGINE': '1'}`
- Test set `affected/discopt-low-dimension-engine`: 7 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 6 |
| unverified | 0 | 0 |
| limit | 4 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): kriging_peaks-red010, kriging_peaks-red020, kriging_peaks-red200  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 37.77 s → 1.94 s, ratio **0.076**
- Finished by both (3): 20.19 s → 0.73 s, ratio **0.082**
- Largest speedups: kriging_peaks-red100 (37.4 → 0.9 s), kriging_peaks-red050 (26.7 → 0.7 s), kriging_peaks-red030 (7.9 → 0.6 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 9.3, median 12.0, max 12.8 on 96 CPUs, from 3 samples; runnable processes min 11, median 15, max 15

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.9419 | 0.9419 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.9419 | 0.9419 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 7 instances at 60 s (shift 1 s): 3 finished by both, 1 unfinished by both
- Clear gains: 3 (kriging_peaks-red010, kriging_peaks-red020, kriging_peaks-red200)
- Clear gains by family: kriging 3; seconds saved on them: at least 177.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.082 (band 0.040), nodes 0.250, LP iterations unknown, seconds saved 69.9
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 7 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| kriging_peaks-red010 | limit | solved | 60.94 | 0.57 | 0.2911207821735342 | 0.2911207821735342 |
| kriging_peaks-red020 | limit | solved | 60.99 | 0.57 | 0.3724285365612836 | 0.3724285365612835 |
| kriging_peaks-red030 | solved | solved | 7.92 | 0.62 | -1.5865879183085931 | -1.5865879183085931 |
| kriging_peaks-red050 | solved | solved | 26.75 | 0.67 | -1.156589910008526 | -1.1565899100085262 |
| kriging_peaks-red100 | solved | solved | 37.41 | 0.92 | -2.637512381524761 | -2.63751238152476 |
| kriging_peaks-red200 | limit | solved | 60.54 | 1.47 | -3.8901988035880826 | -3.8901988035880835 |
| kriging_peaks-red500 | limit | limit | 60.84 | 60.84 | -4.927978685952789 | -4.927978685952789 |

</details>
