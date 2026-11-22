## discopt benchmark: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` vs `81d40e8f1f9fc8a80b1c396103f16339eb3dc956`

- Base: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` = `81d40e8f1f`, options `{'DISCOPT_OPTION_ZONOTOPES': '0'}`
- Candidate: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` = `81d40e8f1f`, options `{'DISCOPT_OPTION_ZONOTOPES': '1'}`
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

- All instances (unfinished counted at 600 s): shifted geometric mean 272.61 s → 157.66 s, ratio **0.593**
- Finished by both (6): 26.32 s → 9.47 s, ratio **0.536**
- Largest speedups: rsyn0820m (146.7 → 15.0 s), rsyn0840m (165.4 → 21.7 s), rsyn0815m (17.7 → 10.8 s)
- Largest slowdowns: rsyn0810m (4.9 → 6.7 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.3, median 19.3, max 28.1 on 96 CPUs, from 41 samples; runnable processes min 9, median 15, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 12 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 12 | 12 |
| Mean final gap | 0.5953 | 0.4440 |
| Mean primal gap to reference | 0.0352 | 0.0000 |
| Mean dual gap to reference | 0.5775 | 0.4440 |

Candidate against base: incumbent better on 3, worse on 0, same on 9, missing in both on 0; bound better on 11, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 600 s (shift 10 s): 6 finished by both, 12 unfinished by both
- Clear gains: 4 (rsyn0805m03m, rsyn0805m04m, rsyn0810m02m, rsyn0815m02m)
- Clear gains by family: rsyn 4; seconds saved on them: at least 2045.3
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.536 (band 0.010), nodes 0.044, LP iterations unknown, seconds saved 281.1
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 9 (rsyn0810m03m, rsyn0810m04m, rsyn0815m03m, rsyn0815m04m, rsyn0820m02m, rsyn0820m03m, rsyn0820m04m, rsyn0840m02m, rsyn0840m03m), materially worse 1 (rsyn0840m04m); better where the feature did not act, not counted: none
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
| rsyn0805m | solved | solved | 8.68 | 7.92 | 1296.120602752685 | 1296.1206027522505 |
| rsyn0805m03m | limit | solved | 601.93 | 72.65 | 3068.9314146335455 | 3068.931414716802 |
| rsyn0805m04m | limit | solved | 602.1 | 34.66 | 7174.219034441966 | 7174.219034556053 |
| rsyn0810m | solved | solved | 4.87 | 6.67 | 1721.447710806935 | 1721.4477108068904 |
| rsyn0810m02m | limit | solved | 601.8 | 164.29 | 1741.3868550488844 | 1741.3868550488708 |
| rsyn0810m03m | limit | limit | 602.67 | 601.97 | 2722.4480051099445 | 2722.4480050843426 |
| rsyn0810m04m | limit | limit | 602.22 | 602.52 | 6581.934407082726 | 6581.934407082688 |
| rsyn0815m | solved | solved | 17.69 | 10.78 | 1269.9256492300822 | 1269.9256492566221 |
| rsyn0815m02m | limit | solved | 601.8 | 83.12 | 1774.3973347812218 | 1774.397334795845 |
| rsyn0815m03m | limit | limit | 601.91 | 602.19 | 2827.9258893644283 | 2827.925889364924 |
| rsyn0815m04m | limit | limit | 602.29 | 602.69 | 3410.8543428440544 | 3410.854342844093 |
| rsyn0820m | solved | solved | 146.71 | 14.99 | 1150.300527903271 | 1150.300527911447 |
| rsyn0820m02m | limit | limit | 601.85 | 601.49 | 1092.091100337763 | 1092.0911004389357 |
| rsyn0820m03m | limit | limit | 601.94 | 602.25 | 2028.811940161168 | 2028.8119400663027 |
| rsyn0820m04m | limit | limit | 602.52 | 602.94 | 2450.765276092199 | 2450.7652751798346 |
| rsyn0830m03m | limit | limit | 600.98 | 602.77 | 1540.0141836993942 | 1543.0593208785933 |
| rsyn0830m04m | limit | limit | 601.68 | 603.53 | 1632.4162348908624 | 2529.073409918119 |
| rsyn0840m | solved | solved | 165.38 | 21.7 | 325.5545067809267 | 325.55450679044316 |
| rsyn0840m02m | limit | limit | 601.93 | 602.09 | 734.9834968236793 | 734.9834968482794 |
| rsyn0840m03m | limit | limit | 602.61 | 603.4 | 2742.6456506836803 | 2742.645650792521 |
| rsyn0840m04m | limit | limit | 602.29 | 603.82 | 2395.0432548927897 | 2564.4994819250383 |
| synthes3 | solved | solved | 0.87 | 1.07 | 68.0097405678232 | 68.00974053142983 |

</details>
