**Every adverse paired-limit row**

There are 1000 paired-limit rows. The harness tolerance marks 66 incumbent and 235 bound deteriorations, on 278 distinct rows. This appendix also retains 41 further rows with an increased reported gap distance (>1e-12); those are diagnostics, not extra tolerance-significant value losses. Incumbent and bound comparisons use objective sense and missing-value ordering. Higher distance to the reference can occur for an incumbent better than the reference. Exact raw records, finite-reference normalization and both-arm gap values are in paired-limit-all.json; every adverse raw record is in paired-limit-quality-union.json.

All costs below are uncapped raw wall seconds. Causes cannot be assigned to path cuts from these fields. The BASE is cached and server callbacks/rows/routes are absent.

| Instance | Incumbent change | Bound change | Objective B → C | Bound B → C | Wall B → C | Increased distance |
|---|---|---|---|---|---|---|
| 4stufen | missing | same | — → — | 19713.03606 → 19713.03606 | 62.00025783 → 60.46150632 | dual_gap |
| ann_compressor_exp | same | worse | 22331.90064 → 22331.90064 | 6076.621485 → 5654.602118 | 60.39368579 → 60.50416254 | final_gap, dual_gap |
| ann_fermentation_exp | same | same | -99.93663292 → -99.93663292 | -100.0365313 → -100.0366275 | 60.49058627 → 60.50734646 | final_gap, dual_gap |
| ann_peaks_tanh | same | worse | -6.563039251 → -6.563039251 | -87.63916784 → -99.9939343 | 60.39776662 → 60.81350041 | final_gap, dual_gap |
| arki0015 | worse | same | -269.1717571 → -267.6935531 | -465.2560785 → -465.270127 | 63.54857072 → 63.55827285 | final_gap, primal_gap, dual_gap |
| arki0017 | worse | worse | -121.8330761 → — | -8641.330509 → — | 62.14800719 → 64.31550278 | final_gap, primal_gap, dual_gap |
| arki0019 | same | worse | -17.54532779 → -17.54532779 | -43.66992928 → -43.68234748 | 63.45884079 → 63.71173973 | final_gap, dual_gap |
| autocorr_bern20-10 | same | worse | -2936 → -2936 | -8808 → -9528 | 60.54515725 → 60.61346701 | final_gap, dual_gap |
| autocorr_bern25-06 | same | worse | -960 → -960 | -2072 → -2152 | 60.44575573 → 60.60614832 | final_gap, dual_gap |
| autocorr_bern25-19 | worse | same | -14624 → -14616 | -508536 → -508536 | 71.16714429 → 60.46044903 | final_gap, primal_gap |
| autocorr_bern30-08 | same | worse | -2952 → -2952 | -16204 → -16584 | 60.54986471 → 60.6045939 | final_gap, dual_gap |
| autocorr_bern35-09 | same | worse | -5092 → -5092 | -41808 → -47636 | 60.64447963 → 60.75558137 | final_gap, dual_gap |
| autocorr_bern35-18 | worse | same | -31040 → -30760 | -1081728 → -1081728 | 76.51754722 → 85.59184608 | final_gap, primal_gap |
| autocorr_bern35-26 | missing | worse | — → — | -1999680 → — | 67.95388544 → 60.76440419 | dual_gap |
| autocorr_bern35-35fix | missing | worse | — → — | -1479592 → — | 65.00164495 → 61.0055243 | dual_gap |
| autocorr_bern40-05 | same | worse | -936 → -936 | -3352 → -3448 | 60.4474252 → 60.56133444 | final_gap, dual_gap |
| autocorr_bern55-06 | same | worse | -2400 → -2400 | -12752 → -13200 | 60.54489124 → 60.61553191 | final_gap, dual_gap |
| batch0812_nc | missing | worse | — → — | 2540939.661 → 2532675.31 | 60.69120989 → 60.55251999 | dual_gap |
| batch_nc | same | worse | 300301.818 → 300301.818 | 246286.1628 → 235615.8388 | 60.34348583 → 60.40525656 | final_gap, dual_gap |
| blend146 | missing | worse | — → — | 47.2347 → 47.46371905 | 60.39614165 → 60.40716523 | dual_gap |
| blend480 | missing | worse | — → — | 11.11773667 → 11.30977778 | 60.39359499 → 60.55717834 | dual_gap |
| blend531 | missing | worse | — → — | 21.26240002 → 21.31133044 | 60.39213382 → 60.46298144 | dual_gap |
| blend721 | worse | worse | -1.402800038 → -1.702806041 | 13.94453334 → 14.00540001 | 60.39248714 → 60.46105449 | dual_gap |
| blend852 | same | worse | 36.60459381 → 36.60459381 | 55.1085 → 55.11450001 | 60.43889609 → 60.45912768 | final_gap, dual_gap |
| btest14 | same | worse | -59.8173878 → -59.8173878 | -153.302454 → -153.3725549 | 60.49198547 → 60.60826303 | final_gap, dual_gap |
| camshape100 | same | worse | -4.284147093 → -4.284147093 | -4.821563669 → -4.837325124 | 60.44282275 → 60.50685148 | final_gap, dual_gap |
| camshape400 | same | same | -4.276500858 → -4.276500858 | -5.304850746 → -5.304850746 | 62.2961395 → 62.05838578 | final_gap, dual_gap |
| camshape800 | same | same | -4.277523152 → -4.277523152 | -5.422533875 → -5.422551385 | 65.20503364 → 67.27035178 | final_gap, dual_gap |
| cardqp_iqp | worse | worse | 3905.35567 → 4067.775908 | 458.54113 → 408.6996783 | 39.66729959 → 39.82447771 | final_gap, primal_gap, dual_gap |
| casctanks | same | worse | 9.207583239 → 9.207583239 | 2.909772218 → -90.17862337 | 60.74858592 → 60.75576889 | final_gap, dual_gap |
| cecil_13 | missing | worse | — → — | -127759.1288 → -127802.6153 | 60.50185071 → 61.6711738 | dual_gap |
| cesam2cent | same | same | -163.6568537 → -163.6568537 | -1618.869971 → -1618.870258 | 62.39836048 → 61.61251356 | final_gap |
| chain100 | same | worse | 5.069784611 → 5.069784611 | -342.6290353 → -389.0576745 | 60.54851793 → 60.6525964 | — |
| chain200 | same | worse | 5.068917342 → 5.068917342 | -1756.41801 → -1927.70195 | 60.64069997 → 60.50239281 | — |
| chain50 | same | worse | 5.072261494 → 5.072261494 | -108.4491463 → -109.2684609 | 60.44507879 → 60.40373942 | — |
| chem | same | worse | -47.70651482 → -47.70651482 | -53.07724016 → -53.33142734 | 60.35019289 → 60.40601904 | final_gap, dual_gap |
| chenery | same | same | -1058.919856 → -1058.919856 | -1177.815271 → -1177.820966 | 60.3960282 → 60.50752072 | final_gap, dual_gap |
| chimera_k64maxcut-02 | worse | worse | 23.4 → 23 | 29.7 → 30 | 60.69330697 → 60.80900214 | final_gap, primal_gap, dual_gap |
| chimera_lga-01 | worse | worse | 118.4 → 117.6 | 459.9 → — | 66.60508067 → 61.10787475 | final_gap, primal_gap, dual_gap |
| chimera_lga-02 | same | worse | 116.3 → 116.3 | 429.7 → 429.9 | 65.7984294 → 62.06218883 | final_gap, dual_gap |
| chimera_mgw-c8-439-onc8-001 | same | worse | 402 → 402 | 625 → 629 | 60.64638461 → 60.80793387 | final_gap, dual_gap |
| chimera_selby-c8-onc8-01 | same | worse | 161.4 → 161.4 | 239.6 → 241.2 | 60.59661129 → 60.70251181 | final_gap, dual_gap |
| chimera_selby-c8-onc8-02 | worse | same | 154.8 → 154.5 | 225.8 → 225.8 | 60.89230738 → 60.76232278 | final_gap, primal_gap |
| chp_shorttermplan2a | missing | worse | — → — | -146311.1549 → -147046.5906 | 63.00256346 → 63.56013713 | — |
| clay0205hfsg | same | same | 8222.5 → 8222.5 | 1889.999949 → 1889.999938 | 60.89899316 → 61.15827871 | final_gap, dual_gap |
| clay0305m | worse | same | 8278.470581 → 8720 | 4262.499968 → 4262.499968 | 60.59495098 → 60.70600483 | final_gap, primal_gap |
| color_lab3_3x0 | same | worse | 79.944 → 79.944 | 7.9655 → 6.7175 | 60.54412909 → 60.67404248 | final_gap, dual_gap |
| color_lab3_4x0 | same | worse | 64.575 → 64.575 | 3.4 → 3.26875 | 60.59819829 → 60.5087491 | final_gap, dual_gap |
| color_lab6b_4x20 | worse | missing | 12.8 → — | — → — | 41.02171277 → 63.10861888 | primal_gap |
| contvar | worse | same | 809149.8279 → 813745.1251 | 183652.0885 → 183652.0885 | 60.54395986 → 60.66110446 | final_gap, primal_gap |
| crudeoil_lee2_10 | missing | worse | — → — | 103.0000187 → 2712 | 60.94609066 → 60.92348037 | dual_gap |
| crudeoil_li02 | missing | same | — → — | 102905860.2 → 102915334.3 | 60.59244815 → 60.71014664 | dual_gap |
| crudeoil_pooling_ct1 | missing | worse | — → — | 9113.072333 → 12.99999999 | 61.15134872 → 60.90171655 | dual_gap |
| crudeoil_pooling_ct2 | missing | worse | — → — | 10298.839 → 10899.11082 | 60.39371783 → 60.45891633 | dual_gap |
| csched1 | same | worse | -30639.25784 → -30639.25784 | -40492.09622 → -40723.74855 | 60.3411422 → 60.60747453 | final_gap, dual_gap |
| csched1a | same | same | -30430.17682 → -30430.17682 | -30830.06528 → -30830.34193 | 60.34511839 → 60.45881885 | final_gap, dual_gap |
| csched2 | worse | worse | -164650.4034 → -163639.966 | -2412122.121 → -2764810.562 | 60.49353379 → 60.80839363 | final_gap, primal_gap, dual_gap |
| cvxnonsep_nsig40r | same | same | 133.9613309 → 133.9613305 | 129.8296685 → 129.8191491 | 60.39649195 → 60.46788803 | final_gap, dual_gap |
| deb7 | worse | same | 186.0823234 → — | -2.220446049e-14 → -2.220446049e-14 | 61.34358757 → 60.61425125 | primal_gap |
| edgecross10-060 | same | worse | 459.0000015 → 459.0000015 | 291 → 285.5 | 61.54423154 → 61.75901971 | final_gap, dual_gap |
| edgecross10-080 | same | worse | 1037 → 1037 | 868 → 859 | 61.55149871 → 61.65879939 | final_gap, dual_gap |
| edgecross20-080 | same | worse | 517 → 517 | -2168 → -2172 | 60.74171473 → 60.86603575 | — |
| edgecross22-096 | missing | worse | — → — | -3052 → -3056 | 62.69834307 → 60.75368409 | — |
| eniplac | missing | worse | — → — | -144257.7678 → -144802.0907 | 60.34353453 → 60.40730882 | dual_gap |
| etamac | same | same | -15.29467564 → -15.29467564 | -16.36291362 → -16.3630797 | 60.99528447 → 60.40433522 | final_gap, dual_gap |
| ex1233 | same | worse | 155010.6713 → 155010.6713 | 120700.9909 → 119299.4569 | 60.45126551 → 61.06462212 | final_gap, dual_gap |
| ex5_2_5 | same | worse | -3500 → -3500 | -7393.860752 → -7433.403092 | 60.39427813 → 60.4541109 | final_gap, dual_gap |
| ex5_3_3 | same | worse | 3.234018224 → 3.234018224 | 2.236805231 → 2.216847316 | 60.34944524 → 60.45669778 | final_gap, dual_gap |
| ex5_4_4 | same | worse | 10077.77541 → 10077.7754 | 6601.329639 → 6332.544116 | 60.50102993 → 60.40334002 | final_gap, dual_gap |
| ex6_1_1 | same | worse | -0.02019770729 → -0.02019770729 | -0.1745990047 → -0.3133154043 | 60.39963831 → 60.60572158 | final_gap, dual_gap |
| ex6_1_3 | same | worse | -0.352487615 → -0.352487615 | -0.7507419691 → -0.7534633477 | 60.39110111 → 60.4028903 | final_gap, dual_gap |
| ex6_2_10 | same | worse | -3.051976126 → -3.051976126 | -5.805620113 → -6.108857203 | 60.39776186 → 60.40853142 | final_gap, dual_gap |
| ex6_2_11 | same | worse | -2.67240776e-06 → -2.67240776e-06 | -0.1354210977 → -0.1596506874 | 60.35073854 → 60.3663571 | final_gap, dual_gap |
| ex6_2_12 | same | worse | 0.2891947485 → 0.2891947485 | 0.2677419219 → 0.2571024747 | 60.34965982 → 60.46765843 | final_gap, dual_gap |
| ex6_2_13 | same | worse | -0.2162094369 → -0.2162094369 | -0.4116448908 → -0.4238267826 | 60.34319174 → 60.41379469 | final_gap, dual_gap |
| ex6_2_14 | same | worse | -0.6953579346 → -0.6953579346 | -2.829325235 → -3.289901305 | 60.39457309 → 60.71013014 | final_gap, dual_gap |
| ex6_2_5 | same | worse | -70.75207783 → -70.75207783 | -7458.682439 → -7593.211317 | 60.39475232 → 60.4536139 | final_gap, dual_gap |
| ex6_2_6 | same | worse | -2.59857674e-06 → -2.59857674e-06 | -0.6815621767 → -0.8673321701 | 60.39229805 → 60.46226122 | final_gap, dual_gap |
| ex6_2_7 | same | worse | -0.1608476155 → -0.1608476155 | -52.12729056 → -55.57882597 | 60.49292268 → 60.45274535 | final_gap, dual_gap |
| ex6_2_8 | same | worse | -0.02700634884 → -0.02700634884 | -0.6714661805 → -0.8956579226 | 60.34798568 → 60.50400967 | final_gap, dual_gap |
| ex6_2_9 | same | worse | -0.03406618412 → -0.03406618412 | -0.6301295251 → -0.7192955497 | 60.39424292 → 60.46539579 | final_gap, dual_gap |
| ex7_2_4 | same | same | 3.918010265 → 3.918010265 | 2.424109759 → 2.424085547 | 60.34162231 → 60.4110895 | final_gap, dual_gap |
| ex8_1_5 | same | same | -1.031628453 → -1.031628453 | -1.265624879 → -1.265624924 | 60.34233936 → 60.42460295 | final_gap, dual_gap |
| ex8_1_6 | same | same | -10.0860015 → -10.0860015 | -10.17040419 → -10.17041001 | 60.35025698 → 60.41260927 | final_gap, dual_gap |
| ex8_3_13 | worse | same | -43.08947808 → -42.65345795 | -99.68645664 → -99.68645664 | 60.59517733 → 60.96901532 | final_gap, primal_gap |
| ex8_4_3 | same | worse | 0.004649715665 → 0.004649715665 | -0.06936225033 → -0.0705666074 | 60.39873021 → 60.41323823 | — |
| ex8_4_4 | same | worse | 0.2124598387 → 0.2124598387 | 0.21182589 → 0.2113573451 | 60.49098566 → 60.40808737 | final_gap, dual_gap |
| ex8_4_5 | same | same | 0.0003074859878 → 0.0003074859878 | 2.352854306e-05 → 2.198531196e-05 | 60.34333062 → 60.40779376 | final_gap, dual_gap |
| ex8_4_7 | same | worse | 29.04730672 → 29.04730672 | 24.56367942 → 24.41742645 | 60.34546198 → 60.75602984 | final_gap, dual_gap |
| ex8_5_5 | same | worse | -0.01075334273 → -0.01075334273 | -0.01085847396 → -0.01105148598 | 60.34437667 → 60.50744853 | final_gap, dual_gap |
| faclay30h | worse | worse | 46381 → 46576 | -177358 → -177460 | 65.4496424 → 63.1585585 | primal_gap |
| faclay33 | worse | worse | 62665 → — | -236223 → — | 66.20785689 → 61.1573979 | primal_gap |
| feedtray | same | same | -13.40599771 → -13.40599771 | -68.68421053 → -68.68421053 | 60.44295779 → 60.91098109 | final_gap, dual_gap |
| fin2bb | worse | same | 1370.981482 → 1612.721253 | 0 → 0 | 60.88964251 → 61.00942735 | — |
| flay04h | same | worse | 54.40588206 → 54.40588211 | 40.04772399 → 40.00000019 | 60.64476835 → 60.61795753 | final_gap, dual_gap |
| flay05m | same | worse | 64.49806204 → 64.49806204 | 43.27781305 → 41.95235389 | 60.55282568 → 60.40419191 | final_gap, dual_gap |
| fo7 | missing | same | — → — | 2.500000135 → 2.500000135 | 60.64634404 → 60.75612934 | dual_gap |
| fo7_ar25_1 | same | worse | 23.1225025 → 23.1225025 | 10.62659812 → 10.04837358 | 60.94510078 → 61.00575749 | final_gap, dual_gap |
| fo7_ar3_1 | same | same | 23.21841428 → 23.21841428 | 10.68316212 → 10.68316211 | 60.44347269 → 60.86098911 | final_gap, dual_gap |
| fo7_ar4_1 | worse | worse | 26.08186762 → 35.50556642 | 5.108849136 → 5.068897004 | 60.94497743 → 61.11121041 | final_gap, primal_gap, dual_gap |
| fo7_ar5_1 | same | worse | 17.74932956 → 17.74932956 | 4.634582043 → 2.698366739 | 60.69361262 → 61.05280791 | final_gap, dual_gap |
| fo8_ar25_1 | same | worse | 36.8666854 → 36.8666854 | 11.26412822 → 9.789788586 | 61.19733564 → 60.76065404 | final_gap, dual_gap |
| fo9_ar25_1 | same | worse | 39.81825044 → 39.81825044 | 10.32992576 → 10.32250758 | 60.94393288 → 61.5029708 | final_gap, dual_gap |
| fo9_ar2_1 | missing | worse | — → — | 18.56246005 → 18.19843768 | 60.69665824 → 60.95931621 | dual_gap |
| fo9_ar5_1 | missing | same | — → — | 4.137419353 → 4.137417584 | 61.14145112 → 60.41020721 | dual_gap |
| gabriel01 | missing | worse | — → — | 47.32277062 → 47.3869038 | 60.39203204 → 60.46064489 | dual_gap |
| gabriel02 | missing | worse | — → — | 47.16635744 → 47.25527087 | 60.40254756 → 60.40946057 | dual_gap |
| gabriel04 | same | worse | -0.9842064122 → -0.9842064122 | 11.2162 → 11.24158571 | 60.54529092 → 60.61855439 | dual_gap |
| gams02 | missing | worse | — → — | -2786.407119 → — | 64.60455201 → 62.16062507 | — |
| gasnet | worse | same | 7004607.806 → 7179301.225 | 2326915.592 → 2326901.413 | 65.64976859 → 61.75315043 | final_gap, primal_gap, dual_gap |
| gasprod_sarawak16 | same | worse | -31449.40491 → -31449.40491 | -32424.3323 → -32596.63745 | 63.89594743 → 64.46587759 | final_gap, dual_gap |
| genpooling_meyer04 | same | worse | 1206182.617 → 1206182.617 | 750325.2945 → 746385.2294 | 60.40029378 → 60.41189339 | final_gap, dual_gap |
| ghg_1veh | same | same | 7.781634903 → 7.781634903 | 1.926085304 → 1.926067243 | 62.49726683 → 60.50216104 | final_gap, dual_gap |
| gilbert | same | worse | 482.0272995 → 482.0272995 | 252.8889891 → 252.8173752 | 60.6987938 → 60.75958347 | final_gap, dual_gap |
| glider200 | worse | missing | -1248.809426 → — | — → — | 65.29676131 → 60.70937863 | primal_gap |
| graphpart_3g-0444-0444 | same | worse | -7603756 → -7603756 | -8242195 → -8552509 | 39.617805 → 39.67461453 | final_gap, dual_gap |
| graphpart_3pm-0444-0444 | worse | worse | -65 → -63 | -86 → -87 | 39.51653707 → 39.72516295 | final_gap, primal_gap, dual_gap |
| graphpart_clique-30 | same | worse | 495 → 495 | 282 → 230 | 39.66609648 → 39.67448236 | final_gap, dual_gap |
| graphpart_clique-40 | same | worse | 1183 → 1183 | 300.5 → 250.5 | 60.44672877 → 60.70528572 | final_gap, dual_gap |
| graphpart_clique-50 | worse | worse | 2312 → 4189 | 241.5 → 66.99999999 | 60.69968982 → 60.95300507 | final_gap, primal_gap, dual_gap |
| graphpart_clique-60 | worse | worse | 3990 → 12350 | 49.5 → 25 | 60.74464348 → 61.00669669 | final_gap, primal_gap, dual_gap |
| graphpart_clique-70 | same | worse | 12271 → 12271 | 2.5 → 1 | 60.80789683 → 61.10711222 | final_gap, dual_gap |
| gsg_0001 | same | worse | 2378.160513 → 2378.160513 | 2364.814006 → 2363.151169 | 60.39574374 → 60.45481586 | final_gap, dual_gap |
| hadamard_6 | same | worse | 9 → 9 | 201 → 215 | 60.59388839 → 60.71508401 | final_gap, dual_gap |
| hadamard_7 | worse | worse | 31.99999999 → — | 2520 → — | 60.74354221 → 60.85684986 | final_gap, primal_gap, dual_gap |
| heatexch_gen2 | same | worse | 635838.8464 → 635838.8464 | 578091.8644 → 566237.076 | 61.39474181 → 61.10629985 | final_gap, dual_gap |
| heatexch_gen3 | worse | same | 346607.6478 → 386944.8378 | 43887.57993 → 43887.57993 | 60.74445966 → 60.76908885 | final_gap, primal_gap |
| hhfair | same | worse | -87.1590376 → -87.1590376 | -107.6433816 → -107.8614587 | 60.39366097 → 60.40597504 | final_gap, dual_gap |
| himmel16 | same | worse | -0.8660254037 → -0.8660254037 | -1.429828124 → -1.51025124 | 60.34515752 → 60.46346157 | final_gap, dual_gap |
| hs62 | same | worse | -26272.51449 → -26272.51449 | -26331.50902 → -26404.42531 | 60.44322799 → 60.45801345 | final_gap, dual_gap |
| hybriddynamic_varcc | same | worse | 1.536421809 → 1.536421809 | 1.367851219 → 1.365411004 | 60.84811085 → 60.90860576 | final_gap, dual_gap |
| hydroenergy1 | same | worse | 209023.3837 → 209023.3837 | 211471.3701 → 211493.8829 | 60.39583674 → 60.4496015 | final_gap, dual_gap |
| hydroenergy2 | same | worse | 371112.7408 → 371112.7408 | 378576.6287 → 378750.9823 | 60.49692026 → 60.60872162 | final_gap, dual_gap |
| hydroenergy3 | same | worse | 744263.4365 → 744263.4365 | 763787.6322 → 764006.418 | 60.7943516 → 60.86507281 | final_gap, dual_gap |
| inscribedsquare02 | same | worse | 0.9680145805 → 0.9680145805 | 2.179180431 → 2.370699093 | 60.35067869 → 60.4087468 | final_gap, dual_gap |
| kall_circlespolygons_c1p6a | worse | same | 6.305356707 → — | -1e-12 → -1e-12 | 62.04658724 → 60.60540883 | primal_gap |
| kan_r3_h1_n4 | worse | same | 26.7516527 → — | -638.7879924 → -638.7879924 | 63.85389782 → 60.70592501 | primal_gap |
| kissing2 | worse | missing | 106.7206492 → 142.2719935 | — → — | 61.35334048 → 61.61407841 | primal_gap |
| knp3-12 | same | worse | 1.105572536 → 1.105572536 | 7.6 → 7.609560845 | 60.44228127 → 60.45485921 | final_gap, dual_gap |
| knp4-24 | same | worse | 0.9660433989 → 0.9660433989 | 14.82842927 → 16 | 60.44425694 → 60.55922484 | final_gap, dual_gap |
| knp5-40 | worse | same | 0.9781526272 → 0.963949968 | 20 → 20 | 61.19748774 → 61.01036293 | final_gap, primal_gap |
| knp5-41 | same | same | 0.9648638211 → 0.964863717 | 20 → 20 | 60.99953239 → 61.05940203 | final_gap, primal_gap |
| knp5-44 | same | same | 0.9258192153 → 0.9258191596 | 20 → 20 | 61.04317387 → 61.06048257 | final_gap, primal_gap |
| kport40 | missing | same | — → — | 31.92506772 → 31.92330085 | 61.04754592 → 60.40852731 | dual_gap |
| kriging_peaks-full010 | same | worse | 0.2911207822 → 0.2911207822 | -0.03102552495 → -0.06204522522 | 60.34546391 → 60.40609758 | — |
| kriging_peaks-full020 | same | worse | 0.3724285366 → 0.3724285366 | 0.115236206 → 0.1043668615 | 60.38918797 → 60.40409839 | final_gap, dual_gap |
| kriging_peaks-full050 | same | same | -1.15658991 → -1.15658991 | -141.5492348 → -141.5492348 | 60.6425616 → 60.46175411 | final_gap, dual_gap |
| kriging_peaks-full100 | same | same | -2.637512382 → -2.637512382 | -346.862257 → -346.867692 | 60.44389645 → 60.60910532 | final_gap, dual_gap |
| kriging_peaks-full200 | same | worse | -3.890198804 → -3.890198804 | -754.4787945 → -757.1996345 | 60.60051331 → 60.71570911 | final_gap, dual_gap |
| kriging_peaks-red010 | same | worse | 0.2911207822 → 0.2911207822 | -0.6027857188 → -0.7042724818 | 60.33981309 → 60.65380789 | — |
| kriging_peaks-red020 | same | worse | 0.3724285366 → 0.3724285366 | 0.2629220264 → 0.2321083037 | 61.04835586 → 61.16547293 | final_gap, dual_gap |
| kriging_peaks-red050 | same | worse | -1.156589912 → -1.156589912 | -19.8776508 → -25.71517194 | 60.84072925 → 61.40917047 | final_gap, dual_gap |
| kriging_peaks-red200 | same | worse | -3.890198804 → -3.890198804 | -967.4398158 → -1245.361497 | 60.5432354 → 67.41637544 | final_gap, dual_gap |
| kriging_peaks-red500 | worse | same | -4.927978686 → -2.333323592 | -3521.391912 → -3521.391912 | 62.9501491 → 63.26578552 | final_gap, primal_gap |
| lip | same | worse | 5685067.877 → 5685067.877 | 5755638.438 → 5756239.871 | 60.45128851 → 60.5056394 | final_gap, dual_gap |
| lop97icx | same | worse | 4776.783219 → 4776.783219 | 2548.265004 → 2547.714591 | 60.89663342 → 60.95905823 | final_gap, dual_gap |
| mathopt6 | same | worse | -3.306868647 → -3.306868647 | -3.437313188 → -3.438793453 | 60.34153955 → 60.46412487 | final_gap, dual_gap |
| mpbp_33 | missing | worse | — → — | 12876.6712 → 12879.5728 | 60.74266815 → 60.75587891 | — |
| multiplants_mtg2 | same | worse | 7081.100968 → 7081.100968 | 9079.795524 → 9096.33409 | 61.89451878 → 61.51234804 | final_gap, dual_gap |
| multiplants_mtg5 | same | worse | 5809.850906 → 5809.850906 | 8198.34222 → 10488.2563 | 62.45317449 → 61.60671445 | final_gap, dual_gap |
| nd_netgen-2000-2-5-a-a-ns_7 | missing | worse | — → — | -1e-12 → — | 61.69950987 → 66.27942047 | — |
| nd_netgen-2000-3-4-b-a-ns_7 | missing | worse | — → — | -1e-12 → — | 61.64331265 → 68.01444326 | — |
| ndcc14persp | worse | same | 135.9421119 → 139.3053179 | 47.52881574 → 47.52881574 | 60.69724632 → 60.80482136 | final_gap, primal_gap |
| netmod_dol1 | same | worse | -0.3586009626 → -0.3586009626 | -0.7806734884 → -0.7993343849 | 64.94837428 → 60.76770378 | final_gap, dual_gap |
| no7_ar25_1 | missing | worse | — → — | 38.79064945 → 30.75098985 | 60.94204675 → 60.50557383 | dual_gap |
| no7_ar2_1 | same | worse | 139.0949962 → 139.0949962 | 28.75923028 → 28.24938757 | 60.8958213 → 60.85242363 | final_gap, dual_gap |
| no7_ar4_1 | same | worse | 131.7235311 → 131.7235311 | 30.69063001 → 29.8829369 | 60.85039391 → 60.41209006 | final_gap, dual_gap |
| no7_ar5_1 | missing | worse | — → — | 19.45942946 → 18.58379426 | 60.94027727 → 61.16679016 | dual_gap |
| nuclear14a | missing | worse | — → — | -15.54244837 → -23.9976 | 60.49696631 → 61.21182587 | dual_gap |
| nuclearvc | worse | missing | -0.9919280905 → — | — → — | 61.24473447 → 58.10883482 | primal_gap |
| o7_ar25_1 | same | worse | 168.0509998 → 168.0509998 | 49.71553336 → 49.65055649 | 60.9935052 → 61.15316897 | final_gap, dual_gap |
| o7_ar2_1 | same | worse | 163.6541762 → 163.6541762 | 60.77450772 → 60.6089283 | 60.94200002 → 61.06391753 | final_gap, dual_gap |
| o7_ar3_1 | same | worse | 175.2190175 → 175.2190175 | 35.58604592 → 32.64843863 | 60.69424242 → 61.04754628 | final_gap, dual_gap |
| o7_ar4_1 | same | worse | 212.7481133 → 212.7481133 | 23.94474411 → 23.47028856 | 60.79613147 → 60.75734876 | final_gap, dual_gap |
| o7_ar5_1 | missing | worse | — → — | 30.3918317 → 24.88082266 | 60.79662504 → 61.00945849 | dual_gap |
| o8_ar4_1 | missing | worse | — → — | 45.64991853 → 44.95133067 | 61.2486193 → 60.96724156 | dual_gap |
| oil2 | same | same | -0.7332540126 → -0.733258986 | -0.7333781889 → -0.7333830198 | 61.30031475 → 62.01134951 | dual_gap |
| ortez | same | worse | -9532.039053 → -9532.039053 | -9564.043507 → -9633.159261 | 60.49443695 → 60.51100838 | final_gap, dual_gap |
| p_ball_10b_5p_4d_m | worse | same | 71.37194813 → 73.61390798 | 6.650219361e-07 → 6.650219361e-07 | 60.59574485 → 60.46027365 | final_gap, primal_gap |
| p_ball_20b_5p_2d_m | worse | same | 3.692120197 → 7.115168319 | 3.195489996e-07 → 3.195489996e-07 | 60.496669 → 60.55987054 | final_gap, primal_gap |
| p_ball_30b_10p_2d_m | worse | same | 56.18577843 → — | 1.559713221e-06 → 1.559713221e-06 | 60.59497941 → 61.36473558 | final_gap, primal_gap |
| p_ball_30b_5p_3d_m | worse | same | 19.76355394 → 19.95119804 | 4.922856623e-07 → 4.922856623e-07 | 60.49582073 → 60.60523139 | final_gap, primal_gap |
| parallel | same | worse | 924.2955891 → 924.2955839 | -57155.78043 → -57424.40285 | 60.54205797 → 60.6083395 | — |
| pedigree_ex485 | same | worse | -20780.73 → -20780.73 | -22448.44767 → -22501.57403 | 60.79711262 → 60.55847883 | final_gap, dual_gap |
| pedigree_ex485_2 | same | same | -25705.37 → -25705.37 | -25796.74503 → -25799.32357 | 60.49544461 → 60.5595691 | final_gap, dual_gap |
| pedigree_sim400 | worse | missing | -2152 → — | — → — | 61.34650496 → 64.81490777 | primal_gap |
| pedigree_sp_top4_250 | same | worse | -13628.5 → -13628.5 | -23443.40422 → -23596.6088 | 60.54384332 → 63.96515549 | final_gap, dual_gap |
| pedigree_sp_top4_350tr | same | worse | -17911.67 → -17911.67 | -23256.23243 → -23260.80677 | 60.79653038 → 60.87513291 | final_gap, dual_gap |
| pedigree_sp_top5_200 | same | worse | -13599.5 → -13599.5 | -23702.38069 → -23730.45534 | 69.95424746 → 73.438394 | final_gap, dual_gap |
| pindyck | same | worse | -1170.486285 → -1170.486285 | -2926.168709 → -3027.541591 | 60.59566489 → 60.50943479 | final_gap, dual_gap |
| pointpack06 | same | worse | 0.361111111 → 0.361111111 | 0.3636363636 → 0.3675383352 | 60.34572005 → 60.40427434 | final_gap, dual_gap |
| pointpack08 | same | worse | 0.2679491329 → 0.2679491329 | 0.3541666667 → 0.3636363636 | 60.4942703 → 60.40836612 | final_gap, dual_gap |
| pointpack10 | same | worse | 0.177476394 → 0.177476394 | 0.3821428571 → 0.3970588235 | 60.39335027 → 60.40819013 | final_gap, dual_gap |
| pointpack14 | same | worse | 0.1217415112 → 0.1217415112 | 0.4375 → 0.5 | 60.44516982 → 60.45789268 | final_gap, dual_gap |
| polygon75 | missing | worse | — → — | -36.5 → — | 63.7461954 → 61.55613886 | dual_gap |
| pooling_digabel16 | same | worse | -2410.687683 → -2410.687683 | -2413.937561 → -2414.19703 | 60.39025286 → 60.45403488 | final_gap, dual_gap |
| pooling_digabel18 | same | worse | -689.1605695 → -689.1605695 | -714.2174755 → -715.9439034 | 60.44798684 → 60.4636666 | final_gap, dual_gap |
| pooling_epa1 | same | same | -280.8056923 → -280.8056929 | -286.7725542 → -286.7726343 | 60.9990114 → 61.00646563 | final_gap, dual_gap |
| pooling_sppa0pq | worse | better | -33041.69834 → — | -37687.28993 → -37182.73551 | 60.79110904 → 60.6077735 | final_gap, primal_gap |
| pooling_sppa0stp | missing | worse | — → — | -37067.85043 → -37090.63422 | 60.54286748 → 60.76467911 | dual_gap |
| pooling_sppa0tp | missing | worse | — → — | -36760.57573 → -36820.11431 | 60.50161341 → 60.61662915 | dual_gap |
| popdynm100 | worse | worse | 8687965.624 → — | 0 → — | 61.65010538 → 64.41594888 | primal_gap |
| portfol_classical050_1 | worse | same | -0.09240174605 → -0.08068460294 | -0.09777380608 → -0.09777380608 | 60.64590891 → 60.65463819 | final_gap, primal_gap |
| portfol_robust050_34 | same | same | -0.06961679291 → -0.06961679291 | -0.07214839924 → -0.07214839954 | 61.00199723 → 60.70710657 | final_gap |
| portfol_robust100_09 | missing | same | — → — | -0.1079997193 → -0.1080339045 | 66.65665579 → 77.53182441 | dual_gap |
| portfol_shortfall100_04 | same | same | -1.073935234 → -1.073935234 | -1.134859013 → -1.134950511 | 68.1068657 → 72.37313573 | final_gap, dual_gap |
| powerflow0300r | missing | worse | — → — | 0 → — | 63.95105286 → 62.16164382 | — |
| pricing050 | same | worse | -1813.829079 → -1813.829079 | -1060.106636 → -1053.577729 | 60.39225831 → 60.46913229 | final_gap, dual_gap |
| prob07 | same | same | 154990.2294 → 154990.2294 | 136305.5554 → 136302.0632 | 60.39424604 → 60.5530231 | final_gap, dual_gap |
| procurement1mot | same | worse | 251.7498846 → 251.7498846 | 3547.545249 → 3579.216677 | 61.04435507 → 63.36551501 | final_gap, dual_gap |
| product | worse | same | -1919.020741 → — | -2238.376705 → -2238.376705 | 62.95003084 → 63.17069889 | final_gap, primal_gap |
| qap | worse | missing | 399796 → — | — → — | 62.74339316 → 61.50783494 | primal_gap |
| qp3 | same | worse | 0.0008094045089 → 0.0008094045089 | -0.1705220263 → -0.1724829479 | 60.39144675 → 60.50773356 | — |
| rbrock | same | worse | -2.235189811e-11 → -2.235189811e-11 | -8.471609412 → -11.08582209 | 60.34616949 → 60.45576636 | — |
| ringpack_20_2 | worse | same | -5.321257957 → -5.03385435 | -41.71643531 → -41.71643531 | 60.64603658 → 60.65615293 | final_gap, primal_gap |
| rocket400 | worse | missing | -1.012831492 → — | — → — | 66.56118636 → 60.75759094 | primal_gap |
| routingdelay_proj | missing | worse | — → — | 5.95764 → 5.02749 | 60.59308112 → 61.05611777 | dual_gap |
| rsyn0805m03m | worse | worse | 3068.931415 → 3050.883294 | 6007.929233 → 6052.056762 | 60.49693222 → 61.40511842 | final_gap, primal_gap, dual_gap |
| rsyn0805m04m | same | worse | 7174.219034 → 7174.219034 | 10842.12958 → 10860.02993 | 61.24726301 → 60.66729007 | final_gap, dual_gap |
| rsyn0810m03m | worse | worse | 2694.892973 → 2376.43503 | 7820.337243 → 7829.112117 | 60.93961252 → 60.60928279 | final_gap, primal_gap, dual_gap |
| rsyn0815m03m | same | worse | 2758.63033 → 2758.63033 | 7156.386375 → 7192.750492 | 61.95238301 → 63.31349799 | final_gap, dual_gap |
| rsyn0815m04m | same | worse | 1951.271826 → 1951.271826 | 10302.72613 → 10334.47083 | 61.74565594 → 62.5170604 | final_gap, dual_gap |
| rsyn0820m02m | same | worse | 1034.423129 → 1034.423129 | 5977.525471 → 5987.693773 | 64.0980683 → 61.91406185 | final_gap, dual_gap |
| rsyn0820m03hfsg | missing | worse | — → — | 2029.182198 → 2037.068787 | 61.19636775 → 61.30505572 | dual_gap |
| rsyn0820m03m | same | worse | 1970.774683 → 1970.774683 | 7929.035774 → — | 65.75471859 → 60.7140085 | final_gap, dual_gap |
| rsyn0820m04hfsg | missing | worse | — → — | 2465.715476 → 2466.821799 | 61.49298051 → 61.61311046 | dual_gap |
| rsyn0820m04m | same | worse | 1371.505655 → 1371.505655 | 10799.88196 → 10815.31407 | 60.94313387 → 61.80521729 | final_gap, dual_gap |
| rsyn0830m02m | same | worse | 690.5072008 → 690.5072008 | 4345.693974 → 4527.191617 | 62.14404413 → 60.60654856 | final_gap, dual_gap |
| rsyn0830m03m | same | same | 1097.480273 → 1097.480273 | 7556.222496 → 7556.222697 | 60.69548796 → 60.86001542 | final_gap, dual_gap |
| rsyn0830m04m | worse | worse | 1991.825329 → 1440.230525 | 11775.47972 → 12143.33425 | 60.94521691 → 61.70856633 | final_gap, primal_gap, dual_gap |
| rsyn0840m02m | worse | worse | 716.2444866 → 701.0887853 | 5885.767152 → 5962.546458 | 61.24112619 → 60.76223353 | final_gap, primal_gap, dual_gap |
| rsyn0840m03hfsg | missing | worse | — → — | 2753.702282 → 2755.052988 | 61.59928326 → 61.80804598 | dual_gap |
| rsyn0840m03m | same | worse | 2381.831721 → 2381.831721 | 8831.953585 → 8844.69249 | 61.74912908 → 61.1088962 | final_gap, dual_gap |
| rsyn0840m04hfsg | missing | worse | — → — | 2575.080381 → 2576.316259 | 61.94576979 → 62.76083499 | dual_gap |
| sfacloc1_2_80 | worse | same | 12.75206309 → 13.0884254 | 0 → 0 | 63.55415784 → 62.17517535 | primal_gap |
| sfacloc1_2_90 | same | worse | 17.89155529 → 17.89155529 | 0.1397143306 → 0.138904184 | 60.95216132 → 60.51581789 | final_gap, dual_gap |
| sfacloc1_2_95 | same | worse | 18.85008346 → 18.85008346 | 1.071889266 → 0.9639442873 | 60.89360555 → 60.5077699 | final_gap, dual_gap |
| sfacloc1_3_80 | worse | same | 8.532742949 → 8.772021918 | 0 → 0 | 62.74653008 → 61.65593763 | primal_gap |
| sfacloc1_3_90 | same | worse | 11.62198883 → 11.62198883 | 0.007772868414 → 0.007419109473 | 61.15230071 → 61.31391947 | final_gap, dual_gap |
| sfacloc1_4_80 | worse | same | 11.2493907 → 11.25500746 | 0 → 0 | 64.30366878 → 61.70216396 | primal_gap |
| sfacloc2_2_90 | same | worse | 22.93980771 → 22.93980771 | 4.17223436 → 4.010767753 | 60.69366611 → 60.80808411 | final_gap, dual_gap |
| sfacloc2_2_95 | same | worse | 23.75742645 → 23.75742645 | 5.62900374 → 5.527462398 | 60.79532106 → 60.46267311 | final_gap, dual_gap |
| sfacloc2_3_90 | same | worse | 17.04438262 → 17.04438262 | 0.272065152 → 0 | 60.44507845 → 60.70455183 | final_gap, dual_gap |
| sfacloc2_3_95 | missing | worse | — → — | 0.4298180068 → 0.3551618441 | 60.39023122 → 61.05308452 | dual_gap |
| slay06h | worse | same | 32757.02019 → 32852.70061 | 30474.05594 → 30474.05594 | 60.44467706 → 60.50380945 | final_gap, primal_gap |
| slay09h | worse | same | 113006.3087 → 113186.038 | 103126.0292 → 103126.0292 | 60.64016999 → 60.90566547 | final_gap, primal_gap |
| sonet17v4 | same | worse | 1315242 → 1315242 | 1061413.991 → 1054254.102 | 60.64412333 → 60.7160356 | final_gap, dual_gap |
| sonet19v5 | same | worse | 2564864 → 2564864 | 1759841.223 → 1707156.77 | 60.7984427 → 60.65579976 | final_gap, dual_gap |
| sonet23v4 | worse | same | -22113 → -21699 | -53974.37531 → -53974.37531 | 61.29515707 → 61.50915988 | final_gap, primal_gap |
| sonetgr17 | same | worse | -8550 → -8550 | -27320.50587 → -28125.08973 | 39.56542374 → 39.62600412 | final_gap, dual_gap |
| spectra2 | same | worse | 13.97830588 → 13.97830588 | 13.92955738 → 13.71464218 | 60.39757069 → 60.52176924 | final_gap, dual_gap |
| sporttournament26 | same | worse | 324 → 324 | 374 → 376 | 60.49361511 → 60.56110594 | final_gap, dual_gap |
| sporttournament28 | worse | same | 374 → 370 | 428 → 428 | 60.49277315 → 60.6111595 | final_gap, primal_gap |
| sporttournament32 | worse | same | 458 → 456 | 548 → 548 | 60.59569056 → 60.65717673 | final_gap, primal_gap |
| sporttournament34 | worse | same | 530 → 528 | 632 → 632 | 60.54727424 → 60.66539496 | final_gap, primal_gap |
| sporttournament44 | worse | same | 840 → 782 | 1074 → 1074 | 60.74215808 → 60.76043946 | final_gap, primal_gap |
| squfl010-025persp | same | worse | 214.1109548 → 214.1109548 | 145.7082182 → 105.9405753 | 60.6442565 → 61.55719625 | final_gap, dual_gap |
| sssd08-04persp | worse | worse | 182022.5703 → 183501.3176 | 87419.46036 → 76042.77187 | 60.34532341 → 60.55314864 | final_gap, primal_gap, dual_gap |
| sssd12-05persp | same | worse | 281864.2324 → 281864.2324 | 83514.21827 → 75269.24968 | 60.44554935 → 60.60583097 | final_gap, dual_gap |
| sssd15-04persp | same | worse | 205160.9927 → 205160.9927 | 67270.59406 → 64943.86085 | 60.54436549 → 60.51142804 | final_gap, dual_gap |
| sssd15-06persp | same | worse | 545062.3985 → 545062.3985 | 13215.60156 → 13060.23893 | 60.39744567 → 60.71143897 | final_gap, dual_gap |
| sssd15-08persp | same | worse | 570949.0817 → 570949.0817 | 22660.53044 → 22636.42359 | 60.39963602 → 60.56319401 | final_gap, dual_gap |
| sssd16-07 | worse | worse | 417835.3634 → 419474.7535 | 318954.5658 → 303225.4067 | 60.79254111 → 60.55830611 | final_gap, primal_gap, dual_gap |
| sssd16-07persp | same | worse | 425472.1599 → 425472.1599 | 3650.073658 → 3541.071467 | 60.39454243 → 60.55237251 | final_gap, dual_gap |
| sssd18-06 | worse | worse | 398040.1293 → 399099.3902 | 178970.9748 → 178944.6146 | 60.49199363 → 60.70619441 | final_gap, primal_gap, dual_gap |
| sssd18-06persp | same | worse | 400069.1245 → 400069.1245 | 28370.31371 → 28269.88517 | 60.4909034 → 60.65230365 | final_gap, dual_gap |
| sssd18-08 | same | same | 834161.9427 → 834161.9427 | 795964.6144 → 795891.4022 | 60.49109534 → 60.55957821 | final_gap, dual_gap |
| sssd18-08persp | same | worse | 857521.3961 → 857521.3961 | 6489.962277 → 6465.663989 | 60.49263887 → 60.50626152 | final_gap, dual_gap |
| sssd20-04persp | same | worse | 347993.8273 → 347993.8273 | 34519.30641 → 34304.67572 | 60.49289747 → 60.40301696 | final_gap, dual_gap |
| sssd20-08 | worse | worse | 500404.1598 → 514074.8776 | 384820.375 → 364700.9377 | 60.79552026 → 60.60873287 | final_gap, primal_gap, dual_gap |
| sssd20-08persp | same | worse | 471898.8772 → 471898.8773 | 24160.5388 → 16347.93289 | 61.24737757 → 60.7654657 | final_gap, primal_gap, dual_gap |
| sssd22-08 | same | worse | 681845.7314 → 681845.7314 | 301565.4876 → 291446.4562 | 60.44657892 → 60.51555006 | final_gap, dual_gap |
| sssd22-08persp | worse | worse | 510266.1346 → 510409.6528 | 6481.472379 → 6405.896979 | 60.645001 → 61.11558142 | final_gap, primal_gap, dual_gap |
| sssd25-04persp | same | same | 300946.4198 → 300946.4198 | 15795.37099 → 15794.63005 | 60.3963561 → 60.6542086 | final_gap, dual_gap |
| sssd25-08 | same | worse | 476768.0891 → 476768.0891 | 251035.3544 → 238757.2672 | 60.64644055 → 60.80804026 | final_gap, dual_gap |
| sssd25-08persp | same | worse | 475036.8409 → 475036.8409 | 5415.210483 → 4923.785726 | 61.04219371 → 60.71251434 | final_gap, primal_gap, dual_gap |
| st_e32 | same | worse | -1.240360054 → -1.240360054 | -4.805204485 → -4.825623199 | 60.44793854 → 62.66437917 | final_gap, dual_gap |
| st_e35 | worse | same | 107419.8045 → — | 13784.18337 → 13784.18337 | 60.89530688 → 60.65761035 | final_gap, primal_gap |
| st_e41 | same | worse | 641.8235626 → 641.8235626 | 640.1657506 → 639.2715466 | 60.44367046 → 60.50436714 | final_gap, dual_gap |
| supplychainp1_022020 | missing | worse | — → — | 1332786.784 → 1324707.288 | 60.7439119 → 60.77400482 | dual_gap |
| supplychainr1_053050 | missing | worse | — → — | 2630168.731 → 2585325.529 | 61.15094698 → 61.21204384 | dual_gap |
| syn20m04hfsg | same | same | 3387.978509 → 3387.978509 | 3535.248084 → 3535.46188 | 62.34689813 → 60.80704328 | final_gap, dual_gap |
| syn40m03m | same | worse | 395.0653223 → 395.0653223 | 4832.378287 → 4841.554507 | 61.89633215 → 62.00919334 | final_gap, dual_gap |
| syn40m04hfsg | same | worse | 901.7536979 → 901.7536979 | 9672.322097 → — | 61.24713442 → 61.85557729 | final_gap, dual_gap |
| syn40m04m | same | worse | 680.8944011 → 680.8944011 | 7511.352557 → 7521.845433 | 61.64201128 → 62.06438125 | final_gap, dual_gap |
| tln12 | missing | worse | — → — | 85.71145833 → 85.7 | 60.34290327 → 60.45810548 | dual_gap |
| tln6 | same | worse | 17.7 → 17.7 | 15.3 → 15.2225 | 60.34395326 → 60.35787546 | final_gap, dual_gap |
| tls4 | same | worse | 9.6 → 9.6 | 1.932178262 → 1.924577365 | 60.59930662 → 60.40951198 | final_gap, dual_gap |
| tls5 | missing | worse | — → — | 1.429270423 → 1.428594346 | 60.39197998 → 61.11952537 | dual_gap |
| tls6 | missing | worse | — → — | 1.837835748 → 1.834280401 | 60.44395044 → 60.91247138 | dual_gap |
| toroidal3g7_6666 | same | worse | 31688641 → 31688641 | 41258660 → 41644358 | 60.59540302 → 60.60940969 | final_gap, dual_gap |
| torsion25 | worse | better | -0.4175107273 → — | -0.8317806761 → -0.8229709101 | 62.7458832 → 61.80676903 | final_gap, primal_gap |
| transswitch0039r | same | same | 41866.12319 → 41866.12319 | 25468.02381 → 25468.02356 | 62.74887189 → 60.65545812 | final_gap, dual_gap |
| transswitch0118r | missing | worse | — → — | 0 → — | 107.7092913 → 60.76066693 | — |
| tspn10 | same | same | 225.1260717 → 225.1260717 | 165.4863498 → 165.4863326 | 60.44241216 → 60.65940966 | final_gap, dual_gap |
| wastewater05m2 | missing | worse | — → — | 135.2872044 → 134.8524213 | 60.34335855 → 60.36232569 | dual_gap |
| wastewater11m1 | same | worse | 2127.115385 → 2127.115385 | 1813.704002 → 1803.377375 | 60.39438908 → 60.45878823 | final_gap, dual_gap |
| wastewater11m2 | same | worse | 2127.115385 → 2127.115385 | 1396.685093 → 1391.452622 | 60.44375272 → 60.50202994 | final_gap, dual_gap |
| wastewater12m1 | same | worse | 1201.038462 → 1201.038462 | 1009.360018 → 1003.072799 | 60.39518178 → 60.5062058 | final_gap, dual_gap |
| wastewater12m2 | same | worse | 1201.038462 → 1201.038462 | 694.6990757 → 693.5408435 | 60.54571984 → 60.75511905 | final_gap, dual_gap |
| wastewater13m1 | same | worse | 1842.333333 → 1842.333333 | 1206.066186 → 1195.996963 | 60.39439019 → 60.51150209 | final_gap, dual_gap |
| wastewater14m1 | same | worse | 513.0008681 → 513.0008681 | 435.594126 → 426.0672582 | 60.39303525 → 60.40710173 | final_gap, dual_gap |
| wastewater14m2 | same | worse | 513.0008685 → 513.0008685 | 399.4896112 → 398.5097115 | 60.3987439 → 60.46296756 | final_gap, dual_gap |
| wastewater15m2 | missing | worse | — → — | 1827.995975 → 1779.384882 | 60.34321704 → 60.40862329 | dual_gap |
| water4 | missing | worse | — → — | 213.3598762 → 207.2658825 | 60.44454055 → 61.36740217 | dual_gap |
| waternd2 | same | same | 1062685.084 → 1062685.684 | 1043835.968 → 1043835.968 | 60.89453243 → 60.66101339 | final_gap |
| waters | missing | worse | — → — | 23.91224972 → 23.89650819 | 60.39464834 → 61.56469619 | dual_gap |
| watersbp | missing | worse | — → — | 23.14652732 → 22.53766301 | 60.39367543 → 61.4085608 | dual_gap |
| watertreatnd_conc | missing | worse | — → — | 289732.222 → 288791.3275 | 61.19805214 → 60.70717983 | dual_gap |
| waterund01 | same | worse | 86.83333333 → 86.83333333 | 83.01845947 → 81.80774533 | 60.3972765 → 60.50487566 | final_gap, dual_gap |
| waterund14 | same | worse | 329.5698387 → 329.5698387 | 318.2875372 → 318.0682023 | 60.44853416 → 60.66291183 | final_gap, dual_gap |
| waterund17 | same | worse | 157.0944447 → 157.0944447 | 143.1960025 → 141.5549736 | 60.44241458 → 61.5116176 | final_gap, dual_gap |
| waterund18 | same | worse | 238.7333335 → 238.7333335 | 219.158606 → 215.8957023 | 60.54589585 → 60.46405982 | final_gap, dual_gap |
| waterund22 | same | worse | 323.6815705 → 323.6815698 | 265.5501473 → 264.0348266 | 60.9463575 → 61.11106298 | final_gap, dual_gap |
| waterund25 | same | worse | 410.6353929 → 410.6353929 | 350.4952045 → 349.063205 | 60.39296189 → 60.80120158 | final_gap, dual_gap |
| waterund27 | same | worse | 556.6751655 → 556.6751626 | 467.3261055 → 467.2725978 | 60.54309367 → 60.65582525 | final_gap, dual_gap |
| waterund32 | same | same | 638.7348514 → 638.7348525 | 233.7149919 → 233.7149919 | 60.69402709 → 62.87315248 | final_gap |
| waterund36 | same | worse | 662.8070384 → 662.8070384 | 545.3402432 → 544.6357534 | 60.54336642 → 60.60458583 | final_gap, dual_gap |
| waterx | same | same | 909.0278627 → 909.0278627 | 145.3297616 → 145.3297616 | 60.69788209 → 60.66025606 | final_gap |
