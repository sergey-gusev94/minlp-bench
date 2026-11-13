## discopt benchmark: `2de04fb870007108854afb799ec2d69f139650ee` vs `a624e0f296f3314243337d429ff6e9e8b8f852d6`

- Base: `a624e0f296f3314243337d429ff6e9e8b8f852d6` = `a624e0f296`
- Candidate: `2de04fb870007108854afb799ec2d69f139650ee` = `2de04fb870`, options `{'DISCOPT_PACKING_FLOORS': '1'}`
- Test set `discopt-packing-floors-step2`: 26 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 3 |
| unverified | 0 | 0 |
| limit | 24 | 23 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): kall_diffcircles_5a  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 536.39 s → 522.15 s, ratio **0.974**
- Finished by both (2): 135.73 s → 157.36 s, ratio **1.148**
- Largest speedups: none
- Largest slowdowns: pointpack08 (39.7 → 59.3 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 2.2, median 24.7, max 25.3 on 96 CPUs, from 54 samples; runnable processes min 3, median 26, max 27

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

23 instances, 23 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 23 | 23 |
| Mean final gap | 0.9010 | 0.2136 |
| Mean primal gap to reference | 0.0522 | 0.0456 |
| Mean dual gap to reference | 0.9010 | 0.1712 |

Candidate against base: incumbent better on 4, worse on 5, same on 14, missing in both on 0; bound better on 23, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 26 instances at 600 s (shift 10 s): 2 finished by both, 23 unfinished by both
- Clear gains: 1 (kall_diffcircles_5a)
- Clear gains by family: kall 1; seconds saved on them: at least 377.2
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.148 (band 0.017), nodes 0.960, LP iterations unknown, seconds saved 3.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 23 (kall_circles_c6a, kall_circles_c6b, kall_circles_c7a, kall_circles_c8a, kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, kall_congruentcircles_c42, kall_congruentcircles_c51, kall_congruentcircles_c52, kall_congruentcircles_c61, kall_congruentcircles_c62, kall_congruentcircles_c63, kall_congruentcircles_c71, kall_congruentcircles_c72, kall_diffcircles_10, kall_diffcircles_5b, kall_diffcircles_7, kall_diffcircles_8, kall_diffcircles_9, pointpack10, pointpack12, pointpack14), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: kall_circles_c6c, kall_congruentcircles_c31, kall_congruentcircles_c32, kall_congruentcircles_c41, maxmin, pointpack04, pointpack06

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 26 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| kall_circles_c6a | limit | limit | 600.49 | 600.39 | 2.1117155200574897 | 2.1117156648930995 |
| kall_circles_c6b | limit | limit | 600.46 | 600.44 | 1.9735997572215396 | 1.9735999021026949 |
| kall_circles_c7a | limit | limit | 600.46 | 600.49 | 2.662812379317386 | 2.6628123563570307 |
| kall_circles_c8a | limit | limit | 600.39 | 600.42 | 2.5409193928334632 | 2.5409191386931806 |
| kall_circlesrectangles_c6r1 | limit | limit | 602.38 | 602.82 | 7.627050524098091 | 7.471889627078107 |
| kall_circlesrectangles_c6r29 | limit | limit | 606.3 | 606.32 | 7.736761136081956 | 8.50626047526835 |
| kall_circlesrectangles_c6r39 | limit | limit | 614.04 | 612.34 | 9.043399225468917 | 8.94866750752708 |
| kall_congruentcircles_c42 | limit | limit | 600.4 | 600.41 | 0.8584074734187523 | 0.8584074754229517 |
| kall_congruentcircles_c51 | limit | limit | 600.4 | 600.46 | 1.5371109434714056 | 1.0730091831727597 |
| kall_congruentcircles_c52 | limit | limit | 600.39 | 600.4 | 1.5371107981505145 | 1.5371107981505145 |
| kall_congruentcircles_c61 | limit | limit | 600.47 | 600.44 | 1.2876111921715694 | 1.2876111912198034 |
| kall_congruentcircles_c62 | limit | limit | 600.45 | 600.46 | 1.2876111151198497 | 1.2876111196755955 |
| kall_congruentcircles_c63 | limit | limit | 600.4 | 600.46 | 1.2876111922005138 | 1.2876111695061347 |
| kall_congruentcircles_c71 | limit | limit | 600.42 | 600.44 | 1.5022130560315088 | 1.502213032877941 |
| kall_congruentcircles_c72 | limit | limit | 600.47 | 600.45 | 1.9663145895638547 | 1.9663144713556144 |
| kall_diffcircles_10 | limit | limit | 600.43 | 600.4 | 14.152893370289545 | 14.964454941057479 |
| kall_diffcircles_5a | limit | solved | 600.47 | 222.81 | 5.116178921394269 | 5.116178974047374 |
| kall_diffcircles_5b | limit | limit | 600.37 | 600.36 | 5.116178921322828 | 5.116178974059654 |
| kall_diffcircles_6 | solved | solved | 417.56 | 394.18 | 7.78789459640211 | 7.78789459640212 |
| kall_diffcircles_7 | limit | limit | 600.48 | 600.46 | 7.153131657410504 | 7.458913438219604 |
| kall_diffcircles_8 | limit | limit | 600.45 | 600.42 | 15.534958766830316 | 15.463078264592342 |
| kall_diffcircles_9 | limit | limit | 600.43 | 600.39 | 15.009831294789734 | 15.278400255964733 |
| pointpack08 | solved | solved | 39.67 | 59.3 | 0.26794913290378203 | 0.26794913441178425 |
| pointpack10 | limit | limit | 485.74 | 600.38 | 0.17747639403764545 | 0.17747639404339208 |
| pointpack12 | limit | limit | 600.37 | 600.34 | 0.15111108111110746 | 0.1511110284493879 |
| pointpack14 | limit | limit | 600.44 | 600.39 | 0.12174176119162096 | 0.12117913428933244 |

</details>
