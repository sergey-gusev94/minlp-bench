## scip benchmark: `82402b498fa39042eb1ba66b5b0d203e4b4760d7` vs `82402b498fa39042eb1ba66b5b0d203e4b4760d7`

- Base: `82402b498fa39042eb1ba66b5b0d203e4b4760d7` = `82402b498f`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'FALSE', 'randomization/randomseedshift': '1'}`
- Candidate: `82402b498fa39042eb1ba66b5b0d203e4b4760d7` = `82402b498f`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-boolean-levels-repair-seed`: 3 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 2 | 2 |
| minlplib | 0 | 0 |
| solver | 1 | 1 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| check_error | 0 | 0 |

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 20.73 s → 20.71 s, ratio **0.999**
- Finished by both (2): 11.97 s → 11.95 s, ratio **0.999**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 0.999, p10 0.999, p90 1.000 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 23.6, median 25.1, max 25.4 on 96 CPUs, from 3 samples; runnable processes min 26, median 26, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.2606 | 0.2605 |
| Mean primal gap to reference | 0.0463 | 0.0463 |
| Mean dual gap to reference | 0.2248 | 0.2246 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished by the candidate where the base stopped at the limit, not a clear gain: none
- Lost after the base finished after 11/12 of the limit, not counted: none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: sporttournament08, sporttournament10, sporttournament12, sporttournament16, sporttournament18, sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44

### Outside A

- 3 instances at 60 s, 2 finished by both
- Identity on nodes and LP iterations: 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both 0.999 (band 0.018)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 3 of 3 instances; small cost: yes

<details><summary>All 3 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| edgecross22-048 | solved | solved | 46.73 | 46.68 | 84.0 | 84.0 |
| fo8_ar5_1 | limit | limit | 60.16 | 60.15 | 23.4680313429775 | 23.4680313429775 |
| kriging_peaks-red500 | solved | solved | 2.52 | 2.52 | -4.92797868595211 | -4.92797868595211 |

</details>
