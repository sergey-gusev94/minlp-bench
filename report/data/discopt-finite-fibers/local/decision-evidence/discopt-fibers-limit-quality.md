# Discopt finite fibers: paired-limit quality supplement

No completion loss does not mean no solution-quality loss. The saved run has two disappearing incumbents, two finite worse incumbents and 45 worse finite bounds across the full paired-limit set. Within the declared 177 cases, the only incumbent worsening is the disappearance on autocorr_bern30-30; no bound worsens.

This supplement reads only the completed independent audit JSON for run 40564946748. It does not rerun CSV aggregation, raw classification or a solver, and makes no activation, causal or recommendation claim.

| View | Paired limits / with reference | Incumbents better/worse/same/missing | Bounds better/worse/same/missing |
|---|---:|---:|---:|
| Full | 1004/962 | 6/4/547/447 | 55/45/637/267 |
| Declared 177 | 23/23 | 0/1/16/6 | 3/0/15/5 |

Missing in the comparison counts means absent in both arms. Availability changes below are separate and explain why total incumbent counts can increase despite losses.

| View / value | Present base/candidate | Newly present | Newly absent | Present both | Absent both | Finite better/worse |
|---|---:|---:|---:|---:|---:|---:|
| Full / incumbent | 554/555 | 3 | 2 | 552 | 447 | 3/2 |
| Full / bound | 733/737 | 4 | 0 | 733 | 267 | 51/45 |
| Declared 177 / incumbent | 17/16 | 0 | 1 | 16 | 6 | 0/0 |
| Declared 177 / bound | 17/18 | 1 | 0 | 17 | 5 | 2/0 |

## All four worse incumbents

| Instance / sense | Cohort | Type | Base | Candidate | Feasible reference | Reference gap base/candidate |
|---|---|---|---:|---:|---:|---:|
| autocorr_bern30-30 / min | yes | disappeared | -22703.99999999091 | absent | -22888.0 | 0.00803915/1.00000000 |
| chimera_k64maxcut-01 / max | no | finite numeric worse | 22.899999999999487 | 22.699999999999584 | 23.6 | 0.02966102/0.03813559 |
| portfol_shortfall050_68 / min | no | finite numeric worse | -1.0851142444224198 | -1.0840323897695805 | -1.097203743 | 0.01101846/0.01200447 |
| watertreatnd_flow / min | no | disappeared | 360420.09712604573 | absent | 348337.0417 | 0.03352492/1.00000000 |

Autocorr_bern30-30 reports feasible -22703.99999999091 at 63.82 seconds in the base, versus no incumbent at time_limit after 60.66 seconds in the candidate. Both report seven nodes and bound -818480. Watertreatnd_flow reports feasible 360420.09712604573 at 60.71 seconds versus no incumbent at time_limit after 63.66 seconds; both report three nodes and bound 293318.26046301617. These are lost limited-run incumbent reports, without an attributed cause. The other two losses retain finite incumbent values: maximization 22.90→22.70 and minimization -1.0851142444→-1.0840323898.

## All 45 worse bounds

Every worse bound is finite in both arms and outside the declared cohort. These are the original audit's material direction-aware changes, without a second selection threshold. Lower is weaker for a minimization lower bound; higher is weaker for a maximization upper bound. Relative gaps use the listed feasible reference and the protocol tolerance/sign conventions; a capped gap can remain unchanged despite a weaker bound.

