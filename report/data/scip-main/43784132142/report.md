## scip benchmark: `3b4cb63899f2d976204c1ea8498ecd2f409d5e50` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `3b4cb63899f2d976204c1ea8498ecd2f409d5e50` = `3b4cb63899`, options `{'randomization/randomseedshift': '1'}`
- Test set `scip-main-epoch3-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 60 s): shifted geometric mean 36.76 s → 37.27 s, ratio **1.013**
- Finished by both (1): 36.76 s → 37.27 s, ratio **1.013**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 15.8, median 16.1, max 16.3 on 96 CPUs, from 2 samples; runnable processes min 18, median 19, max 20

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| rsyn0815m04hfsg | solved | solved | 36.76 | 37.27 | 3410.85525864203 | 3410.85525864203 |

</details>
