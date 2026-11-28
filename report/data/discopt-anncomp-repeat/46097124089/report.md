## discopt benchmark: `c53f89d721d545b9938d05b75ec474e308c4aed7` vs `a624e0f296f3314243337d429ff6e9e8b8f852d6`

- Base: `a624e0f296f3314243337d429ff6e9e8b8f852d6` = `a624e0f296`
- Candidate: `c53f89d721d545b9938d05b75ec474e308c4aed7` = `c53f89d721`
- Test set `discopt-anncomp-repeat`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 600 s): shifted geometric mean 476.24 s → 599.28 s, ratio **1.253**
- Finished by both (1): 476.24 s → 599.28 s, ratio **1.253**
- Largest speedups: none
- Largest slowdowns: ann_compressor_tanh (476.2 → 599.3 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.6, median 7.0, max 7.1 on 96 CPUs, from 20 samples; runnable processes min 7, median 8, max 12

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ann_compressor_tanh | solved | solved | 476.24 | 599.28 | 22331.900637354178 | 22331.900637354178 |

</details>
