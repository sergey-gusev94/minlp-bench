## scip benchmark: `402dde9942f9d3f7446a76182d83c7ddc6026e29` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `402dde9942f9d3f7446a76182d83c7ddc6026e29` = `402dde9942`, options `{'separating/frustratedcycles/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-frustrated-cycles-epoch3-step4-600`: 3 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 50.52 s → 155.48 s, ratio **2.734**
- Finished by both (3): 50.52 s → 155.48 s, ratio **2.734**
- Largest speedups: none
- Largest slowdowns: sporttournament22 (42.9 → 213.0 s), edgecross14-039 (28.2 → 96.5 s), edgecross10-070 (99.8 → 180.7 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.2, median 16.6, max 17.7 on 96 CPUs, from 8 samples; runnable processes min 16, median 18.5, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 3 instances at 600 s (shift 10 s): 3 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 2.734 (band 0.010), nodes 1.102, LP iterations 2.575, seconds saved -319.4
- Slowdowns over 2x costing more than 50 s: edgecross14-039, sporttournament22
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.413 on 3 instances
- Without a paired result in this run: chimera_k64ising-01, chimera_k64ising-02, chimera_k64maxcut-01, chimera_k64maxcut-02, chimera_lga-01, chimera_lga-02, chimera_mgw-c16-2031-01, chimera_mgw-c16-2031-02, chimera_mgw-c8-439-onc8-001, chimera_mgw-c8-439-onc8-002, chimera_mgw-c8-507-onc8-01, chimera_mgw-c8-507-onc8-02, chimera_mis-01, chimera_mis-02, chimera_rfr-01, chimera_rfr-02, chimera_selby-c16-01, chimera_selby-c16-02, chimera_selby-c8-onc8-01, chimera_selby-c8-onc8-02, edgecross10-010, edgecross10-020, edgecross10-030, edgecross10-040, edgecross10-050, edgecross10-060, edgecross10-080, edgecross10-090, edgecross14-019, edgecross14-058, edgecross14-078, edgecross14-098, edgecross14-117, edgecross14-137, edgecross14-156, edgecross14-176, edgecross20-040, edgecross20-080, edgecross22-048, edgecross22-096, edgecross24-057, edgecross24-115, faclay20h, faclay25, faclay30, faclay30h, faclay33, faclay35, faclay60, ising2_5-300_5555, sporttournament06, sporttournament08, sporttournament10, sporttournament12, sporttournament14, sporttournament16, sporttournament18, sporttournament20, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44, sporttournament46, sporttournament48, sporttournament50, toroidal2g20_5555, toroidal3g7_6666

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 3 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| edgecross10-070 | solved | solved | 99.79 | 180.74 | 717.0 | 717.0 |
| edgecross14-039 | solved | solved | 28.2 | 96.54 | 109.0 | 109.0 |
| sporttournament22 | solved | solved | 42.87 | 212.98 | 234.0 | 234.0 |

</details>
