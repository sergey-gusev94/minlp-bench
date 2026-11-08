## scip benchmark: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `7e487d66d2e2e6039d49a3c9758511aca9c01a2c` = `7e487d66d2`, options `{'separating/sharedservice/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-shared-service-perspective-step4`: 4 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 17.24 s → 20.77 s, ratio **1.194**
- Finished by both (3): 11.19 s → 14.44 s, ratio **1.266**
- Largest speedups: sssd15-06 (8.3 → 6.8 s)
- Largest slowdowns: sssd18-08 (21.5 → 44.6 s), sssd18-06 (7.6 → 9.4 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 0.3, median 2.2, max 2.3 on 96 CPUs, from 3 samples; runnable processes min 3, median 4, max 5

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.1518 | 0.1518 |
| Mean primal gap to reference | 0.0602 | 0.0602 |
| Mean dual gap to reference | 0.0975 | 0.0975 |

Candidate against base: incumbent better on 0, worse on 0, same on 1, missing in both on 0; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 3 instances at 60 s (shift 1 s): 3 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.266 (band 0.036), nodes 1.066, LP iterations 1.339, seconds saved -23.3
- Slowdowns over 2x costing more than 5 s: sssd18-08
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.400 on 3 instances
- Without a paired result in this run: sssd08-04, sssd08-04persp, sssd12-05, sssd12-05persp, sssd15-04, sssd15-04persp, sssd15-06persp, sssd15-08, sssd15-08persp, sssd16-07, sssd16-07persp, sssd18-06persp, sssd18-08persp, sssd20-04, sssd20-04persp, sssd20-08, sssd20-08persp, sssd22-08, sssd22-08persp, sssd25-04, sssd25-04persp, sssd25-08, sssd25-08persp

### Outside A

- 1 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 4 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| blend480 | limit | limit | 60.09 | 60.09 | 8.67158959961521 | 8.67158959961521 |
| sssd15-06 | solved | solved | 8.32 | 6.77 | 539635.468842143 | 539635.149726838 |
| sssd18-06 | solved | solved | 7.63 | 9.38 | 397992.259715354 | 397992.291240159 |
| sssd18-08 | solved | solved | 21.54 | 44.62 | 832795.542534515 | 832795.584697865 |

</details>
