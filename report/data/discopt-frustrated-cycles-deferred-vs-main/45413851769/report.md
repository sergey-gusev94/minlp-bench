## discopt benchmark: `432c21cf90a77f90df38b33c3a9eae94f4abf627` vs `a81e2eb4d64ed5253357d3e4cae6382a894867fb`

- Base: `a81e2eb4d64ed5253357d3e4cae6382a894867fb` = `a81e2eb4d6`, options `{'DISCOPT_FRUSTRATED_CYCLES': '1'}`
- Candidate: `432c21cf90a77f90df38b33c3a9eae94f4abf627` = `432c21cf90`, options `{'DISCOPT_FRUSTRATED_CYCLES': '1'}`
- Test set `affected/discopt-frustrated-cycles`: 76 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 28 | 28 |
| unverified | 0 | 0 |
| limit | 48 | 48 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 22.90 s → 22.49 s, ratio **0.983**
- Finished by both (28): 3.79 s → 3.57 s, ratio **0.954**
- Largest speedups: chimera_k64ising-01 (23.6 → 19.0 s), edgecross10-030 (4.1 → 3.3 s), chimera_k64ising-02 (28.5 → 24.1 s), edgecross10-090 (8.2 → 6.9 s), edgecross14-019 (3.4 → 2.9 s), edgecross10-020 (2.2 → 1.9 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 9 instances with an identical search, median 0.832, p10 0.801, p90 0.920 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 8.2, median 23.7, max 27.9 on 96 CPUs, from 11 samples; runnable processes min 6, median 29, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

48 instances, 48 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 43 | 43 |
| Mean final gap | 0.3164 | 0.3196 |
| Mean primal gap to reference | 0.2152 | 0.2193 |
| Mean dual gap to reference | 0.1291 | 0.1291 |

Candidate against base: incumbent better on 0, worse on 2, same on 41, missing in both on 5; bound better on 0, worse on 1, same on 47, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 76 instances at 60 s (shift 1 s): 28 finished by both, 48 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.955 (band 0.013), nodes 1.000, LP iterations 0.973, seconds saved 20.2
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes and LP iterations (reported only: this solver's runs are not deterministic): 1 of 11 differ (edgecross10-010); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 76 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| chimera_k64ising-01 | solved | solved | 23.59 | 19.04 | 24.3 | 24.300000000000065 |
| chimera_k64ising-02 | solved | solved | 28.45 | 24.1 | 24.3 | 24.300000000000065 |
| chimera_k64maxcut-01 | limit | limit | 61.15 | 60.59 | 22.899999999999487 | 22.900000000000002 |
| chimera_k64maxcut-02 | limit | limit | 61.14 | 60.64 | 22.999999999999318 | 23.0 |
| chimera_lga-01 | limit | limit | 61.41 | 59.85 | 118.39999999999768 | 118.4 |
| chimera_lga-02 | limit | limit | 61.64 | 59.54 | 116.29999999999771 | 116.30000000000001 |
| chimera_mgw-c16-2031-01 | limit | limit | 62.85 | 61.49 | 1802.0 | 1802.0 |
| chimera_mgw-c16-2031-02 | limit | limit | 62.95 | 61.44 | 1815.0 | 1815.0 |
| chimera_mgw-c8-439-onc8-001 | limit | limit | 61.0 | 58.14 | 402.0 | 402.0 |
| chimera_mgw-c8-439-onc8-002 | limit | limit | 61.0 | 58.09 | 384.0 | 384.0 |
| chimera_mgw-c8-507-onc8-01 | limit | limit | 61.09 | 58.12 | 457.0 | 457.0 |
| chimera_mgw-c8-507-onc8-02 | limit | limit | 61.15 | 58.1 | 442.0 | 442.0 |
| chimera_mis-01 | limit | limit | 62.11 | 60.59 | 360.6000000000071 | 360.6 |
| chimera_mis-02 | limit | limit | 62.19 | 60.69 | 370.9999999999933 | 371.0 |
| chimera_rfr-01 | limit | limit | 63.2 | 63.3 | 1103.3999999999967 | 1103.4 |
| chimera_rfr-02 | limit | limit | 63.26 | 63.16 | 1059.2999999999965 | 1059.3 |
| chimera_selby-c16-01 | limit | limit | 62.6 | 62.74 | 644.3999999999994 | 644.3999999999994 |
| chimera_selby-c16-02 | limit | limit | 62.49 | 62.8 | 636.0999999999985 | 636.0999999999985 |
| chimera_selby-c8-onc8-01 | limit | limit | 61.05 | 59.25 | 161.4 | 161.4 |
| chimera_selby-c8-onc8-02 | limit | limit | 61.05 | 59.39 | 154.79999999999998 | 154.5 |
| edgecross10-010 | solved | solved | 2.47 | 2.22 | 1.0 | 1.0 |
| edgecross10-020 | solved | solved | 2.22 | 1.87 | 11.0 | 11.0 |
| edgecross10-030 | solved | solved | 4.12 | 3.32 | 52.0 | 52.0 |
| edgecross10-040 | solved | solved | 15.43 | 13.88 | 142.0 | 142.0 |
| edgecross10-050 | solved | solved | 30.95 | 29.05 | 276.0 | 276.0 |
| edgecross10-060 | limit | limit | 60.85 | 57.05 | 562.0000001509092 | 562.0000001509092 |
| edgecross10-070 | limit | limit | 61.0 | 56.99 | 719.0 | 719.0 |
| edgecross10-080 | limit | limit | 60.9 | 57.09 | 1173.0000000827272 | 1173.0000000827272 |
| edgecross10-090 | solved | solved | 8.22 | 6.88 | 1387.0 | 1387.0 |
| edgecross14-019 | solved | solved | 3.42 | 2.87 | 4.0 | 4.0 |
| edgecross14-039 | limit | limit | 61.09 | 58.24 | 152.00000041000044 | 152.00000041000047 |
| edgecross14-058 | limit | limit | 61.39 | 57.95 | 353.0 | 353.0 |
| edgecross14-078 | limit | limit | 61.09 | 57.24 | 772.0000000227274 | 772.0000000227274 |
| edgecross14-098 | limit | limit | 61.84 | 57.79 | 1430.000000000989 | 1430.000000000989 |
| edgecross14-117 | limit | limit | 62.3 | 57.64 | 2794.000000004909 | 2794.000000004909 |
| edgecross14-137 | limit | limit | 62.09 | 59.09 | 2874.0000018449146 | 2874.0000018449146 |
| edgecross14-156 | limit | limit | 62.45 | 58.09 | 4310.000000285452 | 4310.000000285452 |
| edgecross14-176 | limit | limit | 61.35 | 57.49 | 5875.000001844915 | 5875.000001844915 |
| edgecross20-040 | limit | limit | 62.7 | 62.85 | None | None |
| edgecross20-080 | limit | limit | 62.65 | 58.99 | 1385.000000000989 | 1385.000000000989 |
| edgecross22-048 | limit | limit | 71.72 | 61.15 | None | None |
| edgecross22-096 | limit | limit | 63.3 | 59.69 | 1149.0000000009893 | 1149.0000000009893 |
| edgecross24-057 | limit | limit | 67.45 | 67.11 | None | None |
| edgecross24-115 | limit | limit | 63.85 | 59.75 | 3269.000000100909 | 3269.000000100909 |
| faclay20h | limit | limit | 61.74 | 58.05 | 15673.000000000915 | 15673.000000000915 |
| faclay25 | limit | limit | 62.59 | 59.2 | 4618.000001844915 | 4618.000001844915 |
| faclay30 | limit | limit | 63.89 | 60.1 | 8247.000000067133 | 10248.000000061515 |
| faclay30h | limit | limit | 63.95 | 60.3 | 65126.00000000969 | 65126.00000000969 |
| faclay33 | limit | limit | 64.56 | 62.2 | 86090.00000000994 | 86090.00000000994 |
| faclay35 | limit | limit | 65.84 | 62.15 | 98871.00000000786 | 98871.00000000786 |
| ising2_5-300_5555 | limit | limit | 64.04 | 62.34 | 8204037.0 | 8204037.0 |
| sporttournament06 | solved | solved | 0.71 | 0.66 | 12.0 | 12.0 |
| sporttournament08 | solved | solved | 0.51 | 0.52 | 24.0 | 24.0 |
| sporttournament10 | solved | solved | 0.56 | 0.56 | 44.0 | 44.0 |
| sporttournament12 | solved | solved | 0.56 | 0.56 | 68.0 | 68.0 |
| sporttournament14 | solved | solved | 26.9 | 26.7 | 96.0 | 96.0 |
| sporttournament16 | solved | solved | 0.56 | 0.56 | 130.0 | 130.0 |
| sporttournament18 | solved | solved | 0.61 | 0.62 | 160.0 | 160.0 |
| sporttournament20 | solved | solved | 0.66 | 0.62 | 192.0 | 192.0 |
| sporttournament22 | solved | solved | 0.61 | 0.61 | 234.0 | 234.0 |
| sporttournament24 | solved | solved | 0.67 | 0.66 | 282.0 | 282.0 |
| sporttournament26 | solved | solved | 0.77 | 0.77 | 334.0 | 334.0 |
| sporttournament28 | solved | solved | 0.87 | 0.87 | 384.0 | 384.0 |
| sporttournament30 | solved | solved | 1.13 | 1.12 | 422.0 | 422.0 |
| sporttournament32 | solved | solved | 1.62 | 1.62 | 478.0 | 478.0 |
| sporttournament34 | solved | solved | 2.72 | 2.77 | 554.0 | 554.0 |
| sporttournament36 | solved | solved | 5.22 | 5.27 | 602.0 | 602.0 |
| sporttournament38 | solved | solved | 10.93 | 10.88 | 682.0 | 682.0 |
| sporttournament40 | solved | solved | 23.05 | 23.1 | 746.0 | 746.0 |
| sporttournament42 | limit | limit | 61.04 | 59.09 | 712.0 | 712.0 |
| sporttournament44 | limit | limit | 61.14 | 59.1 | 754.0 | 754.0 |
| sporttournament46 | limit | limit | 63.15 | 58.93 | 1025.9999999974941 | 1025.9999999974941 |
| sporttournament48 | limit | limit | 62.15 | 59.7 | None | None |
| sporttournament50 | limit | limit | 63.0 | 59.35 | None | None |
| toroidal2g20_5555 | solved | solved | 52.28 | 47.93 | 24838942.0 | 24838941.999999996 |
| toroidal3g7_6666 | limit | limit | 60.89 | 58.94 | 31688641.0 | 31688641.0 |

</details>
