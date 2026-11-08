## scip benchmark: `d880e14f50d0d68350ef8acc92e77de542861282` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `d880e14f50d0d68350ef8acc92e77de542861282` = `d880e14f50`, options `{'separating/polarpair/enabled': 'TRUE', 'separating/polarpair/sharing': 'TRUE', 'separating/polarpair/perspective': 'TRUE'}`
- Test set `scip-polar-pair-cones-step2`: 10 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 10 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): transswitch0009p  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 500.32 s, ratio **0.837**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 9.3, median 28.1, max 28.3 on 96 CPUs, from 21 samples; runnable processes min 13, median 29, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

9 instances, 7 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 7 | 6 |
| Mean final gap | 0.8733 | 0.4122 |
| Mean primal gap to reference | 0.0012 | 0.1439 |
| Mean dual gap to reference | 0.8371 | 0.1162 |

Candidate against base: incumbent better on 1, worse on 1, same on 5, missing in both on 2; bound better on 9, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 10 instances at 600 s (shift 10 s): 0 finished by both, 9 unfinished by both
- Clear gains: 1 (transswitch0009p)
- Clear gains by family: transswitch 1; seconds saved on them: at least 507.6
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 9 (lnts200, powerflow0014p, powerflow0030p, powerflow0039p, powerflow0057p, powerflow0118p, powerflow0300p, transswitch0014p, transswitch0039p), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.137 on 10 instances
- Without a paired result in this run: deb10, deb6, deb7, deb8, deb9, lnts100, lnts400, lnts50, polygon100, polygon25, polygon50, polygon75, powerflow0009p, powerflow2383wpp, powerflow2736spp, transswitch0030p, transswitch0057p, transswitch0118p, transswitch0300p, transswitch2383wpp, transswitch2736spp, truck, var_con10, var_con5

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 10 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| lnts200 | limit | limit | 600.22 | 600.26 | 0.554577015994711 | 0.554577016076944 |
| powerflow0014p | limit | limit | 600.83 | 600.65 | 8082.58168126911 | 8082.58168128224 |
| powerflow0030p | limit | limit | 600.42 | 600.44 | 576.893409349374 | 576.893409349372 |
| powerflow0039p | limit | limit | 600.09 | 600.34 | 41869.0514591934 | 41869.0514591933 |
| powerflow0057p | limit | limit | 600.35 | 600.3 | None | None |
| powerflow0118p | limit | limit | 600.13 | 600.24 | 129657.08977959 | 129657.089779589 |
| powerflow0300p | limit | limit | 600.2 | 600.21 | None | None |
| transswitch0009p | limit | solved | 601.27 | 92.43 | 5296.68620131784 | 5296.68567539824 |
| transswitch0014p | limit | limit | 600.83 | 600.99 | 8152.3884527721 | 8141.18495183786 |
| transswitch0039p | limit | limit | 600.36 | 600.49 | 41869.0514591934 | None |

</details>
