## discopt benchmark: `f54581818873482eafa1801252c7970e84ac1a58` vs `baseline`

- Base: `baseline` = `a624e0f296`
- Candidate: `f54581818873482eafa1801252c7970e84ac1a58` = `f545818188`, options `{'DISCOPT_OPTION_ZONOTOPES': '1'}`
- Test set `discopt-option-zonotopes-step2`: 15 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 3 |
| unverified | 0 | 0 |
| limit | 15 | 12 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): rsyn0805m03m, rsyn0810m02m, rsyn0815m02m  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 455.11 s, ratio **0.762**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.5, median 18.2, max 29.2 on 96 CPUs, from 41 samples; runnable processes min 8, median 12, max 32

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.5874 | 0.3853 |
| Mean primal gap to reference | 0.0352 | 0.0001 |
| Mean dual gap to reference | 0.5689 | 0.3852 |

Candidate against base: incumbent better on 3, worse on 0, same on 9, missing in both on 0; bound better on 12, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 15 instances at 600 s (shift 10 s): 0 finished by both, 12 unfinished by both
- Clear gains: 3 (rsyn0805m03m, rsyn0810m02m, rsyn0815m02m)
- Clear gains by family: rsyn 3; seconds saved on them: at least 1318.1
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 11 (rsyn0810m03m, rsyn0810m04m, rsyn0815m03m, rsyn0815m04m, rsyn0820m02m, rsyn0820m03m, rsyn0820m04m, rsyn0830m03m, rsyn0840m02m, rsyn0840m03m, rsyn0840m04m), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: cecil_13, hda, multiplants_mtg1a, multiplants_mtg1c, product2, rsyn0805m, rsyn0805m02m, rsyn0805m04m, rsyn0810m, rsyn0815m, rsyn0820m, rsyn0830m, rsyn0830m02m, rsyn0840m, sepasequ_complex, super3t, synthes3

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 15 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| rsyn0805m03m | limit | solved | 601.38 | 239.37 | 3068.9314146335455 | 3068.831965973815 |
| rsyn0810m02m | limit | solved | 601.33 | 161.83 | 1741.3868550488844 | 1741.3868550488708 |
| rsyn0810m03m | limit | limit | 601.61 | 601.87 | 2722.4480051099445 | 2722.4480050843426 |
| rsyn0810m04m | limit | limit | 601.99 | 602.33 | 6581.934407082726 | 6581.934407082688 |
| rsyn0815m02m | limit | solved | 601.29 | 80.67 | 1774.3973347812218 | 1774.397334795845 |
| rsyn0815m03m | limit | limit | 601.7 | 601.93 | 2827.9258893644283 | 2827.925889364924 |
| rsyn0815m04m | limit | limit | 601.95 | 602.17 | 3410.8543428440544 | 3410.854342844093 |
| rsyn0820m02m | limit | limit | 601.31 | 601.4 | 1092.091100337763 | 1092.0911004389357 |
| rsyn0820m03m | limit | limit | 601.69 | 602.08 | 2028.811940161168 | 2028.8119400663027 |
| rsyn0820m04m | limit | limit | 602.31 | 602.96 | 2450.765276092199 | 2450.7652751798346 |
| rsyn0830m03m | limit | limit | 601.15 | 602.58 | 1540.0141836993942 | 1543.0593208785933 |
| rsyn0830m04m | limit | limit | 601.28 | 603.17 | 1632.4162348908624 | 2529.073409918119 |
| rsyn0840m02m | limit | limit | 601.49 | 601.56 | 734.9834968236793 | 734.9834968482794 |
| rsyn0840m03m | limit | limit | 602.29 | 602.9 | 2742.6456506836803 | 2742.645650792521 |
| rsyn0840m04m | limit | limit | 601.38 | 601.73 | 2395.0432548927897 | 2561.8404779474145 |

</details>
