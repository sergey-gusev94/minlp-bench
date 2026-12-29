## discopt benchmark: `7e887e591f2a21c974c91f52a1c46cfcaf65f77d` vs `a624e0f296f3314243337d429ff6e9e8b8f852d6`

- Base: `a624e0f296f3314243337d429ff6e9e8b8f852d6` = `a624e0f296`
- Candidate: `7e887e591f2a21c974c91f52a1c46cfcaf65f77d` = `7e887e591f`
- Test set `discopt-anncomp-repeat`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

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
| solved | 1 | 0 |
| unverified | 0 | 0 |
| limit | 0 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (1): ann_compressor_tanh

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 477.44 s → 600.00 s, ratio **1.251**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 21.3, median 28.8, max 31.1 on 96 CPUs, from 21 samples; runnable processes min 22, median 31, max 37

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ann_compressor_tanh | solved | limit | 477.44 | 600.72 | 22331.900637354178 | 22331.900637354178 |

</details>
