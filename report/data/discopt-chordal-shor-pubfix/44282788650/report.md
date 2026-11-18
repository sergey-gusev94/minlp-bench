## discopt benchmark: `8f75fb7787e93465875636e256d36790c6f013da` vs `8f75fb7787e93465875636e256d36790c6f013da`

- Base: `8f75fb7787e93465875636e256d36790c6f013da` = `8f75fb7787`, options `{'DISCOPT_CHORDAL_SHOR': '0'}`
- Candidate: `8f75fb7787e93465875636e256d36790c6f013da` = `8f75fb7787`, options `{'DISCOPT_CHORDAL_SHOR': '1'}`
- Test set `affected/discopt-chordal-shor`: 18 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 2 |
| limit | 18 | 16 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): powerflow0057p, powerflow0057r  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 44.43 s, ratio **0.745**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.0, median 16.1, max 18.6 on 96 CPUs, from 5 samples; runnable processes min 11, median 16, max 28

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

16 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 9 | 9 |
| Mean final gap | 0.9191 | 0.5109 |
| Mean primal gap to reference | 0.2500 | 0.2500 |
| Mean dual gap to reference | 0.8922 | 0.3478 |

Candidate against base: incumbent better on 0, worse on 0, same on 9, missing in both on 7; bound better on 8, worse on 0, same on 3, missing in both on 5.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 18 instances at 60 s (shift 1 s): 0 finished by both, 16 unfinished by both
- Clear gains: 2 (powerflow0057p, powerflow0057r)
- Clear gains by family: powerflow 2; seconds saved on them: at least 113.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 8 (powerflow0009p, powerflow0009r, powerflow0014p, powerflow0014r, powerflow0030p, powerflow0030r, powerflow0039p, powerflow0039r), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 18 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| powerflow0009p | limit | limit | 61.25 | 62.15 | 5296.68620475634 | 5296.68620475634 |
| powerflow0009r | limit | limit | 62.84 | 60.74 | 5296.686204769928 | 5296.686204769928 |
| powerflow0014p | limit | limit | 60.44 | 60.44 | 8082.581691321572 | 8082.581691321572 |
| powerflow0014r | limit | limit | 60.74 | 60.45 | 8082.581691308949 | 8082.581691308949 |
| powerflow0030p | limit | limit | 60.84 | 61.94 | 576.893413577284 | 576.8934135772862 |
| powerflow0030r | limit | limit | 60.54 | 60.59 | 576.8934135773629 | 576.8934135773635 |
| powerflow0039p | limit | limit | 60.54 | 61.49 | 41869.05151310388 | 41869.05151310388 |
| powerflow0039r | limit | limit | 60.49 | 60.54 | 41869.0515131048 | 41869.05151310479 |
| powerflow0057p | limit | unverified | 60.76 | 2.92 | None | None |
| powerflow0057r | limit | unverified | 60.45 | 3.72 | None | None |
| powerflow0118p | limit | limit | 64.11 | 66.76 | 129657.0898599867 | 129657.0898599867 |
| powerflow0118r | limit | limit | 97.2 | 97.24 | None | None |
| powerflow0300p | limit | limit | 62.99 | 68.15 | None | None |
| powerflow0300r | limit | limit | 71.15 | 63.15 | None | None |
| powerflow2383wpp | limit | limit | 64.2 | 64.8 | None | None |
| powerflow2383wpr | limit | limit | 64.5 | 64.3 | None | None |
| powerflow2736spp | limit | limit | 65.0 | 65.05 | None | None |
| powerflow2736spr | limit | limit | 64.0 | 64.9 | None | None |

</details>
