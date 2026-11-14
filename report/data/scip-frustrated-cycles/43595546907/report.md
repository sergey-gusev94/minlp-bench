## scip benchmark: `f2a82e9a6a7b1322c1f698964eca2edc15299fe4` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `f2a82e9a6a7b1322c1f698964eca2edc15299fe4` = `f2a82e9a6a`, options `{'separating/frustratedcycles/enabled': 'TRUE'}`
- Test set `affected/scip-frustrated-cycles-step2`: 77 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 35 | 36 |
| unverified | 0 | 0 |
| limit | 42 | 41 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): sporttournament26  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 159.38 s → 165.13 s, ratio **1.034**
- Finished by both (35): 26.40 s → 29.53 s, ratio **1.086**
- Largest speedups: sporttournament24 (153.7 → 34.8 s), sporttournament28 (285.3 → 107.7 s), edgecross22-048 (44.5 → 34.7 s), toroidal3g7_6666 (269.0 → 226.9 s), edgecross10-050 (26.1 → 21.8 s)
- Largest slowdowns: edgecross14-039 (33.9 → 103.1 s), sporttournament22 (43.9 → 104.0 s), edgecross10-070 (97.0 → 210.1 s), edgecross10-060 (38.2 → 64.2 s), sporttournament18 (3.9 → 11.1 s), edgecross20-040 (24.2 → 40.6 s), chimera_mgw-c8-439-onc8-001 (190.3 → 258.8 s), edgecross14-058 (75.7 → 99.6 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 1.038, p10 1.011, p90 1.066 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 11.3, median 35.2, max 36.5 on 96 CPUs, from 84 samples; runnable processes min 15, median 36, max 38

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

41 instances, 41 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 41 | 41 |
| Mean final gap | 0.3737 | 0.3659 |
| Mean primal gap to reference | 0.1615 | 0.1757 |
| Mean dual gap to reference | 0.2808 | 0.2629 |

Candidate against base: incumbent better on 14, worse on 15, same on 12, missing in both on 0; bound better on 35, worse on 5, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 77 instances at 600 s (shift 10 s): 35 finished by both, 41 unfinished by both
- Clear gains: 1 (sporttournament26)
- Clear gains by family: sporttournament 1; seconds saved on them: at least 163.3
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.086 (band 0.010), nodes 0.609, LP iterations 0.994, seconds saved -104.0
- Slowdowns over 2x costing more than 50 s: edgecross10-070, edgecross14-039, sporttournament22
- Unfinished by both: materially better 20 (chimera_mgw-c8-507-onc8-01, chimera_mgw-c8-507-onc8-02, chimera_selby-c8-onc8-01, chimera_selby-c8-onc8-02, edgecross14-078, edgecross14-117, edgecross14-137, edgecross14-176, edgecross24-057, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44, sporttournament46, sporttournament48, sporttournament50), materially worse 1 (faclay20h); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.085 on 77 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 4 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 77 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| chimera_k64ising-01 | solved | solved | 23.94 | 31.56 | 24.3 | 24.3000000000002 |
| chimera_k64ising-02 | solved | solved | 19.7 | 21.24 | 24.3000000000001 | 24.3000000000001 |
| chimera_k64maxcut-01 | solved | solved | 259.03 | 266.64 | 23.6000000000001 | 23.6000000000001 |
| chimera_k64maxcut-02 | solved | solved | 411.99 | 385.99 | 23.6 | 23.5999999999999 |
| chimera_lga-01 | limit | limit | 600.13 | 600.21 | 142.800000000003 | 143.000000000003 |
| chimera_lga-02 | limit | limit | 600.1 | 600.13 | 132.199999999997 | 131.699999999998 |
| chimera_mgw-c16-2031-01 | limit | limit | 600.21 | 600.25 | 752.0 | 582.0 |
| chimera_mgw-c16-2031-02 | limit | limit | 600.24 | 600.27 | 740.0 | 598.0 |
| chimera_mgw-c8-439-onc8-001 | solved | solved | 190.32 | 258.83 | 405.0 | 405.0 |
| chimera_mgw-c8-439-onc8-002 | solved | solved | 413.39 | 472.01 | 397.0 | 397.0 |
| chimera_mgw-c8-507-onc8-01 | limit | limit | 600.1 | 600.1 | 491.0 | 487.0 |
| chimera_mgw-c8-507-onc8-02 | limit | limit | 600.09 | 600.11 | 484.0 | 485.0 |
| chimera_mis-01 | solved | solved | 8.13 | 9.23 | 389.399999999999 | 389.399999999999 |
| chimera_mis-02 | solved | solved | 9.88 | 10.43 | 398.599999999999 | 398.599999999999 |
| chimera_rfr-01 | limit | limit | 600.21 | 600.2 | 176.800000000002 | 176.800000000002 |
| chimera_rfr-02 | limit | limit | 600.27 | 600.25 | 1097.4 | 1024.2 |
| chimera_selby-c16-01 | limit | limit | 600.24 | 600.24 | 236.8 | 181.4 |
| chimera_selby-c16-02 | limit | limit | 600.19 | 600.24 | 329.3 | 178.7 |
| chimera_selby-c8-onc8-01 | limit | limit | 600.11 | 600.09 | 170.1 | 173.4 |
| chimera_selby-c8-onc8-02 | limit | limit | 600.1 | 600.1 | 166.9 | 165.6 |
| edgecross10-010 | solved | solved | 0.06 | 0.06 | 1.0 | 1.0 |
| edgecross10-020 | solved | solved | 0.21 | 0.26 | 11.0 | 11.0 |
| edgecross10-030 | solved | solved | 1.12 | 0.87 | 52.0 | 52.0 |
| edgecross10-040 | solved | solved | 4.73 | 8.33 | 142.0 | 142.0 |
| edgecross10-050 | solved | solved | 26.1 | 21.84 | 276.0 | 276.0 |
| edgecross10-060 | solved | solved | 38.22 | 64.17 | 459.0 | 459.0 |
| edgecross10-070 | solved | solved | 97.0 | 210.11 | 717.0 | 717.0 |
| edgecross10-080 | solved | solved | 77.13 | 82.27 | 1037.0 | 1037.0 |
| edgecross10-090 | solved | solved | 2.42 | 3.92 | 1387.0 | 1387.0 |
| edgecross14-019 | solved | solved | 0.66 | 0.67 | 4.0 | 4.0 |
| edgecross14-039 | solved | solved | 33.86 | 103.07 | 109.0 | 109.0 |
| edgecross14-058 | solved | solved | 75.71 | 99.57 | 353.0 | 353.0 |
| edgecross14-078 | limit | limit | 600.09 | 600.09 | 736.0 | 736.0 |
| edgecross14-098 | limit | limit | 600.11 | 600.1 | 1965.0 | 1965.0 |
| edgecross14-117 | limit | limit | 600.15 | 600.09 | 2928.0 | 2754.0 |
| edgecross14-137 | limit | limit | 600.17 | 600.1 | 3165.0 | 3426.0 |
| edgecross14-156 | limit | limit | 600.2 | 600.13 | 4379.99997957702 | 4411.0 |
| edgecross14-176 | limit | limit | 600.14 | 600.15 | 5954.0 | 5899.0 |
| edgecross20-040 | solved | solved | 24.2 | 40.62 | 57.0 | 57.0 |
| edgecross20-080 | limit | limit | 600.09 | 600.09 | 526.0 | 574.0 |
| edgecross22-048 | solved | solved | 44.55 | 34.67 | 84.0 | 84.0 |
| edgecross22-096 | limit | limit | 600.14 | 600.18 | 1965.0 | 1965.0 |
| edgecross24-057 | limit | limit | 600.2 | 600.18 | 178.0 | 178.0 |
| edgecross24-115 | limit | limit | 600.18 | 600.16 | 2420.0 | 2420.0 |
| faclay20h | limit | limit | 600.24 | 600.23 | 15599.9999999999 | 15867.0 |
| faclay25 | limit | limit | 600.14 | 600.15 | 5793.0 | 5793.0 |
| faclay30 | limit | limit | 600.22 | 600.19 | 9921.0 | 10492.0 |
| faclay30h | limit | limit | 600.18 | 600.15 | 57006.0 | 57006.0 |
| faclay33 | limit | limit | 600.19 | 600.16 | 76425.0 | 76425.0 |
| faclay35 | limit | limit | 600.2 | 600.17 | 85813.0 | 85813.0 |
| faclay60 | limit | limit | 600.51 | 600.51 | 1745672.0 | 1745672.0 |
| ising2_5-300_5555 | limit | limit | 600.23 | 600.2 | 8446035.0 | 8460731.0 |
| sporttournament06 | solved | solved | 0.06 | 0.06 | 12.0 | 12.0 |
| sporttournament08 | solved | solved | 0.36 | 0.57 | 24.0 | 24.0 |
| sporttournament10 | solved | solved | 0.32 | 0.52 | 44.0 | 44.0 |
| sporttournament12 | solved | solved | 0.31 | 0.41 | 68.0 | 68.0 |
| sporttournament14 | solved | solved | 0.56 | 1.92 | 96.0 | 96.0 |
| sporttournament16 | solved | solved | 0.61 | 1.07 | 130.0 | 130.0 |
| sporttournament18 | solved | solved | 3.87 | 11.13 | 160.0 | 160.0 |
| sporttournament20 | solved | solved | 13.98 | 20.39 | 192.0 | 192.0 |
| sporttournament22 | solved | solved | 43.89 | 103.97 | 234.0 | 234.0 |
| sporttournament24 | solved | solved | 153.67 | 34.82 | 282.0 | 282.0 |
| sporttournament26 | limit | solved | 600.33 | 436.73 | 334.0 | 334.0 |
| sporttournament28 | solved | solved | 285.3 | 107.75 | 384.0 | 384.0 |
| sporttournament30 | limit | limit | 600.11 | 600.1 | 420.0 | 422.0 |
| sporttournament32 | limit | limit | 600.09 | 600.1 | 476.0 | 478.0 |
| sporttournament34 | limit | limit | 600.07 | 600.1 | 550.0 | 552.0 |
| sporttournament36 | limit | limit | 600.1 | 600.08 | 598.0 | 598.0 |
| sporttournament38 | limit | limit | 600.06 | 600.08 | 672.0 | 678.0 |
| sporttournament40 | limit | limit | 600.09 | 600.12 | 720.0 | 736.0 |
| sporttournament42 | limit | limit | 600.08 | 600.1 | 826.0 | 838.0 |
| sporttournament44 | limit | limit | 600.2 | 600.13 | 896.0 | 906.0 |
| sporttournament46 | limit | limit | 600.15 | 600.12 | 1014.0 | 1012.0 |
| sporttournament48 | limit | limit | 600.08 | 600.11 | 1102.0 | 1122.0 |
| sporttournament50 | limit | limit | 600.08 | 600.08 | 1162.0 | 1154.0 |
| toroidal2g20_5555 | solved | solved | 6.33 | 8.62 | 24838942.0 | 24838942.0 |
| toroidal3g7_6666 | solved | solved | 268.95 | 226.92 | 33611981.0 | 33611981.0 |

</details>
