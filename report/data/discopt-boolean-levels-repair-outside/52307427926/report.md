## discopt benchmark: `6b56cb51069d14756556d786ad6001f7019d53b2` vs `6b56cb51069d14756556d786ad6001f7019d53b2`

- Base: `6b56cb51069d14756556d786ad6001f7019d53b2` = `6b56cb5106`, options `{'DISCOPT_BOOLEAN_EXACT': '1', 'DISCOPT_BOOLEAN_EXACT_LEVELS': '0'}`
- Candidate: `6b56cb51069d14756556d786ad6001f7019d53b2` = `6b56cb5106`, options `{'DISCOPT_BOOLEAN_EXACT': '1', 'DISCOPT_BOOLEAN_EXACT_LEVELS': '1'}`
- Test set `affected/discopt-boolean-levels-outside`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 0 | 0 |
| minlplib | 1 | 1 |
| solver | 0 | 0 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| check_error | 0 | 0 |

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 49.83 s → 49.93 s, ratio **1.002**
- Finished by both (1): 49.83 s → 49.93 s, ratio **1.002**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 17.4, median 18.9, max 20.5 on 96 CPUs, from 2 samples; runnable processes min 19, median 22.5, max 26

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 0 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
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

- 1 instances at 600 s, 1 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.002; finished by both 1.002 (band 0.025)
- Clear losses: none
- Gate overhead: at most 0.001 s on an instance, 0.001 s in total, 0.0020% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| flay04h | solved | solved | 49.83 | 49.93 | 54.40588206130466 | 54.40588206130466 |

</details>
