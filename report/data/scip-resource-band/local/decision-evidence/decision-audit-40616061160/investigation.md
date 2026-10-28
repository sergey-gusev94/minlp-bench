# Independent SCIP resource-band result audit

Run `40616061160`, candidate `5b026aa999f5fec5029928487342f79e13831bbc`, PR16.
Reviewer: GPT gpt-6.1-sol, `/root/alias_revision_sol`.

All 3,218 raw records for 1,609 instances reconcile with the preserved CSV and summary. No new wrong result, process-class difference, completion loss or slowdown exceeding both twice the base wall time and five additional seconds was found. Limited-solve quality is mixed and includes all adverse rows described below. This is an evidence audit, not a performance recommendation; root owns the metrics, freeze and final judgment.

## Binding and comparison base

The run uses harness `255831890a6a446257916e8f9e2df039976a9456`, SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, sole candidate option `presolving/resourceband/enabled=TRUE`, full set, 60 seconds, 16,000 MB, **24 workers** and explicit `cpus:null`. All raw CPU keys are explicitly null. The metadata gives recipe `ec76801e5129` and host `dantzig.ecn.purdue.edu`.

`base_reused_from` is null. This normal first 24-worker comparison measured 1,609 base and 1,609 candidate records. Its own base arm is the comparison base; no historical raw records were substituted. This is not a new self-comparison or a baseline freeze. Historical 48-worker noise run `40077599340` remains context only, not the 24-worker comparison base or a measurement of its execution variation. The root helper's `--historical-noise-reference` distinction remains necessary.

The canceled queued dispatch `40611499853` has stored evidence of zero job steps and is not an experiment. The original prebinding and separate profile override remain unchanged. No run, solver, probe, source qualification or remote action was added for this audit.

The raw hash is `a75c6b8765a005dce627d205a8edc8c2ae776d22972a4cbc1cd2d199bdff23c5`; run metadata hash is `bbba9f21e9839248d696f2e1d79078df18855fb1fdc0ee9c02ad8434015e90a6`. The audit extracts only pure classification/gap/comparison functions and tolerance constants from the measured Git object. It does not import live harness or solver code. The reference CSV matches the checksum pinned by that measured object, and all names match its full set.

## Correctness and process gate

Both arms have 806 solved, one unverified, 790 limited, five wrong and seven error results. There are **no class changes**, including no borderline completion changes. The unverified result is `mpbp_06`, reported optimal with objective/bound `337.15505313628` without a pinned feasible primal reference; it is not relabeled as externally verified.

Every wrong classification has identical base/candidate optimal objective, bound and nodes. The same five scalar results also occur in the historical baseline report; that observation identifies inherited correctness flags and does not make the historical run the comparison base. The tolerance comparisons are recorded individually in `raw-audit.json`.

| Instance | Reported objective = bound, both arms | Harness flag |
| --- | ---: | --- |
| emfl050_5_5 | 18.9135980590373 | Above reference primal 18.91165289 by 0.001945169, beyond tolerance 0.001892165 |
| ex7_3_5 | 1.20593672543405 | Below reference dual 1.206653048 by 0.000716323, beyond tolerance 0.000121665 |
| hybriddynamic_fixedcc | 1.47352686807125 | Below reference dual 1.473777778 by 0.000250910, beyond tolerance 0.000148378 |
| hybriddynamic_varcc | 1.53587537971815 | Below reference dual 1.536415161 by 0.000539781, beyond tolerance 0.000154642 |
| sepasequ_convent | 481.120332550933 | Below reference dual 482.4997952 by 1.379462649, beyond tolerance 0.048250980 |

These remain benchmark wrong classes. This audit does not certify those points, repair the baseline or resolve their underlying mathematical/reference discrepancies. It finds no new candidate-attributed wrong result relative to this run's base. There is no strict sense-normalized primal/dual inversion among records with both values.

The seven errors are paired and have matching diagnostics:

