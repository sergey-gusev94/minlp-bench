# Completed HiGHS run: author-side numerical audit

This is author-side support for the feature investigation, not an independent whole-feature or independent decision-data review. It executes no solver and makes no source changes. The source is run `40526250898`, candidate `1e36857ba96807ac8d025385532cb2fb89ee3278`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The original `bench.py` classification, tolerance, gap and comparison functions were imported directly. All 3218 raw records reproduce their CSV classes; all reported limit counts and raw gap means reproduce the artifact summary.

## Full run and required investigations

- Solved: 604 to 606; one unverified in each arm; wrong/error zero in either arm. Candidate-only completions: ex1244 and tln6; lost completions: none.
- From rounded `instances.csv`, all-instance SGM = 23.2815226582 to 23.277282197 s, ratio 0.999817861517. Both-finished (605) = 4.26483527383 to 4.28056210784 s, ratio 1.00368755954.
- From full-precision raw times (matching `summary.json`), all-instance ratio 0.999819730599; both-finished ratio 1.0036941403. The report chapter should use the CSV values under the protocol; the small precision difference is rounding, not a new measurement.
- Neither gained finish is borderline: ex1244 finishes at 18.79 s and tln6 at 22.36 s, both below 55 s. Their base arms hit time limits at 60.41/60.42 s. Those unfinished base times are not a borderline finished result.
- The complete >2x slowdown costing >5 s list has exactly one instance: nous1, 20.30 to 47.75 s (2.35221675x, +27.45 s); nodes 11685 to 21862 (1.870946x). This audit does not explain the backend mechanism; the parent author is investigating it locally. No server LP-counter or activation claim can be derived from these artifacts.

## Both arms stopped at a limit

1002 instances, 960 with a finite reference feasible value. Incumbents present: 553 to 556. Candidate incumbents improve on 10, worsen on 6, agree within the harness tolerance on 542, and are missing in both on 444. Candidate bounds improve on 97, worsen on 40, agree within tolerance on 600, and are missing in both on 265.
Comparison uses original objective sense and `1e-6 + 1e-4*max(1,abs(base))`; missing values rank worse than finite values. The relative gaps are distances to the reference feasible value, not signed shortfalls. These paired counts do not prove that this feature activated on every changed row.

| Mean gap (raw precision) | Base | Candidate |
| --- | ---: | ---: |
| final_gap | 0.825029496256 | 0.818316501854 |
| primal_gap | 0.473780685656 | 0.470905240188 |
| dual_gap | 0.705928792121 | 0.694296862341 |

### Availability changes

- objective: newly available: faclay30h, hvb11, oil, pooling_sppa0pq, sepasequ_complex; newly missing: autocorr_bern30-30, rocket400.
- bound: newly available: sonet19v5, sonet20v6, sonet21v6, sonet22v4, watercontamination0202r, watercontamination0303r; newly missing: none.

Availability changes are not hard-kill artifacts: none of the 16 changed incumbent rows or 137 changed bound rows was killed in either arm. Seven changed incumbent rows and 21 changed bound rows have the same reported node count in both arms; this shows that changed limit values are not uniformly explained by processing more nodes. The artifacts do not identify the route or engine of each row and therefore do not support a stronger per-instance mechanism claim.

### Largest normalized movements

Among pairs with both values finite, the normalized improvement is the objective-sense adjusted change divided by max(1, abs(base), abs(candidate)). This is descriptive, not another decision rule.

**objective: largest improvements**

- watertreatnd_flow: 360420.097126 to 350575.712492 (min); normalized improvement 0.0273136; distance to reference 0.0335249 to 0.0063857.
- pooling_epa2: -4468.81481437 to -4557.95090444 (min); normalized improvement 0.0195562; distance to reference 0.0215751 to 0.00205916.
- portfol_classical050_1: -0.0811103960246 to -0.0924017460462 (min); normalized improvement 0.0112914; distance to reference 0.144045 to 0.0248878.
- autocorr_bern35-18: -30760 to -31000 (min); normalized improvement 0.00774194; distance to reference 0.0130903 to 0.00539014.
- knp5-43: 0.935155059577 to 0.936050252712 (max); normalized improvement 0.000895193; distance to reference 0.0130522 to 0.0121074.

**objective: largest adverse changes**

