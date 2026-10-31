DATA PRELIMINARY_UNACCEPTED. Author intake is complete; two official complete NEW-run DATA reviews and ROOT adoption/freeze remain required.

The complete tables are keyed by original instance name. `tables/all-pairs.jsonl` retains every full exported BASE/CAND record, reference, class, checker margin, nonclock change and directional flag. Its category tables retain the complete selected records; no raw record or exported tail has been discarded.

Run: https://github.com/sergey-gusev94/minlp-bench/actions/runs/41243606306. Artifact ID `13060592106`, name `bench-41243606306`, exact ZIP SHA256 `8d9505404c8c0816f24fe3ac47b5ed0f0d6ed2a01ce5383b3efe151a8e147e06`. GitHub API digest agrees. The exact ZIP and all five members are in `github/original-artifact.zip` and `artifact/`; the original log ZIP and every log member are in `github/`. `github/download-receipt.json` binds each member by hash, size and CRC.

Both arms are exact `b4a481d944097755c652877421d4d40ba043f3fa`. Harness `255831890a6a446257916e8f9e2df039976a9456` was read as a Git object, captured as data and never executed. The ordinary SCIP recipe is `ec76801e5129`; the same reported build directory serves both arms and equals old-to-b4 CAND. Recipe files, pinned SoPlex 8.1.0/PaPILO 3.0.2 and cache/parser rules are preserved under `inputs/harness/`. This confirms reported recipe identity; neither the remote conda lock nor a physical executable hash was exported.

The exact profile is full 1609 unique original names per arm, 60 s, 24 workers, automatic placement, 16000 MB, shift 1 and empty options. Every CPU identifier is genuinely null. The dispatch request says fresh_base=true; run.base_reused_from is present and null. The log contains all 3218 original progress entries, matching arm/name/status/rounded wall; it records the fresh request. No previous BASE rows were reused. See `tables/profile-checks.json` and `tables/calculation-binding.json`.

Host `dantzig.ecn.purdue.edu`, platform `Linux-5.15.0-325.220.5.el9uek.x86_64-x86_64-with-glibc2.34`. Host run window `2026-10-31T17:26:42.677432` to `2026-10-31T18:42:46.409434` is naive and stays naive. GitHub workflow/step times in `tables/execution-windows.json` are separately UTC. No arm-finish or per-solve timestamp is exported. Automatic placement proves neither affinity, occupancy, isolation nor statistical independence.

Classification and formulas

FINISHED means solved or unverified. Error status, or absent status without a kill, is error before the reference checks. Wrong covers infeasibility despite a finite feasible reference, finite objective on proven infeasible input, a bound cutting off a feasible reference, an objective beyond the proven dual, and claimed optimality worse than the known feasible reference. The check tolerance is 1e-6+1e-4*max(1,abs(reference)); maximize values change sign for comparisons. Kills never count as FINISHED; wrong/error checks precede the kill-to-limit rule. An unchecked finished status is unverified. Other native statuses remain limited.

SGM=exp(mean(log(t+1)))-1; the reported ratio divides CAND SGM by BASE SGM after removing the 1 s shift. For the all-instance score, solved/unverified use observed wall time, and every other class costs exactly 60 s. Finished walls are not clipped. Common-finished uses the intersection, with observed wall time in both arms. Raw and rounded 0.01 s CSV calculations are separate. Empty common sets return null. Uncapped raw wall cost always remains separate; severe means C>2B and C-B>5s. CSV severe tests use exact decimal fractions. Both positive and negative raw differences with absolute value>5s are retained.

Quality uses objective sense, the same tolerance evaluated at BASE, lower incumbent/higher bound in minimization and the reverse in maximization; missing is worse than finite. Gap is 0 within tolerance of its second operand, 1 for missing/opposite signs, otherwise abs(a-b)/max(abs(a),abs(b)). Final gap compares objective/bound; primal and dual reference gaps compare each to the known feasible reference. All changed fields and all directional improvements/deteriorations are retained, including outside paired limits. Missing, zero and nonfinite parser outputs are not conflated.

Full outcomes and source-bound noise

| Class | BASE | CAND |
|---|---:|---:|
| error | 7 | 7 |
| limit | 802 | 802 |
| solved | 796 | 796 |
| unverified | 0 | 0 |
| wrong | 4 | 4 |

Each arm has 6 kills. No class flip, gain/loss or borderline flip occurs between fresh arms. The raw full SGM is `[13.300173330936163, 13.297375094425991]`, ratio `0.9997896090193303`; raw common 796 SGM is `[2.2501113407105215, 2.2488259329071902]`, ratio `0.9994287359118303`. CSV full SGM is `[13.292282809978174, 13.289298538728387]`, and common 796 SGM is `[2.2464873823508658, 2.2451172987198333]`.

| Exact selector | Names | Common FINISHED | CSV full ratio | CSV common ratio |
|---|---:|---:|---:|---:|
| Full | 1609 | 796 | 0.999775488432465 | 0.999390121822274 |
| Boolean | 55 | 14 | 1.000455592320725 | 1.00262167619428 |
| Grid | 6 | 2 | 1 | 1 |
| Binary aliases | 57 | 16 | 0.9992877027473838 | 0.9971650411847677 |
| Integer quadratic | 15 | 15 | 1.005141103180657 | 1.005141103180657 |
| Integer energy | 6 | 4 | 1.005252950779634 | 1.034142811607271 |
| Reflection | 6 | 1 | 1.00646343021275 | 1.161290322580645 |
| JC04 original | 9 | 3 | 1.000824755060617 | 1.002678145828912 |

Each selector was read from its original predeclared names and checked against retained preparation and impact-plan bindings, rather than inferred from count or outcomes. JC04 removes only the declared .nl suffix to join original names. All full and common raw/CSV SGM values and names are in `tables/source-bound-noise.json`; exact cohort declarations and their hashes are under `inputs/cohorts/` and `inputs/cohorts.json`. The cohorts include structural/refusal coverage, not proof of activation. Reflection has only one common finish; its ratio has no aggregate representativeness claim. Near-one full noise does not replace a cohort-specific observation or explain its quality.

Uncapped costs, processes and inherited canaries

All 1609 precise wall pairs were scanned, regardless of class. There is no severe slowdown and no absolute wall delta>5s. The largest increase is cvxnonsep_pcon40 at +1.8313920709770173s; the largest decrease is pinene100 at -2.164454340003431s. Both empty exception tables are retained explicitly.

Each arm records 1601 nonkilled rc0, two nonkilled rc255, and six killed rc-9. Five rc0 records are unsupported-reader errors, so a zero process return does not establish a solve. The same six kill identities occur in accepted old-to-b4 CAND. Every kill remains limited with null status/objective/bound/nodes and a retained exported tail. The hard watchdog is 1.5*60+30=120s.

| Kill | BASE wall | CAND wall |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.07404325995594 | 120.07274947385304 |
| acopf_caseactivsg25k_qcqp | 120.14109435584396 | 120.17898530396633 |
| arki0018 | 120.02464628592134 | 120.02379235485569 |
| parabol_p | 120.01867610402405 | 120.01874907012098 |
| radar-3000-10-a-8_lat_7 | 120.01547444798052 | 120.0152014058549 |
| saa_2 | 120.23195214685984 | 120.25102321710438 |

The four wrong names and seven error names in each fresh arm match both accepted old-to-b4 arms. Every status/objective/bound/node/rc/kill canary tuple equals old-to-b4 CAND; clocks differ and are retained. `tables/inherited-wrong-errors.json` compares each new arm with each old arm, including literal tail differences and every changed field. Error tails agree after replacing only run/arm settings paths and progress-clock columns including their padding. Original tails remain byte-exact in the raw files; normalization does not replace evidence.

| Wrong/error | Class | BASE native status | Objective | Bound | Nodes | rc / kill |
|---|---|---|---:|---:|---:|---|
| ann_compressor_tanh | error | null | null | null | null | 0 / False |
| ann_cumene_tanh | error | null | null | null | null | 0 / False |
| ann_fermentation_tanh | error | null | null | null | null | 0 / False |
| ann_peaks_tanh | error | null | null | null | null | 0 / False |
| batchs201210m | error | null | 2295891.0 | 2287345.0 | null | 255 / False |
| emfl050_5_5 | wrong | optimal | 18.9135980590373 | 18.9135980590373 | 1.0 | 0 / False |
| ex7_3_5 | wrong | optimal | 1.20596419925727 | 1.20596419925727 | 6695.0 | 0 / False |
| fuzzy | error | null | null | null | null | 0 / False |
| hybriddynamic_fixedcc | wrong | optimal | 1.47352686807125 | 1.47352686807125 | 1.0 | 0 / False |
| hybriddynamic_varcc | wrong | optimal | 1.53587537971815 | 1.53587537971815 | 1273.0 | 0 / False |
| wastewater12m2 | error | null | 2354.342 | 693.0847 | null | 255 / False |

