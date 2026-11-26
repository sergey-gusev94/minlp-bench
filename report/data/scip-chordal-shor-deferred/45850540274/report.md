## scip benchmark: `83062a1926e86dcc9cae8a85ab1b21b76be7915c` vs `a530e81aefd90a0297abef57e962720cab1b42be`

- Base: `a530e81aefd90a0297abef57e962720cab1b42be` = `a530e81aef`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `83062a1926e86dcc9cae8a85ab1b21b76be7915c` = `83062a1926`, options `{'relaxing/chordalshor/enabled': 'TRUE', 'relaxing/chordalshor/dualbarrier': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-chordal-shor-deferred-step4`: 2 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 2 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.4, median 5.9, max 6.7 on 96 CPUs, from 3 samples; runnable processes min 9, median 9, max 9

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.1283 | 0.1286 |
| Mean primal gap to reference | 0.0301 | 0.0301 |
| Mean dual gap to reference | 0.1011 | 0.1015 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 0; bound better on 0, worse on 1, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: polygon100, polygon25, polygon50, polygon75, powerflow0009p, powerflow0009r, powerflow0014p, powerflow0014r, powerflow0030p, powerflow0030r, powerflow0039p, powerflow0039r, powerflow0057p, powerflow0057r, powerflow0118p, powerflow0118r, powerflow0300p, powerflow0300r, powerflow2383wpp, powerflow2383wpr, powerflow2736spp, powerflow2736spr

### Outside A

- 2 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 2 of 2 instances; small cost: yes

<details><summary>All 2 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| blend480 | limit | limit | 60.09 | 60.09 | 8.67158959961521 | 8.67158959961521 |
| fo8 | limit | limit | 60.12 | 60.09 | 22.3818946120629 | 22.3818946120629 |

</details>
