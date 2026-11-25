## scip benchmark: `483053cf1cca737fa1a2b39aa2abd9c588381ebd` vs `baseline`

- Base: `baseline` = `481940617f`
- Candidate: `483053cf1cca737fa1a2b39aa2abd9c588381ebd` = `483053cf1c`, options `{'relaxing/chordalshor/enabled': 'TRUE', 'relaxing/chordalshor/dualbarrier': 'TRUE'}`
- Test set `affected/scip-chordal-shor`: 22 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 1 | 2 |
| limit | 20 | 19 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): powerflow0057p  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 488.72 s → 369.01 s, ratio **0.760**
- Finished by both (2): 56.54 s → 12.73 s, ratio **0.342**
- Largest speedups: powerflow0057r (95.9 → 2.5 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.9, median 22.4, max 28.9 on 96 CPUs, from 41 samples; runnable processes min 9, median 26, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

19 instances, 15 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 13 | 13 |
| Mean final gap | 0.7354 | 0.7355 |
| Mean primal gap to reference | 0.1380 | 0.1380 |
| Mean dual gap to reference | 0.5558 | 0.5560 |

Candidate against base: incumbent better on 0, worse on 0, same on 13, missing in both on 6; bound better on 2, worse on 4, same on 13, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 600 s (shift 10 s): 2 finished by both, 19 unfinished by both
- Clear gains: 1 (powerflow0057p)
- Clear gains by family: powerflow 1; seconds saved on them: at least 597.5
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.342 (band 0.025), nodes 0.057, LP iterations 0.001, seconds saved 93.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.010 on 20 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 22 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| polygon100 | limit | limit | 601.13 | 601.15 | -0.752581670414577 | -0.752581670414577 |
| polygon25 | limit | limit | 601.16 | 601.16 | -0.775296730617993 | -0.775296730617993 |
| polygon50 | limit | limit | 601.32 | 601.3 | -0.776127892446221 | -0.776127892446221 |
| polygon75 | limit | limit | 601.0 | 600.87 | -0.77450659077293 | -0.77450659077293 |
| powerflow0009p | limit | limit | 601.17 | 601.2 | 5296.68620131588 | 5296.68620131588 |
| powerflow0009r | solved | solved | 31.82 | 31.42 | 5296.68426054184 | 5296.68426054184 |
| powerflow0014p | limit | limit | 601.07 | 600.99 | 8082.58168126911 | 8082.58168126911 |
| powerflow0014r | limit | limit | 600.83 | 600.92 | 8082.58168509134 | 8082.58168509134 |
| powerflow0030p | limit | limit | 600.38 | 600.35 | 576.893409349374 | 576.893409349374 |
| powerflow0030r | limit | limit | 600.59 | 600.57 | 576.893409505931 | 576.893409505931 |
| powerflow0039p | limit | limit | 600.06 | 600.08 | 41869.0514591934 | 41869.0514591934 |
| powerflow0039r | limit | limit | 600.31 | 600.28 | 41869.0514657625 | 41869.0514657625 |
| powerflow0057p | limit | unverified | 600.31 | 2.47 | None | None |
| powerflow0057r | unverified | unverified | 95.88 | 2.47 | None | None |
| powerflow0118p | limit | limit | 600.11 | 600.09 | 129657.08977959 | 129657.08977959 |
| powerflow0118r | limit | limit | 600.36 | 600.48 | None | None |
| powerflow0300p | limit | limit | 600.23 | 600.25 | None | None |
| powerflow0300r | limit | limit | 600.17 | 600.18 | None | None |
| powerflow2383wpp | limit | limit | 601.2 | 601.23 | None | None |
| powerflow2383wpr | limit | limit | 601.31 | 601.35 | None | None |
| powerflow2736spp | limit | limit | 601.4 | 601.41 | 1316355.15385892 | 1316355.15385892 |
| powerflow2736spr | limit | limit | 601.55 | 601.47 | None | None |

</details>
