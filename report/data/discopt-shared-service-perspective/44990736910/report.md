## discopt benchmark: `f8b16fe5d79b51770bb9155377aad7bb4c7fd97f` vs `f8b16fe5d79b51770bb9155377aad7bb4c7fd97f`

- Base: `f8b16fe5d79b51770bb9155377aad7bb4c7fd97f` = `f8b16fe5d7`, options `{'DISCOPT_SHARED_SERVICE_PERSPECTIVE': '0'}`
- Candidate: `f8b16fe5d79b51770bb9155377aad7bb4c7fd97f` = `f8b16fe5d7`, options `{'DISCOPT_SHARED_SERVICE_PERSPECTIVE': '1'}`
- Test set `affected/discopt-shared-service-perspective`: 26 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 6 | 7 |
| unverified | 0 | 0 |
| limit | 20 | 19 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sssd15-06  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 41.86 s → 36.15 s, ratio **0.867**
- Finished by both (6): 12.22 s → 6.63 s, ratio **0.577**
- Largest speedups: sssd25-04 (18.1 → 4.5 s), sssd15-04 (8.8 → 4.1 s), sssd18-06 (53.5 → 29.5 s), sssd20-04 (12.0 → 6.9 s), sssd12-05 (7.9 → 5.9 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 7.5, median 20.9, max 22.5 on 96 CPUs, from 5 samples; runnable processes min 13, median 24, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

19 instances, 19 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 19 | 19 |
| Mean final gap | 0.6623 | 0.0110 |
| Mean primal gap to reference | 0.0265 | 0.0042 |
| Mean dual gap to reference | 0.6437 | 0.0068 |

Candidate against base: incumbent better on 9, worse on 4, same on 6, missing in both on 0; bound better on 19, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 26 instances at 60 s (shift 1 s): 6 finished by both, 19 unfinished by both
- Clear gains: 1 (sssd15-06)
- Clear gains by family: sssd 1; seconds saved on them: at least 20.8
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.577 (band 0.028), nodes 0.006, LP iterations unknown, seconds saved 49.7
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 18 (sssd08-04persp, sssd12-05persp, sssd15-04persp, sssd15-06persp, sssd15-08, sssd15-08persp, sssd16-07, sssd16-07persp, sssd18-06persp, sssd18-08, sssd18-08persp, sssd20-04persp, sssd20-08, sssd20-08persp, sssd22-08, sssd22-08persp, sssd25-04persp, sssd25-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 26 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd08-04 | solved | solved | 3.52 | 3.22 | 182022.5703037653 | 182022.57030374132 |
| sssd08-04persp | limit | limit | 60.69 | 61.24 | 183501.31764430276 | 183137.4215581999 |
| sssd12-05 | solved | solved | 7.93 | 5.93 | 281408.6353013627 | 281408.6353013498 |
| sssd12-05persp | limit | limit | 60.89 | 61.3 | 281864.232445828 | 281864.2324787941 |
| sssd15-04 | solved | solved | 8.78 | 4.12 | 205054.45853420798 | 205054.45853418522 |
| sssd15-04persp | limit | limit | 60.69 | 61.55 | 205160.99266438963 | 205160.9926377015 |
| sssd15-06 | limit | solved | 61.2 | 39.22 | 539638.7137412652 | 539638.7137410695 |
| sssd15-06persp | limit | limit | 61.04 | 61.54 | 545062.3984693872 | 548860.5723804184 |
| sssd15-08 | limit | limit | 61.15 | 61.69 | 562656.5828470151 | 562667.7814458244 |
| sssd15-08persp | limit | limit | 60.79 | 61.34 | 570949.0817114282 | 570949.0816967611 |
| sssd16-07 | limit | limit | 61.3 | 61.84 | 417217.80701098754 | 417188.810489839 |
| sssd16-07persp | limit | limit | 60.79 | 61.44 | 425472.1599118267 | 421129.0265133697 |
| sssd18-06 | solved | solved | 53.48 | 29.5 | 397992.2950749747 | 397992.2950749714 |
| sssd18-06persp | limit | limit | 60.89 | 61.35 | 400069.1244897725 | 400737.4407772497 |
| sssd18-08 | limit | limit | 60.85 | 61.0 | 832795.5852161914 | 832795.585217598 |
| sssd18-08persp | limit | limit | 60.64 | 60.74 | 857521.3961232707 | 838791.4959826096 |
| sssd20-04 | solved | solved | 11.98 | 6.87 | 347691.4104875825 | 347691.41048771486 |
| sssd20-04persp | limit | limit | 60.7 | 61.06 | 347993.8272989266 | 348195.16478642414 |
| sssd20-08 | limit | limit | 61.15 | 60.95 | 747640.774102157 | 469644.4027962928 |
| sssd20-08persp | limit | limit | 60.69 | 60.94 | 471898.8771877053 | 471610.79218419146 |
| sssd22-08 | limit | limit | 61.09 | 60.95 | 518634.7638943383 | 508754.8630730708 |
| sssd22-08persp | limit | limit | 60.7 | 60.74 | 510409.6527517817 | 512066.15159856825 |
| sssd25-04 | solved | solved | 18.14 | 4.47 | 300176.56366845145 | 300176.5636688836 |
| sssd25-04persp | limit | limit | 60.85 | 61.2 | 300946.41981296724 | 300562.7292196719 |
| sssd25-08 | limit | limit | 61.09 | 60.94 | 475102.95583436 | 472101.03850566497 |
| sssd25-08persp | limit | limit | 60.85 | 60.84 | 475036.84086963825 | 473866.7419114892 |

</details>
