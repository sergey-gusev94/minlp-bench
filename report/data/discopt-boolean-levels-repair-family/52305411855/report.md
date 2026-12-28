## discopt benchmark: `6b56cb51069d14756556d786ad6001f7019d53b2` vs `6b56cb51069d14756556d786ad6001f7019d53b2`

- Base: `6b56cb51069d14756556d786ad6001f7019d53b2` = `6b56cb5106`, options `{'DISCOPT_BOOLEAN_EXACT': '1', 'DISCOPT_BOOLEAN_EXACT_LEVELS': '0'}`
- Candidate: `6b56cb51069d14756556d786ad6001f7019d53b2` = `6b56cb5106`, options `{'DISCOPT_BOOLEAN_EXACT': '1', 'DISCOPT_BOOLEAN_EXACT_LEVELS': '1'}`
- Test set `affected/discopt-boolean-levels-main`: 18 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 15 | 18 |
| minlplib | 3 | 0 |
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

- All instances (unfinished counted at 600 s): shifted geometric mean 145.38 s → 7.06 s, ratio **0.110**
- Finished by both (9): 29.58 s → 1.10 s, ratio **0.280**
- Largest speedups: sporttournament28 (415.9 → 1.1 s), sporttournament24 (152.1 → 1.1 s), sporttournament22 (153.9 → 1.2 s), sporttournament20 (40.4 → 1.3 s), sporttournament18 (16.0 → 0.9 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 25.6, median 29.6, max 50.3 on 96 CPUs, from 21 samples; runnable processes min 20, median 28, max 55

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 18 instances at 600 s (shift 10 s): 9 finished by both, 0 unfinished by both
- Clear gains: 14 (sporttournament18, sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44)
- Clear gains by family: sporttournament 14; seconds saved on them: at least 5899.0
- Clear losses: 0 (none)
- Finished by the candidate where the base stopped at the limit, not a clear gain: none
- Lost after the base finished after 11/12 of the limit, not counted: none
- Finished by both: SGM ratio 0.281 (band 0.010), nodes 0.012, LP iterations unknown, seconds saved 773.4
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sporttournament08 | solved | solved | 0.97 | 0.98 | 24.0 | 24.0 |
| sporttournament10 | solved | solved | 1.22 | 1.07 | 44.0 | 44.0 |
| sporttournament12 | solved | solved | 1.42 | 1.07 | 68.0 | 68.0 |
| sporttournament16 | solved | solved | 1.47 | 1.27 | 130.0 | 130.0 |
| sporttournament18 | solved | solved | 15.96 | 0.87 | 160.0 | 160.0 |
| sporttournament20 | solved | solved | 40.39 | 1.27 | 192.0 | 192.0 |
| sporttournament22 | solved | solved | 153.94 | 1.22 | 234.0 | 234.0 |
| sporttournament24 | solved | solved | 152.09 | 1.08 | 282.0 | 282.0 |
| sporttournament26 | limit | solved | 598.86 | 1.72 | 332.0000000000001 | 334.0 |
| sporttournament28 | solved | solved | 415.88 | 1.12 | 384.0 | 384.0 |
| sporttournament30 | limit | solved | 598.83 | 1.77 | 416.0000000000035 | 422.0 |
| sporttournament32 | limit | solved | 599.43 | 2.12 | 470.0 | 478.0 |
| sporttournament34 | limit | solved | 599.0 | 5.88 | 540.0 | 554.0 |
| sporttournament36 | limit | solved | 599.51 | 10.99 | 588.0 | 602.0 |
| sporttournament38 | limit | solved | 599.4 | 13.0 | 654.0000000000003 | 682.0 |
| sporttournament40 | limit | solved | 599.12 | 29.43 | 716.0 | 746.0 |
| sporttournament42 | limit | solved | 599.45 | 74.01 | 818.0 | 850.0 |
| sporttournament44 | limit | solved | 600.55 | 128.4 | 882.0 | 922.0 |

</details>