The four wrong flags retain the accepted numerical/reference-conflict context; this intake adds no reference override, exact returned-point reconstruction or claim of repaired correctness. The tanh cases and fuzzy remain unsupported reader paths. batchs201210m and wastewater12m2 retain LPERROR-6/rc255, not a normal limit: last LP/node contexts and truncated diagnostics remain raw evidence. Reuse the accepted diagnostic/source qualification, without repeating or broadening it. The prior ROOT judgment under inputs/old-to-b4 is historical: its then-pending move/authorization statements do not override the current actual transition receipt.

Each arm has 13 null native statuses, 179 null objectives, 71 null bounds and 13 null node/solver-time values. There is no unbounded/inf_or_unbd/memory-limit status and no nonfinite numeric JSON field. parse_scip maps nonfinite/native abs(value)>=1e20 to null, so the artifact cannot recover each original infinity or token. No complete native stdout, unexported feasible point, physical binary hash, remote cache read or exact point feasibility proof is claimed.

Historical comparison against accepted old-to-b4 CAND

Both fresh arms lose blend480 and fo8 versus the earlier b4 CAND. Both old finishes exceed 55 s and are borderline; no other historical class flip occurs. Their incumbent remains unchanged while the proof is incomplete. The complete historical nonclock changes and all affected tuples appear in `tables/historical-b4-comparison.json`. That earlier CAND is context, never this self BASE, current noise or an extra control observation. Timing/load/algorithmic causes remain unknown.

| Instance | Observation | Class/status | Wall | Objective | Bound | Nodes |
|---|---|---|---:|---:|---:|---:|
| blend480 | old b4 CAND | solved/optimal | 59.2488992549479 | 9.2266004024255 | 9.2266004024255 | 7357.0 |
| blend480 | fresh BASE | limit/time_limit | 60.044306232826784 | 9.2266004024255 | 9.65118524015882 | 6712.0 |
| blend480 | fresh CAND | limit/time_limit | 60.043443286791444 | 9.2266004024255 | 9.68659521915597 | 6657.0 |
| fo8 | old b4 CAND | solved/optimal | 58.83808270981535 | 22.3818959431557 | 22.3818959431557 | 65082.0 |
| fo8 | fresh BASE | limit/time_limit | 60.10289524705149 | 22.3818959431557 | 19.7327189859988 | 59897.0 |
| fo8 | fresh CAND | limit/time_limit | 60.05716323503293 | 22.3818959431557 | 19.6394872264027 | 59571.0 |

Paired-limit quality and every directional change

Of 802 paired limits, 759 have a finite known feasible reference. Incumbents remain 634/634. Final gaps `[0.6497647016265745, 0.6498011098895625]`, primal-reference gaps `[0.32907487068793617, 0.32921810441922383]` and dual-reference gaps `[0.5131596662683439, 0.5131343579480265]`. Incumbent better/worse/same/missing-both counts are `{'better': 1, 'missing': 168, 'same': 628, 'worse': 5}`; bound counts are `{'better': 61, 'missing': 60, 'same': 607, 'worse': 74}`. Five worse incumbents and 74 worse bounds overlap on tln12/tls5: 77 paired-limit cases have at least one deterioration. One incumbent and 61 bounds improve. These changes have unknown causes; near-one timing does not explain them.

The following table includes every directional improvement and deterioration across every class. Values stay in original objective sense; +1 means better, -1 worse,0 same within tolerance, null missing in both. Exact tuples, times, nodes, classes and margins remain in the linked complete machine-readable rows.