- cesam2cent: -163.656853737 to -62.4568514331 (min); normalized improvement -0.618367; distance to reference 1 to 1.
- kissing2: 155.58775912 to 157.220249934 (min); normalized improvement -0.0103835; distance to reference 0.357276 to 0.36395.
- chimera_k64maxcut-01: 22.9 to 22.7 (max); normalized improvement -0.00873362; distance to reference 0.029661 to 0.0381356.
- arki0015: -269.171757146 to -267.693553117 (min); normalized improvement -0.00549168; distance to reference 0.0114874 to 0.016916.

**bound: largest improvements**

- genpooling_meyer15: -3.41399361276e-321 to 658261.28845 (min); normalized improvement 1; distance to reference 1 to 0.302493.
- hvb11: 0 to 38704.740623 (min); normalized improvement 1; distance to reference 1 to 0.175829.
- qapw: -1e-12 to 22115.3657819 (min); normalized improvement 1; distance to reference 1 to 0.943033.
- graphpart_clique-70: 0.999999999992 to 907.99999459 (min); normalized improvement 0.998899; distance to reference 0.999842 to 0.856963.
- crudeoil_lee3_10: 4164.61764706 to 100 (max); normalized improvement 0.975988; distance to reference 0.979482 to 0.145511.

**bound: largest adverse changes**

- waterno2_06: 9.15813314269 to 2.31202722078 (min); normalized improvement -0.747544; distance to reference 0.967626 to 0.991827.
- waterno2_04: 19.0138102529 to 11.5695612397 (min); normalized improvement -0.391518; distance to reference 0.869267 to 0.920451.
- waterno2_03: 41.725343501 to 28.5502891079 (min); normalized improvement -0.315757; distance to reference 0.637185 to 0.751746.
- kriging_peaks-full010: -0.60465284915 to -0.788326639848 (min); normalized improvement -0.183674; distance to reference 1 to 1.
- netmod_kar1: -0.639354727345 to -0.750000000209 (min); normalized improvement -0.110645; distance to reference 0.343417 to 0.440281.

### Reference validity and interpretation

All changed incumbent/bound pairs retain their reference direction: no reported candidate or base bound cuts off a known feasible reference beyond the harness tolerance, and no incumbent exceeds the proven reference bound in the favorable direction beyond tolerance. This follows from reclassifying every raw record and explicit direction checks on every changed limit pair. A reference feasible value need not be the optimum, so being better than it can increase the absolute reference distance without being wrong. These checks compare objective values; they do not independently validate each returned MINLP point.
The artifact contains generic solver records, with no node-LP engine/counter output. Therefore changes to limit results can be observed exactly, but the active engine, LP fallback cause, specific branching decisions, and counterfactual contribution are unknown for the server run. Local traces may clarify a mechanism on separately labeled local runs; they cannot retroactively establish activation on these server rows.

## Every changed limit incumbent

| Instance | Sense | Direction | Base incumbent | Candidate incumbent | Base nodes | Candidate nodes | Reference feasible | Reference bound |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arki0015 | min | worse | -269.171757146 | -267.693553117 | 15 | 31 | -272.2997782 | -279.5334172 |
| autocorr_bern30-30 | min | worse | -22704 | missing | 7 | 3 | -22888 | -37192 |
| autocorr_bern35-18 | min | better | -30760 | -31000 | 15 | 3 | -31168 | -36464 |
| cesam2cent | min | worse | -163.656853737 | -62.4568514331 | 125 | 157 | 0.5079604248 | missing |
| chimera_k64maxcut-01 | max | worse | 22.9 | 22.7 | 267 | 258 | 23.6 | 23.6 |
| faclay30h | min | better | missing | 46381 | 7 | 7 | 44965 | 36260.87766 |
| hvb11 | min | better | missing | 46961.9999522 | 1 | 316 | 46962 | 46961.99995 |
| kissing2 | min | worse | 155.58775912 | 157.220249934 | 0 | 0 | 100 | 100 |
| knp5-43 | max | better | 0.935155059577 | 0.936050252712 | 15 | 15 | 0.9475223259 | 4.000000002 |
| oil | min | better | missing | -0.851376206698 | 3 | 15 | -0.9325081663 | -0.9325081663 |
| pooling_epa2 | min | better | -4468.81481437 | -4557.95090444 | 3 | 3 | -4567.355812 | -4567.408211 |
| pooling_sppa0pq | min | better | missing | -34512.0021078 | 747 | 812 | -35812.33357 | -36102.09785 |
| portfol_classical050_1 | min | better | -0.0811103960246 | -0.0924017460462 | 159 | 171 | -0.09476011791 | -0.09476011805 |
| rocket400 | min | worse | -1.01283149211 | missing | 3 | 3 | -1.012836339 | -9.301265255 |
| sepasequ_complex | min | better | missing | 490.145431501 | 3 | 3 | 368.7616155 | 343.2876264 |
| watertreatnd_flow | min | better | 360420.097126 | 350575.712492 | 3 | 3 | 348337.0417 | 348337.04 |