| Instance / sense | Base bound | Candidate bound | Feasible reference | Reference gap base/candidate |
|---|---:|---:|---:|---:|
| blend480 / max | 11.30977777926666 | 11.31497150686607 | 9.2266 | 0.18419264/0.18456710 |
| blend721 / max | 14.004421116113747 | 14.017700003709969 | 13.5268 | 0.03410502/0.03502001 |
| camshape100 / min | -4.8215636607188905 | -4.832599880049089 | -4.284147122 | 0.11146105/0.11349021 |
| chain200 / min | -1763.2962435751867 | -1835.3648689555007 | 5.068917342 | 1.00000000/1.00000000 |
| chain50 / min | -108.45013956155763 | -108.86896729257785 | 5.072261494 | 1.00000000/1.00000000 |
| chimera_mgw-c8-439-onc8-002 / max | 618.0 | 619.0 | 397.0 | 0.35760518/0.35864297 |
| color_lab3_3x0 / min | 6.818999999331954 | 6.795999999992018 | 79.93 | 0.91468785/0.91497560 |
| color_lab3_4x0 / min | 3.262499980095377 | 3.2499999861452835 | 64.1 | 0.94910296/0.94929797 |
| csched2 / min | -2412143.872316975 | -2413216.357979339 | -166101.9964 | 0.93113927/0.93116987 |
| edgecross10-070 / min | 496.0 | 491.0 | 717.0 | 0.30822873/0.31520223 |
| ex5_3_3 / min | 2.2251653787189443 | 2.223716910603713 | 3.234018224 | 0.31195027/0.31239815 |
| ex6_2_7 / min | -54.52987070942938 | -54.58820454712345 | -0.1608476155 | 0.99705028/0.99705344 |
| ex8_4_7 / min | 24.472787235895034 | 24.468529447152456 | 29.04730672 | 0.15748515/0.15763173 |
| ex8_5_5 / min | -0.011051485980108078 | -0.011171655748895781 | -0.01075334273 | 0.02697766/0.03744414 |
| fo8_ar3_1 / min | 13.126152467785179 | 13.022553526532635 | 23.91005347 | 0.45101953/0.45535239 |
| fo9_ar3_1 / min | 15.042716725019366 | 13.828948092594239 | 24.81547619 | 0.39381712/0.44272888 |
| genpooling_meyer04 / min | 753732.3018311512 | 753387.7529049044 | 1086187.137 | 0.30607510/0.30639231 |
| hhfair / min | -107.8614587405375 | -109.52606742118066 | -87.15903761 | 0.19193530/0.20421650 |
| himmel16 / min | -1.4606512263100715 | -1.4784382445035325 | -0.8660254038 | 0.40709638/0.41422957 |
| inscribedsquare02 / max | 2.3150401004815198 | 2.423294922079136 | 0.9680145805 | 0.58185840/0.60053786 |
| kriging_peaks-full010 / min | -0.6046528491503915 | -0.7883266398479211 | 0.2911207822 | 1.00000000/1.00000000 |
| mpbp_33 / max | 12885.053600015444 | 12890.212000015154 | absent | no reference/no reference |
| no7_ar25_1 / min | 35.911738541326926 | 31.331425439493838 | 107.8153083 | 0.66691429/0.70939725 |
| o7_ar2_1 / min | 60.77450771035922 | 60.60892829564461 | 140.4119583 | 0.56717000/0.56834924 |
| o7_ar4_1 / min | 23.47028856840173 | 23.466361050681325 | 131.6531381 | 0.82172633/0.82175616 |
| o7_ar5_1 / min | 25.213917067582145 | 25.114552971988203 | 116.9458471 | 0.78439664/0.78524630 |
| pedigree_sp_top5_250 / min | -23464.99036569191 | -23646.995851554508 | -23176.19 | 0.01230771/0.01990975 |
| pointpack06 / max | 0.36568632903456627 | 0.36607142857150926 | 0.3611111113 | 0.01251132/0.01355013 |
| pointpack08 / max | 0.3579545454546407 | 0.36111111111117067 | 0.2679491924 | 0.25144353/0.25798685 |
| pointpack10 / max | 0.3906250000002066 | 0.3925925925930221 | 0.1774764542 | 0.54566028/0.54793733 |
| pricing050 / max | -1053.577729427863 | -1053.1399834077883 | -1813.829078 | 0.41914167/0.41938301 |
| qp3 / min | -0.17294701988859965 | -0.17315417558406415 | 0.0008093150504 | 1.00000000/1.00000000 |
| rbrock / min | -10.443085690206615 | -10.775083703570242 | 2.045321084e-23 | 1.00000000/1.00000000 |
| sssd12-05persp / min | 79646.30412929818 | 77873.43432898803 | 281408.6353 | 0.71697278/0.72327276 |
| sssd15-04persp / min | 66150.29557006754 | 66027.12513370074 | 205054.4585 | 0.67740133/0.67800200 |
| sssd18-06persp / min | 28319.707340742825 | 28269.885168635825 | 397992.2951 | 0.92884358/0.92896876 |
| sssd20-08 / min | 367186.5763166966 | 363145.7310009185 | 469619.8376 | 0.21811954/0.22672404 |
| tln12 / min | 85.70249999023719 | 85.65794642814687 | 90.5 | 0.05301105/0.05350335 |
| wastewater11m2 / min | 1389.5825872340058 | 1389.2030813275362 | 2127.115385 | 0.34672910/0.34690751 |
| wastewater12m1 / min | 1001.4239304274471 | 1001.3210220092836 | 1201.038462 | 0.16620161/0.16628730 |
| wastewater12m2 / min | 694.3262301536079 | 693.6875292361656 | 1201.038462 | 0.42189509/0.42242688 |
| wastewater13m1 / min | 1200.0485208884331 | 1199.2612953181138 | 1564.957983 | 0.23317525/0.23367828 |
| wastewater14m1 / min | 432.4505110073251 | 432.19733765830404 | 513.0008681 | 0.15701797/0.15751149 |
| waterund14 / min | 317.7626064973125 | 317.5416021721045 | 329.5698382 | 0.03582619/0.03649677 |
| waterund25 / min | 348.7500960920791 | 348.66164243794356 | 410.6353929 | 0.15070619/0.15092160 |

The JSON also retains every newly present/absent value, original source rows, normalized-minimization values and references. These losses coexist with better observations; they do not change the previously audited no-completion-loss result or independently determine a recommendation.

Input SHA-256: `f194ffd4ea03b1707183231819834487a93a0928d8ec85b1c1b4898716123c63`. Supplement script: `21db4204b7478187e6dac28072a00d54cbcfe584d4ff24b24fb2fa2d8e37b01d`.
