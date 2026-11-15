## scip benchmark: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`
- Candidate: `1966cbb4435c509f7ed675a85c9a16f6f652f3ef` = `1966cbb443`, options `{'separating/sharedservice/enabled': 'TRUE'}`
- Test set `scip-shared-service-perspective-epoch3-step2`: 26 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 14 | 18 |
| unverified | 0 | 0 |
| limit | 12 | 8 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (4): sssd12-05persp, sssd15-06persp, sssd15-08persp, sssd25-04persp  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 98.90 s → 68.21 s, ratio **0.718**
- Finished by both (14): 14.87 s → 15.72 s, ratio **1.034**
- Largest speedups: sssd15-08 (75.6 → 13.9 s), sssd25-08 (55.4 → 36.2 s), sssd08-04persp (10.5 → 4.6 s), sssd22-08 (58.1 → 42.3 s)
- Largest slowdowns: sssd18-08 (29.7 → 146.3 s), sssd15-06 (3.5 → 14.0 s), sssd16-07 (20.7 → 35.2 s), sssd18-06 (4.4 → 8.3 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 17.6, median 34.3, max 36.4 on 96 CPUs, from 24 samples; runnable processes min 16, median 35, max 40

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

8 instances, 8 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 8 | 8 |
| Mean final gap | 0.1901 | 0.0041 |
| Mean primal gap to reference | 0.0018 | 0.0014 |
| Mean dual gap to reference | 0.1886 | 0.0027 |

Candidate against base: incumbent better on 4, worse on 3, same on 1, missing in both on 0; bound better on 8, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 26 instances at 600 s (shift 10 s): 14 finished by both, 8 unfinished by both
- Clear gains: 4 (sssd12-05persp, sssd15-06persp, sssd15-08persp, sssd25-04persp)
- Clear gains by family: sssd 4; seconds saved on them: at least 2103.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.034 (band 0.010), nodes 0.605, LP iterations 0.970, seconds saved -39.3
- Slowdowns over 2x costing more than 50 s: sssd18-08
- Unfinished by both: materially better 8 (sssd15-04persp, sssd16-07persp, sssd18-06persp, sssd18-08persp, sssd20-04persp, sssd20-08persp, sssd22-08persp, sssd25-08persp), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.271 on 26 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 26 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd08-04 | solved | solved | 1.57 | 2.52 | 182022.449492451 | 182022.565668348 |
| sssd08-04persp | solved | solved | 10.48 | 4.57 | 182022.569846415 | 182022.570297181 |
| sssd12-05 | solved | solved | 2.33 | 3.47 | 281408.630954876 | 281408.614459547 |
| sssd12-05persp | limit | solved | 601.78 | 114.9 | 281589.568069277 | 281408.63479565 |
| sssd15-04 | solved | solved | 1.92 | 1.12 | 205054.44930325 | 205054.458531809 |
| sssd15-04persp | limit | limit | 602.57 | 600.06 | 205054.453517566 | 205157.581206398 |
| sssd15-06 | solved | solved | 3.47 | 14.03 | 539635.421360579 | 539635.459121299 |
| sssd15-06persp | limit | solved | 601.52 | 79.49 | 540299.526123001 | 539635.469266425 |
| sssd15-08 | solved | solved | 75.64 | 13.89 | 562617.873441699 | 562617.760862843 |
| sssd15-08persp | limit | solved | 601.23 | 99.31 | 563278.587655497 | 562617.802967712 |
| sssd16-07 | solved | solved | 20.69 | 35.22 | 417188.772843434 | 417188.7947023 |
| sssd16-07persp | limit | limit | 601.65 | 600.13 | 417732.957267806 | 417735.256077115 |
| sssd18-06 | solved | solved | 4.42 | 8.33 | 397992.294803863 | 397992.29506038 |
| sssd18-06persp | limit | limit | 601.92 | 600.42 | 398768.439704341 | 399003.780510422 |
| sssd18-08 | solved | solved | 29.72 | 146.31 | 832795.542447159 | 832795.551462369 |
| sssd18-08persp | limit | limit | 601.24 | 600.15 | 833949.641387807 | 837104.852055683 |
| sssd20-04 | solved | solved | 2.72 | 3.77 | 347691.410302669 | 347691.212820557 |
| sssd20-04persp | limit | limit | 602.31 | 600.69 | 348118.034774723 | 348068.342440021 |
| sssd20-08 | solved | solved | 63.74 | 57.3 | 469619.69064972 | 469619.772718058 |
| sssd20-08persp | limit | limit | 601.35 | 600.85 | 471031.646573953 | 469654.619703294 |
| sssd22-08 | solved | solved | 58.12 | 42.33 | 508713.708628147 | 508713.709772523 |
| sssd22-08persp | limit | limit | 601.62 | 600.89 | 510741.158260065 | 508770.085386288 |
| sssd25-04 | solved | solved | 1.72 | 2.17 | 300176.49397198 | 300176.398270678 |
| sssd25-04persp | limit | solved | 602.05 | 2.93 | 300519.329683514 | 300176.563665868 |
| sssd25-08 | solved | solved | 55.44 | 36.23 | 472093.008339274 | 472093.064302918 |
| sssd25-08persp | limit | limit | 601.31 | 601.12 | 472961.739183101 | 472181.096981106 |

</details>
