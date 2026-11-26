## scip benchmark: `1872a788efd9d28e6f4e27fd1c8c2019b55983ad` vs `1872a788efd9d28e6f4e27fd1c8c2019b55983ad`

- Base: `1872a788efd9d28e6f4e27fd1c8c2019b55983ad` = `1872a788ef`
- Candidate: `1872a788efd9d28e6f4e27fd1c8c2019b55983ad` = `1872a788ef`, options `{'constraints/packingfloors/enabled': 'TRUE', 'constraints/packingfloors/outsidetree': 'TRUE'}`
- Test set `affected/scip-packing-floors`: 33 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 23 | 23 |
| unverified | 0 | 0 |
| limit | 10 | 10 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 59.09 s → 59.32 s, ratio **1.003**
- Finished by both (23): 16.80 s → 16.93 s, ratio **1.005**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.3, median 24.8, max 27.8 on 96 CPUs, from 29 samples; runnable processes min 6, median 27, max 30

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

10 instances, 10 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 10 | 10 |
| Mean final gap | 0.5445 | 0.3015 |
| Mean primal gap to reference | 0.1025 | 0.1025 |
| Mean dual gap to reference | 0.5419 | 0.2117 |

Candidate against base: incumbent better on 0, worse on 0, same on 10, missing in both on 0; bound better on 8, worse on 1, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 33 instances at 600 s (shift 10 s): 23 finished by both, 10 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.005 (band 0.010), nodes 1.000, LP iterations 1.000, seconds saved -11.5
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 7 (kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, maxmin, pointpack10, pointpack12, pointpack14), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.595 on 33 instances

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 33 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| kall_circles_c6a | solved | solved | 161.87 | 162.88 | 2.11171332004228 | 2.11171332004228 |
| kall_circles_c6b | solved | solved | 95.94 | 96.53 | 1.9735970996375 | 1.9735970996375 |
| kall_circles_c6c | limit | limit | 602.98 | 602.88 | 2.91461071709914 | 2.91461071709914 |
| kall_circles_c7a | solved | solved | 111.96 | 112.61 | 2.66280922202425 | 2.66280922202425 |
| kall_circles_c8a | limit | limit | 601.23 | 601.25 | 2.54091893148411 | 2.54091893148411 |
| kall_circlesrectangles_c6r1 | limit | limit | 601.18 | 601.24 | 8.1486127629539 | 8.1486127629539 |
| kall_circlesrectangles_c6r29 | limit | limit | 600.77 | 600.8 | 10.6732170403603 | 10.6732170403603 |
| kall_circlesrectangles_c6r39 | limit | limit | 600.61 | 600.67 | 11.3102241272357 | 11.3102241272357 |
| kall_congruentcircles_c31 | solved | solved | 0.31 | 0.31 | 0.643805400920523 | 0.643805400920523 |
| kall_congruentcircles_c32 | solved | solved | 0.26 | 0.26 | 1.37585551520403 | 1.37585551520403 |
| kall_congruentcircles_c41 | solved | solved | 0.21 | 0.26 | 0.858406884809813 | 0.858406884809813 |
| kall_congruentcircles_c42 | solved | solved | 0.36 | 0.41 | 0.85840701686936 | 0.85840701686936 |
| kall_congruentcircles_c51 | solved | solved | 3.37 | 3.42 | 1.07300886790382 | 1.07300886790382 |
| kall_congruentcircles_c52 | solved | solved | 1.32 | 1.32 | 1.53710987940206 | 1.53710987940206 |
| kall_congruentcircles_c61 | solved | solved | 21.49 | 21.94 | 1.28760866202085 | 1.28760866202085 |
| kall_congruentcircles_c62 | solved | solved | 1.67 | 1.72 | 1.28760965919055 | 1.28760965919055 |
| kall_congruentcircles_c63 | solved | solved | 2.12 | 2.12 | 1.28761064569331 | 1.28761064569331 |
| kall_congruentcircles_c71 | solved | solved | 253.35 | 253.69 | 1.50221167442484 | 1.50221167442484 |
| kall_congruentcircles_c72 | solved | solved | 15.44 | 15.63 | 1.96631239237435 | 1.96631239237435 |
| kall_diffcircles_10 | solved | solved | 505.73 | 512.7 | 11.9354930620007 | 11.9354930620007 |
| kall_diffcircles_5a | solved | solved | 1.52 | 1.57 | 5.11617712965588 | 5.11617712965588 |
| kall_diffcircles_5b | solved | solved | 3.97 | 4.02 | 5.11617816403933 | 5.11617816403933 |
| kall_diffcircles_6 | solved | solved | 2.62 | 2.67 | 7.78789227182957 | 7.78789227182957 |
| kall_diffcircles_7 | solved | solved | 8.53 | 8.68 | 7.15312922406086 | 7.15312922406086 |
| kall_diffcircles_8 | solved | solved | 49.18 | 49.93 | 14.481257334709 | 14.481257334709 |
| kall_diffcircles_9 | limit | limit | 600.23 | 600.19 | 13.3502839089545 | 13.3502839089545 |
| maxmin | limit | limit | 603.16 | 603.18 | -0.366095993121746 | -0.366095993121746 |
| pointpack04 | solved | solved | 0.21 | 0.21 | 1.00000004468913 | 1.00000004468913 |
| pointpack06 | solved | solved | 2.07 | 2.12 | 0.361111743457037 | 0.361111743457037 |
| pointpack08 | solved | solved | 34.32 | 34.32 | 0.267949475523991 | 0.267949475523991 |
| pointpack10 | limit | limit | 602.4 | 602.32 | 0.177476470959689 | 0.177476470959689 |
| pointpack12 | limit | limit | 602.23 | 602.33 | 0.151111122349662 | 0.151111122349662 |
| pointpack14 | limit | limit | 602.02 | 602.0 | 0.121741851821788 | 0.121741851821788 |

</details>
