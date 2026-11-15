## scip benchmark: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`
- Candidate: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` = `1966cbb443`, options `{'separating/sharedservice/enabled': 'TRUE'}`
- Test set `scip-shared-service-perspective-epoch3-step3`: 8 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 4 | 4 |
| unverified | 0 | 0 |
| limit | 4 | 4 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 237.85 s → 239.48 s, ratio **1.007**
- Finished by both (4): 90.71 s → 92.03 s, ratio **1.013**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 0.986, p10 0.971, p90 1.001 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 15.5, median 22.9, max 25.8 on 96 CPUs, from 21 samples; runnable processes min 19, median 24, max 33

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 4 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 3 |
| Mean final gap | 0.7500 | 0.7500 |
| Mean primal gap to reference | 0.2500 | 0.2500 |
| Mean dual gap to reference | 0.6880 | 0.6880 |

Candidate against base: incumbent better on 0, worse on 0, same on 3, missing in both on 1; bound better on 1, worse on 1, same on 2, missing in both on 0.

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

- 8 instances at 600 s, 4 finished by both
- Identity on nodes and LP iterations: 0 of 4 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.007; finished by both 1.013 (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.050 s on an instance, 0.070 s in total, 0.0025% of solve time; known on 8 of 8 instances; small cost: yes

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| acopf_case6468rte_qcqp | limit | limit | 601.26 | 601.32 | None | None |
| casctanks | limit | limit | 601.22 | 601.19 | 9.16347696670124 | 9.16347696660401 |
| cesam2log | limit | limit | 600.94 | 601.0 | 0.507960353178554 | 0.507960353178554 |
| fo8 | solved | solved | 61.12 | 61.39 | 22.3818959431557 | 22.3818959431557 |
| kriging_peaks-full100 | solved | solved | 212.74 | 221.44 | -2.63753754449749 | -2.63753754449749 |
| kriging_peaks-red050 | limit | limit | 600.14 | 600.15 | -1.15659057863612 | -1.15659057863612 |
| no7_ar3_1 | solved | solved | 83.88 | 81.13 | 107.815297586227 | 107.815297586227 |
| syn30m03hfsg | solved | solved | 59.17 | 61.97 | 654.155536886163 | 654.155536886163 |

</details>