## Every changed limit bound

| Instance | Sense | Direction | Base bound | Candidate bound | Base nodes | Candidate nodes | Reference feasible |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| autocorr_bern25-06 | min | worse | -2216 | -2312 | 8296 | 7897 | -960 |
| autocorr_bern30-08 | min | worse | -16844 | -17036 | 1808 | 1802 | -2952 |
| autocorr_bern35-04 | min | better | -536 | -516 | 13972 | 14654 | -384 |
| batch_nc | min | better | 237833.967742 | 240111.856186 | 459 | 455 | 285506.5082 |
| blend146 | max | better | 47.2963153947 | 46.9465143163 | 1134 | 3570 | 45.29656579 |
| blend480 | max | better | 11.3097777793 | 10.2195000152 | 66 | 2479 | 9.2266 |
| blend531 | max | better | 21.3195246621 | 20.456395965 | 412 | 1960 | 20.039 |
| blend718 | max | better | 19.3757844929 | 18.9285800218 | 1061 | 1942 | 7.3936 |
| blend721 | max | better | 14.0044211161 | 13.5566000446 | 1097 | 4321 | 13.5268 |
| blend852 | max | better | 55.1363333379 | 54.3872000193 | 309 | 1878 | 53.96269993 |
| cecil_13 | min | worse | -127759.128839 | -127802.615319 | 15 | 15 | -115656.4997 |
| chain100 | min | better | -414.099508778 | -411.522005917 | 127 | 127 | 5.069784611 |
| chain200 | min | worse | -1763.29624358 | -1898.45800646 | 63 | 63 | 5.068917342 |
| chem | min | better | -53.3973489684 | -53.3335608906 | 1577 | 1605 | -47.70651483 |
| chimera_mgw-c8-439-onc8-002 | max | worse | 618 | 619 | 868 | 864 | 397 |
| color_lab3_3x0 | min | better | 6.81899999933 | 9.63949999774 | 336 | 1800 | 79.93 |
| color_lab3_4x0 | min | better | 3.2624999801 | 5.68749999251 | 147 | 1153 | 64.1 |
| crossdock_15x7 | min | better | 13019.9190718 | 13353.5851746 | 13 | 150 | 14409 |
| crossdock_15x8 | min | better | 13504 | 13708.8502175 | 4 | 68 | 15595 |
| crudeoil_lee2_05 | max | better | 103.000000804 | 102.543127269 | 4 | 75 | 96.169875 |
| crudeoil_lee2_06 | max | better | 103.000004734 | 102.793245644 | 4 | 56 | 101.1745663 |
| crudeoil_lee2_09 | max | better | 2416 | 103.000225575 | 1 | 12 | 101.1745663 |
| crudeoil_lee2_10 | max | better | 2712 | 103.000022624 | 1 | 14 | 101.1745663 |
| crudeoil_lee3_07 | max | better | 100 | 99.0000000085 | 3 | 21 | 85.44891308 |
| crudeoil_lee3_10 | max | better | 4164.61764706 | 100 | 1 | 17 | 85.44891308 |
| crudeoil_lee4_07 | max | better | 3228.415 | 132.585 | 1 | 26 | 132.5476009 |
| crudeoil_lee4_08 | max | better | 3750.56 | 132.585 | 1 | 7 | 132.5476009 |
| crudeoil_li02 | max | better | 102915966.984 | 102866191.297 | 372 | 705 | 101567417.2 |
| crudeoil_pooling_ct2 | max | better | 10899.1108177 | 10296.534005 | 6 | 509 | 10246.21996 |
| crudeoil_pooling_ct4 | max | better | 13904.4963637 | 13258.3300036 | 4 | 232 | 13258.25973 |
| edgecross10-070 | min | worse | 496 | 491 | 1453 | 1406 | 717 |
| eniplac | min | better | -144707.756813 | -138107.504264 | 3230 | 22957 | -132117.083 |
| ex5_2_5 | min | worse | -7454.43175114 | -7693.4716924 | 66090 | 56892 | -3500 |
| ex5_3_3 | min | worse | 2.22516537872 | 2.22109210895 | 22125 | 16590 | 3.234018224 |
| ex6_2_11 | min | worse | -0.153336993315 | -0.153555996947 | 2073 | 2049 | -2.672407762e-06 |
| ex6_2_12 | min | better | 0.25668676777 | 0.257102474725 | 1437 | 1467 | 0.2891947485 |
| ex6_2_9 | min | better | -0.71725030864 | -0.676360109666 | 1443 | 1471 | -0.03406618412 |
| ex8_4_3 | min | worse | -0.0706851925266 | -0.074838266807 | 4822 | 4022 | 0.004649715665 |
| ex8_4_7 | min | worse | 24.4727872359 | 24.4647745487 | 191 | 191 | 29.04730672 |
| faclay30h | min | better | -177460 | -177358 | 7 | 7 | 44965 |
| faclay33 | min | better | -236343 | -236223 | 7 | 7 | 60704 |
| flay04h | min | better | 40.0000514586 | 40.0477239898 | 18543 | 18589 | 54.40588204 |
| fo8_ar3_1 | min | worse | 13.1261524678 | 13.0225535265 | 19682 | 19634 | 23.91005347 |
| gabriel01 | max | better | 47.41300001 | 46.7566106136 | 392 | 1638 | 45.24444817 |
| gabriel02 | max | better | 47.2552708682 | 47.1794019356 | 102 | 166 | 39.6096563 |
| gabriel04 | max | better | 11.2415857144 | 10.8938730863 | 119 | 465 | 9.2266 |
| gabriel05 | max | better | 51.9014285724 | 51.8500000237 | 52 | 883 | missing |
| gabriel07 | max | better | 2130.76891667 | 230.18 | 1 | 10 | missing |
| gasprod_sarawak16 | min | better | -32587.2551542 | -32404.9140502 | 33 | 317 | -32271.21801 |
| genpooling_meyer04 | min | better | 753732.301831 | 775167.617972 | 4847 | 15104 | 1086187.137 |
| genpooling_meyer10 | min | better | 671026.939605 | 673802.117601 | 161 | 394 | 1086187.137 |
| genpooling_meyer15 | min | better | -3.41399361276e-321 | 658261.28845 | 17 | 140 | 943734.0436 |
| gilbert | min | worse | 252.862454281 | 252.721663799 | 9405 | 7655 | 482.0272995 |
| graphpart_clique-40 | min | better | 265.5 | 469.999999552 | 203 | 1242 | 1183 |
| graphpart_clique-50 | min | better | 66.9999999899 | 635.499998416 | 77 | 1026 | 2312 |
| graphpart_clique-60 | min | better | 24.9999999999 | 827.999997548 | 49 | 634 | 3990 |
| graphpart_clique-70 | min | better | 0.999999999992 | 907.99999459 | 23 | 435 | 6348 |
| heatexch_spec1 | min | worse | 118916.490663 | 118594.783224 | 215 | 215 | 154997.3349 |
| hhfair | min | better | -107.861458741 | -107.844916995 | 243 | 269 | -87.15903761 |
| himmel16 | min | worse | -1.46065122631 | -1.46172422022 | 245 | 245 | -0.8660254038 |
| hvb11 | min | better | 0 | 38704.740623 | 1 | 316 | 46962 |
| hydroenergy1 | max | better | 211457.601708 | 210662.091971 | 4816 | 17452 | 209721.0066 |
| hydroenergy2 | max | better | 378582.606102 | 377976.557373 | 1137 | 2299 | 371811.847 |
| hydroenergy3 | max | better | 763990.599436 | 763625.508549 | 979 | 1444 | 744963.7246 |
| kport40 | min | better | 31.9150372723 | 31.9189409031 | 383 | 383 | 37.17581241 |
| kriging_peaks-full010 | min | worse | -0.60465284915 | -0.788326639848 | 735 | 767 | 0.2911207822 |
| kriging_peaks-red010 | min | better | -0.733818715159 | -0.704272481849 | 267 | 267 | 0.2911207822 |
| mpbp_33 | max | better | 12885.0536 | 12792.4855247 | 108 | 126 | missing |
| mpbp_34 | max | better | 16860.7409589 | 16697.9395002 | 14 | 114 | missing |
| mpbp_35 | max | better | 14536.3880094 | 14428.3081707 | 14 | 319 | missing |
| netmod_kar1 | min | worse | -0.639354727345 | -0.750000000209 | 1535 | 1567 | -0.4197896121 |
| no7_ar25_1 | min | worse | 35.9117385413 | 34.014950354 | 25801 | 24742 | 107.8153083 |
| no7_ar2_1 | min | better | 27.0316107421 | 27.6152224544 | 24834 | 24866 | 107.8153083 |
| nuclear14a | min | better | -23.9976000034 | -15.542448368 | 3 | 3 | -1.129633526 |
| o7_ar2_1 | min | worse | 60.7745077104 | 60.6089282956 | 22069 | 23425 | 140.4119583 |
| o7_ar4_1 | min | better | 23.4702885684 | 24.0814911659 | 19882 | 19747 | 131.6531381 |
| o8_ar4_1 | min | better | 44.7815830304 | 45.6499185406 | 12957 | 11999 | 243.0707486 |
| o9_ar4_1 | min | better | 39.0001194219 | 45.2199132361 | 9087 | 9091 | 236.1384562 |
| oil | min | better | -3.08786388947 | -2.58934096588 | 3 | 15 | -0.9325081663 |
| parallel | min | better | -98924.6478217 | -57425.5525615 | 119 | 119 | 924.2955507 |
| pedigree_sp_top5_250 | min | worse | -23464.9903657 | -23648.2130859 | 20 | 19 | -23176.19 |
| pointpack08 | max | worse | 0.357954545455 | 0.359674329502 | 6009 | 5921 | 0.2679491924 |
| pooling_digabel16 | min | better | -2414.25613347 | -2413.93562698 | 8499 | 13004 | -2410.687687 |
| pooling_digabel18 | min | better | -715.839310677 | -712.863977631 | 2226 | 3431 | -689.1605698 |
| pooling_digabel19 | min | better | -4562.74942364 | -4545.45817478 | 38 | 7210 | -4539.912185 |
| pooling_sppa0pq | min | better | -36928.29548 | -36887.8740027 | 747 | 812 | -35812.33357 |
| pooling_sppa0stp | min | better | -37093.505683 | -36988.6821213 | 228 | 862 | -35812.33357 |
| pooling_sppa0tp | min | better | -36800.781106 | -36655.6148298 | 609 | 1412 | -35812.33357 |
| pricing050 | max | better | -1053.57772943 | -1054.63485261 | 479 | 479 | -1813.829078 |
| qapw | min | better | -1e-12 | 22115.3657819 | 16 | 432 | 388214 |
| qp3 | min | worse | -0.172947019889 | -0.176345182746 | 25001 | 22470 | 0.0008093150504 |
| rbrock | min | worse | -10.4430856902 | -10.5927040742 | 19017 | 18845 | 2.045321084e-23 |
| rsyn0830m02m | max | better | 4568.65616536 | 4527.1916169 | 3106 | 3106 | 730.5072012 |
| rsyn0830m04m | max | better | 12143.3342116 | 11775.4797235 | 1436 | 1361 | 2529.073411 |
| sfacloc1_2_95 | min | better | 1.00274624544 | 1.05157328174 | 863 | 927 | 18.8500827 |
| sfacloc1_3_90 | min | better | 0.00741910947256 | 0.00753121306811 | 383 | 383 | 11.62198856 |
| sfacloc2_3_95 | min | worse | 0.318469694225 | 0.280698911831 | 351 | 351 | 16.15112012 |
| sonet17v4 | min | better | 1054254.10185 | 1081179.77465 | 16 | 74 | 1182604.5 |
| sonet18v6 | min | better | 2445725.30883 | 2593977.49216 | 12 | 34 | 3389110 |
| sonet19v5 | min | better | missing | 1856826.77551 | 3 | 22 | 2528144 |
| sonet20v6 | min | better | missing | 1415369.27109 | 2 | 14 | 3311060 |
| sonet21v6 | min | better | missing | 6943192.61447 | 2 | 20 | 7600750 |
| sonet22v4 | min | better | missing | 2144216.66888 | 2 | 13 | 2373966 |
| squfl010-025persp | min | better | 20 | 125.114805165 | 573 | 215 | 214.1109525 |
| sssd12-05persp | min | worse | 79646.3041293 | 77873.434329 | 1627 | 1595 | 281408.6353 |
| sssd15-08 | min | worse | 427574.140719 | 425811.561106 | 8374 | 8342 | 562617.8818 |
| sssd15-08persp | min | worse | 22654.0845739 | 22643.4400884 | 1247 | 1247 | 562617.8818 |
| sssd18-06persp | min | worse | 28319.7073407 | 28269.8851686 | 1119 | 1119 | 397992.2951 |
| sssd20-04persp | min | worse | 34406.9839538 | 34398.2621934 | 2329 | 2297 | 347691.4105 |
| sssd20-08 | min | worse | 367186.576317 | 364784.808225 | 19495 | 19455 | 469619.8376 |
| sssd22-08persp | min | worse | 6466.77424987 | 6444.67177255 | 1215 | 1151 | 508713.731 |
| sssd25-08 | min | better | 235355.804196 | 238745.275954 | 16260 | 16292 | 472093.078 |
| st_e32 | min | better | -4.90186552625 | -4.89426518335 | 25 | 25 | -1.430407283 |
| supplychainp1_022020 | min | better | 1321782.03876 | 1373370.83723 | 335 | 1421 | 1776977.122 |
| supplychainr1_022020 | min | better | 1389962.4963 | 1602641.5737 | 239 | 2328 | 1776970.202 |
| supplychainr1_053050 | min | better | 2585325.52878 | 2708703.34148 | 65 | 392 | 3728021.355 |
| tls4 | min | worse | 1.92884586606 | 1.92167871083 | 2995 | 2949 | 8.3 |
| tls5 | min | better | 1.42927042324 | 1.43742007696 | 11754 | 13092 | 10.3 |
| unitcommit2 | min | better | 492934.299269 | 499280.818253 | 16 | 451 | 578176.639 |
| wastewater05m2 | min | better | 134.831443649 | 159.871303602 | 11418 | 15158 | 229.7008394 |
| wastewater11m1 | min | worse | 1799.86578202 | 1768.50952129 | 37857 | 33007 | 2127.115385 |
| wastewater11m2 | min | worse | 1389.58258723 | 1383.32444212 | 3185 | 6496 | 2127.115385 |
| wastewater12m1 | min | worse | 1001.42393043 | 955.003529976 | 17062 | 19393 | 1201.038462 |
| wastewater12m2 | min | better | 694.326230154 | 696.428538855 | 3032 | 4431 | 1201.038462 |
| wastewater13m1 | min | worse | 1200.04852089 | 1164.49299765 | 8446 | 11006 | 1564.957983 |
| wastewater14m1 | min | better | 432.450511007 | 433.240133035 | 24851 | 25955 | 513.0008681 |
| wastewater14m2 | min | better | 397.950459957 | 405.856826177 | 2559 | 6312 | 513.0008681 |
| wastewater15m2 | min | better | 1768.78537013 | 1906.99562259 | 7314 | 13097 | 2446.428571 |
| watercontamination0202r | min | better | missing | -36286.4867125 | 1 | 3 | 97.90445517 |
| watercontamination0303r | min | better | missing | -165700.018351 | 1 | 2 | 424.5441417 |
| waterno2_03 | min | worse | 41.725343501 | 28.5502891079 | 338 | 140 | 115.0045167 |
| waterno2_04 | min | worse | 19.0138102529 | 11.5695612397 | 208 | 143 | 145.4397918 |
| waterno2_06 | min | worse | 9.15813314269 | 2.31202722078 | 177 | 129 | 282.8880374 |
| waterund14 | min | better | 317.762606497 | 317.847962456 | 287 | 287 | 329.5698382 |
| waterund18 | min | better | 216.947828726 | 218.590666464 | 83 | 115 | 238.7333333 |
| waterund25 | min | worse | 348.750096092 | 348.604921363 | 269 | 271 | 410.6353929 |
| waterund36 | min | better | 544.635753412 | 545.104530632 | 63 | 63 | 662.8070384 |

Reproduction: `python3 /home/sgusev/work/minlp-campaign/discopt-highs/limit-analysis.py`. Full precision values and artifact SHA-256 hashes are in `limit-analysis.json`.
