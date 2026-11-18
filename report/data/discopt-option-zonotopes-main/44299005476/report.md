## discopt benchmark: `54b8f0c0ee224d9fd5a92541529147e24ca49e3c` vs `54b8f0c0ee224d9fd5a92541529147e24ca49e3c`

- Base: `54b8f0c0ee224d9fd5a92541529147e24ca49e3c` = `54b8f0c0ee`, options `{'DISCOPT_OPTION_ZONOTOPES': '0'}`
- Candidate: `54b8f0c0ee224d9fd5a92541529147e24ca49e3c` = `54b8f0c0ee`, options `{'DISCOPT_OPTION_ZONOTOPES': '1'}`
- Test set `discopt-option-zonotopes-main-step2`: 22 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 6 | 5 |
| unverified | 0 | 0 |
| limit | 16 | 17 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (1): rsyn0840m

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 272.20 s → 281.35 s, ratio **1.032**
- Finished by both (5): 16.41 s → 13.62 s, ratio **0.894**
- Largest speedups: rsyn0820m (146.2 → 66.9 s)
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 8.9, median 20.0, max 27.2 on 96 CPUs, from 41 samples; runnable processes min 7, median 16, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

16 instances, 16 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 16 | 16 |
| Mean final gap | 0.4853 | 0.4703 |
| Mean primal gap to reference | 0.0268 | 0.0095 |
| Mean dual gap to reference | 0.4715 | 0.4646 |

Candidate against base: incumbent better on 2, worse on 2, same on 12, missing in both on 0; bound better on 12, worse on 4, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 22 instances at 600 s (shift 10 s): 5 finished by both, 16 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 1 (rsyn0840m)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.894 (band 0.011), nodes 0.625, LP iterations unknown, seconds saved 76.6
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 5 (rsyn0805m03m, rsyn0815m02m, rsyn0820m04m, rsyn0830m04m, rsyn0840m04m), materially worse 3 (rsyn0805m04m, rsyn0810m03m, rsyn0830m03m); better where the feature did not act, not counted: none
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
| rsyn0805m | solved | solved | 8.23 | 9.88 | 1296.120602752685 | 1296.120602752249 |
| rsyn0805m03m | limit | limit | 601.85 | 601.41 | 3068.9314146335455 | 3068.931414613749 |
| rsyn0805m04m | limit | limit | 601.82 | 602.04 | 7174.219034441966 | 7174.219034441964 |
| rsyn0810m | solved | solved | 5.02 | 5.62 | 1721.447710806935 | 1721.447710806942 |
| rsyn0810m02m | limit | limit | 601.5 | 601.28 | 1741.3868550488844 | 1741.3868550499242 |
| rsyn0810m03m | limit | limit | 602.26 | 601.65 | 2722.4480051099445 | 2722.4480051201913 |
| rsyn0810m04m | limit | limit | 602.02 | 602.12 | 6581.934407082726 | 6581.934407082726 |
| rsyn0815m | solved | solved | 17.69 | 17.84 | 1269.9256492300822 | 1269.9256492305872 |
| rsyn0815m02m | limit | limit | 601.71 | 601.17 | 1774.3973347812218 | 1774.397334788598 |
| rsyn0815m03m | limit | limit | 601.81 | 601.87 | 2827.9258893644283 | 2827.9258893644246 |
| rsyn0815m04m | limit | limit | 602.02 | 602.15 | 3410.8543428440544 | 3410.8543428440507 |
| rsyn0820m | solved | solved | 146.15 | 66.9 | 1150.300527903271 | 1150.3005279225792 |
| rsyn0820m02m | limit | limit | 601.71 | 601.4 | 1092.091100337763 | 1092.0911004360107 |
| rsyn0820m03m | limit | limit | 601.64 | 601.76 | 2028.811940161168 | 2028.811940161064 |
| rsyn0820m04m | limit | limit | 602.19 | 601.16 | 2450.765276092199 | 2311.380077104094 |
| rsyn0830m03m | limit | limit | 603.58 | 602.13 | 1530.0593208786238 | 1543.0593208939288 |
| rsyn0830m04m | limit | limit | 601.26 | 602.5 | 1632.4162348908624 | 2468.9348366188215 |
| rsyn0840m | solved | limit | 162.93 | 601.06 | 325.5545067809267 | 325.55450678092836 |
| rsyn0840m02m | limit | limit | 601.75 | 601.76 | 734.9834968236793 | 734.9834968274457 |
| rsyn0840m03m | limit | limit | 602.39 | 602.52 | 2742.6456506836803 | 2742.6456506837203 |
| rsyn0840m04m | limit | limit | 601.35 | 603.93 | 2395.0432548927897 | 2381.2950067065103 |
| synthes3 | solved | solved | 0.86 | 1.07 | 68.0097405678232 | 68.00974053142983 |

</details>
