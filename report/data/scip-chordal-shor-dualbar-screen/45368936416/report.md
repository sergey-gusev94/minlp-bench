## scip benchmark: `483053cf1cca737fa1a2b39aa2abd9c588381ebd` vs `483053cf1cca737fa1a2b39aa2abd9c588381ebd`

- Base: `483053cf1cca737fa1a2b39aa2abd9c588381ebd` = `483053cf1c`, options `{'relaxing/chordalshor/enabled': 'TRUE'}`
- Candidate: `483053cf1cca737fa1a2b39aa2abd9c588381ebd` = `483053cf1c`, options `{'relaxing/chordalshor/enabled': 'TRUE', 'relaxing/chordalshor/dualbarrier': 'TRUE'}`
- Test set `affected/scip-chordal-shor`: 22 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 2 |
| limit | 21 | 19 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): powerflow0057p, powerflow0057r  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 58.26 s → 44.66 s, ratio **0.771**
- Finished by both (1): 31.26 s → 31.80 s, ratio **1.017**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 7.5, median 20.6, max 21.2 on 96 CPUs, from 5 samples; runnable processes min 13, median 23, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

19 instances, 15 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 13 | 13 |
| Mean final gap | 0.7700 | 0.7699 |
| Mean primal gap to reference | 0.1426 | 0.1426 |
| Mean dual gap to reference | 0.7083 | 0.7083 |

Candidate against base: incumbent better on 0, worse on 0, same on 13, missing in both on 6; bound better on 2, worse on 1, same on 16, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 60 s (shift 1 s): 1 finished by both, 19 unfinished by both
- Clear gains: 2 (powerflow0057p, powerflow0057r)
- Clear gains by family: powerflow 2; seconds saved on them: at least 115.1
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.017 (band 0.031), nodes 1.000, LP iterations 1.000, seconds saved -0.5
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 1.014 on 20 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 22 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| polygon100 | limit | limit | 60.24 | 60.24 | -0.751840293552297 | -0.751840293552297 |
| polygon25 | limit | limit | 60.14 | 60.14 | -0.774229955420944 | -0.774229955420944 |
| polygon50 | limit | limit | 60.16 | 60.2 | -0.752581447261166 | -0.752581447261166 |
| polygon75 | limit | limit | 60.19 | 60.4 | -0.745619514976117 | -0.745619514976117 |
| powerflow0009p | limit | limit | 60.14 | 60.15 | 5296.68620131635 | 5296.68620131635 |
| powerflow0009r | solved | solved | 31.26 | 31.8 | 5296.68426054184 | 5296.68426054184 |
| powerflow0014p | limit | limit | 60.14 | 60.14 | 8082.58168128352 | 8082.58168128352 |
| powerflow0014r | limit | limit | 60.09 | 60.1 | 8082.58168509169 | 8082.58168509169 |
| powerflow0030p | limit | limit | 60.09 | 60.1 | 576.893409350049 | 576.893409350049 |
| powerflow0030r | limit | limit | 60.1 | 60.1 | 576.893409506602 | 576.893409506602 |
| powerflow0039p | limit | limit | 60.09 | 60.09 | 41869.0514591934 | 41869.0514591934 |
| powerflow0039r | limit | limit | 60.09 | 60.06 | 41869.0514657625 | 41869.0514657625 |
| powerflow0057p | limit | unverified | 60.08 | 2.47 | None | None |
| powerflow0057r | limit | unverified | 60.05 | 2.42 | None | None |
| powerflow0118p | limit | limit | 60.11 | 60.09 | 129657.08977959 | 129657.08977959 |
| powerflow0118r | limit | limit | 60.1 | 60.25 | None | None |
| powerflow0300p | limit | limit | 60.15 | 60.17 | None | None |
| powerflow0300r | limit | limit | 61.03 | 60.85 | None | None |
| powerflow2383wpp | limit | limit | 61.09 | 61.23 | None | None |
| powerflow2383wpr | limit | limit | 60.79 | 60.79 | None | None |
| powerflow2736spp | limit | limit | 61.14 | 61.2 | 1316355.15385892 | 1316355.15385892 |
| powerflow2736spr | limit | limit | 60.9 | 60.9 | None | None |

</details>