- Four `ann_*_tanh` inputs fail the NL reader on unsupported `tanh`; `fuzzy` fails on unsupported vararg expression. These return rc0 with no solver status, and the harness correctly classifies them as errors rather than completions.
- `batchs201210m` and `wastewater12m2` return rc255 with no final status after unresolved numerical LP trouble, respectively node688/LP2021 and node1616/LP8016. Both arms show the same failure locations and scalar fields.

Six inputs are hard-killed in each arm with rc−9 and no final status: `acopf_case13659pegase_qcqp`, `acopf_caseactivsg70k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their roughly 120-second walls match the measured harness's `1.5*60+30` hard limit; they remain limited, not finished. Across all inputs there are no base/candidate differences in status, return code or killed flag. All 26 error/kill arm events and available diagnostic tails are retained in `raw-audit.json`.

## Losses and actual wall time

There are no new or lost completions and no actual-wall slowdown satisfying both `candidate > 2*base` and `candidate-base > 5 seconds`. This check includes **all raw classes**, including errors and hard kills; it is not restricted to common solved inputs or capped SGM times.

The largest absolute wall increase is nevertheless material enough to retain: `supplychainr1_053050` changes from `60.2972738741` to `73.1039704529` seconds, an increase of `12.8066965789` seconds and ratio about1.2124. Both arms report time limit, one node, incumbent `5298361.58299343` and bound `2475093.65643124`; solver times are60.19 and72.96. It is below the 2× threshold but is not called zero overhead or ignored because unfinished SGM time is capped at60. Its runtime cause remains unresolved; terminal records contain no feature/copy/LP/NLP activation history.

## Every adverse paired-limit outcome

There are 790 paired limits, 749 with a finite pinned primal reference. Incumbent availability stays626 to626. One incumbent improves, one worsens,624 are unchanged within the measured tolerance, and164 are missing in both. No incumbent appears or disappears.

The adverse incumbent is `maxmin` (minimization): `−0.366037405826547` becomes `−0.358109080666833`. Its bound also weakens from `−0.591274540086929` to `−0.591783710488867`; final gap grows from0.380934944750484 to0.394864923924651. Nodes fall13136 to13018 under the same60-second solver limit. No causal attribution follows from those terminal values.

Bounds improve on30 cases and worsen on93, with608 unchanged and59 missing in both. **All93 adverse-bound rows, including maxmin, and the adverse incumbent are listed with both raw values, objective sense, gaps and raw line numbers in `paired-limit-all-adverse.csv`.** The complete790-row quality table is retained in `raw-audit.json`; no adverse row is omitted through selection by cohort or mean.

The reconstructed gap means exactly match the summary:

| Mean | Base | Candidate |
| --- | ---: | ---: |
| Final gap,790 paired limits | 0.6437613561845342 | 0.6438953158837879 |
| Primal gap,749 referenced | 0.33011536070160175 | 0.33011162561568763 |
| Dual gap,749 referenced | 0.5083377216846476 | 0.5084568208235474 |

Final and dual means worsen slightly; the primal mean improves slightly. Unchanged incumbent availability and a favorable primal mean do not erase the worse incumbent or93 weaker bounds.

## Cohort, mechanism and remaining uncertainty

The prospectively frozen affected list is empty, SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. It is not enlarged or replaced after seeing results, and no affected SGM is meaningful. The declaration's source census reported448 selected headers,447 parsed sources, two full captures and zero accepted certificates, with one reader error. That original-source result does not establish whole-solve inactivity: transformed and auxiliary SCIP states can differ, and registration, dispatch and refusal work remain possible.

The qualified method has exact necessary-relaxation and attaining-witness authority for strong-dual optimization fixings. It is not a heuristic merely because witness checks or callbacks participate. Conversely, code qualification and constructed activation do not establish official-library speed. This run supplies no demonstrated targeted completion benefit and no concrete new structural opportunity justifying another variant, probe or solve. The limited quality changes and supplychain wall overrun lack activation traces, so their causes remain unknown. No new source proof, test, run, default change, merge or baseline move is proposed.
