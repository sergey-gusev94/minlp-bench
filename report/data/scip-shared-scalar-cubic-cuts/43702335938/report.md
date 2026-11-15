## scip benchmark: `bb8e9a7d37569029d76619a07be70ebbbdb6965b` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`
- Candidate: `bb8e9a7d37569029d76619a07be70ebbbdb6965b` = `bb8e9a7d37`, options `{'separating/sharedscalar/enabled': 'TRUE'}`
- Test set `scip-shared-scalar-cubic-cuts-epoch3-step3`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 1 |
| unverified | 0 | 0 |
| limit | 4 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (1): kriging_peaks-red050

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 439.45 s → 442.87 s, ratio **1.008**
- Finished by both (1): 87.93 s → 92.14 s, ratio **1.043**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.6, median 24.1, max 24.3 on 96 CPUs, from 21 samples; runnable processes min 18, median 25, max 27

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 3 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.9006 | 0.9002 |
| Mean primal gap to reference | 0.3480 | 0.3480 |
| Mean dual gap to reference | 0.7786 | 0.7780 |

Candidate against base: incumbent better on 0, worse on 0, same on 2, missing in both on 2; bound better on 2, worse on 0, same on 2, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: 4stufen, ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh, ann_peaks_tanh, arki0003, arki0018, autocorr_bern35-35fix, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-25, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, beuster, btest14, camcns, case_1scv2, chenery, chp_partload, cvxnonsep_psig40, densitymod, elec100, elec200, ex1226, ex1252, ex1252a, ex14_1_1, ex4_1_1, ex4_1_2, ex4_1_3, ex4_1_4, ex4_1_5, ex4_1_6, ex4_1_7, ex4_1_9, ex7_2_4, ex7_3_1, ex7_3_4, ex7_3_5, ex7_3_6, ex8_1_4, ex8_1_5, ex8_1_7, ex8_3_13, ex8_4_2, ex8_4_7, ex8_5_1, ex8_5_2, ex8_5_3, ex8_5_4, ex8_5_5, ex8_5_6, ex8_6_1, feedtray, fuzzy, gams02, gams04, gancns, ghg_1veh, ghg_2veh, ghg_3veh, hadamard_8, hadamard_9, hybriddynamic_var, ibs2, johnall, kan_peaks_h1_n5, kan_r3_h1_n9, korcns, launch, mathopt5_4, mathopt5_7, mathopt5_8, mbtd, mhw4d, milinfract, nvs04, nvs05, nvs08, nvs16, nvs20, nvs21, nvs22, oil, oil2, ortez, otpop, pooling_epa1, pooling_epa2, pooling_epa3, powerflow2383wpp, powerflow2736spp, pricing050, primary, rocket100, rocket200, rocket400, rocket50, saa_2, spring, st_e19, st_e35, st_e36, st_e38, st_e40, steenbrf, super3t, supplychainp1_053050, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, uselinear, wastepaper3, wastepaper4, wastepaper5, wastepaper6, water, waterno2_01, waterno2_02, waterno2_03, waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24, waterx

### Outside A

- 6 instances at 600 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.008; finished by both 1.043 (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.017 s on an instance, 0.018 s in total, 0.0006% of solve time; known on 6 of 6 instances; small cost: yes

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| acopf_case6468rte_qcqp | limit | limit | 601.35 | 601.45 | None | None |
| ball_mk4_10 | limit | limit | 601.22 | 601.12 | None | None |
| ex6_2_12 | limit | limit | 602.29 | 602.4 | 0.289193931215747 | 0.289193931215747 |
| kriging_peaks-red050 | solved | limit | 597.86 | 600.1 | -1.15659086230775 | -1.15659086230775 |
| pb302095 | limit | limit | 601.04 | 601.03 | 5973778.0 | 5973778.0 |
| radar-2000-10-a-6_lat_7 | solved | solved | 87.93 | 92.14 | 2638.99999999146 | 2638.99999999146 |

</details>