| Instance | Incumbent BASE → CAND | Inc direction | Bound BASE → CAND | Bound direction | Paired limit |
|---|---|---:|---|---:|---|
| autocorr_bern20-15 | -5960.0 → -5960.0 | 0 | -8158.0 → -8182.0 | -1 | True |
| autocorr_bern30-08 | -2952.0 → -2952.0 | 0 | -6073.6 → -6030.0 | 1 | True |
| autocorr_bern35-35fix | 0.0 → 0.0 | 0 | -297516.0 → -299085.333333334 | -1 | True |
| autocorr_bern40-05 | -936.0 → -936.0 | 0 | -1381.61414141414 → -1382.73435114815 | -1 | True |
| autocorr_bern40-30 | 0.0 → 0.0 | 0 | -792704.000000001 → -773509.333333335 | 1 | True |
| autocorr_bern40-40 | 0.0 → 0.0 | 0 | -784159.111111108 → -753657.777777775 | 1 | True |
| autocorr_bern45-05 | -1064.0 → -1064.0 | 0 | -1720.88245764388 → -1714.67553191489 | 1 | True |
| autocorr_bern45-11 | -11564.0 → -10808.0 | -1 | -64244.5333333334 → -64244.5333333334 | 0 | True |
| autocorr_bern50-06 | -2128.0 → -2128.0 | 0 | -5680.75 → -5688.23327982878 | -1 | True |
| ball_mk4_10 | null → null | null | 19.5680179912353 → 19.6448400442676 | 1 | True |
| blend480 | 9.2266004024255 → 9.2266004024255 | 0 | 9.65118524015882 → 9.68659521915597 | -1 | True |
| blend718 | 7.3936 → 7.3936 | 0 | 13.1624854387116 → 13.1564651046854 | 1 | True |
| btest14 | -59.8174982378174 → -59.8174982378174 | 0 | -71.3422388151855 → -71.3139195244221 | 1 | True |
| casctanks | 9.16347696670124 → 9.16347696670124 | 0 | -15.5301483160471 → -15.3956879409044 | 1 | True |
| cesam2log | 0.507960354544138 → 0.507960354544138 | 0 | -419.193007325132 → -419.253537486219 | -1 | True |
| chain50 | 5.07226148142917 → 5.07226148142917 | 0 | -98.4164552183135 → -99.0404063290762 | -1 | True |
| chimera_selby-c8-onc8-02 | 148.697002863295 → 148.697002863295 | 0 | 195.058157276995 → 195.958157276996 | -1 | True |
| color_lab3_4x0 | 68.875 → 68.875 | 0 | 15.7552521460936 → 15.7387810242068 | -1 | True |
| crossdock_15x7 | 15069.0 → 15069.0 | 0 | 3514.56255268704 → 3512.52430960716 | -1 | True |
| crudeoil_li01 | 5120.85127379828 → 5120.85127379828 | 0 | 5198.7840636889 → 5198.13457472612 | 1 | True |
| crudeoil_li06 | 3345.00000075998 → 3265.0000014724 | -1 | 3375.0 → 3375.0 | 0 | True |
| crudeoil_pooling_ct1 | 213690.557640673 → 213690.557640673 | 0 | 103746.423494276 → 103770.171004252 | 1 | True |
| cvxnonsep_nsig40 | 136.872602543795 → 136.872602543795 | 0 | 104.820382287364 → 104.839635060223 | 1 | True |
| edgecross10-080 | 1037.0 → 1037.0 | 0 | 964.5 → 966.0 | 1 | True |
| edgecross14-156 | 4683.0 → 4683.0 | 0 | 3421.33333333333 → 3416.45380294089 | -1 | True |
| ex5_2_5 | -3500.00004262675 → -3500.00004262675 | 0 | -4147.5010491404 → -4146.78572473781 | 1 | True |
| ex5_3_3 | 3.23401820610108 → 3.23401820610108 | 0 | 2.53864474227345 → 2.53892404790792 | 1 | True |
| ex6_1_3 | -0.352497811193383 → -0.352497811193383 | 0 | -1.55851492742278 → -1.55738849672773 | 1 | True |
| ex6_2_12 | 0.289194387512073 → 0.289194387512073 | 0 | -10.0159569676694 → -10.019542748472 | -1 | True |
| ex6_2_13 | -0.216209446872212 → -0.216209446872212 | 0 | -13.0243369673839 → -13.0386815623242 | -1 | True |
| ex6_2_14 | -0.69535818938297 → -0.69535818938297 | 0 | -8.88699894002761 → -8.84535580855814 | 1 | True |
| ex6_2_7 | -0.160848104119242 → -0.160848104119242 | 0 | -8.12334949555201 → -8.01005538516281 | 1 | True |
| ex7_2_1 | 1227.22570046018 → 1227.22570046018 | 0 | 1136.31392864213 → 1136.14509581928 | -1 | True |
| ex8_4_2 | 0.48515158646921 → 0.48515158646921 | 0 | 0.294124212658481 → 0.2936162506399 | -1 | True |
| ex8_5_2 | -2.15020450450541e-08 → -2.15020450450541e-08 | 0 | -9.90520633394084 → -9.9130049150635 | -1 | True |
| faclay20h | 18643.0 → 18643.0 | 0 | 7248.5 → 7702.5 | 1 | True |
| flay05h | 64.4980556132554 → 64.4980556132554 | 0 | 54.381504991691 → 54.1321295917559 | -1 | True |
| flay06h | 66.9327952454457 → 66.9327952454457 | 0 | 49.8180149633495 → 49.7709609597613 | -1 | True |
| flay06m | 66.9327952756937 → 66.9327952756937 | 0 | 57.9124889373052 → 57.9392337339251 | 1 | True |
| fo7 | 20.7298231996821 → 20.7298231996821 | 0 | 15.7646044640329 → 15.6322074934818 | -1 | True |
| fo8 | 22.3818959431557 → 22.3818959431557 | 0 | 19.7327189859988 → 19.6394872264027 | -1 | True |
| fo8_ar25_1 | 28.0451806189038 → 28.0451806189038 | 0 | 22.0642473899629 → 22.083146990438 | 1 | True |
| fo8_ar2_1 | 30.3406086620092 → 30.3406086620092 | 0 | 26.9473570457293 → 26.0693356983874 | -1 | True |
| fo9 | 30.0931355277518 → 30.0931355277518 | 0 | 11.3547544518505 → 11.2375339456962 | -1 | True |
| fo9_ar25_1 | 32.6794866910992 → 32.6794866910992 | 0 | 23.0123629111583 → 23.0079560519742 | -1 | True |
| fo9_ar3_1 | 32.6666639097067 → 32.6666639097067 | 0 | 20.9926897504077 → 20.9777795557787 | -1 | True |
| gabriel01 | 40.6862359833949 → 40.6862359833949 | 0 | 46.9863392517921 → 47.0561180081476 | -1 | True |
| gabriel02 | 28.0346235713274 → 28.0346235713274 | 0 | 46.608259268607 → 46.5996439120828 | 1 | True |
| gams02 | 90863246.9668317 → 90863246.9668317 | 0 | 2660502.63403732 → 2633568.02050966 | -1 | True |
| heatexch_spec3 | 64209.838045873 → 64209.838045873 | 0 | 54438.8263795335 → 54532.4480726497 | 1 | True |
| hydroenergy1 | 209721.013275884 → 209721.013275884 | 0 | 210853.494070604 → 210878.154948389 | -1 | True |
| ising2_5-300_5555 | 7207598.0 → 7460093.0 | 1 | 10841386.8681034 → 10841386.8681034 | 0 | True |
| kall_circles_c6a | 2.11171530766555 → 2.11171530766555 | 0 | 0.815110702540647 → 0.809024719633626 | -1 | True |
| kall_circles_c6b | 2.15826014676347 → 2.15826014676347 | 0 | 0.966270275668704 → 0.956010636919968 | -1 | True |
| kall_circles_c7a | 2.66281198001553 → 2.66281198001553 | 0 | 1.78192227949787 → 1.77315970272913 | -1 | True |
| kall_congruentcircles_c71 | 1.96631431258881 → 1.96631431258881 | 0 | 0.114379655507084 → 0.127960179666732 | 1 | True |
| kall_diffcircles_10 | 15.8103082721739 → 15.8103082721739 | 0 | 6.36150691781531 → 6.33204077024574 | -1 | True |
| kall_diffcircles_9 | 15.2970765784212 → 15.2970765784212 | 0 | 8.23079541788695 → 8.20152013540767 | -1 | True |
| kport20 | 32.534749578181 → 32.534749578181 | 0 | 29.9188321454916 → 29.9294954738046 | 1 | True |
| kriging_peaks-full100 | -2.63751238152477 → -2.63751238152477 | 0 | -3.94096875187324 → -3.96576439076298 | -1 | True |
| kriging_peaks-full200 | -3.89019880398422 → -3.89019880398422 | 0 | -34.3376486050743 → -35.1053470084308 | -1 | True |
| kriging_peaks-red030 | -1.58658792830063 → -1.58658792830068 | 0 | -1.58873894327047 → -1.58789403808023 | 1 | True |
| kriging_peaks-red050 | -1.15658992098952 → -1.15658992098952 | 0 | -1.19196462669418 → -1.18171004786535 | 1 | True |
| kriging_peaks-red200 | -3.74467021048236 → -3.74467021048236 | 0 | -127.538217755156 → -115.053356180473 | 1 | True |
| maxmin | -0.358109080666833 → -0.358109080666833 | 0 | -0.623048300268868 → -0.623253840089542 | -1 | True |
| multiplants_mtg1c | 667.414585821818 → 667.414585821818 | 0 | 7353.87183412725 → 7340.32582714559 | 1 | True |
| multiplants_stg1 | null → null | null | 7026.88294837371 → 7021.79709728471 | 1 | True |
| multiplants_stg1a | null → null | null | 5577.98041483413 → 5572.13895040781 | 1 | True |
| multiplants_stg1b | 265.190719433507 → 265.190719433507 | 0 | 12562.6469892377 → 12581.6643992775 | -1 | True |
| ndcc15 | null → null | null | 71.2216921741714 → 71.2598990152006 | 1 | True |
| no7_ar4_1 | 98.5184017250946 → 98.5184017250946 | 0 | 77.0624843836684 → 77.3579428306961 | 1 | True |
| no7_ar5_1 | 90.6226714642118 → 90.6226714642118 | 0 | 77.7098481621529 → 77.6914190537403 | -1 | True |
| o7 | 149.037619277573 → 149.037619277573 | 0 | 76.7183305690959 → 76.8059776185384 | 1 | True |
| o7_ar25_1 | 140.411953389848 → 140.411953389848 | 0 | 99.5532816142453 → 99.4936750557878 | -1 | True |
| o7_ar3_1 | 137.931838980638 → 137.931838980638 | 0 | 99.0668962993862 → 99.1883393702246 | 1 | True |
| o7_ar4_1 | 136.731308515633 → 136.731308515633 | 0 | 84.3366660132454 → 84.3686191526327 | 1 | True |
| o7_ar5_1 | 116.945840949716 → 116.945840949716 | 0 | 76.7917496352446 → 76.6811036962127 | -1 | True |
| o8_ar4_1 | 261.096720798046 → 261.096720798046 | 0 | 130.034173218048 → 129.499028564173 | -1 | True |
| pb302075 | 4629786.0 → 4732151.0 | -1 | 458026.875346885 → 458026.875346885 | 0 | True |
| pb302095 | 5973778.0 → 5973778.0 | 0 | 1842919.16954717 → 1827485.63988093 | -1 | True |
| pb351595 | 7028647.0 → 7028647.0 | 0 | 1137660.18238144 → 1137347.13216531 | -1 | True |
| pindyck | -1170.48628543615 → -1170.48628543615 | 0 | -1816.80302830057 → -1816.27798389829 | 1 | True |
| pointpack14 | 0.121179237840553 → 0.121179237840553 | 0 | 0.299319500167035 → 0.299446011733024 | -1 | True |
| polygon100 | -0.751840293552297 → -0.751840293552297 | 0 | -42.8705848271764 → -42.8970465295387 | -1 | True |
| polygon50 | -0.752581447261166 → -0.752581447261166 | 0 | -15.547931036174 → -15.778701156826 | -1 | True |
| pooling_digabel18 | -689.160600573292 → -689.160601163279 | 0 | -695.004445356678 → -694.867214280146 | 1 | True |
| powerflow0009p | 5296.68620131645 → 5296.68620131645 | 0 | 2387.94431289732 → 2386.11641811231 | -1 | True |
| powerflow0014r | 8082.58168509169 → 8082.58168509169 | 0 | 8069.20088466434 → 8070.30284791119 | 1 | True |
| powerflow0030r | 576.893409506602 → 576.893409506602 | 0 | 571.895944184907 → 571.822509140257 | -1 | True |
| procurement1mot | 287.971555182619 → 287.971555182619 | 0 | 1855.74746742721 → 1856.51618877575 | -1 | True |
| product | -2133.23720906511 → -2133.23720906511 | 0 | -2185.50768777925 → -2185.9756220977 | -1 | True |
| qap | 421298.0 → 421298.0 | 0 | 36.0 → 363.333333333333 | 1 | True |
| qspp_0_10_0_1_10_1 | 621.0 → 621.0 | 0 | 364.939193524219 → 359.617384315088 | -1 | True |
| qspp_0_14_0_1_10_1 | 1426.0 → 1426.0 | 0 | 338.875702272552 → 330.849577338977 | -1 | True |
| qspp_0_15_0_1_10_1 | 1595.0 → 1595.0 | 0 | 312.38539009832 → 368.637849114115 | 1 | True |
| routingdelay_bigm | 148.02372 → 148.02372 | 0 | 142.672662666386 → 142.657989810992 | -1 | True |
| rsyn0820m02hfsg | 1092.09113597144 → 1092.09113597144 | 0 | 1297.5540073749 → 1298.24897726346 | -1 | True |
| rsyn0820m03hfsg | 2026.61918185186 → 2026.61918185186 | 0 | 2884.47404182588 → 2841.79092598995 | 1 | True |
| rsyn0820m04hfsg | 2421.1568095947 → 2421.1568095947 | 0 | 2945.55360944798 → 2944.66145458999 | 1 | True |
| rsyn0820m04m | 2450.77292151184 → 2450.77292151184 | 0 | 2752.97737214372 → 2741.23680904237 | 1 | True |
| rsyn0830m03hfsg | 1543.06129342823 → 1543.06129342823 | 0 | 1727.13695341125 → 1725.72209286507 | 1 | True |
| rsyn0830m04hfsg | 2514.96663909299 → 2514.96663909299 | 0 | 2806.91920707635 → 2807.45590015187 | -1 | True |
| rsyn0840m02hfsg | 730.313157912586 → 730.313157912586 | 0 | 844.17065156579 → 839.151099724465 | 1 | True |
| rsyn0840m03hfsg | 2702.57703093584 → 2702.57703093584 | 0 | 3113.91935064224 → 3103.26104274214 | 1 | True |
| rsyn0840m04hfsg | 2522.82642391129 → 2522.82642391129 | 0 | 4016.22282024378 → 4029.76993120332 | -1 | True |
| sfacloc1_2_90 | 17.9749585973185 → 17.9749585973185 | 0 | 2.26591157087612 → 2.32925712481904 | 1 | True |
| sfacloc1_3_90 | 11.6688364149794 → 11.6688364149794 | 0 | 1.45444973530247 → 1.47887412116418 | 1 | True |
| sfacloc1_4_95 | 11.184110574947 → 11.184110574947 | 0 | 0.0159230898718287 → 0.0213776030305956 | 1 | True |
| sfacloc2_3_80 | 11.3171648514974 → 11.3171648514974 | 0 | 5.48351627843797 → 5.52153425252852 | 1 | True |
| sonet25v5 | 9255176.0 → 9255176.0 | 0 | 6284472.96175774 → 6270968.38429276 | -1 | True |
| st_e35 | 64868.075283196 → 64868.075283196 | 0 | 59571.2669347015 → 59586.2545829955 | 1 | True |
| steenbrf | 282.678055446764 → 282.678055446764 | 0 | 267.095427421042 → 267.021653152789 | -1 | True |
| supplychainp1_022020 | 1889585.04978652 → 1889585.04978652 | 0 | 1435524.39216697 → 1412426.67677296 | -1 | True |
| syn20m04hfsg | 3531.01063061728 → 3531.01063061728 | 0 | 3775.52625221944 → 3779.52625183954 | -1 | True |
| syn30m03hfsg | 654.155175464019 → 654.155175464019 | 0 | 728.293623362021 → 729.466826119795 | -1 | True |
| syn30m04hfsg | 863.723645752977 → 863.723645752977 | 0 | 966.360363179077 → 966.747018713487 | -1 | True |
| syn40m03hfsg | 345.169393700952 → 345.169393700952 | 0 | 694.374846597555 → 694.048232660218 | 1 | True |
| syn40m04hfsg | 857.845577780566 → 857.845577780566 | 0 | 1378.70133753622 → 1372.41324288874 | 1 | True |
| tln12 | 98.5 → 101.5 | -1 | 63.9585762037295 → 63.8309677428545 | -1 | True |
| tls5 | 10.7 → 10.8 | -1 | 5.76143981050842 → 5.70682511248103 | -1 | True |
| tls6 | 17.5 → 17.5 | 0 | 4.51528753900104 → 4.50500446253659 | -1 | True |
| topopt-zhou-rozvany_75 | null → null | null | 119.669068036044 → 119.693006048478 | 1 | True |
| torsion50 | -0.418087637947144 → -0.418087637947144 | 0 | -0.727871559865859 → -0.723490002908977 | 1 | True |
| transswitch0009r | 5296.68620220464 → 5296.68620220464 | 0 | 4097.98835963042 → 4096.52798575507 | -1 | True |
| tspn05 | 191.25519342285 → 191.25519342285 | 0 | 150.003742545111 → 149.983093086592 | -1 | True |
| tspn12 | 262.647351087088 → 262.647351087088 | 0 | 52.7081755769408 → 52.5638196323596 | -1 | True |
| wastewater11m1 | 2127.11538163656 → 2127.11538163656 | 0 | 1902.3472822957 → 1902.91522534502 | 1 | True |
| wastewater11m2 | 2707.75520946641 → 2707.75520946641 | 0 | 1450.50450782489 → 1451.27769670008 | 1 | True |
| wastewater12m1 | 1201.03845773761 → 1201.03845773761 | 0 | 1149.93208724984 → 1149.81543856983 | -1 | True |
| wastewater14m1 | 513.000865570002 → 513.000865570002 | 0 | 422.204760389957 → 422.103610501203 | -1 | True |
| wastewater14m2 | 800.644439948862 → 800.644439948862 | 0 | 450.372180628022 → 450.09348242072 | -1 | True |
| water4 | 950.856936046544 → 950.856936046544 | 0 | 451.879205383695 → 451.725642421266 | -1 | True |
| waterno2_12 | 2675.42410037253 → 2675.42410037253 | 0 | 280.46052775363 → 285.740042668496 | 1 | True |
| watersbp | 1922.1661593146 → 1922.1661593146 | 0 | 88.0606858124643 → 88.2222346519056 | 1 | True |
| watersym2 | 1089.26408162527 → 1089.26408162527 | 0 | 695.81995329327 → 699.571306849888 | 1 | True |
| waterund25 | 410.635392088631 → 410.635392088631 | 0 | 395.518854103161 → 395.193556643382 | -1 | True |
| waterund27 | 556.675160882589 → 556.675160882589 | 0 | 513.502685777564 → 513.188739993865 | -1 | True |
| waterund28 | 1812.17029561451 → 1812.17029561451 | 0 | 1709.27527102028 → 1713.28312294623 | 1 | True |
| waterz | 948.390945606173 → 948.390945606173 | 0 | 101.048029276715 → 100.919911436184 | -1 | True |

