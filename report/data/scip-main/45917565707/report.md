## scip benchmark: `81218514b3f237bde4356da39fd1e48d3b8305d5` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `81218514b3f237bde4356da39fd1e48d3b8305d5` = `81218514b3`, options `{'randomization/randomseedshift': '1'}`
- Test set `scip-main-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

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

- All instances (unfinished counted at 60 s): shifted geometric mean 35.01 s → 31.40 s, ratio **0.900**
- Finished by both (1): 35.01 s → 31.40 s, ratio **0.900**
- Largest speedups: sfacloc2_2_80 (35.0 → 31.4 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.7, median 5.9, max 6.1 on 96 CPUs, from 2 samples; runnable processes min 6, median 7.5, max 9

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sfacloc2_2_80 | solved | solved | 35.01 | 31.4 | 13.2795073576 | 13.2795073576 |

</details>
