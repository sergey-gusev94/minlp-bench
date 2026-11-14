## scip benchmark: `59fc52c59f767f3ac3b7cd1bb901e51be51c48ff` vs `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4`

- Base: `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4` = `1f1bdda0b4`
- Candidate: `59fc52c59f767f3ac3b7cd1bb901e51be51c48ff` = `59fc52c59f`, options `{'presolving/mixfix/enabled': 'TRUE'}`
- Test set `scip-mixfix-outside-step3`: 7 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 288.28 s → 290.90 s, ratio **1.009**
- Finished by both (3): 104.91 s → 107.28 s, ratio **1.021**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 3 instances with an identical search, median 1.033, p10 1.003, p90 1.037 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 17.4, median 19.4, max 22.6 on 96 CPUs, from 21 samples; runnable processes min 17, median 20, max 26

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 3 |
| Mean final gap | 0.7500 | 0.7500 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.6667 | 0.6667 |

Candidate against base: incumbent better on 0, worse on 0, same on 3, missing in both on 1; bound better on 0, worse on 2, same on 2, missing in both on 0.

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
- Without a paired result in this run: blend029, blend718, gabriel02, gabriel05, gabriel07

### Outside A

- 7 instances at 600 s, 3 finished by both
- Identity on nodes and LP iterations: 0 of 3 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.009; finished by both 1.021 (band 0.017)
- Clear losses: none
- Gate overhead: at most 0.035 s on an instance, 0.036 s in total, 0.0013% of solve time; known on 7 of 7 instances; small cost: yes

<details><summary>All 7 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| autocorr_bern20-15 | solved | solved | 84.93 | 88.18 | -5960.0 | -5960.0 |
| ball_mk4_10 | limit | limit | 601.22 | 601.22 | None | None |
| blend480 | solved | solved | 59.19 | 58.94 | 9.2266004024255 | 9.2266004024255 |
| cesam2log | limit | limit | 601.12 | 601.08 | 0.507960353178554 | 0.507960353178554 |
| chain50 | limit | limit | 601.07 | 601.17 | 5.07226148142917 | 5.07226148142917 |
| kriging_peaks-full100 | solved | solved | 220.98 | 228.31 | -2.63753754449749 | -2.63753754449749 |
| kriging_peaks-red050 | limit | limit | 600.16 | 600.19 | -1.15659057863612 | -1.15659057863612 |

</details>