Own BASE and custody

The derived cache key is `e8e8b327e3606675`. Expected source.json is `{'measured': '2026-10-31T18:42:46.409434', 'run': '/local/scratch/a/sgusev/minlp-bench-data/runs/41243606306-scip-full'}`. This is the measured harness successful fresh-write contract, independently bound to the own BASE artifact; no SSH cache-file read occurred. The cache measured string is run.finished, a naive host run completion value, not an exported BASE finish.

Canonical BASE raw-object SHA256 `836656d868ea40e56ae7ce7eca631372bb0a1f292aa6047b78f525537ef696dc`; original-order BASE lines with final LF `5776632c68f369a912047dd8947fb388078e987c8c87dad82dfe6f63374d43d6`; BASE/reference CSV `855f2e22737ab8e486e6909c69ab3c770b09b4c66082ed93b796a9288bf4b4a7`. Definitions, actual canonical files, exact cache-key object and origin are in `tables/own-BASE-descriptor.json`. Later reuse requires exact source/profile/origin and both raw/CSV identities; this author has not accepted or frozen that origin.

Fresh calculator SHA256 `a95e3424077b43da82ea72eb82c651b1acda3c0ec134da1769ac37c8222dac20`. `tables/calculation-binding.json` binds every captured input and formula; `calculator-output.json` retains its output. The independently rebuilt CSV matches every byte of the original CSV; summary matches within 1e-12 only for floating aggregates. Every report table row, count and SGM was reconciled. Original GitHub workflow records and all progress tuples reconcile. No old calculator, checker, solver, diagnostic program or scientific script was executed.

Readiness remains separate: SOURCE is the pre-existing bounded ROOT acceptance of exact b4; practical baseline is moved with this fresh self completed but not accepted/frozen; activation of prepared features is not established by empty-option self data; DATA is PRELIMINARY_UNACCEPTED pending two official complete independent NEW-run reviews and ROOT adoption; performance is descriptive self variation, with no speed or feature recommendation. No shared report, ledger, pins, baseline refs, PRs or runtimes were changed. No child was authorized or created.

All 476 protected originals are byte-exact and unstaged, checked at capture and handoff. Final dependencies are Python 3 stdlib and retained exact inputs, not native solver builds. Cleanup is limited to this private directory’s generated bytecode and empty disposable diagnostics; the exact cleanup receipt and per-file custody manifest bind retained evidence.

