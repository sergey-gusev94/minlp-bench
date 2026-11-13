The gate performs bounded support matching before exact tolerance bands and domain propagation. Both solvers retain the same nine affected models and 2,844 rows (711 pump rows and 2,133 station tangents). These local preparation timings do not decide the feature.

Each row of [gate-cost.csv](gate-cost.csv) corresponds to a solver and a name in `sets/full.txt`. The before/after comparison uses the same local machine and single-threaded frozen solver dependencies. SCIP links the same measured core and probe object in both arms; only the helper changes, compiled with the production `-O3 -ffp-contract=off` flags. Discopt uses the measured native extension in both arms and changes only the helper source. At most four processes share a slot, each with a 5 GB address-space limit and a 90-second process limit. The enclosing scope has a 16 GB memory limit. Parsing and snapshot construction precede the timed gate.

Five SCIP models have native NL reader errors in both arms: ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh, ann_peaks_tanh and fuzzy. Discopt snapshot construction for acopf_caseactivsg70k_qcqp reaches the process limit before the gate; it has no local timing. These cases are listed with their status and excluded from paired totals. No unmeasured case is assigned a zero cost.

| Solver | Group | Paired models | Before total (s) | After total (s) | Before max (ms) | After max (ms) |
|---|---|---:|---:|---:|---:|---:|
| scip | outside A | 1595 | 108.263673 | 0.751941 | 1144.729 | 40.962 |
| scip | A | 9 | 2.990372 | 2.916032 | 864.539 | 834.567 |
| scip | full paired | 1604 | 111.254045 | 3.667973 | 1144.729 | 834.567 |
| discopt | outside A | 1599 | 141.408757 | 6.371818 | 3361.509 | 208.443 |
| discopt | A | 9 | 22.365656 | 21.180944 | 7295.928 | 6360.720 |
| discopt | full paired | 1608 | 163.774413 | 27.552762 | 7295.928 | 6360.720 |

The following two tables rank the 20 largest server gate times outside A. Server seconds are from the collected decision runs. The spending phase is the largest exclusive phase in a separate local replay of the measured helper. Phase instrumentation uses a private instrumented helper; its shares identify the work, not the exact server phase durations. Capture includes graph and exact-coefficient construction; bands means original-checker tolerance/error bands; domains means whole-model bound propagation.

SCIP outside A, ranked by server cost.

| Instance | Server before (s) | Local before (ms) | Local after (ms) | Largest local phase | Share |
|---|---:|---:|---:|---|---:|
| celar6-sub0 | 6.558801 | 118.276 | 0.010 | domains | 89.2% |
| pb302055 | 4.284008 | 135.036 | 0.008 | domains | 78.1% |
| pedigree_sp_top5_200 | 3.704025 | 54.288 | 0.026 | bands | 59.2% |
| pb302095 | 2.568796 | 120.891 | 0.012 | domains | 82.4% |
| pedigree_ex1058 | 2.472178 | 53.389 | 0.012 | bands | 61.0% |
| pedigree_sim400 | 2.384121 | 5.380 | 0.007 | bands | 52.0% |
| gasprod_sarawak81 | 1.737847 | 1107.227 | 4.125 | bands | 56.2% |
| pb302075 | 1.272851 | 124.991 | 0.015 | domains | 76.7% |
| waste | 1.169919 | 72.167 | 3.268 | capture | 61.6% |
| pooling_sppc3stp | 1.061982 | 1144.729 | 0.237 | bands | 53.9% |
| faclay35 | 1.018936 | 1070.244 | 0.010 | bands | 68.9% |
| qap | 1.000158 | 33.957 | 0.004 | domains | 74.9% |
| crudeoil_li21 | 0.995440 | 978.683 | 4.015 | domains | 61.6% |
| faclay33 | 0.953796 | 968.133 | 0.006 | bands | 60.1% |
| qapw | 0.949045 | 37.168 | 0.005 | domains | 71.9% |
| pooling_sppb5stp | 0.932322 | 922.745 | 0.272 | bands | 56.5% |
| pooling_sppc3pq | 0.884149 | 833.040 | 0.208 | bands | 65.4% |
| pb351575 | 0.881921 | 88.770 | 0.009 | domains | 77.3% |
| pooling_sppc3tp | 0.837889 | 870.511 | 0.274 | bands | 68.1% |
| pb351595 | 0.814581 | 99.285 | 0.008 | domains | 77.2% |
DISCOPT outside A, ranked by server cost.

