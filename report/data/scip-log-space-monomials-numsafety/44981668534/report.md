## scip benchmark: `109f88504c4cd70125bad6028e3c8a44dd0e02d5` vs `109f88504c4cd70125bad6028e3c8a44dd0e02d5`

- Base: `109f88504c4cd70125bad6028e3c8a44dd0e02d5` = `109f88504c`, options `{'presolving/logspace/enabled': 'FALSE'}`
- Candidate: `109f88504c4cd70125bad6028e3c8a44dd0e02d5` = `109f88504c`, options `{'presolving/logspace/enabled': 'TRUE'}`
- Test set `affected/scip-log-space-monomials`: 10 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 4 |
| unverified | 0 | 0 |
| limit | 8 | 6 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): cvxnonsep_nsig30, cvxnonsep_nsig40  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 37.21 s → 11.97 s, ratio **0.339**
- Finished by both (2): 4.89 s → 0.12 s, ratio **0.191**
- Largest speedups: cvxnonsep_nsig20 (32.5 → 0.2 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 10.2, median 13.9, max 15.5 on 96 CPUs, from 3 samples; runnable processes min 13, median 20, max 20

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.0111 | 0.0000 |
| Mean primal gap to reference | 0.0013 | 0.0000 |
| Mean dual gap to reference | 0.0098 | 0.0000 |

Candidate against base: incumbent better on 2, worse on 0, same on 4, missing in both on 0; bound better on 2, worse on 0, same on 4, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 10 instances at 60 s (shift 1 s): 2 finished by both, 6 unfinished by both
- Clear gains: 2 (cvxnonsep_nsig30, cvxnonsep_nsig40)
- Clear gains by family: cvxnonsep 2; seconds saved on them: at least 119.1
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.191 (band 0.022), nodes 0.017, LP iterations 0.103, seconds saved 32.3
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 2 (cvxnonsep_psig30, cvxnonsep_psig40), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.479 on 10 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 10 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| batch0812_nc | limit | limit | 60.19 | 60.17 | 2687026.76893562 | 2687026.75332697 |
| batch_nc | limit | limit | 60.11 | 60.17 | 285506.508200054 | 285506.506384842 |
| cvxnonsep_nsig20 | solved | solved | 32.51 | 0.22 | 80.9492494812888 | 80.949271631199 |
| cvxnonsep_nsig30 | limit | solved | 60.51 | 0.37 | 132.726098346771 | 130.628660947855 |
| cvxnonsep_nsig40 | limit | solved | 60.39 | 0.52 | 135.245931758651 | 133.961257270292 |
| cvxnonsep_psig20 | limit | limit | 60.17 | 60.17 | 93.811387154476 | 93.8113869452635 |
| cvxnonsep_psig30 | limit | limit | 60.41 | 60.1 | 79.3941222841969 | 78.9988539454472 |
| cvxnonsep_psig40 | limit | limit | 60.47 | 60.09 | 85.7547594915918 | 85.4957671951246 |
| prob03 | solved | solved | 0.03 | 0.03 | 10.0 | 10.0 |
| prob07 | limit | limit | 60.17 | 60.16 | 154990.22876696 | 154990.22876671 |

</details>
