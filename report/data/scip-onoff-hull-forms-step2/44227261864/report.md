## scip benchmark: `034f6b418bc5849572d21ad874bc7236be0f7bfd` vs `baseline`

- Base: `baseline` = `481940617f`
- Candidate: `034f6b418bc5849572d21ad874bc7236be0f7bfd` = `034f6b418b`, options `{'presolving/onoffhull/enabled': 'TRUE'}`
- Test set `scip-onoff-hull-forms-step2`: 43 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 36 | 38 |
| unverified | 0 | 0 |
| limit | 7 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): rsyn0830m04hfsg, syn40m02hfsg  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 22.14 s → 22.44 s, ratio **1.009**
- Finished by both (36): 8.14 s → 9.50 s, ratio **1.075**
- Largest speedups: syn20m03hfsg (44.9 → 29.1 s), rsyn0820m02hfsg (176.8 → 141.3 s), syn15m02hfsg (3.8 → 1.8 s), rsyn0815m04hfsg (55.0 → 46.9 s)
- Largest slowdowns: syn30m03hfsg (59.3 → 323.2 s), rsyn0810m03hfsg (7.4 → 15.5 s), rsyn0805m03hfsg (3.9 → 9.1 s), rsyn0815m03hfsg (73.2 → 102.0 s), rsyn0840hfsg (5.6 → 7.7 s), rsyn0830m02hfsg (26.6 → 31.6 s), rsyn0810hfsg (1.4 → 2.7 s), syn15m03hfsg (5.1 → 6.8 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.4, median 17.8, max 22.5 on 96 CPUs, from 22 samples; runnable processes min 9, median 18.5, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.1712 | 0.0769 |
| Mean primal gap to reference | 0.0081 | 0.0020 |
| Mean dual gap to reference | 0.1649 | 0.0750 |

Candidate against base: incumbent better on 4, worse on 0, same on 1, missing in both on 0; bound better on 5, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 43 instances at 600 s (shift 10 s): 36 finished by both, 5 unfinished by both
- Clear gains: 2 (rsyn0830m04hfsg, syn40m02hfsg)
- Clear gains by family: rsyn 1, syn 1; seconds saved on them: at least 806.6
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.075 (band 0.010), nodes 0.756, LP iterations 0.990, seconds saved -260.9
- Slowdowns over 2x costing more than 50 s: syn30m03hfsg
- Unfinished by both: materially better 4 (rsyn0820m03hfsg, rsyn0840m04hfsg, syn30m04hfsg, syn40m03hfsg), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.886 on 43 instances
- Without a paired result in this run: rsyn0820m04hfsg, rsyn0830m03hfsg, rsyn0840m02hfsg, syn20m04hfsg, syn40m04hfsg

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 43 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| rsyn0805hfsg | solved | solved | 0.26 | 0.36 | 1296.12073595481 | 1296.12062143658 |
| rsyn0805m02hfsg | solved | solved | 3.92 | 3.82 | 2238.39606967527 | 2238.39581403703 |
| rsyn0805m03hfsg | solved | solved | 3.92 | 9.13 | 3068.93203266226 | 3068.93215786509 |
| rsyn0805m04hfsg | solved | solved | 4.12 | 4.42 | 7174.22045661751 | 7174.21989087332 |
| rsyn0810hfsg | solved | solved | 1.42 | 2.72 | 1721.44771105884 | 1721.44772992966 |
| rsyn0810m02hfsg | solved | solved | 6.42 | 6.83 | 1741.38765452412 | 1741.38760026647 |
| rsyn0810m03hfsg | solved | solved | 7.42 | 15.49 | 2722.44917102797 | 2722.44916696223 |
| rsyn0810m04hfsg | solved | solved | 7.47 | 7.97 | 6581.9359016965 | 6581.93578944306 |
| rsyn0815hfsg | solved | solved | 6.87 | 5.22 | 1269.92579525096 | 1269.925779593 |
| rsyn0815m02hfsg | solved | solved | 5.22 | 6.37 | 1774.39777550688 | 1774.39778333888 |
| rsyn0815m03hfsg | solved | solved | 73.22 | 101.97 | 2827.92635356001 | 2827.92628775498 |
| rsyn0815m04hfsg | solved | solved | 55.0 | 46.89 | 3410.85573006159 | 3410.85497546429 |
| rsyn0820hfsg | solved | solved | 2.87 | 2.92 | 1150.30137363215 | 1150.3019579702 |
| rsyn0820m02hfsg | solved | solved | 176.8 | 141.34 | 1092.09127260762 | 1092.09139427978 |
| rsyn0820m03hfsg | limit | limit | 600.81 | 600.42 | 2012.59306112025 | 2026.62002547527 |
| rsyn0830hfsg | solved | solved | 7.62 | 9.38 | 510.072435369748 | 510.072368796609 |
| rsyn0830m02hfsg | solved | solved | 26.6 | 31.61 | 730.508459755409 | 730.508471752001 |
| rsyn0830m04hfsg | limit | solved | 600.77 | 239.37 | 2522.85681295752 | 2529.07549100309 |
| rsyn0840hfsg | solved | solved | 5.57 | 7.73 | 325.554719056569 | 325.554580324275 |
| rsyn0840m03hfsg | limit | limit | 600.61 | 600.48 | 2736.9433741371 | 2739.39273817804 |
| rsyn0840m04hfsg | limit | limit | 600.56 | 600.45 | 2544.82852799184 | 2551.10674474196 |
| syn05hfsg | solved | solved | 0.11 | 0.12 | 837.732400898051 | 837.732400898051 |
| syn05m02hfsg | solved | solved | 0.16 | 0.26 | 3032.73552118764 | 3032.73564409396 |
| syn05m03hfsg | solved | solved | 0.36 | 0.82 | 4027.37191592636 | 4027.37226777704 |
| syn05m04hfsg | solved | solved | 0.67 | 0.66 | 5510.38753818901 | 5510.38770693398 |
| syn10hfsg | solved | solved | 0.46 | 0.66 | 1267.35355069114 | 1267.35355000283 |
| syn10m02hfsg | solved | solved | 1.07 | 1.07 | 2310.30137556827 | 2310.30144903241 |
| syn10m03hfsg | solved | solved | 1.22 | 2.27 | 3354.68375113671 | 3354.68413580155 |
| syn10m04hfsg | solved | solved | 3.22 | 2.72 | 4557.06375747253 | 4557.06355835426 |
| syn15hfsg | solved | solved | 0.81 | 1.42 | 853.284794392092 | 853.2848421104 |
| syn15m02hfsg | solved | solved | 3.77 | 1.82 | 2832.74913014187 | 2832.74924678215 |
| syn15m03hfsg | solved | solved | 5.07 | 6.77 | 3850.18232601824 | 3850.18204090484 |
| syn15m04hfsg | solved | solved | 9.68 | 10.63 | 4937.47851153469 | 4937.47837148817 |
| syn20hfsg | solved | solved | 1.72 | 2.37 | 924.264271700193 | 924.263816672821 |
| syn20m02hfsg | solved | solved | 10.28 | 9.08 | 1752.1334227586 | 1752.1336506689 |
| syn20m03hfsg | solved | solved | 44.92 | 29.06 | 2646.95165488797 | 2646.95117632556 |
| syn30hfsg | solved | solved | 2.47 | 3.02 | 138.159976604407 | 138.159989393173 |
| syn30m02hfsg | solved | solved | 17.69 | 19.09 | 399.68379423518 | 399.684274805862 |
| syn30m03hfsg | solved | solved | 59.26 | 323.19 | 654.155536886163 | 654.155743309613 |
| syn30m04hfsg | limit | limit | 601.0 | 600.71 | 863.723701911781 | 863.724209200776 |
| syn40hfsg | solved | solved | 4.02 | 3.37 | 67.7136246459829 | 67.7133534003669 |
| syn40m02hfsg | limit | solved | 600.64 | 154.0 | 388.489620994452 | 388.773649156476 |
| syn40m03hfsg | limit | limit | 600.79 | 600.42 | 387.145450599905 | 395.065377346792 |

</details>
