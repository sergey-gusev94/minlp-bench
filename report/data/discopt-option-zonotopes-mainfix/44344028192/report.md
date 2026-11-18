## discopt benchmark: `9db801866bdd9b2b3bf455785d5c2c2174816756` vs `9db801866bdd9b2b3bf455785d5c2c2174816756`

- Base: `9db801866bdd9b2b3bf455785d5c2c2174816756` = `9db801866b`, options `{'DISCOPT_OPTION_ZONOTOPES': '0'}`
- Candidate: `9db801866bdd9b2b3bf455785d5c2c2174816756` = `9db801866b`, options `{'DISCOPT_OPTION_ZONOTOPES': '1'}`
- Test set `discopt-option-zonotopes-main-step2`: 22 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 6 | 10 |
| unverified | 0 | 0 |
| limit | 16 | 12 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (4): rsyn0805m03m, rsyn0805m04m, rsyn0810m02m, rsyn0815m02m  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 273.72 s → 158.67 s, ratio **0.594**
- Finished by both (6): 26.85 s → 9.68 s, ratio **0.534**
- Largest speedups: rsyn0820m (150.8 → 15.2 s), rsyn0840m (171.2 → 21.7 s), rsyn0815m (18.1 → 11.0 s)
- Largest slowdowns: rsyn0810m (4.9 → 6.8 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 13.3, median 24.9, max 34.2 on 96 CPUs, from 41 samples; runnable processes min 13, median 22, max 38

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.6001 | 0.3863 |
| Mean primal gap to reference | 0.0352 | 0.0001 |
| Mean dual gap to reference | 0.5824 | 0.3862 |

Candidate against base: incumbent better on 3, worse on 0, same on 9, missing in both on 0; bound better on 12, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 600 s (shift 10 s): 6 finished by both, 12 unfinished by both
- Clear gains: 4 (rsyn0805m03m, rsyn0805m04m, rsyn0810m02m, rsyn0815m02m)
- Clear gains by family: rsyn 4; seconds saved on them: at least 2038.8
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.534 (band 0.010), nodes 0.044, LP iterations unknown, seconds saved 290.3
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 11 (rsyn0810m03m, rsyn0810m04m, rsyn0815m03m, rsyn0815m04m, rsyn0820m02m, rsyn0820m03m, rsyn0820m04m, rsyn0830m03m, rsyn0840m02m, rsyn0840m03m, rsyn0840m04m), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: cecil_13, hda, multiplants_mtg1a, multiplants_mtg1c, product2, rsyn0805m02m, rsyn0830m, rsyn0830m02m, sepasequ_complex, super3t

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 22 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| rsyn0805m | solved | solved | 8.83 | 8.48 | 1296.120602752685 | 1296.1206027522505 |
| rsyn0805m03m | limit | solved | 601.84 | 73.74 | 3068.9314146335455 | 3068.931414716802 |
| rsyn0805m04m | limit | solved | 601.78 | 36.01 | 7174.219034441966 | 7174.219034556053 |
| rsyn0810m | solved | solved | 4.92 | 6.82 | 1721.447710806935 | 1721.4477108068904 |
| rsyn0810m02m | limit | solved | 601.71 | 167.99 | 1741.3868550488844 | 1741.3868550488708 |
| rsyn0810m03m | limit | limit | 602.39 | 601.96 | 2722.4480051099445 | 2722.4480050843426 |
| rsyn0810m04m | limit | limit | 602.06 | 602.44 | 6581.934407082726 | 6581.934407082688 |
| rsyn0815m | solved | solved | 18.14 | 10.98 | 1269.9256492300822 | 1269.9256492566221 |
| rsyn0815m02m | limit | solved | 601.63 | 83.43 | 1774.3973347812218 | 1774.397334795845 |
| rsyn0815m03m | limit | limit | 601.79 | 602.26 | 2827.9258893644283 | 2827.925889364924 |
| rsyn0815m04m | limit | limit | 602.32 | 602.66 | 3410.8543428440544 | 3410.854342844093 |
| rsyn0820m | solved | solved | 150.82 | 15.24 | 1150.300527903271 | 1150.300527911447 |
| rsyn0820m02m | limit | limit | 601.72 | 601.35 | 1092.091100337763 | 1092.0911004389357 |
| rsyn0820m03m | limit | limit | 601.65 | 602.12 | 2028.811940161168 | 2028.8119400663027 |
| rsyn0820m04m | limit | limit | 602.26 | 602.96 | 2450.765276092199 | 2450.7652751798346 |
| rsyn0830m03m | limit | limit | 601.23 | 602.54 | 1540.0141836993942 | 1543.0593208785933 |
| rsyn0830m04m | limit | limit | 601.61 | 603.4 | 1632.4162348908624 | 2529.073409918119 |
| rsyn0840m | solved | solved | 171.15 | 21.74 | 325.5545067809267 | 325.55450679044316 |
| rsyn0840m02m | limit | limit | 601.86 | 601.93 | 734.9834968236793 | 734.9834968482794 |
| rsyn0840m03m | limit | limit | 602.73 | 603.16 | 2742.645650683679 | 2742.645650792521 |
| rsyn0840m04m | limit | limit | 602.06 | 608.53 | 2395.0432548927897 | 2561.840477947906 |
| synthes3 | solved | solved | 0.87 | 1.12 | 68.0097405678232 | 68.00974053142983 |

</details>
