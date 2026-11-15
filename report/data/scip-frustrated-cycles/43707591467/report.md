## scip benchmark: `402dde9942f9d3f7446a76182d83c7ddc6026e29` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `402dde9942f9d3f7446a76182d83c7ddc6026e29` = `402dde9942`, options `{'separating/frustratedcycles/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-frustrated-cycles-epoch3-step4`: 2 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 7.85 s → 11.97 s, ratio **1.464**
- Finished by both (2): 7.85 s → 11.97 s, ratio **1.464**
- Largest speedups: none
- Largest slowdowns: sporttournament18 (3.7 → 9.1 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.8, median 14.8, max 14.8 on 96 CPUs, from 1 samples; runnable processes min 19, median 19, max 19

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 1 instances at 60 s (shift 1 s): 1 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 2.158 (band 0.031), nodes 1.402, LP iterations 1.585, seconds saved -5.4
- Slowdowns over 2x costing more than 5 s: sporttournament18
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.597 on 1 instances
- Without a paired result in this run: chimera_k64ising-01, chimera_k64ising-02, chimera_k64maxcut-01, chimera_k64maxcut-02, chimera_lga-01, chimera_lga-02, chimera_mgw-c16-2031-01, chimera_mgw-c16-2031-02, chimera_mgw-c8-439-onc8-001, chimera_mgw-c8-439-onc8-002, chimera_mgw-c8-507-onc8-01, chimera_mgw-c8-507-onc8-02, chimera_mis-01, chimera_mis-02, chimera_rfr-01, chimera_rfr-02, chimera_selby-c16-01, chimera_selby-c16-02, chimera_selby-c8-onc8-01, chimera_selby-c8-onc8-02, edgecross10-010, edgecross10-020, edgecross10-030, edgecross10-040, edgecross10-050, edgecross10-060, edgecross10-070, edgecross10-080, edgecross10-090, edgecross14-019, edgecross14-039, edgecross14-058, edgecross14-078, edgecross14-098, edgecross14-117, edgecross14-137, edgecross14-156, edgecross14-176, edgecross20-040, edgecross20-080, edgecross22-048, edgecross22-096, edgecross24-057, edgecross24-115, faclay20h, faclay25, faclay30, faclay30h, faclay33, faclay35, faclay60, ising2_5-300_5555, sporttournament06, sporttournament08, sporttournament10, sporttournament12, sporttournament14, sporttournament16, sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44, sporttournament46, sporttournament48, sporttournament50, toroidal2g20_5555, toroidal3g7_6666

### Outside A

- 1 instances at 60 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.994; finished by both 0.994 (band 0.031)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0005% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sporttournament18 | solved | solved | 3.67 | 9.08 | 160.0 | 160.0 |
| tls4 | solved | solved | 15.79 | 15.69 | 8.3 | 8.3 |

</details>
