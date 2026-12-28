## scip benchmark: `4286d3e1366ca247c87887dc21e1c48d6884481e` vs `4286d3e1366ca247c87887dc21e1c48d6884481e`

- Base: `4286d3e1366ca247c87887dc21e1c48d6884481e` = `4286d3e136`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'FALSE'}`
- Candidate: `4286d3e1366ca247c87887dc21e1c48d6884481e` = `4286d3e136`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'TRUE'}`
- Test set `affected/scip-boolean-levels`: 18 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 18 | 18 |
| minlplib | 0 | 0 |
| solver | 0 | 0 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| check_error | 0 | 0 |

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 9 | 18 |
| unverified | 0 | 0 |
| limit | 9 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (9): sporttournament26, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 121.45 s → 4.73 s, ratio **0.112**
- Finished by both (9): 18.32 s → 0.09 s, ratio **0.356**
- Largest speedups: sporttournament28 (302.3 → 0.3 s), sporttournament24 (163.9 → 0.1 s), sporttournament22 (43.1 → 0.1 s), sporttournament20 (14.3 → 0.1 s), sporttournament18 (4.0 → 0.1 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 35.1, median 49.0, max 49.5 on 96 CPUs, from 21 samples; runnable processes min 27, median 50, max 55

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 18 instances at 600 s (shift 10 s): 9 finished by both, 0 unfinished by both
- Clear gains: 13 (sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44)
- Clear gains by family: sporttournament 13; seconds saved on them: at least 5721.9
- Clear losses: 0 (none)
- Finished by the candidate where the base stopped at the limit, not a clear gain: none
- Lost after the base finished after 11/12 of the limit, not counted: none
- Finished by both: SGM ratio 0.356 (band 0.012), nodes 0.010, LP iterations 0.000, seconds saved 528.6
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.249 on 18 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sporttournament08 | solved | solved | 0.37 | 0.04 | 24.0 | 24.0 |
| sporttournament10 | solved | solved | 0.36 | 0.03 | 44.0 | 44.0 |
| sporttournament12 | solved | solved | 0.37 | 0.03 | 68.0 | 68.0 |
| sporttournament16 | solved | solved | 0.72 | 0.07 | 130.0 | 130.0 |
| sporttournament18 | solved | solved | 4.02 | 0.06 | 160.0 | 160.0 |
| sporttournament20 | solved | solved | 14.29 | 0.12 | 192.0 | 192.0 |
| sporttournament22 | solved | solved | 43.08 | 0.12 | 234.0 | 234.0 |
| sporttournament24 | solved | solved | 163.94 | 0.12 | 282.0 | 282.0 |
| sporttournament26 | limit | solved | 600.43 | 0.22 | 334.0 | 334.0 |
| sporttournament28 | solved | solved | 302.28 | 0.27 | 384.0 | 384.0 |
| sporttournament30 | limit | solved | 600.12 | 0.52 | 420.0 | 422.0 |
| sporttournament32 | limit | solved | 600.12 | 1.07 | 476.0 | 478.0 |
| sporttournament34 | limit | solved | 600.1 | 2.12 | 550.0 | 554.0 |
| sporttournament36 | limit | solved | 600.07 | 4.63 | 598.0 | 602.0 |
| sporttournament38 | limit | solved | 600.09 | 10.23 | 672.0 | 682.0 |
| sporttournament40 | limit | solved | 600.1 | 22.06 | 720.0 | 746.0 |
| sporttournament42 | limit | solved | 600.09 | 48.85 | 826.0 | 850.0 |
| sporttournament44 | limit | solved | 600.13 | 111.41 | 896.0 | 922.0 |

</details>
