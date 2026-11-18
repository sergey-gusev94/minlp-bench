## discopt benchmark: `c61ceef5aff80a4627cf6061d1e00935be0bf5e0` vs `c61ceef5aff80a4627cf6061d1e00935be0bf5e0`

- Base: `c61ceef5aff80a4627cf6061d1e00935be0bf5e0` = `c61ceef5af`, options `{'DISCOPT_SHARED_SERVICE_PERSPECTIVE': '1', 'DISCOPT_ONEHOT_TRANSPORT_FLOOR': '1', 'DISCOPT_SHARED_SERVICE_MODELS': '0'}`
- Candidate: `c61ceef5aff80a4627cf6061d1e00935be0bf5e0` = `c61ceef5af`, options `{'DISCOPT_SHARED_SERVICE_PERSPECTIVE': '1', 'DISCOPT_ONEHOT_TRANSPORT_FLOOR': '1', 'DISCOPT_SHARED_SERVICE_MODELS': '1'}`
- Test set `discopt-shared-service-models-step2`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 600.00 s, ratio **1.000**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.4, median 6.0, max 6.1 on 96 CPUs, from 21 samples; runnable processes min 7, median 7, max 10

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.0104 | 0.0022 |
| Mean primal gap to reference | 0.0017 | 0.0011 |
| Mean dual gap to reference | 0.0087 | 0.0011 |

Candidate against base: incumbent better on 1, worse on 0, same on 0, missing in both on 0; bound better on 1, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 1 instances at 600 s (shift 10 s): 0 finished by both, 1 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 1 (sssd20-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: sssd08-04, sssd08-04persp, sssd12-05, sssd12-05persp, sssd15-04, sssd15-04persp, sssd15-06, sssd15-06persp, sssd15-08, sssd15-08persp, sssd16-07, sssd16-07persp, sssd18-06, sssd18-06persp, sssd18-08, sssd18-08persp, sssd20-04, sssd20-04persp, sssd20-08, sssd22-08, sssd22-08persp, sssd25-04, sssd25-04persp, sssd25-08, sssd25-08persp

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd20-08persp | limit | limit | 600.7 | 600.46 | 470437.5369895441 | 470122.725157648 |

</details>
