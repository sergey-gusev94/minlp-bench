## scip benchmark: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` = `1966cbb443`, options `{'separating/sharedservice/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-shared-service-perspective-epoch3-step4-600`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 600 s): shifted geometric mean 35.96 s → 83.88 s, ratio **2.043**
- Finished by both (1): 35.96 s → 83.88 s, ratio **2.043**
- Largest speedups: none
- Largest slowdowns: sssd18-08 (36.0 → 83.9 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.2, median 14.9, max 15.1 on 96 CPUs, from 3 samples; runnable processes min 16, median 17, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 1 instances at 600 s (shift 10 s): 1 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 2.043 (band 0.010), nodes 3.399, LP iterations 2.345, seconds saved -47.9
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.507 on 1 instances
- Without a paired result in this run: sssd08-04, sssd08-04persp, sssd12-05, sssd12-05persp, sssd15-04, sssd15-04persp, sssd15-06, sssd15-06persp, sssd15-08, sssd15-08persp, sssd16-07, sssd16-07persp, sssd18-06, sssd18-06persp, sssd18-08persp, sssd20-04, sssd20-04persp, sssd20-08, sssd20-08persp, sssd22-08, sssd22-08persp, sssd25-04, sssd25-04persp, sssd25-08, sssd25-08persp

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd18-08 | solved | solved | 35.96 | 83.88 | 832795.58479467 | 832795.557286048 |

</details>
