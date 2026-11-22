## scip benchmark: `14a3d1c6e96b7e451a114070a4c8c0ec4bb9be40` vs `14a3d1c6e96b7e451a114070a4c8c0ec4bb9be40`

- Base: `14a3d1c6e96b7e451a114070a4c8c0ec4bb9be40` = `14a3d1c6e9`, options `{'presolving/nuclear/enabled': 'FALSE'}`
- Candidate: `14a3d1c6e96b7e451a114070a4c8c0ec4bb9be40` = `14a3d1c6e9`, options `{'presolving/nuclear/enabled': 'TRUE'}`
- Test set `affected/scip-nuclear-root-bounds`: 18 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 18 | 18 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 9.2, median 18.0, max 21.1 on 96 CPUs, from 5 samples; runnable processes min 12, median 18, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

18 instances, 16 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 10 |
| Mean final gap | 0.9640 | 0.5114 |
| Mean primal gap to reference | 0.6352 | 0.3860 |
| Mean dual gap to reference | 0.9405 | 0.0881 |

Candidate against base: incumbent better on 10, worse on 2, same on 0, missing in both on 6; bound better on 18, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 18 instances at 60 s (shift 1 s): 0 finished by both, 18 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 18 (nuclear104, nuclear10a, nuclear10b, nuclear14, nuclear14a, nuclear14b, nuclear25, nuclear25a, nuclear25b, nuclear49, nuclear49a, nuclear49b, nuclearva, nuclearvb, nuclearvc, nuclearvd, nuclearve, nuclearvf), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.468 on 18 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| nuclear104 | limit | limit | 60.29 | 60.29 | None | None |
| nuclear10a | limit | limit | 63.9 | 60.24 | None | None |
| nuclear10b | limit | limit | 60.24 | 60.34 | None | None |
| nuclear14 | limit | limit | 60.09 | 60.1 | None | -1.11505897203816 |
| nuclear14a | limit | limit | 60.09 | 60.1 | -1.07650194950474 | None |
| nuclear14b | limit | limit | 60.11 | 60.11 | -1.09128334248732 | -1.11358258817969 |
| nuclear25 | limit | limit | 60.09 | 60.12 | None | -1.10335716120958 |
| nuclear25a | limit | limit | 60.05 | 60.09 | None | -1.05903440994768 |
| nuclear25b | limit | limit | 60.11 | 60.11 | -1.08094549794632 | -1.08686737366872 |
| nuclear49 | limit | limit | 60.14 | 60.5 | -1.13787024534575 | None |
| nuclear49a | limit | limit | 60.15 | 60.14 | None | None |
| nuclear49b | limit | limit | 60.35 | 60.69 | None | None |
| nuclearva | limit | limit | 60.09 | 60.09 | None | None |
| nuclearvb | limit | limit | 60.09 | 60.09 | -1.01424487535746 | -1.02264655054025 |
| nuclearvc | limit | limit | 60.04 | 60.09 | -0.980254808523873 | -0.993640770382173 |
| nuclearvd | limit | limit | 60.1 | 60.06 | None | -1.02680847991723 |
| nuclearve | limit | limit | 60.09 | 60.09 | None | -1.02809929340392 |
| nuclearvf | limit | limit | 60.09 | 60.09 | None | -1.01213161851331 |

</details>
