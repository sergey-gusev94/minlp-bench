## discopt benchmark: `7df741c589d245ce68b84b9de50f10cfa48decae` vs `7df741c589d245ce68b84b9de50f10cfa48decae`

- Base: `7df741c589d245ce68b84b9de50f10cfa48decae` = `7df741c589`, options `{'DISCOPT_BINARY_ALIASES': '0'}`
- Candidate: `7df741c589d245ce68b84b9de50f10cfa48decae` = `7df741c589`, options `{'DISCOPT_BINARY_ALIASES': '1'}`
- Test set `discopt-binary-aliases-ex1252-repeat`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 37.26 s → 37.36 s, ratio **1.003**
- Finished by both (1): 37.26 s → 37.36 s, ratio **1.003**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.1, median 5.6, max 6.0 on 96 CPUs, from 2 samples; runnable processes min 8, median 9.5, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished by the candidate where the base stopped at the limit, not a clear gain: none
- Lost after the base finished after 11/12 of the limit, not counted: none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: ising2_5-300_5555, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, sonet22v5, sonet23v4, sonet24v5, sonet25v6, sonetgr17, toroidal2g20_5555, toroidal3g7_6666

### Outside A

- 1 instances at 60 s, 1 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.003; finished by both 1.003 (band 0.064)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0006% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ex1252 | solved | solved | 37.26 | 37.36 | 128893.74102027799 | 128893.74102027799 |

</details>
