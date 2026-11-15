## scip benchmark: `5d7c0df9da89f2343becd2f14d52ddc64bc9b6b0` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `5d7c0df9da89f2343becd2f14d52ddc64bc9b6b0` = `5d7c0df9da`, options `{'relaxing/facilitylagrangian/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-facility-lagrangian-epoch3-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 60 s): shifted geometric mean 36.76 s → 42.01 s, ratio **1.139**
- Finished by both (1): 36.76 s → 42.01 s, ratio **1.139**
- Largest speedups: none
- Largest slowdowns: pedigree_ex485 (36.8 → 42.0 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.8, median 15.1, max 15.4 on 96 CPUs, from 2 samples; runnable processes min 17, median 19, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: supplychainp1_020306, supplychainp1_022020, supplychainp1_030510, supplychainp1_053050, supplychainr1_020306, supplychainr1_022020, supplychainr1_030510, supplychainr1_053050

### Outside A

- 1 instances at 60 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.139; finished by both 1.139 (band 0.031)
- Clear losses: none
- Gate overhead: at most 0.004 s on an instance, 0.004 s in total, 0.0102% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| pedigree_ex485 | solved | solved | 36.76 | 42.01 | -21931.57 | -21931.57 |

</details>
