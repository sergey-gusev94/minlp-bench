# Aggregate feature and recovered control: saved-record transcription

This is external author support for Discopt aggregate run `40623523333` and baseline control `40644002760`. It copies saved audit summaries, row values and context only. It makes no feature verdict, control-gate decision, new statistical calculation, source assessment or causal claim. No raw JSONL, calculator, solver, tests or shared-report edits were used. Numeric references below come from the saved audit, not a new reference-data join.

## Identities and measurement roles

- Feature: `32625d85c40617f7976871ee53bfb7a08f90db8b`, sole option `DISCOPT_INTEGER_AGGREGATE_ROW=1`. Both use Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Full 1609, 60 seconds, 24 workers, `cpus:null`, 16000 MB, harness `255831890a6a446257916e8f9e2df039976a9456`, recipe `ef1da1dff85c`.
- Actual BASE is the once-measured BASE arm of `40616068911`, with exact saved raw-object and BASE-field identity in both later datasets. Reused copies are not new observations; frontier feature CAND is not a baseline observation. Historical 48-worker `40441271447` remains separate, not matching-profile noise.
- Original control `40644002760` completed measurement and failed upload. Administrative recovery `40655812264` transported existing bytes and adds zero measurements/control slots. The fresh control CAND is one additional baseline observation.
- Metadata windows are retained as written: cached origin finishes `2026-10-28T00:26:20.770985`; feature `2026-10-28T01:05:57.507750`→`2026-10-28T01:52:38.202900`; control `2026-10-28T02:27:59.462790`→`2026-10-28T03:14:32.103649`. They are not simultaneous and do not identify physical placement or intervening workload.
- The unchanged 848-member set is an exposure screen, not an admission/activation subset; its saved original census had zero admissions. Neither dataset contains the missing whole-call/cut/phase telemetry.

## Feature paired-limit quality

997 paired limits, 955 with a known feasible reference; incumbent availability 562→561. Incumbents: 7 better / 5 worse / 550 same / 435 missing in both. Bounds: 88 better / 46 worse / 608 same / 255 missing in both. The saved audit retains 50 distinct adverse rows. `st_e35` is the row adverse in both incumbent and bound; do not present 5+46 as 51 distinct cases.

Final-gap mean 0.8200920796523282→0.8195439331827546 and dual-gap mean 0.7022273582973578→0.7008893315342729 improve; primal-gap mean 0.46403478138790416→0.4643357942670719 worsens. These mixed averages do not erase individual losses.

`st_e35` loses its incumbent. Bounds actually disappear for `netmod_dol2`, `autocorr_bern35-26` and `autocorr_bern35-35fix`. `ex1252` instead keeps finite zero; `fo8_ar3_1` keeps a weaker finite bound. Gap one alone does not establish absence. All 46 worse-bound rows have a known feasible reference. Original MAX values below are not minimization-normalized.

### All 50 saved feature adverse rows

Only adverse scalar pairs are printed here; the JSON companion also retains the other scalar pair, nodes, saved gap values and line anchors. “Missing” in a scalar pair denotes absence; the saved change label `missing` means both arms lack that scalar.

