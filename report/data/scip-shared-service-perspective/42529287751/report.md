## scip benchmark: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` = `7e487d66d2`, options `{'separating/sharedservice/enabled': 'TRUE'}`
- Test set `scip-shared-service-perspective-step2b`: 15 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 14 | 15 |
| unverified | 0 | 0 |
| limit | 1 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sssd25-04persp  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 21.46 s → 13.11 s, ratio **0.735**
- Finished by both (14): 15.46 s → 14.11 s, ratio **0.947**
- Largest speedups: sssd15-08 (79.9 → 12.3 s), sssd08-04persp (9.8 → 4.3 s), sssd16-07 (44.5 → 30.0 s), sssd22-08 (48.6 → 37.3 s)
- Largest slowdowns: sssd15-06 (6.2 → 13.1 s), sssd18-08 (50.2 → 73.6 s), sssd18-06 (4.1 → 9.1 s), sssd20-08 (45.1 → 61.8 s), sssd20-04 (2.6 → 4.0 s), sssd12-05 (2.1 → 3.5 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 0.5, median 1.2, max 6.2 on 96 CPUs, from 21 samples; runnable processes min 2, median 2, max 13

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 15 instances at 600 s (shift 10 s): 14 finished by both, 0 unfinished by both
- Clear gains: 1 (sssd25-04persp)
- Clear gains by family: sssd 1; seconds saved on them: at least 597.2
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.947 (band 0.010), nodes 0.568, LP iterations 0.824, seconds saved 46.2
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.068 on 15 instances
- Without a paired result in this run: sssd12-05persp, sssd15-04persp, sssd15-06persp, sssd15-08persp, sssd16-07persp, sssd18-06persp, sssd18-08persp, sssd20-04persp, sssd20-08persp, sssd22-08persp, sssd25-08persp

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 15 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd08-04 | solved | solved | 1.52 | 2.42 | 182022.449492451 | 182022.565668348 |
| sssd08-04persp | solved | solved | 9.78 | 4.32 | 182022.569846415 | 182022.570297181 |
| sssd12-05 | solved | solved | 2.12 | 3.47 | 281408.630954876 | 281408.614459547 |
| sssd15-04 | solved | solved | 1.72 | 1.22 | 205054.199251793 | 205054.437998759 |
| sssd15-06 | solved | solved | 6.18 | 13.13 | 539635.424168494 | 539635.459121299 |
| sssd15-08 | solved | solved | 79.92 | 12.28 | 562617.866425078 | 562617.760862843 |
| sssd16-07 | solved | solved | 44.52 | 30.0 | 417188.803644094 | 417188.794662488 |
| sssd18-06 | solved | solved | 4.07 | 9.08 | 397992.294803863 | 397992.29506038 |
| sssd18-08 | solved | solved | 50.18 | 73.62 | 832795.584088802 | 832795.339803092 |
| sssd20-04 | solved | solved | 2.57 | 4.02 | 347691.410302669 | 347691.375046799 |
| sssd20-08 | solved | solved | 45.12 | 61.79 | 469619.751601238 | 469619.475944489 |
| sssd22-08 | solved | solved | 48.58 | 37.32 | 508713.730166801 | 508713.32340933 |
| sssd25-04 | solved | solved | 1.62 | 2.17 | 300176.49397198 | 300176.544159231 |
| sssd25-04persp | limit | solved | 602.01 | 2.77 | 300519.329683514 | 300176.563665868 |
| sssd25-08 | solved | solved | 36.91 | 33.81 | 472093.076813575 | 472093.064302918 |

</details>