Every exact cohort row

Boolean

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| autocorr_bern20-03 | solved/optimal | solved/optimal | 0.031925202114507556/0.03210574807599187 | -72.0/-72.0 | -72.0/-72.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern20-05 | solved/optimal | solved/optimal | 1.9675334640778601/1.9666543290950358 | -416.0/-416.0 | -416.0/-416.0 | 1400.0/1400.0 | 0,False/0,False |
| autocorr_bern20-10 | solved/optimal | solved/optimal | 21.39071143604815/21.495823563076556 | -2936.0/-2936.0 | -2936.0/-2936.0 | 3630.0/3630.0 | 0,False/0,False |
| autocorr_bern20-15 | limit/time_limit | limit/time_limit | 60.05292225209996/60.05387698090635 | -5960.0/-5960.0 | -8158.0/-8182.0 | 4047.0/3884.0 | 0,False/0,False |
| autocorr_bern25-03 | solved/optimal | solved/optimal | 0.03203704487532377/0.03204062208533287 | -92.0/-92.0 | -92.0/-92.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern25-06 | solved/optimal | solved/optimal | 36.41555269085802/36.46888659498654 | -960.0/-960.0 | -960.0/-960.0 | 16929.0/16929.0 | 0,False/0,False |
| autocorr_bern25-13 | limit/time_limit | limit/time_limit | 60.09590904810466/60.06431362195872 | -8056.0/-8056.0 | -14919.0/-14919.0 | 786.0/799.0 | 0,False/0,False |
| autocorr_bern25-19 | limit/time_limit | limit/time_limit | 60.106458120048046/60.10675978800282 | -14304.0/-14304.0 | -47088.0/-47088.0 | 48.0/49.0 | 0,False/0,False |
| autocorr_bern25-25 | limit/time_limit | limit/time_limit | 60.0969142629765/60.09527811896987 | -8836.0/-8836.0 | -53934.5000000005/-53934.5000000005 | 17.0/17.0 | 0,False/0,False |
| autocorr_bern30-04 | solved/optimal | solved/optimal | 5.521711671026424/5.37237343005836 | -324.0/-324.0 | -324.0/-324.0 | 2083.0/2083.0 | 0,False/0,False |
| autocorr_bern30-08 | limit/time_limit | limit/time_limit | 60.070135853020474/60.047407136065885 | -2952.0/-2952.0 | -6073.6/-6030.0 | 3472.0/3715.0 | 0,False/0,False |
| autocorr_bern30-15 | limit/time_limit | limit/time_limit | 60.10304558300413/60.098763808142394 | -14636.0/-14636.0 | -53641.3333333333/-53641.3333333333 | 30.0/30.0 | 0,False/0,False |
| autocorr_bern30-23 | limit/time_limit | limit/time_limit | 60.110146737191826/60.12070022895932 | 0.0/0.0 | -178525.750566896/-178525.750566896 | 4.0/4.0 | 0,False/0,False |
| autocorr_bern30-30 | limit/time_limit | limit/time_limit | 60.151924803853035/60.151199197163805 | -4475.0/-4475.0 | -162380.0/-162380.0 | 2.0/2.0 | 0,False/0,False |
| autocorr_bern35-04 | solved/optimal | solved/optimal | 12.33204580610618/12.383088642032817 | -384.0/-384.0 | -384.0/-384.0 | 2563.0/2563.0 | 0,False/0,False |
| autocorr_bern35-09 | limit/time_limit | limit/time_limit | 60.060237606056035/60.07081926497631 | -4828.0/-4828.0 | -15700.0/-15700.0 | 579.0/567.0 | 0,False/0,False |
| autocorr_bern35-18 | limit/time_limit | limit/time_limit | 60.14297019899823/60.107599216047674 | -5768.0/-5768.0 | -180516.888888889/-180516.888888889 | 6.0/6.0 | 0,False/0,False |
| autocorr_bern35-26 | limit/time_limit | limit/time_limit | 60.219947108998895/60.200019386131316 | -37728.0/-37728.0 | -395873.084399206/-395873.084399206 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern35-35fix | limit/time_limit | limit/time_limit | 60.190509936073795/60.20628387806937 | 0.0/0.0 | -297516.0/-299085.333333334 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern40-05 | limit/time_limit | limit/time_limit | 60.063100047875196/60.05860910494812 | -936.0/-936.0 | -1381.61414141414/-1382.73435114815 | 14778.0/14481.0 | 0,False/0,False |
| autocorr_bern40-10 | limit/time_limit | limit/time_limit | 60.06192852300592/60.07168138003908 | -7816.0/-7816.0 | -31296.0/-31296.0 | 211.0/213.0 | 0,False/0,False |
| autocorr_bern40-20 | limit/time_limit | limit/time_limit | 60.15319556905888/60.14914000686258 | -8208.0/-8208.0 | -349381.338096314/-349381.338096314 | 2.0/2.0 | 0,False/0,False |
| autocorr_bern40-30 | limit/time_limit | limit/time_limit | 60.256668392103165/60.249316615983844 | 0.0/0.0 | -792704.000000001/-773509.333333335 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern40-40 | limit/time_limit | limit/time_limit | 60.260438511148095/60.26307816919871 | 0.0/0.0 | -784159.111111108/-753657.777777775 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern45-05 | limit/time_limit | limit/time_limit | 60.058111623860896/60.080738962162286 | -1064.0/-1064.0 | -1720.88245764388/-1714.67553191489 | 12777.0/12877.0 | 0,False/0,False |
| autocorr_bern45-11 | limit/time_limit | limit/time_limit | 60.10270738694817/60.09940245305188 | -11564.0/-10808.0 | -64244.5333333334/-64244.5333333334 | 45.0/44.0 | 0,False/0,False |
| autocorr_bern45-23 | limit/time_limit | limit/time_limit | 60.20908729406074/60.21595801296644 | 0.0/0.0 | -690091.333333332/-690091.333333332 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern45-34 | limit/time_limit | limit/time_limit | 60.31510156090371/60.29949036682956 | 0.0/0.0 | -2144484.0/-2144484.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern45-45 | limit/time_limit | limit/time_limit | 60.310565199004486/60.2958788650576 | 0.0/0.0 | -1880128.0/-1880128.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern50-06 | limit/time_limit | limit/time_limit | 60.04845794197172/60.07467136206105 | -2128.0/-2128.0 | -5680.75/-5688.23327982878 | 935.0/907.0 | 0,False/0,False |
| autocorr_bern50-13 | limit/time_limit | limit/time_limit | 60.093717999057844/60.1157921270933 | -14736.0/-14736.0 | -151132.0/-151132.0 | 6.0/6.0 | 0,False/0,False |
| autocorr_bern50-25 | limit/time_limit | limit/time_limit | 60.22563164005987/60.25054941489361 | 0.0/0.0 | -1226554.88888889/-1226554.88888889 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern50-38 | limit/time_limit | limit/time_limit | 60.44423704803921/60.35171475005336 | -2664.0/-2664.0 | -8708688.0/-8708688.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern50-50 | limit/time_limit | limit/time_limit | 60.39782573399134/60.40557373990305 | 0.0/0.0 | -6177600.0/-6177600.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern55-06 | limit/time_limit | limit/time_limit | 60.05507458909415/60.056891817832366 | -2288.0/-2288.0 | -6870.66076986077/-6870.66076986077 | 755.0/753.0 | 0,False/0,False |
| autocorr_bern55-14 | limit/time_limit | limit/time_limit | 60.10860111215152/60.109070152044296 | -20904.0/-20904.0 | -197762.2425305/-197762.2425305 | 3.0/3.0 | 0,False/0,False |
| autocorr_bern55-28 | limit/time_limit | limit/time_limit | 60.30772556690499/60.35334071516991 | 0.0/0.0 | -3058774.01791212/-3058774.01791212 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern55-41 | limit/time_limit | limit/time_limit | 60.45578189799562/60.45101541816257 | -3120.0/-3120.0 | -12678080.0/-12678080.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern55-55 | limit/time_limit | limit/time_limit | 60.553565400186926/60.57038160599768 | -5724.0/-5724.0 | -8900712.0/-8900712.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern60-08 | limit/time_limit | limit/time_limit | 60.060467335861176/60.06341884401627 | -6088.0/-6088.0 | -33188.1578947369/-33188.1578947369 | 156.0/157.0 | 0,False/0,False |
| autocorr_bern60-15 | limit/time_limit | limit/time_limit | 60.162820673082024/60.160663618007675 | -2993.38666666666/-2993.38666666666 | -296235.50958908/-296235.50958908 | 2.0/2.0 | 0,False/0,False |
| autocorr_bern60-30 | limit/time_limit | limit/time_limit | 60.31717193010263/60.35227988706902 | -1624.0/-1624.0 | -9600080.0/-9600080.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern60-45 | limit/time_limit | limit/time_limit | 60.606874586082995/60.61486049811356 | 0.0/0.0 | -18114432.0/-18114432.0 | 1.0/1.0 | 0,False/0,False |
| autocorr_bern60-60 | limit/time_limit | limit/time_limit | 60.75885419896804/60.80815329216421 | -6844.0/-6844.0 | -12980560.0/-12980560.0 | 1.0/1.0 | 0,False/0,False |
| hadamard_4 | solved/optimal | solved/optimal | 0.16442722105421126/0.16447336901910603 | 3.0/3.0 | 3.0/3.0 | 15.0/15.0 | 0,False/0,False |
| hadamard_5 | solved/optimal | solved/optimal | 2.2673508890438825/2.267514261882752 | 5.0/5.0 | 5.0/5.0 | 875.0/875.0 | 0,False/0,False |
| hadamard_6 | limit/time_limit | limit/time_limit | 60.09421008103527/60.09004711499438 | 4.0/4.0 | 105.824561403509/105.824561403509 | 200.0/200.0 | 0,False/0,False |
| hadamard_7 | limit/time_limit | limit/time_limit | 60.26003079791553/60.21392975607887 | 0.0/0.0 | 1444.00000000002/1444.00000000002 | 1.0/1.0 | 0,False/0,False |
| hadamard_8 | limit/time_limit | limit/time_limit | 61.362943682819605/61.41419681394473 | 0.0/0.0 | 20160.000000001/20160.000000001 | 1.0/1.0 | 0,False/0,False |
| hadamard_9 | limit/time_limit | limit/time_limit | 104.85921501205303/104.57349916896783 | 0.0/0.0 | null/null | 0.0/0.0 | 0,False/0,False |
| sporttournament06 | solved/optimal | solved/optimal | 0.0641202770639211/0.06401916197501123 | 12.0/12.0 | 12.0/12.0 | 1.0/1.0 | 0,False/0,False |
| sporttournament08 | solved/optimal | solved/optimal | 0.3144804409239441/0.3644779180176556 | 24.0/24.0 | 24.0/24.0 | 1.0/1.0 | 0,False/0,False |
| sporttournament10 | solved/optimal | solved/optimal | 0.31438483810052276/0.3143706398550421 | 44.0/44.0 | 44.0/44.0 | 7.0/7.0 | 0,False/0,False |
| sporttournament12 | solved/optimal | solved/optimal | 0.31441411213018/0.3143044011667371 | 68.0/68.0 | 68.0/68.0 | 3.0/3.0 | 0,False/0,False |
| sporttournament16 | solved/optimal | solved/optimal | 0.6653002598322928/0.6650399309583008 | 130.0/130.0 | 130.0/130.0 | 7.0/7.0 | 0,False/0,False |

