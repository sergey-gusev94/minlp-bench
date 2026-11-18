## discopt benchmark: `8ecaef42f0b68530cb4968173facfb9d92f4339e` vs `8ecaef42f0b68530cb4968173facfb9d92f4339e`

- Base: `8ecaef42f0b68530cb4968173facfb9d92f4339e` = `8ecaef42f0`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '0'}`
- Candidate: `8ecaef42f0b68530cb4968173facfb9d92f4339e` = `8ecaef42f0`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '1'}`
- Test set `discopt-composite-pubfix-step2`: 14 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 3 |
| unverified | 0 | 0 |
| limit | 13 | 11 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (2): ex8_5_4, kriging_peaks-red200  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 540.24 s → 411.93 s, ratio **0.767**
- Finished by both (1): 134.04 s → 133.23 s, ratio **0.994**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 3.4, median 25.8, max 26.2 on 96 CPUs, from 25 samples; runnable processes min 5, median 27, max 28

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

11 instances, 11 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 11 | 11 |
| Mean final gap | 0.5486 | 0.5127 |
| Mean primal gap to reference | 0.0115 | 0.0115 |
| Mean dual gap to reference | 0.5476 | 0.5077 |

Candidate against base: incumbent better on 0, worse on 0, same on 11, missing in both on 0; bound better on 6, worse on 1, same on 4, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 14 instances at 600 s (shift 10 s): 1 finished by both, 11 unfinished by both
- Clear gains: 2 (ex8_5_4, kriging_peaks-red200)
- Clear gains by family: ex 1, kriging 1; seconds saved on them: at least 485.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.994 (band 0.025), nodes 1.000, LP iterations unknown, seconds saved 0.8
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 3 (chain200, kriging_peaks-red010, procurement1mot), materially worse 1 (chain400); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: acopf_case1354pegase_qcqp, acopf_case13659pegase_qcqp, acopf_case6468rte_qcqp, acopf_case6515rte_qcqp, acopf_case9241pegase_qcqp, acopf_caseactivsg25k_qcqp, acopf_caseactivsg70k_qcqp, ann_compressor_exp, ann_cumene_exp, ann_fermentation_exp, ann_peaks_exp, arki0002, arki0003, arki0005, arki0006, arki0009, arki0011, arki0012, arki0013, arki0014, arki0015, arki0016, arki0017, arki0018, arki0019, arki0020, arki0021, autocorr_bern20-15, autocorr_bern25-13, autocorr_bern35-09, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-08, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, btest14, celar6-sub0, cesam2log, chenery, chimera_mgw-c16-2031-01, chimera_mgw-c16-2031-02, chimera_rfr-01, chimera_rfr-02, chp_partload, chp_shorttermplan2d, color_lab2_4x0, color_lab6b_4x20, cont6-qq, contvar, crudeoil_pooling_dt3, cvxnonsep_nsig40r, densitymod, dtoc5, edgecross24-057, eg_all_s, eg_disc2_s, eg_disc_s, eg_int_s, eigena2, elec100, elec200, elec50, ex1226, ex14_1_8, ex14_1_9, ex4_1_1, ex4_1_2, ex4_1_3, ex4_1_4, ex4_1_6, ex4_1_7, ex4_1_9, ex6_1_2, ex6_1_4, ex6_2_10, ex6_2_12, ex6_2_13, ex6_2_14, ex6_2_5, ex6_2_7, ex6_2_8, ex6_2_9, ex8_1_1, ex8_3_13, ex8_4_4, ex8_4_6, ex8_4_8_bnd, ex8_5_1, ex8_5_2, ex8_5_3, ex8_5_5, ex8_5_6, faclay60, faclay70, faclay75, faclay80, feedtray, filter, gabriel08, gabriel10, gams01, gams03, gams04, gams05, gancns, gasoil400, ghg_1veh, ghg_2veh, ghg_3veh, gilbert, glider100, glider200, glider400, glider50, hadamard_8, hadamard_9, hda, heatexch_gen1, heatexch_gen2, heatexch_gen3, heatexch_trigen, hs62, hvycrash, ibs2, ising2_5-300_5555, johnall, junkturn, kan_peaks_h1_n2_g24, kan_peaks_h1_n2_g3, kan_peaks_h1_n5, kan_r3_h1_n3, kan_r3_h1_n4, kan_r3_h1_n5, kan_r3_h1_n9, kan_r5_h1_n3, kan_r5_h1_n5, kan_r5_h1_n8, kissing2, kriging_peaks-full030, kriging_peaks-full050, kriging_peaks-full100, kriging_peaks-full200, kriging_peaks-full500, kriging_peaks-red030, kriging_peaks-red050, kriging_peaks-red100, kriging_peaks-red500, launch, mathopt5_4, mathopt5_7, mathopt5_8, maxcsp-ehi-85-297-12, maxcsp-ehi-85-297-36, maxcsp-ehi-85-297-71, maxcsp-ehi-90-315-70, maxcsp-geo50-20-d4-75-36, mbtd, meanvar-orl400_05_e_7, meanvar-orl400_05_e_8, methanol400, milinfract, minlphi, nuclear104, nuclear10a, nuclear10b, nvs01, nvs08, nvs09, nvs20, oil, oil2, optcdeg2, optmass, parabol5_2_2, parabol5_2_3, parabol5_2_4, parabol_p, pb302035, pb302055, pb302075, pb302095, pb351535, pb351555, pb351575, pb351595, pedigree_ex1058, pedigree_sim2000, pedigree_sim400, pedigree_sp_top5_200, pooling_sppa9pq, pooling_sppa9stp, pooling_sppa9tp, pooling_sppb0pq, pooling_sppb0stp, pooling_sppb0tp, pooling_sppb2pq, pooling_sppb2stp, pooling_sppb2tp, pooling_sppb5pq, pooling_sppb5stp, pooling_sppb5tp, pooling_sppc0pq, pooling_sppc0stp, pooling_sppc0tp, pooling_sppc1pq, pooling_sppc1stp, pooling_sppc1tp, pooling_sppc3pq, pooling_sppc3stp, pooling_sppc3tp, portfol_classical200_2, portfol_robust200_03, portfol_shortfall200_05, powerflow2383wpp, powerflow2383wpr, powerflow2736spp, powerflow2736spr, pricing050, primary, procurement1large, qap, qapw, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1, radar-2000-10-a-6_lat_7, rocket100, rocket200, rocket400, rocket50, saa_2, sjup2, sonet22v5, sonet23v4, sporttournament38, sporttournament40, spring, sssd08-04, sssd12-05, sssd15-04, sssd15-06, sssd15-08, sssd16-07, sssd18-06, sssd18-08, sssd20-04, sssd20-08, sssd22-08, sssd25-04, sssd25-08, st_e04, st_e19, super3t, supplychainp1_053050, t1000, telecomsp_metro, telecomsp_njlata, telecomsp_nor_sun, telecomsp_pacbell, topopt-cantilever_60x40_50, topopt-mbb_60x40_50, torsion100, torsion25, torsion50, torsion75, trainf, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, unitcommit_200_0_5_mod_7, unitcommit_200_100_1_mod_8, unitcommit_200_100_2_mod_7, unitcommit_200_100_2_mod_8, unitcommit_50_20_2_mod_8, uselinear, water3, watercontamination0202, watercontamination0303, waterful2, waters, watersbp, watersym1, watersym2

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 14 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| camcns | solved | solved | 134.04 | 133.23 | 0.0 | 0.0 |
| chain100 | limit | limit | 600.57 | 600.67 | 5.069784610742346 | 5.069784610738761 |
| chain200 | limit | limit | 600.83 | 601.58 | 5.068917341835239 | 5.068917341857694 |
| chain400 | limit | limit | 604.04 | 602.93 | 5.068621695044866 | 5.068621695044866 |
| chain50 | limit | limit | 600.47 | 600.43 | 5.072261493983204 | 5.072261493983515 |
| ex6_2_11 | limit | limit | 600.53 | 600.52 | -2.6724077602097163e-06 | -2.6724077602097163e-06 |
| ex6_2_6 | limit | limit | 600.47 | 600.46 | -2.598576740231451e-06 | -2.598576740231451e-06 |
| ex8_5_4 | limit | solved | 57.79 | 62.95 | -0.0004251471008509533 | -0.00042514710085161944 |
| kriging_peaks-full010 | limit | limit | 600.43 | 600.44 | 0.29112078217353565 | 0.29112078217353565 |
| kriging_peaks-full020 | limit | limit | 600.48 | 600.5 | 0.37242853656128666 | 0.37242853656128677 |
| kriging_peaks-red010 | limit | limit | 600.71 | 600.43 | 0.2911207821501414 | 0.2911207821735342 |
| kriging_peaks-red020 | limit | limit | 600.63 | 601.3 | 0.37242853656136 | 0.3724285365612836 |
| kriging_peaks-red200 | limit | solved | 603.67 | 114.62 | -3.8901988037156134 | -3.8901988035880826 |
| procurement1mot | limit | limit | 602.01 | 600.96 | 254.60564452746033 | 254.60564452745993 |

</details>