| Instance | Server before (s) | Local before (ms) | Local after (ms) | Largest local phase | Share |
|---|---:|---:|---:|---|---:|
| kriging_peaks-full500 | 3.645685 | 3361.509 | 0.163 | domains | 96.2% |
| telecomsp_nor_sun | 3.013572 | 634.377 | 5.224 | capture | 100.0% |
| gasprod_sarawak16 | 2.940602 | 2659.411 | 0.225 | bands | 69.2% |
| ann_cumene_exp | 2.786253 | 2384.381 | 57.933 | domains | 58.0% |
| ann_cumene_tanh | 2.776350 | 2241.110 | 42.384 | domains | 55.1% |
| pooling_sppa0stp | 2.581270 | 2573.891 | 0.124 | bands | 39.2% |
| pooling_sppa0pq | 2.539640 | 2458.430 | 0.147 | bands | 38.3% |
| pooling_sppa0tp | 2.534010 | 2520.971 | 0.082 | bands | 35.3% |
| wastewater13m2 | 2.313858 | 1961.897 | 0.154 | domains | 48.4% |
| acopf_case6468rte_qcqp | 2.256434 | 2128.922 | 125.903 | capture | 100.0% |
| chp_partload | 2.199611 | 1890.157 | 102.684 | bands | 51.2% |
| product2 | 1.990515 | 1781.948 | 103.033 | bands | 63.6% |
| cont6-qq | 1.959027 | 1685.790 | 11.960 | capture | 100.0% |
| acopf_case6515rte_qcqp | 1.863245 | 2154.037 | 105.963 | capture | 100.0% |
| kriging_peaks-full200 | 1.669133 | 1439.157 | 0.114 | domains | 90.9% |
| parabol5_2_3 | 1.527760 | 2002.814 | 5.173 | capture | 100.0% |
| parabol5_2_2 | 1.422715 | 1884.046 | 9.203 | capture | 100.0% |
| product | 1.363674 | 1161.117 | 62.042 | bands | 71.8% |
| saa_2 | 1.346208 | 1277.171 | 0.690 | capture | 100.0% |
| pooling_foulds4stp | 1.112504 | 1020.437 | 0.157 | bands | 49.1% |

Gate-time deductions alone do not explain the six materially worse SCIP cases. The rate estimate below converts the lost LP iterations into seconds at the baseline average LP-iteration rate. It is a scale comparison, not a causal model: root LPs, nonlinear checks and bound jumps are uneven, and a time limit can interrupt a long operation. syn30m03hfsg is the additional lost completion, not one of the six materially worse cases.

| Instance | Server gate (s) | Share of base time | Lost LP iterations | Equivalent LP seconds |
|---|---:|---:|---:|---:|
| arki0011 | 0.151897 | 0.2519% | 0.565% | 0.3408 |
| cesam2log | 0.011669 | 0.0194% | 0.746% | 0.4489 |
| eg_int_s | 0.000746 | 0.0012% | 7.911% | 4.7706 |
| gams05 | 0.327376 | 0.5438% | 57.006% | 34.3175 |
| sfacloc2_3_80 | 0.237835 | 0.3961% | 4.639% | 2.7851 |
| syn20m04hfsg | 0.054146 | 0.0901% | 8.252% | 4.9587 |
| syn30m03hfsg | 0.051523 | 0.0883% | 0.125% | 0.0729 |

Local 60-second controls use the frozen baseline, the measured helper on and the revised helper on. No derived rows are added on these seven models. The original server loss pattern is not reproduced uniformly; these controls do not isolate gate time from build/cache/load effects.

| Instance | LP iterations: baseline | Measured on | Revised on | Bounds: baseline / measured / revised |
|---|---:|---:|---:|---|
| arki0011 | 64569 | 64214 | 64583 | -564279.655 / -564279.655 / -564279.655 |
| cesam2log | 541544 | 554578 | 543914 | -417.082482 / -416.980117 / -417.082482 |
| eg_int_s | 604674 | 607977 | 606263 | -3.3677675 / -3.3677675 / -3.3677675 |
| gams05 | 46947 | 45658 | 47669 | 540 / 540 / 540 |
| sfacloc2_3_80 | 317201 | 317201 | 317201 | 11.0585181 / 11.0585181 / 11.0585181 |
| syn20m04hfsg | 365275 | 336995 | 335956 | 3708.54069 / 3725.56589 / 3726.42682 |
| syn30m03hfsg | 490309 | 452148 | 455174 | 685.667695 / 690.218948 / 689.8947 |

The identity discrepancy on autocorr_bern25-06 is not a 60-second cutoff: both server arms finished optimally. The measured binary locally also produces the server alternate counts with the switch **off** (16,811 nodes and 467,916 LP iterations versus 16,929 and 467,718), and a malloc-poison control produces another off result. Eight ordinary baseline repetitions match the canonical counts. Original CIP snapshots before and after the measured gate are byte-identical. No original row mutation has been found; allocator sensitivity is evidence, not an identified underlying SCIP code path.

The revised helper rejects this model through the allocation-free operating-domain prefix: the model has 25 binary columns and one continuous objective auxiliary, so it cannot supply two continuous operating columns. The regression checks original row/expression identities and counts. Four normal final-head on/off pairs and one malloc-poison pair all match 16,929 nodes and 467,718 LP iterations, finish optimally at -960 and pass the original model check at checkfeastolfac=1. The identity controls and their limitations are recorded in the investigation memo. A clean local identity sample does not establish that the old discrepancy has been fully explained.

Validation: 52 discopt tests and 13 SCIP Criterion tests pass. All 11 previously unsafe discopt allowance mutants and all seven SCIP allowance mutants are detected. The lifted-only cubic regressions establish that a cubic need not be present in a raw row to pass the support screen. A rejected discopt attempt also skips captured-column scans in every subsequent LP build. This empty-row fast return does not change preparation, so it does not change this gate-cost comparison. No solve entry frame, general solver option or plugin list changes.