Grid

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| graphpart_clique-20 | solved/optimal | solved/optimal | 0.9155252231284976/0.9151890489738435 | 147.0/147.0 | 147.0/147.0 | 111.0/111.0 | 0,False/0,False |
| graphpart_clique-30 | solved/optimal | solved/optimal | 9.480421687010676/9.47635735408403 | 495.0/495.0 | 495.0/495.0 | 384.0/384.0 | 0,False/0,False |
| graphpart_clique-40 | limit/time_limit | limit/time_limit | 60.10209252592176/60.10097179398872 | 1501.0/1501.0 | 694.75/694.75 | 615.0/613.0 | 0,False/0,False |
| graphpart_clique-50 | limit/time_limit | limit/time_limit | 60.10259217210114/60.101868516998366 | 3068.0/3068.0 | 776.5/776.5 | 442.0/441.0 | 0,False/0,False |
| graphpart_clique-60 | limit/time_limit | limit/time_limit | 60.102870929054916/60.12361414800398 | 6764.0/6764.0 | 767.127071757927/767.127071757927 | 146.0/146.0 | 0,False/0,False |
| graphpart_clique-70 | limit/time_limit | limit/time_limit | 60.11687960801646/60.11719007091597 | 12321.0/12321.0 | 688.869132473884/688.869132473884 | 126.0/126.0 | 0,False/0,False |

