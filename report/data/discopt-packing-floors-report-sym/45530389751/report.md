## discopt benchmark: `90d151597ed3392202282b7a6d6097c6b2832701` vs `90d151597ed3392202282b7a6d6097c6b2832701`

- Base: `90d151597ed3392202282b7a6d6097c6b2832701` = `90d151597e`, options `{'DISCOPT_PACKING_FLOORS': '0'}`
- Candidate: `90d151597ed3392202282b7a6d6097c6b2832701` = `90d151597e`, options `{'DISCOPT_PACKING_FLOORS': 'report'}`
- Test set `affected/discopt-packing-floors`: 33 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 7 | 8 |
| unverified | 0 | 0 |
| limit | 26 | 25 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): kall_diffcircles_5a  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 315.08 s → 316.84 s, ratio **1.005**
- Finished by both (7): 21.39 s → 23.98 s, ratio **1.083**
- Largest speedups: none
- Largest slowdowns: kall_congruentcircles_c31 (10.1 → 13.9 s), kall_congruentcircles_c41 (22.5 → 27.8 s), kall_congruentcircles_c32 (6.6 → 9.2 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 0.993, p10 0.986, p90 1.000 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.1, median 27.9, max 28.7 on 96 CPUs, from 61 samples; runnable processes min 7, median 29, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

25 instances, 25 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 25 | 25 |
| Mean final gap | 0.8891 | 0.2502 |
| Mean primal gap to reference | 0.0503 | 0.0382 |
| Mean dual gap to reference | 0.8891 | 0.2168 |

Candidate against base: incumbent better on 3, worse on 1, same on 21, missing in both on 0; bound better on 23, worse on 0, same on 2, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 33 instances at 600 s (shift 10 s): 7 finished by both, 25 unfinished by both
- Clear gains: 1 (kall_diffcircles_5a)
- Clear gains by family: kall 1; seconds saved on them: at least 192.1
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.083 (band 0.010), nodes 0.994, LP iterations unknown, seconds saved -42.7
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 23 (kall_circles_c6a, kall_circles_c6b, kall_circles_c7a, kall_circles_c8a, kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, kall_congruentcircles_c42, kall_congruentcircles_c51, kall_congruentcircles_c52, kall_congruentcircles_c61, kall_congruentcircles_c62, kall_congruentcircles_c63, kall_congruentcircles_c71, kall_congruentcircles_c72, kall_diffcircles_10, kall_diffcircles_5b, kall_diffcircles_7, kall_diffcircles_8, kall_diffcircles_9, pointpack10, pointpack12, pointpack14), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 3 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 33 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| kall_circles_c6a | limit | limit | 600.76 | 600.71 | 2.1117155200574897 | 2.1117155200574897 |
| kall_circles_c6b | limit | limit | 600.7 | 600.7 | 1.9735997572215396 | 1.9735997572215396 |
| kall_circles_c6c | limit | limit | 600.62 | 600.63 | 2.96108168218366 | 2.96108168218366 |
| kall_circles_c7a | limit | limit | 600.62 | 600.7 | 2.662812379317386 | 2.662812379317386 |
| kall_circles_c8a | limit | limit | 600.65 | 600.65 | 2.5409193928334632 | 2.5409193928334632 |
| kall_circlesrectangles_c6r1 | limit | limit | 602.83 | 600.69 | 7.627050524098091 | 7.627050524098091 |
| kall_circlesrectangles_c6r29 | limit | limit | 606.62 | 606.58 | 7.736761136081956 | 7.736761136081956 |
| kall_circlesrectangles_c6r39 | limit | limit | 614.65 | 614.6 | 9.043399225468917 | 9.043399225468917 |
| kall_congruentcircles_c31 | solved | solved | 10.08 | 13.93 | 0.6438056278960538 | 0.6438056006251895 |
| kall_congruentcircles_c32 | solved | solved | 6.63 | 9.18 | 1.3758563810165125 | 1.3758563810165112 |
| kall_congruentcircles_c41 | solved | solved | 22.49 | 27.8 | 0.8584073464102253 | 0.8584073464102253 |
| kall_congruentcircles_c42 | limit | limit | 600.62 | 600.61 | 0.8584074734187523 | 0.8584074734187523 |
| kall_congruentcircles_c51 | limit | limit | 600.59 | 600.66 | 1.5371109434714056 | 1.0730091831727597 |
| kall_congruentcircles_c52 | limit | limit | 600.63 | 600.6 | 1.5371107981505145 | 1.5371107981505145 |
| kall_congruentcircles_c61 | limit | limit | 600.7 | 600.65 | 1.2876111921715694 | 1.2876111921715694 |
| kall_congruentcircles_c62 | limit | limit | 600.57 | 600.61 | 1.2876111151198497 | 1.2876111151198497 |
| kall_congruentcircles_c63 | limit | limit | 600.63 | 600.6 | 1.2876111922005138 | 1.2876111922005138 |
| kall_congruentcircles_c71 | limit | limit | 600.66 | 600.69 | 1.5022130560315088 | 1.502213056031509 |
| kall_congruentcircles_c72 | limit | limit | 600.6 | 600.63 | 1.9663145895638547 | 1.9663145895638547 |
| kall_diffcircles_10 | limit | limit | 600.6 | 600.64 | 14.152893370289545 | 14.152893370289545 |
| kall_diffcircles_5a | limit | solved | 600.76 | 407.94 | 5.116178901447743 | 5.116178901447744 |
| kall_diffcircles_5b | limit | limit | 600.59 | 600.68 | 5.116178921322828 | 5.116178921322828 |
| kall_diffcircles_6 | solved | solved | 390.55 | 421.28 | 7.78789459640211 | 7.787894596402109 |
| kall_diffcircles_7 | limit | limit | 600.67 | 600.72 | 7.153131657410504 | 7.458913438243507 |
| kall_diffcircles_8 | limit | limit | 600.6 | 600.71 | 15.534958766830316 | 14.913499869303246 |
| kall_diffcircles_9 | limit | limit | 600.62 | 600.72 | 15.009831294789734 | 14.996674376109775 |
| maxmin | limit | limit | 600.62 | 600.62 | -0.36609579429818767 | -0.36609579429818767 |
| pointpack04 | solved | solved | 0.87 | 0.97 | 0.99999996488954 | 0.99999996488954 |
| pointpack06 | solved | solved | 2.77 | 2.77 | 0.361111073791676 | 0.361111073791676 |
| pointpack08 | solved | solved | 39.77 | 39.97 | 0.26794913290378203 | 0.26794913290378203 |
| pointpack10 | limit | limit | 487.66 | 535.16 | 0.17747639403764545 | 0.17747639403764545 |
| pointpack12 | limit | limit | 600.63 | 600.6 | 0.15111108111110746 | 0.15111108111110746 |
| pointpack14 | limit | limit | 600.65 | 600.6 | 0.12174176119162096 | 0.12174176119162096 |

</details>
