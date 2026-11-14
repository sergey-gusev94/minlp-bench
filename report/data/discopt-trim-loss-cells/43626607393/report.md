## discopt benchmark: `93c3c0310a9d8cf77a53bcf4b9c406f2912b537f` vs `5906250754a4126cd89eebc760ac23801931136b`

- Base: `5906250754a4126cd89eebc760ac23801931136b` = `5906250754`, options `{'DISCOPT_TRIM_LOSS_CELLS': '0'}`
- Candidate: `93c3c0310a9d8cf77a53bcf4b9c406f2912b537f` = `93c3c0310a`, options `{'DISCOPT_TRIM_LOSS_CELLS': '1'}`
- Test set `discopt-trim-loss-cells-main-step3`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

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

- All instances (unfinished counted at 600 s): shifted geometric mean 56.68 s → 57.09 s, ratio **1.006**
- Finished by both (1): 56.68 s → 57.09 s, ratio **1.006**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 12.4, median 12.8, max 13.1 on 96 CPUs, from 2 samples; runnable processes min 15, median 16, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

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
- Without a paired result in this run: tln12, tln2, tln4, tln5, tln6, tln7, tls12, tls2, tls4, tls5, tls6, tls7

### Outside A

- 1 instances at 600 s, 1 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.006; finished by both 1.006 (band 0.025)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0003% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| clay0205m | solved | solved | 56.68 | 57.09 | 8092.5000002706265 | 8092.5000002706265 |

</details>