Binary aliases

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| chimera_k64ising-01 | solved/optimal | solved/optimal | 25.455812328960747/25.266240214928985 | 24.3/24.3 | 24.3/24.3 | 11.0/11.0 | 0,False/0,False |
| chimera_k64ising-02 | solved/optimal | solved/optimal | 19.948499848134816/19.79353191005066 | 24.3000000000001/24.3000000000001 | 24.3000000000001/24.3000000000001 | 10.0/10.0 | 0,False/0,False |
| chimera_k64maxcut-01 | limit/time_limit | limit/time_limit | 60.0983655359596/60.10372172296047 | 23.1/23.1 | 27.2499999999993/27.2499999999993 | 491.0/494.0 | 0,False/0,False |
| chimera_k64maxcut-02 | limit/time_limit | limit/time_limit | 60.104830116033554/60.094006350962445 | 22.8000000000001/22.8000000000001 | 27.2999999999993/27.2999999999993 | 408.0/402.0 | 0,False/0,False |
| chimera_lga-01 | limit/time_limit | limit/time_limit | 60.100557134952396/60.09665511595085 | 134.200000000004/134.200000000004 | 207.214373897704/207.214373897704 | 24.0/24.0 | 0,False/0,False |
| chimera_lga-02 | limit/time_limit | limit/time_limit | 60.09974216087721/60.10731146810576 | 129.500000000003/129.500000000003 | 189.702489608669/189.702489608669 | 97.0/101.0 | 0,False/0,False |
| chimera_mgw-c16-2031-01 | limit/time_limit | limit/time_limit | 60.16431541298516/60.1908510599751 | 582.0/582.0 | 3364.33118596681/3364.33118596681 | 2.0/2.0 | 0,False/0,False |
| chimera_mgw-c16-2031-02 | limit/time_limit | limit/time_limit | 60.15822385507636/60.19539377302863 | 598.0/598.0 | 3390.98541666667/3390.98541666667 | 3.0/3.0 | 0,False/0,False |
| chimera_mgw-c8-439-onc8-001 | limit/time_limit | limit/time_limit | 60.16755994805135/60.14466176298447 | 404.0/404.0 | 420.40656748752/420.40656748752 | 710.0/710.0 | 0,False/0,False |
| chimera_mgw-c8-439-onc8-002 | limit/time_limit | limit/time_limit | 60.099937533959746/60.107519048964605 | 394.0/394.0 | 417.510944543556/417.510944543556 | 815.0/815.0 | 0,False/0,False |
| chimera_mgw-c8-507-onc8-01 | limit/time_limit | limit/time_limit | 60.09029745403677/60.104573104996234 | 144.0/144.0 | 562.647846441948/562.647846441948 | 46.0/46.0 | 0,False/0,False |
| chimera_mgw-c8-507-onc8-02 | limit/time_limit | limit/time_limit | 60.093558504013345/60.10915031796321 | 415.0/415.0 | 562.039444477722/562.039444477722 | 308.0/308.0 | 0,False/0,False |
| chimera_mis-01 | solved/optimal | solved/optimal | 8.327161695808172/8.326680182944983 | 389.399999999999/389.399999999999 | 389.399999999999/389.399999999999 | 3.0/3.0 | 0,False/0,False |
| chimera_mis-02 | solved/optimal | solved/optimal | 9.827183326007798/9.828637924045324 | 398.599999999999/398.599999999999 | 398.599999999999/398.599999999999 | 7.0/7.0 | 0,False/0,False |
| chimera_rfr-01 | limit/time_limit | limit/time_limit | 60.20015716692433/60.19567023287527 | 176.800000000002/176.800000000002 | 1885.51138888889/1885.51138888889 | 9.0/9.0 | 0,False/0,False |
| chimera_rfr-02 | limit/time_limit | limit/time_limit | 60.19478444382548/60.19581198692322 | 188.075325560419/188.075325560419 | 1837.65525862373/1837.65525862373 | 3.0/3.0 | 0,False/0,False |
| chimera_selby-c16-01 | limit/time_limit | limit/time_limit | 60.1569417079445/60.16432068287395 | 187.1/187.1 | 928.429166666663/928.429166666663 | 9.0/9.0 | 0,False/0,False |
| chimera_selby-c16-02 | limit/time_limit | limit/time_limit | 60.16079747187905/60.1642975891009 | 112.0/112.0 | 918.210740740736/918.210740740736 | 16.0/16.0 | 0,False/0,False |
| chimera_selby-c8-onc8-01 | limit/time_limit | limit/time_limit | 60.108257993124425/60.10514289094135 | 157.7/157.7 | 208.926101532568/208.926101532568 | 178.0/178.0 | 0,False/0,False |
| chimera_selby-c8-onc8-02 | limit/time_limit | limit/time_limit | 60.11748659401201/60.116570146987215 | 148.697002863295/148.697002863295 | 195.058157276995/195.958157276996 | 161.0/161.0 | 0,False/0,False |
| clay0203m | solved/optimal | solved/optimal | 0.6651521660387516/0.6650249508675188 | 41573.2625075116/41573.2625075116 | 41573.2625075116/41573.2625075116 | 35.0/35.0 | 0,False/0,False |
| clay0204m | solved/optimal | solved/optimal | 2.1168216748628765/2.116715271025896 | 6544.99991228194/6544.99991228194 | 6544.99991228194/6544.99991228194 | 419.0/419.0 | 0,False/0,False |
| clay0205m | solved/optimal | solved/optimal | 9.077151342993602/9.028290790971369 | 8092.4999005327/8092.4999005327 | 8092.4999005327/8092.4999005327 | 3209.0/3209.0 | 0,False/0,False |
| crudeoil_pooling_ct1 | limit/time_limit | limit/time_limit | 60.055457826005295/60.10000944486819 | 213690.557640673/213690.557640673 | 103746.423494276/103770.171004252 | 5871.0/5914.0 | 0,False/0,False |
| crudeoil_pooling_ct2 | solved/optimal | solved/optimal | 42.23680087714456/43.37862388789654 | 10246.21995625/10246.21995625 | 10246.21995625/10246.21995625 | 4926.0/4926.0 | 0,False/0,False |
| crudeoil_pooling_ct3 | limit/time_limit | limit/time_limit | 60.06814890680835/60.06567232985981 | 365625.330461324/365625.330461324 | 12362.4810148062/12362.4810148062 | 93.0/96.0 | 0,False/0,False |
| crudeoil_pooling_ct4 | limit/time_limit | limit/time_limit | 60.05774047994055/60.073830866022035 | 13258.2597378243/13258.2597378243 | 13258.33/13258.33 | 8567.0/8344.0 | 0,False/0,False |
| forest | solved/optimal | solved/optimal | 19.297669106163085/19.14243091805838 | 14396226.489106/14396226.489106 | 14396226.489106/14396226.489106 | 7675.0/7675.0 | 0,False/0,False |
| gasprod_sarawak01 | solved/optimal | solved/optimal | 1.9167446789797395/1.8668226760346442 | -32445.4049126477/-32445.4049126477 | -32445.4049126477/-32445.4049126477 | 184.0/184.0 | 0,False/0,False |
| gasprod_sarawak16 | limit/time_limit | limit/time_limit | 60.10145943192765/60.097283519105986 | -32093.9632263371/-32093.9632263371 | -32397.9985981241/-32397.9985981241 | 1254.0/1254.0 | 0,False/0,False |
| ising2_5-300_5555 | limit/time_limit | limit/time_limit | 60.195203873096034/60.19258341891691 | 7207598.0/7460093.0 | 10841386.8681034/10841386.8681034 | 77.0/97.0 | 0,False/0,False |
| multiplants_mtg5 | limit/time_limit | limit/time_limit | 60.110103686805815/60.11299774516374 | 5890.59640151089/5890.59640151089 | 8295.44215379468/8295.44215379468 | 4637.0/4645.0 | 0,False/0,False |
| netmod_dol2 | limit/time_limit | limit/time_limit | 60.14111023303121/60.16978175099939 | -0.560008370016741/-0.560008370016741 | -0.59506501234339/-0.59506501234339 | 280.0/278.0 | 0,False/0,False |
| nuclearva | limit/time_limit | limit/time_limit | 60.05842064600438/60.07306920713745 | null/null | null/null | 5654.0/5675.0 | 0,False/0,False |
| nuclearvb | limit/time_limit | limit/time_limit | 60.048645270988345/60.049639275996014 | -1.01424487535746/-1.01424487535746 | null/null | 3510.0/3510.0 | 0,False/0,False |
| nuclearvc | limit/time_limit | limit/time_limit | 60.05549862002954/60.04328327206895 | -0.980254808523873/-0.980254808523873 | null/null | 709.0/803.0 | 0,False/0,False |
| nuclearvd | limit/time_limit | limit/time_limit | 60.054272181820124/60.05712643195875 | null/null | null/null | 10.0/10.0 | 0,False/0,False |
| nuclearve | limit/time_limit | limit/time_limit | 60.06471046898514/60.06819411809556 | null/null | null/null | 8.0/8.0 | 0,False/0,False |
| nuclearvf | limit/time_limit | limit/time_limit | 60.05872380081564/60.05527563090436 | null/null | null/null | 8.0/8.0 | 0,False/0,False |
| qspp_0_10_0_1_10_1 | limit/time_limit | limit/time_limit | 60.11447805701755/60.10213076020591 | 621.0/621.0 | 364.939193524219/359.617384315088 | 4354.0/4183.0 | 0,False/0,False |
| qspp_0_11_0_1_10_1 | limit/time_limit | limit/time_limit | 60.152287506032735/60.14762625913136 | 813.0/813.0 | 283.282189032411/283.282189032411 | 83.0/133.0 | 0,False/0,False |
| qspp_0_12_0_1_10_1 | limit/time_limit | limit/time_limit | 60.2024410800077/60.19126886501908 | 1017.0/1017.0 | 354.428041260403/354.416008410434 | 1597.0/1540.0 | 0,False/0,False |
| qspp_0_13_0_1_10_1 | limit/time_limit | limit/time_limit | 60.1984022220131/60.20181844313629 | 1176.0/1176.0 | 272.408577881976/272.408577881976 | 370.0/356.0 | 0,False/0,False |
| qspp_0_14_0_1_10_1 | limit/time_limit | limit/time_limit | 60.25987204699777/60.250379133969545 | 1426.0/1426.0 | 338.875702272552/330.849577338977 | 1043.0/1040.0 | 0,False/0,False |
| qspp_0_15_0_1_10_1 | limit/time_limit | limit/time_limit | 60.29965157294646/60.34736967808567 | 1595.0/1595.0 | 312.38539009832/368.637849114115 | 667.0/745.0 | 0,False/0,False |
| sfacloc2_2_80 | solved/optimal | solved/optimal | 31.20873488392681/31.305112013127655 | 13.2795073576/13.2795073576 | 13.2795073576/13.2795073576 | 1016.0/1016.0 | 0,False/0,False |
| sfacloc2_2_90 | solved/optimal | solved/optimal | 5.6209085918962955/5.573496625060216 | 18.5941091941333/18.5941091941333 | 18.5941091941333/18.5941091941333 | 473.0/473.0 | 0,False/0,False |
| sfacloc2_2_95 | solved/optimal | solved/optimal | 2.420293375151232/2.4172114848624915 | 19.5775398528364/19.5775398528364 | 19.5775398528364/19.5775398528364 | 137.0/137.0 | 0,False/0,False |
| sonet22v5 | limit/time_limit | limit/time_limit | 60.100183489965275/60.10515795182437 | -18128.0/-18128.0 | -68546.1171284305/-68546.1171284305 | 321.0/321.0 | 0,False/0,False |
| sonet23v4 | limit/time_limit | limit/time_limit | 60.11163673689589/60.061872898135334 | -19746.0/-19746.0 | -47332.9963432682/-47332.9963432682 | 410.0/411.0 | 0,False/0,False |
| sonet24v5 | limit/time_limit | limit/time_limit | 60.10296614607796/60.09625300997868 | -26648.0/-26648.0 | -89224.6980736809/-89224.6980736809 | 251.0/251.0 | 0,False/0,False |
| sonet25v6 | limit/time_limit | limit/time_limit | 60.11454920005053/60.1035993960686 | -24100.0/-24100.0 | -114649.804199852/-114649.804199852 | 374.0/374.0 | 0,False/0,False |
| sonetgr17 | limit/time_limit | limit/time_limit | 60.10869661089964/60.103113115997985 | -8882.0/-8882.0 | -25651.5266947427/-25651.5266947427 | 1151.0/1142.0 | 0,False/0,False |
| st_e31 | solved/optimal | solved/optimal | 1.266165800159797/1.2156517149414867 | -2.00000136743582/-2.00000136743582 | -2.00000136743582/-2.00000136743582 | 661.0/661.0 | 0,False/0,False |
| toroidal2g20_5555 | solved/optimal | solved/optimal | 6.122234969167039/6.223265246953815 | 24838942.0/24838942.0 | 24838942.0/24838942.0 | 16.0/16.0 | 0,False/0,False |
| toroidal3g7_6666 | limit/time_limit | limit/time_limit | 60.09131612814963/60.098577660974115 | 32548040.0/32548040.0 | 35900439.7333333/35900439.7333333 | 468.0/469.0 | 0,False/0,False |
| util | solved/optimal | solved/optimal | 0.3155001269187778/0.3145603451412171 | 999.578746763317/999.578746763317 | 999.578746763317/999.578746763317 | 120.0/120.0 | 0,False/0,False |

