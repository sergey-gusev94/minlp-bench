## scip benchmark: `7897bff2114ce831adbf824538de467555fa18ff` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `7897bff2114ce831adbf824538de467555fa18ff` = `7897bff211`, options `{'presolving/finitefibers/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-finite-fibers-epoch3-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.8, median 15.2, max 15.9 on 96 CPUs, from 3 samples; runnable processes min 17, median 18, max 19

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 0 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 0 | 0 |
| Mean final gap | 1.0000 | 1.0000 |
| Mean primal gap to reference | – | – |
| Mean dual gap to reference | – | – |

Candidate against base: incumbent better on 0, worse on 0, same on 0, missing in both on 1; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: alan, autocorr_bern20-03, autocorr_bern20-05, autocorr_bern20-10, autocorr_bern20-15, autocorr_bern25-03, autocorr_bern25-06, autocorr_bern25-13, autocorr_bern25-19, autocorr_bern25-25, autocorr_bern30-04, autocorr_bern30-08, autocorr_bern30-15, autocorr_bern30-23, autocorr_bern30-30, autocorr_bern35-04, autocorr_bern35-09, autocorr_bern35-18, autocorr_bern35-26, autocorr_bern35-35fix, autocorr_bern40-05, autocorr_bern40-10, autocorr_bern40-20, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-05, autocorr_bern45-11, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, ball_mk2_10, ball_mk2_30, ball_mk3_10, ball_mk3_20, ball_mk3_30, ball_mk4_05, ball_mk4_10, ball_mk4_15, batchdes, csched1a, cvxnonsep_normcon20, cvxnonsep_normcon20r, cvxnonsep_normcon30, cvxnonsep_normcon40, cvxnonsep_nsig20, cvxnonsep_nsig20r, cvxnonsep_nsig30, cvxnonsep_nsig40, cvxnonsep_pcon20, cvxnonsep_pcon20r, cvxnonsep_pcon30, cvxnonsep_pcon40, cvxnonsep_psig20, cvxnonsep_psig20r, cvxnonsep_psig30, cvxnonsep_psig40, du-opt, du-opt5, eg_all_s, eg_disc2_s, eg_disc_s, eg_int_s, ex1221, ex1222, ex1223, ex1223a, ex1223b, ex1224, ex1225, ex1226, ex3pb, ex4, fac1, flay02m, flay03m, fuel, gbd, gear, gear2, gear3, gear4, gkocis, graphpart_2g-0044-1601, graphpart_2pm-0044-0044, hadamard_4, hadamard_5, hadamard_6, hmittelman, jit1, nvs01, nvs02, nvs03, nvs04, nvs05, nvs06, nvs07, nvs08, nvs09, nvs10, nvs11, nvs12, nvs13, nvs14, nvs15, nvs16, nvs17, nvs18, nvs19, nvs20, nvs21, nvs22, nvs23, nvs24, oaer, portfol_buyin, portfol_card, portfol_roundlot, prob02, prob03, prob10, procsel, sep1, smallinvDAXr1b010-011, smallinvDAXr1b020-022, smallinvDAXr1b050-055, smallinvDAXr1b100-110, smallinvDAXr1b150-165, smallinvDAXr1b200-220, smallinvDAXr2b010-011, smallinvDAXr2b020-022, smallinvDAXr2b050-055, smallinvDAXr2b100-110, smallinvDAXr2b150-165, smallinvDAXr2b200-220, smallinvDAXr3b010-011, smallinvDAXr3b020-022, smallinvDAXr3b050-055, smallinvDAXr3b100-110, smallinvDAXr3b150-165, smallinvDAXr3b200-220, smallinvDAXr4b010-011, smallinvDAXr4b020-022, smallinvDAXr4b050-055, smallinvDAXr4b100-110, smallinvDAXr4b150-165, smallinvDAXr4b200-220, smallinvDAXr5b010-011, smallinvDAXr5b020-022, smallinvDAXr5b050-055, smallinvDAXr5b100-110, smallinvDAXr5b150-165, smallinvDAXr5b200-220, sporttournament06, sporttournament08, sporttournament10, spring, st_e13, st_e14, st_e15, st_e27, st_e29, st_e32, st_e36, st_e38, st_e40, st_miqp1, st_miqp2, st_miqp3, st_miqp4, st_miqp5, st_test1, st_test2, st_test3, st_test4, st_test5, st_test6, st_test8, st_testgr1, st_testgr3, st_testph4, supplychain, syn05m, synthes1, synthes2, synthes3, tln2, tln4, tln5, tls2, tspn05, tspn08, windfac

### Outside A

- 1 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| gastrans582_freezing27 | limit | limit | 60.1 | 60.07 | None | None |

</details>
