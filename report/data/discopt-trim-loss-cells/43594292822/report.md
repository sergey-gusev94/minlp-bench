## discopt benchmark: `93ebd78d675dda1a430d8ff18a1a1fb35f34298d` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `93ebd78d675dda1a430d8ff18a1a1fb35f34298d` = `93ebd78d67`, options `{'DISCOPT_TRIM_LOSS_CELLS': '1'}`
- Test set `discopt-trim-loss-cells-step3`: 12 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 2 |
| unverified | 0 | 0 |
| limit | 10 | 10 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 473.25 s → 474.61 s, ratio **1.003**
- Finished by both (2): 140.79 s → 143.35 s, ratio **1.017**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 1.018, p10 0.993, p90 1.042 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 11.7, median 31.3, max 33.0 on 96 CPUs, from 21 samples; runnable processes min 15, median 32, max 37

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

10 instances, 9 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.7828 | 0.7830 |
| Mean primal gap to reference | 0.3333 | 0.3333 |
| Mean dual gap to reference | 0.4512 | 0.4497 |

Candidate against base: incumbent better on 0, worse on 0, same on 6, missing in both on 4; bound better on 5, worse on 1, same on 4, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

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

- 12 instances at 600 s, 2 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.003; finished by both 1.017 (band 0.017)
- Clear losses: none
- Gate overhead: at most 0.003 s on an instance, 0.007 s in total, 0.0001% of solve time; known on 12 of 12 instances; small cost: yes

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| chain100 | limit | limit | 600.53 | 600.47 | 5.069784610742344 | 5.069784610742344 |
| chain400 | limit | limit | 601.07 | 600.69 | 5.068621695044866 | 5.0686216946250156 |
| clay0305m | solved | solved | 79.64 | 78.58 | 8092.500000270628 | 8092.500000270628 |
| crossdock_15x8 | limit | limit | 600.95 | 628.95 | None | None |
| gabriel01 | limit | limit | 600.48 | 600.55 | None | None |
| inscribedsquare02 | solved | solved | 243.66 | 255.47 | 0.9680145804510742 | 0.9680145804510742 |
| kriging_peaks-full010 | limit | limit | 600.51 | 600.5 | 0.29112078217353565 | 0.29112078217353565 |
| mpbp_48 | limit | limit | 601.43 | 601.51 | None | None |
| parallel | limit | limit | 601.17 | 600.68 | 924.2955835712352 | 924.2956233883663 |
| supplychainr1_022020 | limit | limit | 600.67 | 600.79 | None | None |
| syn40m04m | limit | limit | 602.05 | 601.91 | 901.7511208697883 | 901.7511208697883 |
| watercontamination0202r | limit | limit | 602.69 | 602.48 | 97.90443677035378 | 97.90443677035378 |

</details>