Integer quadratic

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| nvs03 | solved/optimal | solved/optimal | 0.031973632983863354/0.03203451004810631 | 16.0/16.0 | 16.0/16.0 | 1.0/1.0 | 0,False/0,False |
| nvs10 | solved/optimal | solved/optimal | 0.032130114967003465/0.03206170303747058 | -310.8/-310.8 | -310.8/-310.8 | 1.0/1.0 | 0,False/0,False |
| nvs11 | solved/optimal | solved/optimal | 0.06427729781717062/0.06422051880508661 | -431.000000000003/-431.000000000003 | -431.000000000003/-431.000000000003 | 1.0/1.0 | 0,False/0,False |
| nvs12 | solved/optimal | solved/optimal | 0.11436140979640186/0.11425033607520163 | -481.2/-481.2 | -481.2/-481.2 | 5.0/5.0 | 0,False/0,False |
| nvs13 | solved/optimal | solved/optimal | 0.3144200020469725/0.3646476229187101 | -585.2/-585.2 | -585.2/-585.2 | 21.0/21.0 | 0,False/0,False |
| nvs15 | solved/optimal | solved/optimal | 0.06393015896901488/0.06411314103752375 | 1.0/1.0 | 1.0/1.0 | 1.0/1.0 | 0,False/0,False |
| nvs17 | solved/optimal | solved/optimal | 2.1169764469377697/2.117351605789736 | -1100.4/-1100.4 | -1100.4/-1100.4 | 90.0/90.0 | 0,False/0,False |
| nvs18 | solved/optimal | solved/optimal | 0.6149817728437483/0.6149578671902418 | -778.4/-778.4 | -778.4/-778.4 | 62.0/62.0 | 0,False/0,False |
| nvs19 | solved/optimal | solved/optimal | 3.170026390114799/3.11958340392448 | -1098.4/-1098.4 | -1098.4/-1098.4 | 167.0/167.0 | 0,False/0,False |
| nvs23 | solved/optimal | solved/optimal | 5.82456795591861/5.872764064930379 | -1125.2/-1125.2 | -1125.2/-1125.2 | 343.0/343.0 | 0,False/0,False |
| nvs24 | solved/optimal | solved/optimal | 12.229643726954237/12.230768744135275 | -1033.2/-1033.2 | -1033.2/-1033.2 | 986.0/986.0 | 0,False/0,False |
| st_miqp1 | solved/optimal | solved/optimal | 0.03204866801388562/0.03201351989991963 | 281.0/281.0 | 281.0/281.0 | 0.0/0.0 | 0,False/0,False |
| st_test6 | solved/optimal | solved/optimal | 0.031943863024935126/0.0320703350007534 | 471.0/471.0 | 471.0/471.0 | 0.0/0.0 | 0,False/0,False |
| st_testgr1 | solved/optimal | solved/optimal | 0.11417568591423333/0.11424239398911595 | -12.8116/-12.8116 | -12.8116/-12.8116 | 12.0/12.0 | 0,False/0,False |
| st_testph4 | solved/optimal | solved/optimal | 0.03288761107251048/0.03204447403550148 | -80.5/-80.5 | -80.5/-80.5 | 1.0/1.0 | 0,False/0,False |

Integer energy

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| ball_mk3_10 | solved/infeasible | solved/infeasible | 0.03207366494461894/0.03195613995194435 | null/null | null/null | 0.0/0.0 | 0,False/0,False |
| ball_mk3_20 | solved/infeasible | solved/infeasible | 0.03196686110459268/0.03195959678851068 | null/null | null/null | 1.0/1.0 | 0,False/0,False |
| ball_mk3_30 | solved/infeasible | solved/infeasible | 0.03196975612081587/0.03194905607961118 | null/null | null/null | 1.0/1.0 | 0,False/0,False |
| ball_mk4_05 | solved/infeasible | solved/infeasible | 1.0158379080239683/1.0657668460626155 | null/null | null/null | 3567.0/3567.0 | 0,False/0,False |
| ball_mk4_10 | limit/time_limit | limit/time_limit | 60.30238887993619/60.30485559813678 | null/null | 19.5680179912353/19.6448400442676 | 69676.0/69979.0 | 0,False/0,False |
| ball_mk4_15 | limit/time_limit | limit/time_limit | 60.140684397891164/60.14454704406671 | null/null | -10.8661937743001/-10.8661937743001 | 10959.0/10885.0 | 0,False/0,False |

Reflection

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| autocorr_bern25-19 | limit/time_limit | limit/time_limit | 60.106458120048046/60.10675978800282 | -14304.0/-14304.0 | -47088.0/-47088.0 | 48.0/49.0 | 0,False/0,False |
| autocorr_bern25-25 | limit/time_limit | limit/time_limit | 60.0969142629765/60.09527811896987 | -8836.0/-8836.0 | -53934.5000000005/-53934.5000000005 | 17.0/17.0 | 0,False/0,False |
| autocorr_bern30-23 | limit/time_limit | limit/time_limit | 60.110146737191826/60.12070022895932 | 0.0/0.0 | -178525.750566896/-178525.750566896 | 4.0/4.0 | 0,False/0,False |
| autocorr_bern35-18 | limit/time_limit | limit/time_limit | 60.14297019899823/60.107599216047674 | -5768.0/-5768.0 | -180516.888888889/-180516.888888889 | 6.0/6.0 | 0,False/0,False |
| autocorr_bern35-26 | limit/time_limit | limit/time_limit | 60.219947108998895/60.200019386131316 | -37728.0/-37728.0 | -395873.084399206/-395873.084399206 | 1.0/1.0 | 0,False/0,False |
| sporttournament08 | solved/optimal | solved/optimal | 0.3144804409239441/0.3644779180176556 | 24.0/24.0 | 24.0/24.0 | 1.0/1.0 | 0,False/0,False |

JC04 original

| Instance | BASE class/status | CAND class/status | BASE/CAND wall | BASE/CAND objective | BASE/CAND bound | BASE/CAND nodes | BASE/CAND rc/kill |
|---|---|---|---|---|---|---|---|
| waterno2_01 | solved/optimal | solved/optimal | 1.5159034840762615/1.5163367460481822 | 19.4566771862194/19.4566771862194 | 19.4566771862194/19.4566771862194 | 11.0/11.0 | 0,False/0,False |
| waterno2_02 | solved/optimal | solved/optimal | 5.471427978947759/5.572425034129992 | 39.5709885681708/39.5709885681708 | 39.5709885681708/39.5709885681708 | 113.0/113.0 | 0,False/0,False |
| waterno2_03 | solved/optimal | solved/optimal | 54.492506064940244/54.037377076921985 | 115.003819765424/115.003819765424 | 115.003819765424/115.003819765424 | 9249.0/9249.0 | 0,False/0,False |
| waterno2_04 | limit/time_limit | limit/time_limit | 60.096616194117814/60.10884245112538 | 147.02146694243/147.02146694243 | 66.5573449692957/66.5573449692957 | 4151.0/4197.0 | 0,False/0,False |
| waterno2_06 | limit/time_limit | limit/time_limit | 60.05916124302894/60.103400117950514 | 292.723592554314/292.723592554314 | 59.4371256498641/59.4371256498641 | 1507.0/1497.0 | 0,False/0,False |
| waterno2_09 | limit/time_limit | limit/time_limit | 60.09947679401375/60.08924281713553 | 1009.87765073784/1009.87765073784 | 142.893218933434/142.893218933434 | 550.0/541.0 | 0,False/0,False |
| waterno2_12 | limit/time_limit | limit/time_limit | 60.10030304198153/60.10338097414933 | 2675.42410037253/2675.42410037253 | 280.46052775363/285.740042668496 | 210.0/211.0 | 0,False/0,False |
| waterno2_18 | limit/time_limit | limit/time_limit | 60.10413983883336/60.10122110298835 | 5642.16380326928/5642.16380326928 | 565.117840074632/565.117840074632 | 98.0/94.0 | 0,False/0,False |
| waterno2_24 | limit/time_limit | limit/time_limit | 60.15171726909466/60.101945634931326 | 9490.77549750889/9490.77549750889 | 511.887623821445/511.887623821445 | 1.0/1.0 | 0,False/0,False |

