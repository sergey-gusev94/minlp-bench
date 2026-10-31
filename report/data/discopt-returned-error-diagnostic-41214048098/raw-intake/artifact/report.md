## discopt benchmark: `ef4ab0d18d430cbd432eee2e9b21202f4dbea30c` vs `8740242d1688072bd9b444cc106a5b2370ccad86`

- Base: `8740242d1688072bd9b444cc106a5b2370ccad86` = `8740242d16`
- Candidate: `ef4ab0d18d430cbd432eee2e9b21202f4dbea30c` = `ef4ab0d18d`
- Base results: solved in this run, side by side with the candidate
- Test set `diag-discopt-affine-telemetry-20261031`: 8 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 0 |
| unverified | 0 | 0 |
| limit | 6 | 2 |
| wrong | 0 | 0 |
| error | 0 | 6 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (2): alan, ex2_1_1

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 23.89 s → 60.00 s, ratio **2.512**

Shifted geometric means use a 1 s shift; ratios below 1 favor the candidate. Times are wall-clock times including model loading.

### Stopped at a limit by both arms

1 instances, 1 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 1 | 1 |
| Mean final gap | 0.1849 | 1.0000 |
| Mean primal gap to reference | 0.0000 | 1.0000 |
| Mean dual gap to reference | 0.1849 | 1.0000 |

Candidate against base: incumbent better on 0, worse on 1, same on 0, missing in both on 0; bound better on 0, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

<details><summary>All 8 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| 4stufen | limit | error | 62.0 | 0.31 | None | None |
| acopf_case1354pegase_qcqp | limit | error | 61.89 | 0.97 | None | None |
| alan | solved | error | 0.67 | 0.47 | 2.925 | None |
| cardqp_iqp | limit | error | 39.66 | 1.57 | 3905.35567039 | None |
| color_lab3_3x0 | limit | error | 60.54 | 60.34 | 79.944 | None |
| crossdock_15x7 | limit | error | 60.54 | 60.34 | 14861.0 | None |
| ex2_1_1 | solved | limit | 0.72 | 0.46 | -16.999999999998842 | 0.0 |
| ex8_1_5 | limit | limit | 60.34 | 0.47 | -1.0316284534898776 | 0.0 |

</details>