| Instance | Sense | I change | Adverse incumbent, BASE → feature | B change | Adverse bound, BASE → feature | Reference P / D |
| --- | --- | --- | --- | --- | --- | --- |
| ann_compressor_exp | min | same | — | worse | 6076.621485299683 → 5654.602117657692 | 22331.90064 / 22331.89883 |
| ann_peaks_tanh | min | same | — | worse | -87.63916784037397 → -99.99393429890239 | -6.563039251 / missing |
| autocorr_bern35-26 | min | missing | — | worse | -1999680.0 → missing | -55288.0 / -83272.25588 |
| autocorr_bern35-35fix | min | missing | — | worse | -1479592.0000000007 → missing | -41068.0 / -183683.0 |
| camshape100 | min | same | — | worse | -4.821563668626568 → -4.825841843220957 | -4.284147122 / -4.474993552 |
| chain200 | min | same | — | worse | -1756.4180100120852 → -1869.1261934124188 | 5.068917342 / -145.8855667 |
| chp_shorttermplan2a | min | missing | — | worse | -146311.15493865483 → -146609.16152504933 | 245800.4121 / 245800.185 |
| crudeoil_li02 | max | missing | — | worse | 102905860.158541 → 102919704.59504229 | 101567417.2 / 101621837.8 |
| ex1233 | min | same | — | worse | 120700.99088668103 → 119483.23831015665 | 155010.6713 / 154969.4416 |
| ex1252 | min | better | — | worse | 6620.975089380358 → 0.0 | 128893.741 / 128893.741 |
| ex5_3_3 | min | same | — | worse | 2.2368052309415773 → 2.2362933339487547 | 3.234018224 / 2.472970113 |
| ex6_2_7 | min | same | — | worse | -52.12729056429614 → -52.67031033263406 | -0.1608476155 / -1.354737094 |
| fo8_ar3_1 | min | missing | — | worse | 12.733903971061133 → 10.569947921907989 | 23.91005347 / 23.91005345 |
| fo8_ar5_1 | min | same | — | worse | 6.106475459730212 → 4.474595080906897 | 22.38189652 / 22.38189646 |
| gasprod_sarawak16 | min | same | — | worse | -32424.332304594995 → -32587.255154154394 | -32271.21801 / -32349.50564 |
| hs62 | min | same | — | worse | -26331.50902420586 → -26344.49025634265 | -26272.54101 / -26273.91314 |
| hydroenergy1 | max | same | — | worse | 211471.3701410015 → 211559.3899385085 | 209721.0066 / 209728.7596 |
| kan_r3_h1_n4 | min | worse | 26.75165269993721 → 27.546245324101633 | same | — | 0.002781237224 / -68.849874 |
| kissing2 | min | worse | 106.7206492407382 → 109.31502303303435 | missing | — | 100.0 / 100.0 |
| knp4-24 | max | better | — | worse | 14.828429267741607 → 16.000000000014477 | 1.0 / 3.676074738 |
| kriging_peaks-red010 | min | same | — | worse | -0.6027857188249308 → -0.6030816035850328 | 0.2911207822 / 0.2911072362 |
| kriging_peaks-red200 | min | same | — | worse | -967.4398158118332 → -1111.3831035548126 | -3.890198804 / -3.890269857 |
| netmod_dol2 | min | better | — | worse | -0.6437334645568985 → missing | -0.56000837 / -0.56000837 |
| o7_ar5_1 | min | missing | — | worse | 30.391831696764626 → 22.095903875823357 | 116.9458471 / 116.945847 |
| pedigree_ex485 | min | same | — | worse | -22448.44766818849 → -22459.735673603856 | -21931.57 / -21931.57 |
| pedigree_sp_top5_200 | min | same | — | worse | -23702.38069188527 → -23706.54014372175 | -23176.19 / -23176.19002 |
| pointpack06 | max | same | — | worse | 0.36363636363641744 → 0.3641304347826547 | 0.3611111113 / 0.3611114131 |
| pointpack08 | max | same | — | worse | 0.35416666666694435 → 0.3571428571431118 | 0.2679491924 / 0.267949434 |
| pointpack10 | max | same | — | worse | 0.38214285714318413 → 0.3906250000002066 | 0.1774764542 / 0.2161576766 |
| pooling_sppa0tp | min | missing | — | worse | -36760.57573254549 → -36770.39258156134 | -35812.33357 / -36463.18461 |
| rbrock | min | same | — | worse | -8.471609412220635 → -9.150863950911491 | 2.045321084e-23 / 0.0 |
| sfacloc1_2_80 | min | worse | 12.752063087923302 → 13.088425403349941 | same | — | 12.75206232 / 8.559182845 |
| sfacloc1_3_80 | min | worse | 8.532742949476514 → 8.77202191785124 | same | — | 8.523067051 / 2.039726769 |
| sonet19v5 | min | same | — | worse | 1759841.223094971 → 1707156.7704167762 | 2528144.0 / 2528144.0 |
| spectra2 | min | same | — | worse | 13.929557378730118 → 13.914948006249057 | 13.97830588 / 13.97830588 |
| sssd08-04persp | min | same | — | worse | 87419.46035530837 → 86864.75911596962 | 182022.5703 / 182022.5702 |
| sssd12-05persp | min | same | — | worse | 83514.21826862587 → 80418.46450084176 | 281408.6353 / 281408.4652 |
| sssd15-04persp | min | same | — | worse | 67270.59406399471 → 66414.47547062868 | 205054.4585 / 205054.3529 |
| sssd15-06persp | min | same | — | worse | 13215.601561712172 → 13149.742080949025 | 539635.4697 / 539635.249 |
| sssd15-08persp | min | same | — | worse | 22660.53043831353 → 22655.2346447275 | 562617.8818 / 562617.8552 |
| sssd16-07 | min | same | — | worse | 318954.5657542586 → 316304.01145484764 | 417188.8105 / 417188.7938 |
| sssd16-07persp | min | same | — | worse | 3650.0736577231987 → 3575.9827598244638 | 417188.8105 / 417188.7744 |
| sssd18-06persp | min | same | — | worse | 28370.31371212924 → 28319.707340742825 | 397992.2951 / 397992.1356 |
| sssd20-04persp | min | same | — | worse | 34519.30641307166 → 34498.60653801266 | 347691.4105 / 347691.2933 |
| st_e35 | min | worse | 107419.80448175197 → missing | worse | 13784.183372279944 → 13756.629739279706 | 64868.07684 / 64868.07684 |
| supplychainr1_022020 | min | missing | — | worse | 1442867.5775317356 → 1438414.8326062402 | 1776970.202 / 1776970.2 |
| wastewater14m1 | min | same | — | worse | 435.5941259640464 → 434.5485391389936 | 513.0008681 / 512.9495713 |
| wastewater15m2 | min | missing | — | worse | 1827.9959753588848 → 1825.3191555106173 | 2446.428571 / 2446.428569 |
| waterund01 | min | same | — | worse | 83.0184594749015 → 82.75273266464848 | 86.83333333 / 86.78902985 |
| waterund17 | min | same | — | worse | 143.19600251267187 → 142.48172309577825 | 157.0944444 / 155.5355289 |

