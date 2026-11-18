## scip benchmark: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` vs `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a`

- Base: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` = `9d7add26a4`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'FALSE'}`
- Candidate: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` = `9d7add26a4`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'TRUE'}`
- Test set `scip-boolean-levels-step3`: 5 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 486.50 s → 485.50 s, ratio **0.998**
- Finished by both (1): 207.91 s → 205.71 s, ratio **0.990**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.7, median 13.1, max 14.1 on 96 CPUs, from 21 samples; runnable processes min 8, median 14, max 16

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.6908 | 0.6908 |
| Mean primal gap to reference | 0.0002 | 0.0002 |
| Mean dual gap to reference | 0.3814 | 0.3814 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 2; bound better on 0, worse on 0, same on 4, missing in both on 0.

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
- Without a paired result in this run: sporttournament08, sporttournament10, sporttournament12, sporttournament16, sporttournament18, sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44

### Outside A

- 5 instances at 600 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.998; finished by both 0.990 (band 0.036)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 5 of 5 instances; small cost: yes

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| arki0011 | limit | limit | 600.19 | 600.18 | -224086.460346173 | -224086.460346173 |
| ball_mk4_10 | limit | limit | 601.01 | 600.97 | None | None |
| elec50 | limit | limit | 600.19 | 600.18 | 1055.54045249601 | 1055.54045249601 |
| gams05 | limit | limit | 600.23 | 600.2 | None | None |
| kriging_peaks-full100 | solved | solved | 207.91 | 205.71 | -2.63753754449749 | -2.63753754449749 |

</details>
