## discopt benchmark: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` vs `81d40e8f1f9fc8a80b1c396103f16339eb3dc956`

- Base: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` = `81d40e8f1f`, options `{'DISCOPT_OPTION_ZONOTOPES': '0'}`
- Candidate: `81d40e8f1f9fc8a80b1c396103f16339eb3dc956` = `81d40e8f1f`, options `{'DISCOPT_OPTION_ZONOTOPES': '1'}`
- Test set `affected/discopt-option-zonotopes`: 32 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 4 | 9 |
| unverified | 0 | 0 |
| limit | 28 | 23 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (5): rsyn0805m02m, rsyn0805m04m, rsyn0820m, rsyn0830m, rsyn0840m  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 45.19 s → 39.79 s, ratio **0.883**
- Finished by both (4): 5.59 s → 5.27 s, ratio **0.952**
- Largest speedups: rsyn0815m (17.5 → 10.2 s)
- Largest slowdowns: rsyn0810m (4.8 → 6.4 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 4.4, median 20.9, max 25.8 on 96 CPUs, from 7 samples; runnable processes min 9, median 29, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

23 instances, 23 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 16 | 16 |
| Mean final gap | 0.7079 | 0.5431 |
| Mean primal gap to reference | 0.4755 | 0.3216 |
| Mean dual gap to reference | 0.4699 | 0.3762 |

Candidate against base: incumbent better on 14, worse on 0, same on 2, missing in both on 7; bound better on 10, worse on 6, same on 7, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 32 instances at 60 s (shift 1 s): 4 finished by both, 23 unfinished by both
- Clear gains: 5 (rsyn0805m02m, rsyn0805m04m, rsyn0820m, rsyn0830m, rsyn0840m)
- Clear gains by family: rsyn 5; seconds saved on them: at least 150.5
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.951 (band 0.034), nodes 0.050, LP iterations unknown, seconds saved 5.7
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 9 (rsyn0805m03m, rsyn0810m02m, rsyn0815m02m, rsyn0820m03m, rsyn0820m04m, rsyn0830m03m, rsyn0830m04m, rsyn0840m03m, rsyn0840m04m), materially worse 6 (rsyn0810m03m, rsyn0810m04m, rsyn0815m03m, rsyn0815m04m, rsyn0820m02m, rsyn0840m02m); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 32 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| cecil_13 | limit | limit | 60.95 | 60.81 | None | None |
| hda | limit | limit | 61.59 | 60.74 | None | None |
| multiplants_mtg1a | limit | limit | 61.69 | 61.64 | None | None |
| multiplants_mtg1c | limit | limit | 60.95 | 61.95 | None | None |
| product2 | limit | limit | 61.12 | 61.15 | None | None |
| rsyn0805m | solved | solved | 8.23 | 7.98 | 1296.120602752685 | 1296.1206027522505 |
| rsyn0805m02m | limit | solved | 61.54 | 50.68 | 2238.395445503874 | 2238.395445503938 |
| rsyn0805m03m | limit | limit | 61.7 | 61.05 | 2791.482211719207 | 2957.777267672285 |
| rsyn0805m04m | limit | solved | 60.79 | 34.71 | 7174.219034441966 | 7174.219034556053 |
| rsyn0810m | solved | solved | 4.77 | 6.42 | 1721.447710806935 | 1721.4477108068904 |
| rsyn0810m02m | limit | limit | 70.31 | 61.4 | 1738.9307424254478 | 1741.3868550488708 |
| rsyn0810m03m | limit | limit | 62.3 | 61.9 | 2340.3230050091965 | 2722.4480050843426 |
| rsyn0810m04m | limit | limit | 61.54 | 62.2 | 4976.53475571683 | 6581.934407082688 |
| rsyn0815m | solved | solved | 17.49 | 10.23 | 1269.9256492300822 | 1269.9256492566221 |
| rsyn0815m02m | limit | limit | 61.9 | 61.46 | 1774.3973347812218 | 1774.397334795845 |
| rsyn0815m03m | limit | limit | 70.96 | 61.85 | 2810.34884676079 | 2827.925889364924 |
| rsyn0815m04m | limit | limit | 62.65 | 62.3 | 2233.3134000662562 | 3410.854342844093 |
| rsyn0820m | limit | solved | 61.25 | 15.69 | 1150.300527903271 | 1150.300527911447 |
| rsyn0820m02m | limit | limit | 61.85 | 61.49 | 1092.091100337763 | 1092.0911004389357 |
| rsyn0820m03m | limit | limit | 68.06 | 69.66 | 1268.26631041151 | 2027.3274986995764 |
| rsyn0820m04m | limit | limit | 63.1 | 61.26 | 1465.738493866275 | 2406.940926705801 |
| rsyn0830m | limit | solved | 61.29 | 26.7 | 510.07202223142025 | 510.07202223149073 |
| rsyn0830m02m | limit | limit | 65.45 | 61.65 | 692.6082937929073 | 730.5072008366401 |
| rsyn0830m03m | limit | limit | 61.15 | 63.3 | 759.4858165586049 | 1514.7861320938143 |
| rsyn0830m04m | limit | limit | 62.74 | 65.85 | 905.9303651644589 | 2193.165082680873 |
| rsyn0840m | limit | solved | 61.25 | 21.69 | 325.5545067809267 | 325.55450679044316 |
| rsyn0840m02m | limit | limit | 60.89 | 61.75 | 577.5276457881147 | 734.9834968482794 |
| rsyn0840m03m | limit | limit | 64.75 | 65.65 | 2165.6080611121733 | 2601.598074444138 |
| rsyn0840m04m | limit | limit | 62.99 | 64.23 | 751.1111666051171 | 2208.1331254989036 |
| sepasequ_complex | limit | limit | 62.4 | 64.6 | None | None |
| super3t | limit | limit | 61.75 | 61.8 | None | None |
| synthes3 | solved | solved | 0.92 | 1.07 | 68.0097405678232 | 68.00974053142983 |

</details>