## Feature uncapped elapsed context

The saved all-class severe scan has zero rows satisfying the strict >2× and >5-second conjunction. The following are all TEN entries of the existing `context.json` field `largest_actual_wall_increases`. This field is a saved top-ten list, not an exhaustive >5-second list. Every listed delta was already saved; none is calculated here. The main facts prose names only six limited rows plus `ex5_3_2`; this table additionally retains `tspn08`, `crudeoil_li06` and `rsyn0810m04m`.

| Instance | Actual wall BASE → feature | Saved increase | Status BASE → feature | Nodes BASE → feature |
| --- | --- | --- | --- | --- |
| gastrans582_cold17_95 | 60.64367063413374 → 90.59214852610603 | 29.94847789197229 | time_limit → time_limit | 3.0 → 3.0 |
| ghg_3veh | 63.79873061692342 → 80.97632182994857 | 17.177591213025153 | time_limit → time_limit | 3.0 → 3.0 |
| elec200 | 61.40075388504192 → 77.46787272021174 | 16.067118835169822 | time_limit → time_limit | 0.0 → 0.0 |
| acopf_case13659pegase_qcqp | 74.46524597587995 → 84.22827607695945 | 9.763030101079494 | time_limit → time_limit | 0.0 → 0.0 |
| watertreatnd_flow | 61.8418500199914 → 68.61213925108314 | 6.770289231091738 | time_limit → time_limit | 3.0 → 3.0 |
| portfol_robust100_09 | 66.65665579005145 → 72.86911116400734 | 6.2124553739558905 | time_limit → time_limit | 3.0 → 3.0 |
| tspn08 | 53.78949926793575 → 59.89069177303463 | 6.101192505098879 | optimal → optimal | 115.0 → 115.0 |
| crudeoil_li06 | 60.60005596699193 → 66.35269832191989 | 5.752642354927957 | time_limit → time_limit | 3.0 → 3.0 |
| ex5_3_2 | 7.223090119892731 → 12.931589491898194 | 5.708499372005463 | optimal → optimal | 117.0 → 117.0 |
| rsyn0810m04m | 60.54711262579076 → 66.1528162797913 | 5.605703654000536 | feasible → feasible | 1980.0 → 1113.0 |

`gastrans040` instead finishes 57.78970303712413→31.505647974088788 seconds with zero objective/bound and one node in both. Result-tuple agreement does not establish identical intermediate work. Limited records are scored at 60 seconds, while the uncapped table retains actual elapsed cost. Automatic `cpu:null` is not a physical-core record.

## Control quality and descriptive overlap

The control has 999 paired limits, 957 with a feasible reference and incumbent availability 564→565: 6 better / 4 worse / 556 same / 433 missing incumbents; 41 better / 34 worse / 665 same / 259 missing bounds. It retains 38 distinct adverse rows. All three gap means improve slightly (final 0.8184547740038318→0.8180164703323451; primal 0.4630662078139086→0.4621712572383615; dual 0.7007632951983274→0.7002694064229896). Individual losses remain.

