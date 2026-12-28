## discopt benchmark: `cc918ebbf00173a479a444f8b46a1327878baa8d` vs `cc918ebbf00173a479a444f8b46a1327878baa8d`

- Base: `cc918ebbf00173a479a444f8b46a1327878baa8d` = `cc918ebbf0`, options `{'DISCOPT_POLAR_PAIR_CONES': '0', 'DISCOPT_POLAR_SHARING': '0', 'DISCOPT_POLAR_PAIR_PERSPECTIVE': '0'}`
- Candidate: `cc918ebbf00173a479a444f8b46a1327878baa8d` = `cc918ebbf0`, options `{'DISCOPT_POLAR_PAIR_CONES': '1', 'DISCOPT_POLAR_SHARING': '1', 'DISCOPT_POLAR_PAIR_PERSPECTIVE': '1'}`
- Test set `affected/discopt-polar-pair-cones`: 30 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Primal solution check

| Tier | Base | Candidate |
|---|---:|---:|
| zero_fp | 4 | 4 |
| minlplib | 20 | 20 |
| solver | 0 | 0 |
| marginal | 0 | 0 |
| fail | 0 | 0 |
| no_incumbent | 6 | 6 |
| check_error | 0 | 0 |

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 1 | 1 |
| limit | 29 | 29 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 527.39 s → 527.46 s, ratio **1.000**
- Finished by both (1): 3.62 s → 3.67 s, ratio **1.004**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 24.3, median 47.3, max 59.3 on 96 CPUs, from 63 samples; runnable processes min 25, median 48, max 64

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

29 instances, 26 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 24 | 24 |
| Mean final gap | 0.7409 | 0.6908 |
| Mean primal gap to reference | 0.1122 | 0.1078 |
| Mean dual gap to reference | 0.7107 | 0.6549 |

Candidate against base: incumbent better on 2, worse on 0, same on 22, missing in both on 5; bound better on 7, worse on 0, same on 19, missing in both on 3.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 30 instances at 600 s (shift 10 s): 1 finished by both, 29 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished by the candidate where the base stopped at the limit, not a clear gain: none
- Lost after the base finished after 11/12 of the limit, not counted: none
- Finished by both: SGM ratio 1.004 (band 0.025), nodes 1.000, LP iterations unknown, seconds saved -0.0
- Unfinished by both: materially better 4 (powerflow0030p, powerflow0039p, transswitch0009p, transswitch0039p), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 30 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| deb10 | limit | limit | 601.47 | 601.74 | 219.41711516362432 | 219.41711516362432 |
| deb6 | limit | limit | 601.69 | 601.45 | 209.81829732531622 | 209.81829732531622 |
| deb7 | limit | limit | 602.31 | 602.2 | 120.68258920385136 | 120.68258920385136 |
| deb8 | limit | limit | 602.85 | 602.31 | 284.27601546881664 | 226.60776265506314 |
| deb9 | limit | limit | 601.34 | 601.24 | None | None |
| lnts100 | limit | limit | 600.9 | 602.67 | 0.554595401166937 | 0.554595401166937 |
| lnts200 | limit | limit | 601.94 | 601.54 | 0.554577016103377 | 0.5545770161033768 |
| lnts400 | limit | limit | 613.62 | 603.93 | 0.5545724137043853 | 0.5545724137009695 |
| lnts50 | limit | limit | 600.84 | 600.65 | 0.5546687649386925 | 0.5546687649386925 |
| polygon100 | limit | limit | 607.4 | 607.77 | -0.7381621155156469 | -0.7381621155156469 |
| polygon25 | limit | limit | 601.38 | 601.02 | -0.7522475901530402 | -0.7597737203178849 |
| polygon50 | limit | limit | 608.14 | 605.99 | -0.7407119025185812 | -0.7407119025185812 |
| polygon75 | limit | limit | 608.64 | 604.63 | -0.7381622899853959 | -0.7381622899853959 |
| powerflow0009p | limit | limit | 601.24 | 600.36 | 5296.68620475634 | 5296.686204756339 |
| powerflow0014p | limit | limit | 600.79 | 601.94 | 8082.581691321573 | 8082.581691321575 |
| powerflow0030p | limit | limit | 600.88 | 599.69 | 576.8934135772809 | 576.8934135772831 |
| powerflow0039p | limit | limit | 609.61 | 599.37 | 41869.051513103914 | 41869.05151310389 |
| powerflow0057p | unverified | unverified | 3.62 | 3.67 | None | None |
| powerflow0118p | limit | limit | 608.71 | 606.62 | 129657.0898599867 | 129657.0898599867 |
| powerflow0300p | limit | limit | 332.88 | 338.23 | None | None |
| transswitch0009p | limit | limit | 601.83 | 600.63 | 5296.686206493944 | 5296.686206493941 |
| transswitch0014p | limit | limit | 601.11 | 600.88 | 8082.581692647905 | 8082.581692647921 |
| transswitch0030p | limit | limit | 607.15 | 601.1 | 573.9181325265074 | 573.9181325265055 |
| transswitch0039p | limit | limit | 601.92 | 601.18 | 41866.123194055224 | 41866.123194055195 |
| transswitch0057p | limit | limit | 601.18 | 600.82 | None | None |
| transswitch0118p | limit | limit | 611.38 | 611.4 | 129467.54144767663 | 129467.54144767663 |
| transswitch0300p | limit | limit | 608.89 | 608.52 | None | None |
| truck | limit | limit | 626.5 | 666.4 | None | None |
| var_con10 | limit | limit | 601.52 | 601.15 | 444.21395478274144 | 444.2139547825514 |
| var_con5 | limit | limit | 601.31 | 601.14 | 278.1448951004868 | 278.1448951004968 |

</details>
