## discopt benchmark: `daf29e24ac0097dfa11347da73040db5901a4e82` vs `daf29e24ac0097dfa11347da73040db5901a4e82`

- Base: `daf29e24ac0097dfa11347da73040db5901a4e82` = `daf29e24ac`
- Candidate: `daf29e24ac0097dfa11347da73040db5901a4e82` = `daf29e24ac`, options `{'DISCOPT_SHARED_SCALAR_CUBIC_CUTS': '1'}`
- Test set `discopt-shared-scalar-cubic-cuts-fixround-step2`: 3 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 2 | 2 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 356.84 s → 357.08 s, ratio **1.001**
- Finished by both (1): 122.67 s → 122.92 s, ratio **1.002**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 5.0, median 9.1, max 10.5 on 96 CPUs, from 21 samples; runnable processes min 10, median 10, max 13

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

2 instances, 2 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 2 | 2 |
| Mean final gap | 0.6019 | 0.6441 |
| Mean primal gap to reference | 0.0326 | 0.3291 |
| Mean dual gap to reference | 0.5900 | 0.5086 |

Candidate against base: incumbent better on 0, worse on 2, same on 0, missing in both on 0; bound better on 2, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 3 instances at 600 s (shift 10 s): 1 finished by both, 2 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.002 (band 0.025), nodes 1.000, LP iterations unknown, seconds saved -0.2
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 2 (waterno2_03, waterno2_04), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: 4stufen, arki0005, arki0006, arki0011, arki0012, arki0013, arki0014, arki0016, arki0017, arki0018, arki0019, arki0020, arki0021, autocorr_bern20-10, autocorr_bern20-15, autocorr_bern25-06, autocorr_bern25-13, autocorr_bern30-08, autocorr_bern35-09, autocorr_bern35-35fix, autocorr_bern40-05, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-05, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-06, autocorr_bern50-25, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-06, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-08, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, beuster, btest14, cecil_13, chain200, chain400, chenery, chp_partload, cvxnonsep_psig40, densitymod, eg_all_s, eg_disc2_s, eg_disc_s, eg_int_s, elec100, elec200, elec50, ex1226, ex1252, ex1252a, ex14_1_1, ex4_1_1, ex4_1_2, ex4_1_3, ex4_1_4, ex4_1_5, ex4_1_6, ex4_1_7, ex4_1_9, ex7_2_4, ex7_3_1, ex7_3_4, ex7_3_5, ex7_3_6, ex8_1_4, ex8_1_5, ex8_1_7, ex8_3_13, ex8_4_2, ex8_4_7, ex8_5_1, ex8_5_2, ex8_5_3, ex8_5_4, ex8_5_5, ex8_5_6, ex8_6_1, feedtray, gams02, gams04, gancns, gasoil400, ghg_1veh, ghg_2veh, ghg_3veh, glider400, hadamard_6, hadamard_8, hadamard_9, ibs2, korcns, kriging_peaks-full500, kriging_peaks-red500, launch, lukvle10, mathopt5_4, mathopt5_7, mathopt5_8, mbtd, methanol200, methanol400, mhw4d, milinfract, nvs05, nvs08, nvs16, nvs21, nvs22, oil, oil2, ortez, otpop, polygon100, pooling_epa1, pooling_epa2, pooling_epa3, powerflow2383wpp, powerflow2736spp, pricing050, primary, procurement1large, rocket100, rocket200, rocket400, rocket50, routingdelay_bigm, routingdelay_proj, rsyn0830m04hfsg, rsyn0830m04m, rsyn0840m04hfsg, rsyn0840m04m, saa_2, spring, st_e19, st_e35, st_e38, super3t, supplychainp1_022020, supplychainp1_053050, supplychainr1_022020, supplychainr1_053050, t1000, tls12, transswitch0300p, transswitch0300r, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, unitcommit2, uselinear, wastepaper3, wastepaper4, wastepaper5, wastepaper6, water, water3, waterful2, waterno2_01, waterno2_02, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24, waters, watersbp, watersym1, watersym2, waterx

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 3 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| camcns | solved | solved | 122.67 | 122.92 | 0.0 | 0.0 |
| waterno2_03 | limit | limit | 600.63 | 600.67 | 116.59422569649284 | 117.57622922918785 |
| waterno2_04 | limit | limit | 600.82 | 601.02 | 153.35195640235145 | 399.8321992338679 |

</details>