Its adverse incumbent cases are `kan_r3_h1_n4`, `sfacloc1_2_80`, `sfacloc1_3_80` and `sfacloc1_4_80`; the last actually disappears. Kan and sfacloc1_3_80 repeat the feature’s adverse incumbent values, while sfacloc1_2_80 worsens less (control 12.861258766775896, feature 13.088425403349941). `kissing2` improves in control; `st_e35` retains its cached incumbent and bound. Thus the control does not reproduce every adverse feature row. The selected saved contexts are copied into the JSON without a new overlap count or causal interpretation.

33 of 34 worse control bounds have a feasible primal reference. The exception is MAX `gabriel07`, finite upper 2130.768916668799→2140.340000000001, absent reference primal and reference dual 227.9645034; do not invent its primal-reference gap. `autocorr_bern35-35fix` and `chp_shorttermplan2d` actually lose bounds. `netmod_dol1` and `graphpart_clique-50` keep weaker finite bounds.

The control’s fixed three cases are aggregate-outcome-selected descriptive context, selected before the control ID existed, not a prospective positive cohort. MAXCSP is outside the 848-member screen and repeats the clear finish: aggregate 44.873690388165414 / control 44.67027208395302 seconds, both objective 0 / bound −1.007105427357608e−12 / 1 node. Ortez and util remain limited in control; their two valid borderline aggregate finishes remain recorded. This neither identifies a cause nor proves no feature effect.

Control finishes 609→610 (verified 608→609 plus the same unverified `ball_mk4_15`); no lost finish/new wrong/error. Its 848-member screen stays 268→268 finished. Ratios copied from saved data: full 0.9990744145078017 / common 0.9976243737503252;848-member screen 0.9988210534690136 / common 0.9956567260571689. Feature full 609→612, ratios 1.008878708216 / common 1.029516687921;848-member screen 268→270, ratios 1.002401283412 / common 1.009084195779. These compare different fresh CAND observations against the single reused BASE.

### Every control elapsed increase over five seconds in the saved exhaustive field

| Instance | Actual wall BASE → control | Saved increase | Saved ratio | Class BASE → control |
| --- | --- | --- | --- | --- |
| crudeoil_li06 | 60.60005596699193 → 67.4000041091349 | 6.799948142142966 | 1.1122102617503655 | limit → limit |
| rsyn0810m04m | 60.54711262579076 → 66.35420354013331 | 5.807090914342552 | 1.0959102864282408 | limit → limit |
| mpbp_07 | 60.79450918920338 → 66.05149330198765 | 5.2569841127842665 | 1.086471363662524 | limit → limit |

All three return normally limited. `rsyn0810m04m` changes 1980→1113 nodes and gains a finite upper bound while retaining its MAX incumbent, so unchanged source is not identical work. The largest control common-finish increase is `ex8_5_3`, 36.41245417902246→37.4680235888809, saved +1.0555694098584354 seconds. Saved summed raw wall 66528.299373605→66462.533021624 includes overlapping workers and is not end-to-end benchmark duration.

No final feature recommendation is transcribed here. Root separately weighs exposure limits, finish outcomes, quality, elapsed costs and the bounded source-path assessment. This note creates no rescore, noise distribution, unique scheduling/hardware cause, policy change, hold release or extra experiment.

## Inputs and exact hashes

| Input | SHA-256 |
| --- | --- |
| /home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/facts.md | `7467a70987eee30af7a7da7cddb84b0d27824be8443878a3899de608202bd13c` |
| /home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/evidence-index.json | `21d6883a93fc183e8b6eae2359523a86b73af7a200966ea41333a5452364e2b9` |
| /home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/raw-quality-audit.json | `a8c9270fd31fd977f0107940e9bb6ba9f63083b52eb9d30a30c1700802340bb7` |
| /home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/context.json | `36b0789ff01a0617e38b9a9976824f8ede9dec934759867bbc798500d248746e` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/facts.md | `89546b25318762134e6aba4804226f76384f594efb3f0ae28eb7b5690b7a564e` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/evidence-index.json | `befd22d3ccc130685429737ae2a4540ef4d1b22c39843c9f9928c7a3a1b1efc8` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/audit-data.json | `a30892eba01173586a2ccb478cdbb89dbcea3059d90cd2ef7db2bbb1acce81e1` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/additional-data.json | `e33164a6187607dad6ab00648efdc2bc17c2c5cd8bc176872cb1ad34742ad2e8` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/all-adverse.md | `88ed0a012d0974f61c95210ca3146b1b9c3e015471419716d6b37f5cb13f18ee` |
| /home/sgusev/work/minlp-campaign/supplementary-baseline-controls/discopt-1/40644002760/author-audit/main-facts-read-review.md | `6230710364475765fbe95222d9bac2d12f38ddf8438a16ce320c022198bcab43` |
