Independent audit: separate SCIP baseline-only diagnostic 40555497107

The saved data audit passes. This is a current execution of the identical frozen SCIP source compared with unchanged stored base results, exactly as the authorized plan specifies. It is not a feature comparison, affected cohort, replacement self-comparison, new noise reference, baseline freeze/event or recommendation. No diagnostic cause or consequence for any feature decision is inferred here. The four named targets were fixed before execution and are inspection targets only.

Portable standard-library reproduction is `baseline-audit/scip_baseline_diagnostic_review.py`:

```
python scip_baseline_diagnostic_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40555497107/results.jsonl \
  --plan /path/to/baseline-diagnostic-plan.json \
  --artifact-verification /path/to/diagnostic-artifact-verification.json
```

The script imports no solver, report calculator or harness. It reads copied CSV/pinned objective senses, checks exact actual-wall thresholds using Fraction, and retains full raw records for the four inspection targets plus observed context from retained native feature measurements. The plan and coordinator verification contents/hashes are bound in JSON. All calculations use saved data; no solver, tests, build, shared report edit or additional benchmark was performed.

Metadata matches the plan: both arms exact `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, ref baseline, empty options; full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. It ran 2026-10-27T14:38:47.177841 to 14:58:24.327919. The base was reused from 40077599340, measured 2026-10-24T05:03:28.471340. Every one of the 11263 base CSV fields (seven fields on 1609 rows) is byte-identical to that stored self-comparison base. Both reference columns also match, as independently checked in the raw-classification receipt. The current diagnostic does not replace those original measurements, cache, tag, ledger or noise-reference records.

SGM uses shift 1 second, rounded CSV actual times for solved/unverified and 60 seconds for every unfinished/wrong/error result. Actual overruns remain in CSV and raw records. Independent calculations give:

| View | Finished stored/measured | SGM stored/measured(s) | Ratio |
|---|---:|---:|---:|
| Full1609 |796/795|13.4030753135 /13.4098852766|1.0005080896|
| Common finished794 |794/794|2.2734375088 /2.2765665284|1.0013763385|

The raw-time summary means 13.4093982201->13.4167916595, ratio 1.0005513625, differ only because raw times retain more precision. Full classes are 796 solved/801 limit/5 wrong/7 error versus 795/802/5/7, zero unverified. The only changed completion classes are a borderline p_ball gain and two borderline crudeoil losses, listed below. No pair in any result class exceeds both strict actual-wall conditions candidate>2*base and candidate-base>5s. Every common-finished status, objective, bound and node count is exactly identical between stored and measured arms; their wall times differ. There is no strict primal/dual inversion anywhere in the diagnostic.

Every predefined inspection target follows. These are not aggregated as a feature subset or selected based on the diagnostic outcome. All eight target process records return 0 and killed=false.

| Target | Stored status/wall(s)/nodes | Measured status/wall(s)/nodes | Incumbent stored/measured | Bound stored/measured |
|---|---|---|---|---|
|crudeoil_lee2_09|optimal/59.87/204.0|time_limit/60.06/145.0|101.174566259022/101.174566259022|101.174566259022/102.647607564523|
|crudeoil_lee3_05|optimal/59.77/413.0|time_limit/60.08/225.0|85.4489133394566/85.4489133394566|85.4489133394566/85.9201176841668|
|p_ball_30b_5p_3d_m|time_limit/60.04/11124.0|optimal/59.76/11498.0|8.218287544216/8.218287544216|0.0/8.218287544216|
|wastepaper4|optimal/57.97/18671.0|optimal/58.05/18671.0|0.00347914838997159/0.00347914838997159|0.00347914838997159/0.00347914838997159|

The crudeoil finished stored-arm times 59.87/59.77s make their losses borderline under the fixed 55s rule. Their measured upper bounds remain correctly above the unchanged incumbents because both models maximize. P_ball's new finish 59.76s is borderline; wastepaper4 remains solved with identical scalar values and nodes at 58.05s versus 57.97s. The raw solver_time values for stored/measured are 59.79/60.00, 59.69/60.00, 60.00/59.68 and 57.92/57.98s in the displayed target order. Full-precision raw walls, return codes and killed flags remain in JSON. Near-cap timing, unchanged incumbents or repetition of these names does not establish a unique cause.

For context only, JSON retains the four target rows and available candidate raw records from initial/main-only Boolean 40526279754/40540761157, initial/main-only grid 40526309748/40551787665, initial native integer quadratic 40530506259 and native reflection 40548556025. Those saved feature observations remain distinct exact-source measurements. No new cohort, feature effect, cause/noise attribution, or recommendation is computed from them. The measured diagnostic crudeoil node counts 145/225 differ from several feature observations; the repeated loss names alone neither prove nor disprove feature work as a contributor. The stored self-comparison itself remains the original historical reference and is not recalibrated by this diagnostic.

All five wrong and seven error records are inherited unchanged in class/status/objective/bound/nodes across diagnostic arms and both original self arms. The known README discrepancies remain: emfl050_5_5 objective/bound18.9135980590373 at1node versus listed feasible18.91165289 (the README says that feasible value is below the exact optimum); ex7_3_5 1.20593672543405 at6755nodes, hybriddynamic_fixedcc1.47352686807125 at1node and hybriddynamic_varcc1.53587537971815 at1273nodes are the tolerance-feasible points described there; sepasequ_convent481.120332550933 at7nodes is the approximately481.12 tolerance point versus bounds around482.50. Each remains beyond the corresponding scalar reference check tolerance in the same direction as before. This audit attributes the original-point explanation to the repository audit rather than re-proving historical feasibility. No new bound excluding a known feasible value, incumbent beating a known bound or inconsistent optimality/infeasibility claim appears.

The inherited errors have identical native diagnostics and return codes: four ann_*_tanh inputs refuse unsupported:tanh, fuzzy refuses unsupported:vararg expression, each return 0/no final result. Batchs201210m and wastewater12m2 return 255 with final `SCIP Error (-6): error in LP solver`; fatal fragments at solve.c:4207 identify unresolved numerical trouble at node688/LP2021 and node1616/LP8016, respectively. These LP numbers are identifiers, not return codes. Their parsed progress objective/bound pairs remain 2295891/2287345 and 2354.342/693.0847; both lack final status/nodes and are not killed. Full diagnostics are preserved in the separate classification JSON, not claimed identical in progress timing or path text.

Paired limits use 800 names, 758 with feasible references. All summary counts and gap means independently reproduce:

| Quantity | Stored | Measured |
|---|---:|---:|
| Incumbents available |634|634|
| Mean final gap |0.645294875072|0.645423526791|
| Mean primal reference distance |0.333471863818|0.333247410972|
| Mean dual reference distance |0.509482563092|0.509814509233|

Incumbents are 7 better/5 worse/622 same/166 missing in both; bounds 69 better/78 worse/593 same/60 missing in both. Mean final/dual gaps worsen slightly and primal distance improves slightly. Every changed value and original objective sense is retained in JSON. These are clock-limited scalar observations, not deterministic OFF-check failures or a per-row causal explanation; distance to a known feasible reference is not a signed optimality shortfall.

The raw source is `campaign/downloads/40555497107/bench-40555497107/results.jsonl`. A separate portable independent classifier checks all 3218 raw/CSV status, objective, bound, node, rounded-wall and class comparisons. Its receipts are `report-data-review-scip-baseline-diagnostic-classification.md/json` and script `baseline-audit/scip_baseline_diagnostic_classification_review.py`. The aggregate script takes report/, while the classifier takes the repository root containing README.md and report/, then raw JSONL path and optional --out. No new process anomaly or hard error is found; six inherited hard kills in each arm remain limits with return -9/null results. The diagnostic audit finds no new correctness issue or reporting inconsistency. Root alone assesses the diagnostic's loss-attribution or decision consequences; none follows automatically from this data review.

Final exact inspection/classification binding

The main JSON's fixed_inspection_matrix contains exactly four predeclared targets times eight retained observations: original stored baseline, current baseline-only diagnostic, initial/main-only Boolean, initial/main-only grid, initial native integer quadratic and native reflection. Each observation binds run/source SHA, class/status, actual CSV wall and full-precision raw wall, CSV/raw incumbent, bound and nodes, return code and killed flag. Underlying entire CSV rows and raw records plus their hashes are also retained. This matrix is descriptive context only; it is not an affected subset, timing aggregation, noise calibration, causal analysis or decision recommendation.

The independent raw/classification receipt passes all 3218 comparisons. Six killed names in both arms are acopf_case13659pegase_qcqp, acopf_caseactivsg25k_qcqp, arki0018, parabol_p, radar-3000-10-a-8_lat_7 and saa_2; each is killed=true, return code -9 and missing final scalar result. Inherited wrong/error rows and native diagnostics remain unchanged; no new process anomaly occurs. Its fixed-target raw fields independently agree with the main matrix. No unresolved data/classification or provenance finding remains in this audit scope. Root's interpretation and recommendation consequences are outside the receipt.

Portable script SHA256 `baseline-audit/scip_baseline_diagnostic_review.py`: `84f2454d9eb899485c06424b6af9c719863ab22c121b695cf8daa9ae18b32f87`.

Portable script SHA256 `baseline-audit/scip_baseline_diagnostic_classification_review.py`: `20a469d5497a1e2c5176b32b44045bb4660a61d67efd6a73cbed14c502c6ffd3`.
