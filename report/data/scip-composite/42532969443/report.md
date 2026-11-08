## scip benchmark: `5afd88f3bbe4ca2d2066b2b663cd816a42bbbc48` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `5afd88f3bbe4ca2d2066b2b663cd816a42bbbc48` = `5afd88f3bb`, options `{'nlhdlr/composite/enabled': 'TRUE'}`
- Test set `scip-composite-envelopes-step2`: 108 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 103 | 103 |
| unverified | 0 | 0 |
| limit | 5 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 9.10 s → 9.03 s, ratio **0.996**
- Finished by both (103): 6.15 s → 6.08 s, ratio **0.996**
- Largest speedups: kan_peaks_h1_n2_g24 (43.1 → 32.3 s), kan_peaks_h1_n2_g3 (5.9 → 3.0 s), kriging_peaks-full050 (44.7 → 36.7 s)
- Largest slowdowns: kriging_peaks-full020 (13.4 → 18.8 s), kriging_peaks-full100 (209.0 → 236.3 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 49 instances with an identical search, median 1.000, p10 0.987, p90 1.010 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 0.4, median 10.6, max 19.1 on 96 CPUs, from 23 samples; runnable processes min 5, median 11, max 25

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

5 instances, 5 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 5 | 5 |
| Mean final gap | 0.7456 | 0.7148 |
| Mean primal gap to reference | 0.5063 | 0.3750 |
| Mean dual gap to reference | 0.7283 | 0.6901 |

Candidate against base: incumbent better on 2, worse on 1, same on 2, missing in both on 0; bound better on 4, worse on 1, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 108 instances at 600 s (shift 10 s): 103 finished by both, 5 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.996 (band 0.010), nodes 0.989, LP iterations 0.992, seconds saved -8.2
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 2 (kan_r3_h1_n9, procurement1large), materially worse 1 (kan_r3_h1_n4); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.997 on 107 instances
- Without a paired result in this run: 4stufen, acopf_case13659pegase_qcqp, acopf_case6468rte_qcqp, acopf_case6515rte_qcqp, acopf_case9241pegase_qcqp, acopf_caseactivsg25k_qcqp, acopf_caseactivsg70k_qcqp, ann_compressor_exp, ann_cumene_exp, ann_fermentation_exp, arki0002, arki0003, arki0004, arki0015, arki0016, arki0017, arki0018, arki0019, arki0020, arki0021, autocorr_bern35-26, autocorr_bern35-35fix, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-25, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-15, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, beuster, btest14, celar6-sub0, cesam2log, chain100, chain200, chain400, chain50, chp_partload, color_lab2_4x0, color_lab3_4x0, cont6-qq, contvar, crudeoil_pooling_dt3, deb6, deb7, deb8, deb9, densitymod, dtoc5, eigena2, elec100, elec200, ex1233, ex6_1_1, ex6_1_3, ex6_2_10, ex6_2_11, ex6_2_12, ex6_2_13, ex6_2_14, ex6_2_5, ex6_2_7, ex6_2_9, ex8_1_3, ex8_3_13, ex8_4_6, ex8_4_8_bnd, ex8_5_1, ex8_5_2, ex8_5_5, ex8_5_6, ex8_6_1, faclay33, faclay35, faclay60, faclay70, faclay75, faclay80, feedtray, fin2bb, gabriel09, gabriel10, gams02, gams03, gams04, gams05, gancns, ghg_1veh, ghg_2veh, ghg_3veh, glider100, glider200, glider400, glider50, hadamard_8, hadamard_9, hda, heatexch_gen1, heatexch_gen2, heatexch_gen3, heatexch_spec1, heatexch_spec2, heatexch_spec3, heatexch_trigen, hhfair, johnall, junkturn, kan_peaks_h1_n5, kan_r3_h1_n3, kan_r3_h1_n5, kan_r5_h1_n3, kan_r5_h1_n5, kan_r5_h1_n8, kissing2, lop97ic, lukvle10, maxcsp-ehi-85-297-12, maxcsp-ehi-85-297-36, maxcsp-ehi-85-297-71, maxcsp-ehi-90-315-70, maxcsp-langford-3-11, mbtd, meanvar-orl400_05_e_7, meanvar-orl400_05_e_8, milinfract, mpbp_48, netmod_dol1, nuclear104, nuclear10a, nuclear10b, nuclear49, nuclear49b, oil, optcdeg2, parabol5_2_4, pb302035, pb302055, pb302075, pb302095, pb351535, pb351555, pb351575, pb351595, pedigree_ex1058, pedigree_sim2000, pedigree_sp_top4_250, pedigree_sp_top5_200, pedigree_sp_top5_250, pointpack14, pooling_sppb5stp, pooling_sppc1pq, pooling_sppc3pq, pooling_sppc3stp, pooling_sppc3tp, powerflow0300p, powerflow2383wpp, powerflow2383wpr, powerflow2736spp, powerflow2736spr, pricing050, primary, prob07, procurement1mot, qap, qapw, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1, radar-2000-10-a-6_lat_7, radar-3000-10-a-8_lat_7, ringpack_30_1, ringpack_30_2, rsyn0815m03hfsg, rsyn0820m02hfsg, rsyn0820m03hfsg, rsyn0820m04hfsg, rsyn0830m03hfsg, rsyn0830m04hfsg, rsyn0840m02hfsg, rsyn0840m03hfsg, rsyn0840m04hfsg, saa_2, sepasequ_complex, sjup2, sssd15-08, st_e36, super3t, supplychainp1_053050, syn20m04hfsg, syn30m04hfsg, syn40m02hfsg, syn40m03hfsg, syn40m04hfsg, synheat, telecomsp_metro, telecomsp_njlata, telecomsp_nor_sun, telecomsp_pacbell, topopt-cantilever_60x40_50, topopt-mbb_60x40_50, torsion100, trainf, transswitch0300p, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, unitcommit_200_0_5_mod_7, unitcommit_200_100_1_mod_8, unitcommit_200_100_2_mod_7, unitcommit_200_100_2_mod_8, uselinear, watercontamination0303r

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes and LP iterations: 0 of 71 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 108 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| ann_peaks_exp | solved | solved | 13.79 | 13.74 | -6.56310622004609 | -6.56310622004609 |
| carton9 | solved | solved | 20.65 | 20.55 | 205.137079372836 | 205.137079372836 |
| chenery | solved | solved | 0.81 | 0.81 | -1058.91985897397 | -1058.91985897397 |
| cvxnonsep_nsig40r | solved | solved | 0.12 | 0.12 | 133.960515374693 | 133.960515374693 |
| ex1226 | solved | solved | 0.03 | 0.03 | -17.0 | -17.0 |
| ex1243 | solved | solved | 1.22 | 1.22 | 83402.5062766913 | 83402.5062766913 |
| ex1244 | solved | solved | 3.23 | 3.18 | 82042.9052191362 | 82042.9052191362 |
| ex14_1_8 | solved | solved | 0.11 | 0.11 | -9.94992567972869e-09 | -9.94992567604076e-09 |
| ex14_1_9 | solved | solved | 0.03 | 0.03 | -9.96949949612447e-09 | -9.96949939732718e-09 |
| ex14_2_2 | solved | solved | 0.03 | 0.11 | -9.97096607076329e-09 | -9.97096607076329e-09 |
| ex14_2_5 | solved | solved | 0.03 | 0.04 | -9.91851469628972e-09 | -9.91851469628972e-09 |
| ex14_2_6 | solved | solved | 0.06 | 0.06 | -9.98306885580258e-09 | -9.98306885580258e-09 |
| ex14_2_7 | solved | solved | 0.06 | 0.06 | -9.77720948356569e-09 | -9.77720948356569e-09 |
| ex14_2_8 | solved | solved | 0.03 | 0.12 | -9.93149933707097e-09 | -9.93149933707097e-09 |
| ex14_2_9 | solved | solved | 0.03 | 0.16 | -9.6929593202218e-09 | -9.6929593202218e-09 |
| ex4_1_1 | solved | solved | 0.11 | 0.11 | -7.4873130969579 | -7.48731309695789 |
| ex4_1_2 | solved | solved | 0.27 | 0.26 | -663.500097295791 | -663.500097295791 |
| ex4_1_3 | solved | solved | 0.21 | 0.22 | -443.671705570247 | -443.671705380733 |
| ex4_1_4 | solved | solved | 0.16 | 0.21 | -8.50451797873575e-07 | -9.20463019582485e-07 |
| ex4_1_5 | solved | solved | 2.82 | 2.83 | -9.99575076046168e-09 | -9.99575076046168e-09 |
| ex4_1_6 | solved | solved | 0.21 | 0.21 | 6.99999910000998 | 6.99999910001033 |
| ex4_1_7 | solved | solved | 0.11 | 0.11 | -7.50000076452198 | -7.50000018898678 |
| ex4_1_9 | solved | solved | 0.11 | 0.16 | -5.50801353379048 | -5.50801353379048 |
| ex6_1_2 | solved | solved | 0.47 | 0.52 | -0.032464579080532 | -0.032464579080532 |
| ex6_1_4 | solved | solved | 0.42 | 0.47 | -0.294546743603877 | -0.294546743603877 |
| ex6_2_6 | solved | solved | 16.94 | 16.79 | -3.5485367990788e-06 | -3.5485367990788e-06 |
| ex6_2_8 | solved | solved | 7.43 | 7.33 | -0.0270072641452638 | -0.0270072641452638 |
| ex7_3_6 | solved | solved | 0.03 | 0.03 | None | None |
| ex8_1_1 | solved | solved | 0.11 | 0.12 | -2.02180699533413 | -2.02180699533413 |
| ex8_1_4 | solved | solved | 1.62 | 1.62 | -2.04279544542053e-07 | -2.04279544542053e-07 |
| ex8_1_5 | solved | solved | 14.79 | 14.73 | -1.0316291531421 | -1.0316291531421 |
| ex8_5_3 | solved | solved | 13.29 | 13.03 | -0.00413979953339094 | -0.00413979953339094 |
| ex8_5_4 | solved | solved | 0.51 | 0.57 | -0.000426218919281629 | -0.000426218919281629 |
| filter | solved | solved | 0.03 | 0.03 | 8685.27706897356 | 8685.27706897356 |
| hs62 | solved | solved | 35.77 | 35.47 | -26273.913135074 | -26273.913135074 |
| hybriddynamic_var | solved | solved | 0.72 | 0.71 | 1.53641427254196 | 1.53641427254196 |
| ibs2 | solved | solved | 19.84 | 19.34 | 4.45284674671337 | 4.45284674671337 |
| kan_peaks_h1_n2_g24 | solved | solved | 43.09 | 32.26 | -5.19566499685156 | -5.19566499685156 |
| kan_peaks_h1_n2_g3 | solved | solved | 5.87 | 3.02 | -3.72429998905987 | -3.72429998905987 |
| kan_r3_h1_n4 | limit | limit | 600.16 | 600.16 | 0.69796883132949 | 0.00424490111026898 |
| kan_r3_h1_n9 | limit | limit | 600.26 | 600.12 | 106.905375325396 | 108.884577883577 |
| kriging_peaks-full010 | solved | solved | 2.42 | 1.52 | 0.291114941228221 | 0.29111513909111 |
| kriging_peaks-full020 | solved | solved | 13.44 | 18.79 | 0.372416278627935 | 0.372414179690252 |
| kriging_peaks-full030 | solved | solved | 14.25 | 15.19 | -1.58660032581094 | -1.58660264121023 |
| kriging_peaks-full050 | solved | solved | 44.74 | 36.68 | -1.1566020692433 | -1.15660233630052 |
| kriging_peaks-full100 | solved | solved | 208.97 | 236.26 | -2.63753754449749 | -2.63753427888644 |
| kriging_peaks-full200 | limit | limit | 600.48 | 600.75 | -3.89019880422644 | -3.89019880458028 |
| kriging_peaks-full500 | limit | limit | 601.4 | 601.12 | -2.33332359136736 | -2.33332359136736 |
| launch | solved | solved | 0.16 | 0.16 | 2257.79733033739 | 2257.79733033739 |
| mathopt1 | solved | solved | 0.11 | 0.11 | -3.0586760146889e-07 | -3.0586760146889e-07 |
| mathopt2 | solved | solved | 0.03 | 0.03 | 0.0 | 0.0 |
| mathopt4 | solved | solved | 0.21 | 0.21 | 0.0 | 0.0 |
| mathopt5_4 | solved | solved | 3.17 | 2.07 | -9.96580887147047e-07 | -9.76819791276284e-07 |
| mathopt5_7 | solved | solved | 0.16 | 0.16 | -4.43672917235607 | -4.43672906556601 |
| mathopt5_8 | solved | solved | 0.17 | 0.16 | -0.686072849796269 | -0.686073233744807 |
| maxcsp-geo50-20-d4-75-36 | solved | solved | 11.23 | 11.63 | 0.0 | 0.0 |
| minlphi | solved | solved | 0.11 | 0.11 | 582.236140488618 | 582.236140488618 |
| nvs01 | solved | solved | 0.12 | 0.11 | 12.4696688215682 | 12.4696688215682 |
| nvs04 | solved | solved | 0.11 | 0.11 | 0.719999999999877 | 0.719999999999877 |
| nvs06 | solved | solved | 0.06 | 0.06 | 1.7703125 | 1.7703125 |
| nvs09 | solved | solved | 0.11 | 0.82 | -43.134337711686 | -43.1343369180353 |
| nvs20 | solved | solved | 0.86 | 0.86 | 230.922160945879 | 230.922160945879 |
| oil2 | solved | solved | 13.68 | 11.63 | -0.733260237549301 | -0.733260183849427 |
| pedigree_ex485 | solved | solved | 52.95 | 53.07 | -21931.57 | -21931.57 |
| prob09 | solved | solved | 0.81 | 0.81 | -9.18262458071695e-07 | -9.18262458071695e-07 |
| procurement1large | limit | limit | 600.14 | 600.16 | 3767.78261731508 | 3787.94426739515 |
| rbrock | solved | solved | 1.17 | 1.17 | -9.58374798187833e-07 | -9.58374798187833e-07 |
| rsyn0815hfsg | solved | solved | 6.78 | 6.73 | 1269.92579525096 | 1269.92579525096 |
| rsyn0815m02hfsg | solved | solved | 5.12 | 5.17 | 1774.39777550688 | 1774.39777550688 |
| rsyn0815m04hfsg | solved | solved | 54.63 | 55.16 | 3410.85573006159 | 3410.85573006159 |
| rsyn0820hfsg | solved | solved | 2.82 | 2.83 | 1150.30137363215 | 1150.30137363215 |
| rsyn0830hfsg | solved | solved | 7.62 | 7.67 | 510.072435369748 | 510.072435369748 |
| rsyn0830m02hfsg | solved | solved | 26.85 | 26.65 | 730.508459755409 | 730.508459755409 |
| rsyn0840hfsg | solved | solved | 5.58 | 5.53 | 325.554719056569 | 325.554719056569 |
| sepasequ_convent | solved | solved | 47.08 | 47.43 | 482.499773660383 | 482.499773660383 |
| spring | solved | solved | 0.16 | 0.16 | 0.846245505984775 | 0.846245505984775 |
| sssd08-04 | solved | solved | 1.57 | 1.52 | 182022.449492451 | 182022.449492451 |
| sssd12-05 | solved | solved | 2.17 | 2.17 | 281408.630954876 | 281408.630954876 |
| sssd15-04 | solved | solved | 1.72 | 1.72 | 205054.199251793 | 205054.199251793 |
| sssd15-06 | solved | solved | 6.22 | 6.22 | 539635.424168494 | 539635.424168494 |
| sssd16-07 | solved | solved | 45.24 | 45.03 | 417188.803644094 | 417188.803644094 |
| sssd18-06 | solved | solved | 4.07 | 4.03 | 397992.294803863 | 397992.294803863 |
| sssd18-08 | solved | solved | 50.65 | 51.45 | 832795.584088802 | 832795.584088802 |
| sssd20-04 | solved | solved | 2.52 | 2.57 | 347691.410302669 | 347691.410302669 |
| sssd20-08 | solved | solved | 45.89 | 45.64 | 469619.751601238 | 469619.751601238 |
| sssd22-08 | solved | solved | 49.19 | 48.7 | 508713.730166801 | 508713.730166801 |
| sssd25-04 | solved | solved | 1.62 | 1.62 | 300176.49397198 | 300176.49397198 |
| sssd25-08 | solved | solved | 37.41 | 36.92 | 472093.076813575 | 472093.076813575 |
| st_e04 | solved | solved | 0.26 | 0.26 | 5194.86624922358 | 5194.86624922358 |
| st_e06 | solved | solved | 0.03 | 0.03 | 0.0 | 0.0 |
| st_e19 | solved | solved | 0.16 | 0.16 | -118.70486023419 | -118.704860940616 |
| st_e32 | solved | solved | 6.23 | 6.28 | -1.43040728333714 | -1.43040728333714 |
| st_e37 | solved | solved | 0.66 | 0.61 | 0.00104099537724918 | 0.00104082531021611 |
| st_e40 | solved | solved | 0.16 | 0.16 | 30.4142135 | 30.4142135 |
| syn15hfsg | solved | solved | 0.77 | 0.77 | 853.284794392098 | 853.284794392098 |
| syn15m02hfsg | solved | solved | 3.72 | 3.72 | 2832.74913014187 | 2832.74913014187 |
| syn15m03hfsg | solved | solved | 4.97 | 4.98 | 3850.18232601824 | 3850.18232601824 |
| syn15m04hfsg | solved | solved | 9.53 | 9.53 | 4937.47851153469 | 4937.47851153469 |
| syn20hfsg | solved | solved | 1.67 | 1.67 | 924.264271700193 | 924.264271700193 |
| syn20m02hfsg | solved | solved | 10.19 | 10.23 | 1752.1334227586 | 1752.1334227586 |
| syn20m03hfsg | solved | solved | 45.15 | 45.19 | 2646.95165488797 | 2646.95165488797 |
| syn30hfsg | solved | solved | 2.42 | 2.43 | 138.159976604407 | 138.159976604407 |
| syn30m02hfsg | solved | solved | 17.75 | 17.65 | 399.68379423518 | 399.68379423518 |
| syn30m03hfsg | solved | solved | 58.46 | 58.52 | 654.155536886163 | 654.155536886163 |
| syn40hfsg | solved | solved | 3.97 | 3.97 | 67.7136246459829 | 67.7136246459829 |
| wager | solved | solved | 2.17 | 2.17 | 20339.4318387529 | 20339.4318387529 |
| watercontamination0202 | solved | solved | 8.23 | 8.18 | 125.195614759065 | 125.195614759065 |
| watercontamination0303 | solved | solved | 13.34 | 13.53 | 207.98503366801 | 207.98503366801 |

</details>
