## scip benchmark: `df099b169133acc273c975fcd617eb8f9ffc046a` vs `baseline`

- Base: `baseline` = `481940617f`
- Candidate: `df099b169133acc273c975fcd617eb8f9ffc046a` = `df099b1691`, options `{'presolving/sharedservicemodels/enabled': 'TRUE'}`
- Test set `scip-shared-service-models-step3`: 5 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

**No solve matched the feature name `sharedservicemodels`**, so its gate and activity are unmeasured. Give the SCIP plugin's name or the name in the marker lines.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 5 | 5 |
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
- Server load: 1-minute load average min 5.7, median 14.8, max 15.1 on 96 CPUs, from 21 samples; runnable processes min 9, median 16, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.4707 | 0.4707 |
| Mean primal gap to reference | 0.0000 | 0.0000 |
| Mean dual gap to reference | 0.4707 | 0.4707 |

Candidate against base: incumbent better on 0, worse on 0, same on 5, missing in both on 0; bound better on 1, worse on 1, same on 3, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: sssd08-04, sssd08-04persp, sssd12-05, sssd12-05persp, sssd15-04, sssd15-04persp, sssd15-06, sssd15-06persp, sssd15-08, sssd15-08persp, sssd16-07, sssd16-07persp, sssd18-06, sssd18-06persp, sssd18-08, sssd18-08persp, sssd20-04, sssd20-04persp, sssd20-08, sssd20-08persp, sssd22-08, sssd22-08persp, sssd25-04, sssd25-04persp, sssd25-08, sssd25-08persp

### Outside A

- 5 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 5 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| arki0011 | limit | limit | 600.24 | 600.19 | -224086.460346173 | -224086.460346173 |
| cesam2log | limit | limit | 600.95 | 600.99 | 0.507960353178554 | 0.507960353178554 |
| chain50 | limit | limit | 600.94 | 601.01 | 5.07226148142917 | 5.07226148142917 |
| kriging_peaks-red050 | limit | limit | 600.14 | 600.14 | -1.15659057863612 | -1.15659057863612 |
| waterund28 | limit | limit | 600.34 | 600.29 | 1812.17029553993 | 1812.17029553993 |

</details>
