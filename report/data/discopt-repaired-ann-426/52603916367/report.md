## discopt benchmark: `6e303048b659cdd90becddc1f4483f54b7339431` vs `f3847a7f314fa3dbc1f95d1a7e9065faa02ee37e`

- Base: `f3847a7f314fa3dbc1f95d1a7e9065faa02ee37e` = `f3847a7f31`
- Candidate: `6e303048b659cdd90becddc1f4483f54b7339431` = `6e303048b6`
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
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 464.31 s → 464.17 s, ratio **1.000**
- Finished by both (1): 464.31 s → 464.17 s, ratio **1.000**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 23.3, median 30.4, max 32.6 on 96 CPUs, from 16 samples; runnable processes min 23, median 31, max 33

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ann_compressor_tanh | solved | solved | 464.31 | 464.17 | 22331.900637354174 | 22331.900637354174 |

</details>
