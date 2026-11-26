## scip benchmark: `83062a1926e86dcc9cae8a85ab1b21b76be7915c` vs `a530e81aefd90a0297abef57e962720cab1b42be`

- Base: `a530e81aefd90a0297abef57e962720cab1b42be` = `a530e81aef`
- Candidate: `83062a1926e86dcc9cae8a85ab1b21b76be7915c` = `83062a1926`, options `{'relaxing/chordalshor/enabled': 'TRUE', 'relaxing/chordalshor/dualbarrier': 'TRUE'}`
- Test set `affected/scip-chordal-shor`: 22 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 1 | 2 |
| limit | 19 | 18 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): powerflow0057p  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 437.05 s → 331.77 s, ratio **0.764**
- Finished by both (3): 52.45 s → 21.30 s, ratio **0.501**
- Largest speedups: powerflow0057r (96.6 → 3.1 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 1.014, p10 1.009, p90 1.019 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 10.9, median 21.9, max 28.1 on 96 CPUs, from 41 samples; runnable processes min 8, median 21, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

18 instances, 14 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.5661 | 0.5662 |
| Mean primal gap to reference | 0.1482 | 0.1482 |
| Mean dual gap to reference | 0.3253 | 0.3254 |

Candidate against base: incumbent better on 0, worse on 0, same on 12, missing in both on 6; bound better on 1, worse on 3, same on 14, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 600 s (shift 10 s): 3 finished by both, 18 unfinished by both
- Clear gains: 1 (powerflow0057p)
- Clear gains by family: powerflow 1; seconds saved on them: at least 596.8
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.501 (band 0.021), nodes 0.147, LP iterations 0.125, seconds saved 92.3
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.004 on 20 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 22 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| polygon100 | limit | limit | 600.87 | 600.87 | -0.76272616360235 | -0.76272616360235 |
| polygon25 | limit | limit | 601.15 | 601.2 | -0.776858796017057 | -0.776858796017057 |
| polygon50 | limit | limit | 601.21 | 600.99 | -0.770657891526644 | -0.770657891526644 |
| polygon75 | limit | limit | 601.19 | 601.09 | -0.764094867992205 | -0.764094867992205 |
| powerflow0009p | solved | solved | 45.32 | 46.22 | 5296.68550523272 | 5296.68550523272 |
| powerflow0009r | solved | solved | 31.31 | 31.55 | 5296.68426054184 | 5296.68426054184 |
| powerflow0014p | limit | limit | 600.65 | 600.72 | 8082.58168128224 | 8082.58168128224 |
| powerflow0014r | limit | limit | 600.86 | 600.88 | 8082.58168509134 | 8082.58168509134 |
| powerflow0030p | limit | limit | 600.44 | 600.4 | 576.893409349372 | 576.893409349372 |
| powerflow0030r | limit | limit | 600.56 | 600.6 | 576.893409505931 | 576.893409505931 |
| powerflow0039p | limit | limit | 600.38 | 600.36 | 41869.0514591933 | 41869.0514591933 |
| powerflow0039r | limit | limit | 600.28 | 600.3 | 41869.0514657625 | 41869.0514657625 |
| powerflow0057p | limit | unverified | 600.25 | 3.17 | None | None |
| powerflow0057r | unverified | unverified | 96.58 | 3.13 | None | None |
| powerflow0118p | limit | limit | 600.21 | 600.21 | 129657.089779589 | 129657.089779589 |
| powerflow0118r | limit | limit | 600.11 | 600.13 | None | None |
| powerflow0300p | limit | limit | 600.21 | 600.19 | None | None |
| powerflow0300r | limit | limit | 600.78 | 600.17 | None | None |
| powerflow2383wpp | limit | limit | 601.09 | 600.96 | None | None |
| powerflow2383wpr | limit | limit | 601.25 | 601.23 | None | None |
| powerflow2736spp | limit | limit | 601.29 | 601.33 | 1316355.15385892 | 1316355.15385892 |
| powerflow2736spr | limit | limit | 601.22 | 601.16 | None | None |

</details>
