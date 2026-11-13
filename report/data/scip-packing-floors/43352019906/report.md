## scip benchmark: `6780ce03296fb07964eafd41373435f49d39f067` vs `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4`

- Base: `1f1bdda0b4d289b98400f7a372546d1b77cfb0f4` = `1f1bdda0b4`
- Candidate: `6780ce03296fb07964eafd41373435f49d39f067` = `6780ce0329`, options `{'constraints/packingfloors/enabled': 'TRUE'}`
- Test set `scip-packing-floors-step2`: 12 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 9 | 9 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): kall_diffcircles_9  
Finished only by the base (1): kall_diffcircles_10

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 479.40 s → 444.15 s, ratio **0.928**
- Finished by both (2): 167.68 s → 156.67 s, ratio **0.938**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 10.0, median 24.9, max 26.4 on 96 CPUs, from 21 samples; runnable processes min 8, median 26, max 32

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

8 instances, 8 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 7 | 8 |
| Mean final gap | 0.5620 | 0.1909 |
| Mean primal gap to reference | 0.1914 | 0.0520 |
| Mean dual gap to reference | 0.5592 | 0.1437 |

Candidate against base: incumbent better on 3, worse on 0, same on 5, missing in both on 0; bound better on 8, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 12 instances at 600 s (shift 10 s): 2 finished by both, 8 unfinished by both
- Clear gains: 1 (kall_diffcircles_9)
- Clear gains by family: kall 1; seconds saved on them: at least 373.1
- Clear losses: 1 (kall_diffcircles_10)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.938 (band 0.020), nodes 1.016, LP iterations 1.092, seconds saved 22.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 7 (kall_circlesrectangles_c6r1, kall_circlesrectangles_c6r29, kall_circlesrectangles_c6r39, maxmin, pointpack10, pointpack12, pointpack14), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.319 on 12 instances
- Without a paired result in this run: kall_circles_c6a, kall_circles_c6b, kall_circles_c6c, kall_congruentcircles_c31, kall_congruentcircles_c32, kall_congruentcircles_c41, kall_congruentcircles_c42, kall_congruentcircles_c51, kall_congruentcircles_c52, kall_congruentcircles_c61, kall_congruentcircles_c62, kall_congruentcircles_c63, kall_congruentcircles_c72, kall_diffcircles_5a, kall_diffcircles_5b, kall_diffcircles_6, kall_diffcircles_7, kall_diffcircles_8, pointpack04, pointpack06, pointpack08

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 12 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| kall_circles_c7a | solved | solved | 111.35 | 102.39 | 2.66280922202425 | 2.6628093709083 |
| kall_circles_c8a | limit | limit | 601.57 | 601.42 | 2.54091893148411 | 2.54091893090856 |
| kall_circlesrectangles_c6r1 | limit | limit | 601.48 | 601.75 | 8.1486127629539 | 7.4228154660986 |
| kall_circlesrectangles_c6r29 | limit | limit | 601.05 | 601.12 | 10.6732170403603 | 6.7825464895864 |
| kall_circlesrectangles_c6r39 | limit | limit | 600.75 | 600.75 | None | 8.94473643916984 |
| kall_congruentcircles_c71 | solved | solved | 250.15 | 237.16 | 1.50221167442484 | 1.50221055206486 |
| kall_diffcircles_10 | solved | limit | 501.42 | 600.57 | 11.9354930620007 | 11.956065874745 |
| kall_diffcircles_9 | limit | solved | 600.34 | 226.95 | 13.3502839089545 | 13.3502830031613 |
| maxmin | limit | limit | 603.79 | 602.79 | -0.366095993121746 | -0.366095993147927 |
| pointpack10 | limit | limit | 602.62 | 602.27 | 0.177476470959689 | 0.177476469593371 |
| pointpack12 | limit | limit | 602.71 | 601.71 | 0.151111122349662 | 0.151111126053999 |
| pointpack14 | limit | limit | 602.47 | 601.67 | 0.121741851821788 | 0.121741872114988 |

</details>
