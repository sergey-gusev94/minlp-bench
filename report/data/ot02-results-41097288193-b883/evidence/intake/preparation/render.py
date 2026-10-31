#!/usr/bin/env python3
"""Render the unaccepted intake and future-review brief from checked data."""
import hashlib
import json
from pathlib import Path

P = Path(__file__).resolve().parents[1]
I = P / 'intake'

def main():
    a = json.loads((I / 'arithmetic.json').read_text())
    pairs = json.loads((I / 'paired-all1609.json').read_text())
    by_name = {r['instance']: r for r in pairs}
    wrong_errors = json.loads((I / 'wrong-error-investigations.json').read_text())
    q = a['quality_populations']
    lines = [
        '**PRELIMINARY / UNACCEPTED — completed-run data preparation only.** No official DATA review, ROOT performance judgment, admission, speed recommendation, new experiment, shared-report publication or solver-code change is made by this packet. The published-report/proposal inputs supplied to this task contain the queued snapshot for this run; this task makes no shared-report changes. ROOT owns later results integration, full-report checks and publication. Two fresh official whole-DATA reviews and ROOT judgment remain pending.',
        '',
        'SCIP workflow [41097288193](https://github.com/sergey-gusev94/minlp-bench/actions/runs/41097288193) completed successfully. This packet independently reconciles all 3,218 raw records (1,609 per arm), all 27,353 CSV fields including instance names, and every canonical summary field. Replaying the immutable normal harness report calculator reproduces the original CSV, summary and complete Markdown report byte for byte. The ordinary report calculator independently reproduces full-set metrics and the fixed prospective singleton view. These are data-preparation checks, not official DATA acceptance.',
        '',
        'The recorded candidate is `d0faf8be54bb91c75d730d9d933c6daedda9af68`, [SCIP PR33](https://github.com/sergey-gusev94/scip-dev/pull/33), branch `feat/nuclear-root-bounds`, against corrected AB5 `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Candidate option: `presolving/nuclear/enabled=TRUE`; its source default remains OFF. BASE options are empty. The recorded profile is full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, one-second shift, recipe `ec76801e5129`, harness `255831890a6a446257916e8f9e2df039976a9456`, host `dantzig.ecn.purdue.edu`. Automatic placement proves neither physical affinity nor exclusive occupancy. The memory setting is a limit, not measured peak RSS.',
        '',
        'Source readiness, two independent whole-source reviews, independent preflight and ROOT dispatch controls are immutable inputs bound in `pinned-inputs.json` and `source-profile-provenance.json`. The source-ready SHA is `e94c41a2c9dadbbd11dd2b72fc7159fdee776b849ee46521585ca9060448b29b`; ROOT dispatch seal SHA is `4cc2c31c08e7b8548ec26741cf32ad9634ff5098b9dca4d65e49a4a346539056`. The source packet qualifies only the bounded direct-selector F1 implementation and authentic local `nuclearva` case; it does not qualify every nuclear instance. Its local activation and OFF controls are not server activation evidence. The preflight primitive manifest omitted two copied nested historical receipts; ROOT supplied an additive complete closure before dispatch. This intake preserves both the original limitation and the correction.',
        '',
        'Procedural authority is pinned `PROTOCOL.md` plus the published b883 corrected-AB5 overlay. The protocol’s original A767/48-worker “current status” table is historical. The current corrected self/cache/noise reference is `40779254550` at the same full/60/24/auto/16000/recipe/harness profile. The source and dispatch gates were already authorized by ROOT. The user’s no-merge instruction still controls. This intake changes no PR, default, tag, baseline, ledger, registry or shared report.',
        '',
        'All 1,609 reused BASE objects and their original raw-line sequence match corrected self `40779254550` exactly. All 14,481 BASE/reference CSV fields also match; the origin’s four canonical files equal the separately published self copies. The reuse descriptor identifies `/local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full`, measured `2026-10-28T20:51:00.895387`, exactly the origin’s naive `finished` string. These copied results are one earlier observation. They are not new measurements or another noise sample. The earlier self is fresh AB5 versus AB5, with empty options and `base_reused_from:null`. See `BASE-identity.json`.',
        '',
        'The full API job log confirms the exact setting, `FRESH_BASE:false`, the candidate build/source/recipe, and 1,609 candidate-only progress records. Every progress name, parsed status and one-decimal wall matches its raw record. The initial `gh run view --log` response omitted benchmark stdout; the preserved API log ZIP contains the full 315,158-byte job log. The artifact archive was also retrieved read only: SHA256 `5aaaf6fe4dffdfd36449392ce05dcc433e42786e62183df50cebbbcf8dbaf1e2`, 227,690 bytes, all five members byte-identical to `canonical/`. Metadata and upload log agree on artifact ID `12997823402` and its digest. No polling/watch or workflow mutation occurred.',
        '',
        'The recorded server build recipe matches both candidate build path and accepted origin metadata. Independent recipe hashing with the prior intake’s frozen **local** conda lock yields `3f62bdc1da4b`, not the recorded server `ec76801e5129`; this same distinction was documented in the earlier JC04 intake. Both values and input bytes are retained. Local lock bytes are not substituted for the absent server lock, build log, executable or runtime dependency closure. This packet authenticates recorded source/profile/cache identity; it does not independently reproduce server packages or binaries.',
        '',
        'Correctness is read before performance. Both arms have the same four wrong flags and seven error names. No candidate-only wrong or error identity appears. All four wrong cases retain identical native status/objective/bound/nodes/return/kill fields across arms. Their finite saved-reference violations remain visible rather than being relabelled successful. This is bounded classifier/reference reconciliation, not a global correctness proof, original-point feasibility replay, attribution to the new feature, or clearance of unresolved inherited numerical errors.',
        '',
        '| Wrong identity | Pinned classifier explanation in both arms |',
        '|---|---|']
    for r in wrong_errors:
        if r['base']['class'] != 'wrong':
            continue
        why = r['classification_reasons']['base']
        lines.append(f"| {r['instance']} | {why['rule']}; normalized excess {why['normalized_excess']:.17g}, tolerance {why['tolerance']:.17g}. |")
    lines += [
        '',
        '`emfl050_5_5` has saved primal 18.91165289 below its saved dual; the reported objective/bound is 18.9135980590373. `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc` report objectives below their saved proven reference bounds beyond the harness tolerance. Prior accepted AB5 explanations concern saved-reference or feasibility-tolerance mismatches; the missing original returned points prevent a new original-feasibility determination here.',
        '',
        'The four `ann_*_tanh` reader errors retain “unsupported: tanh”; `fuzzy` retains “unsupported: vararg expression”. These five records per arm have return zero but no parsed final status, objective, bound or nodes, so return zero is not solver success. `batchs201210m` and `wastewater12m2` retain native LPERROR −6, process return 255 and no final status. Both arms reach the same retained diagnostic node/LP counters: 688/2021 and 1616/8016, respectively. Parsed incumbent/bound remain 2295891/2287345 and 2354.342/693.0847. LP counters are not error codes or full-run iteration totals. Full reasons, references, raw records and tails are in `wrong-error-investigations.json`; extracted counters are in `native-error-counter-evidence.json`. The underlying LP failures remain unexplained.',
        '',
        'Finished means solved or unverified. Before considering time, verified finishes fall 798→796, with zero unverified results in either arm, zero gains and two losses. Limits rise 800→802; wrong/error counts remain 4/7. Both lost finishes are borderline under the protocol because BASE finished after 55 seconds. The raw net is −2; excluding borderline flips leaves zero clear gains and zero clear losses, hence clear net zero. Boundary proximity is recorded rather than asserted to explain the changes.',
        '',
        '| Lost finish | Precise BASE wall → candidate wall (s) | Status | Objective | Bound | Nodes |',
        '|---|---|---|---|---|---|']
    for n in a['lost']:
        r = by_name[n]
        b, c = r['base'], r['cand']
        lines.append(f"| {n} | {b['wall']:.15g} → {c['wall']:.15g} | {b['status']} → {c['status']} | {b['objective']} → {c['objective']} | {b['bound']} → {c['bound']} | {b['nodes']} → {c['nodes']} |")
    lines += [
        '',
        'The causes of these two losses are unknown. Neither run-to-run variation nor feature overhead is established as the cause. No common finished case or other pair meets the strict conjunction candidate >2×BASE **and** >5 extra seconds, with either exact raw walls or exact decimal CSV times. Absence of that trigger does not erase smaller regressions, worse quality or wall overruns.',
        '',
        '| Timing view, one-second shift removed before ratio | BASE SGM (s) | Candidate SGM (s) | Ratio |',
        '|---|---:|---:|---:|',
        f"| Full 1609, rounded CSV, unfinished charged 60 | {a['rounded_CSV_charged_SGM']['base']:.14g} | {a['rounded_CSV_charged_SGM']['cand']:.14g} | {a['rounded_CSV_charged_SGM_ratio']:.16g} |",
        f"| Both finished 796, rounded CSV | {a['rounded_CSV_both_finished_SGM']['base']:.14g} | {a['rounded_CSV_both_finished_SGM']['cand']:.14g} | {a['rounded_CSV_both_finished_SGM']['cand']/a['rounded_CSV_both_finished_SGM']['base']:.16g} |",
        f"| Full 1609, precise raw walls, unfinished charged 60 | {a['raw_charged_SGM']['base']:.14g} | {a['raw_charged_SGM']['cand']:.14g} | {a['raw_charged_SGM_ratio']:.16g} |",
        f"| Both finished 796, precise raw walls | {a['raw_both_finished_SGM']['base']:.14g} | {a['raw_both_finished_SGM']['cand']:.14g} | {a['raw_both_finished_SGM']['cand']/a['raw_both_finished_SGM']['base']:.16g} |",
        '',
        'The corrected-self full CSV ratio is 1.0002244773630575; the same-source self comparison is descriptive context, not a cross-run variability distribution or statistical significance test. The current BASE is reused from it. The full-set ratio exceeds 1.01, so the protocol’s numerical ON conditions do not hold under either raw-net or borderline-excluded net arithmetic. This is preliminary rule arithmetic only: no official DATA vote, override, ROOT judgment or ON/OFF admission is issued.',
        '',
        f"Uncapped precise wall totals are {a['uncapped_wall_totals']['base']:.14g}→{a['uncapped_wall_totals']['cand']:.14g} seconds across all 1,609 records, an increase of {a['uncapped_wall_totals']['cand']-a['uncapped_wall_totals']['base']:.14g} seconds. These sums are accumulated process costs, not elapsed workflow duration or isolated solver CPU time. There are 1,304 positive wall deltas and 305 negative wall deltas; all are retained. The three increases above five seconds follow. `truck` remains charged 60/60 in SGM despite its actual overrun.",
        '',
        '| Added wall >5 s | BASE wall → candidate wall (s) | Added wall (s) | Native reported solver time (s) |',
        '|---|---|---:|---|']
    for n in a['added_wall_over5']:
        r = by_name[n]
        lines.append(f"| {n} | {r['base']['wall']:.15g} → {r['cand']['wall']:.15g} | {r['cost']['wall_delta']:.15g} | {r['base']['solver_time']} → {r['cand']['solver_time']} |")
    lines += [
        '',
        'SCIP’s configured 60-second solver limit is distinct from the harness process wall watchdog of 1.5×60+30=120 seconds. Hard kills increase 5→6. The inherited five identities killed in both arms are `acopf_case13659pegase_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`. The candidate additionally kills `acopf_caseactivsg25k_qcqp`: BASE wall 118.15945666702464, solver time 115.31, return zero and time-limit status; candidate wall 120.12201412394643, return −9 and no final status, solver time or parsed node count. This changed process identity is retained, with no causal claim. Each arm’s two return-255 LP errors also remain. All 25 retained native tails, all nonzero returns and all raw wall overruns are preserved in `all-overlimit-process-tails.json`. It is unknown what omitted ordinary stdout would show.',
        '',
        'The prospective affected cohort was declared before dispatch as exactly **`nuclearva`**. It stays fixed. Its per-instance view is the relevant report view; a singleton charged SGM is not a meaningful speed aggregate. Both arms stop at the time limit, with raw walls 60.041897336021066→60.0482965297997 and native reported solver time 60/60 seconds. BASE has no parsed incumbent or bound; candidate has incumbent −1.00637474257509 and dual −1.20202, against reference primal −1.01423116 and dual −1000000. Nodes fall 7270→1831. Final gap changes 1→0.16276372891042587; the missing BASE values are unknown, not zero. Candidate remains unfinished; fewer nodes at a time limit do not by themselves establish faster solving.',
        '',
        'The source’s certified cap is +1.2020200000000016 (`0x1.33b7952d234f3p+0`) before the minimization objective sign, distinct from the stronger historical eight-CW +1.2009658132060967. The cap is a bound, not an optimum or feasible point. The compatible rounded final dual does not prove the feature fired on the server: no target native activation/recognition counters, full LP statistics, feature runtime or peak RSS were artifacted. Their values remain unknown. Raw `solver_time` is a total solver field where available, not feature runtime; it is missing on 12 BASE and 13 candidate records.',
        '',
        'Outside the prospective cohort, all favorable and adverse observations remain in the full-set view. `nuclearvb` improves its incumbent −1.01424487535746→−1.01979971093384 and gains dual −1.23, with nodes 4054→2400. `nuclearvc` gains dual −1.2386775 while **losing** its incumbent −0.980254808523873→missing; nodes increase 1393→4170. These are recorded scalar observations, not an actual-activation census or permission to enlarge the prospective cohort. The other node increase is `gasoil200`, 626→630. Candidate node totals are lower on 521 cases and higher on two, with six paired rows missing at least one count; counts at binding time limits are incomplete work measures, not causal speed evidence.',
        '',
        '| Fixed quality population | n / finite references | Incumbents BASE→candidate | Bounds BASE→candidate | Incumbent better / worse / same / both missing | Bound better / worse / same / both missing |',
        '|---|---|---|---|---|---|']
    for name in ('both_limit', 'any_limit'):
        pop = q[name]
        fmt = lambda key: '/'.join(str(pop[key][c]) for c in ('better', 'worse', 'same', 'missing'))
        lines.append(f"| {name} | {pop['instances']} / {pop['with_reference']} | {pop['incumbents'][0]}→{pop['incumbents'][1]} | {pop['bounds'][0]}→{pop['bounds'][1]} | {fmt('incumbent_change')} | {fmt('bound_change')} |")
    lines += ['', '| Population | Mean final gap BASE→candidate | Mean primal gap BASE→candidate | Mean dual gap BASE→candidate |',
              '|---|---|---|---|']
    for name in ('both_limit', 'any_limit'):
        pop = q[name]
        lines.append('| ' + name + ' | ' + ' | '.join(f"{pop[k][0]:.15g}→{pop[k][1]:.15g}" for k in ('final_gap', 'primal_gap', 'dual_gap')) + ' |')
    lines += [
        '',
        'All gaps use the pinned convention: zero within tolerance, otherwise |a−b|/max(|a|,|b|), with missing values or opposite signs mapped to one. This score convention does not turn missing values into known feasible values or bounds. Reference gaps use only each fixed population’s finite reference-primal rows. Comparisons use original objective sense converted to minimization and tolerance 1e−6+1e−4 max(1,|BASE|); missing is worse than finite. For both-limit incumbents, 632 are present in both, one appears (`nuclearva`), one disappears (`nuclearvc`), and 166 are missing in both. Bounds are present in both on 740, newly present on three, missing in both on 57, and disappear on none. The any-limit population adds the two borderline lost finishes and two weaker-bound entries. Both complete populations, node comparisons, missing patterns and every raw value remain in `all-limit-quality.json` and `paired-all1609.json`.',
        '',
        'The complete adverse register contains 1,423 distinct instances, and the complete favorable register 698; membership overlaps. These deliberately retain every positive or negative precise wall delta, every exact directional gap change, tolerance-qualified incumbent/bound change, node change, lost finish, wrong/error flag, kill and return-code issue, including small changes whose cause or materiality is unknown. They are not restricted to top-eight report lists. The full JSON records retain raw precision and source fields; parallel Markdown tables are readable complete lists. `paired-costs.csv` records every pair, including zero/missing values and all uncapped costs. `added-wall-over5.json` is the complete three-case >5-second view. Empty strict-slowdown and gained-finish lists are explicit in `arithmetic.json`.',
        '',
        'Possible explanations for the full-set deterioration include feature scanning cost, changed search, and environment or clock variation, but this intake establishes none of them. A future diagnostic would need authentic native recognition/publication counters, feature cost and complete consumer/LP evidence, particularly for `nuclearva`, `nuclearvb`, `nuclearvc`, and the changed kill identity. Such diagnostic or implementation work requires a separate ROOT task. This packet performs no code changes or native experiment and makes no claim that a further improvement is proven.',
        '',
        'Reproduction uses only ordinary data calculators: `python3 preparation/prepare.py` copies pinned inputs and replays the normal harness `report` command plus `report/tools/analyze_run.py`; `python3 preparation/intake.py` independently classifies and reconciles raw/reference/CSV/summary/progress data; `python3 preparation/provenance.py` verifies recorded controls and hashes recipe inputs. The exact subprocess argv, environment overrides, exit codes, stdout/stderr and hashes are retained in `pin-commands.json`, `replay-commands.json`, `commands.json` and `build-context/recipe-reconciliation.json`. No saved mathematical/scientific producer or checker was imported or executed. The narrow raw-net/borderline-field correction and the unavailable read-path query are retained under `preparation/`.',
        '',
        'ROOT’s next step is the complete results report and its actual integration/build/readback, followed by the required fresh whole-DATA reviews and a separate recorded ROOT judgment. See `official-DATA-review-brief.md`. This packet is sealed only as preliminary preparation. Its seal binds exact file membership, unchanged canonical originals and immutable source/preflight/dispatch inputs, and verifies that the 476 protected user files remain byte-identical.'
    ]
    (I / 'report.md').write_text('\n'.join(lines) + '\n')
    files = ['canonical-manifest.json', 'canonical/run.json', 'canonical/results.jsonl', 'canonical/instances.csv',
             'canonical/summary.json', 'canonical/report.md', 'intake/pinned-inputs.json', 'intake/replay-commands.json',
             'intake/calculator/analysis.json', 'intake/pinned-tools/bench.py', 'intake/pinned-tools/analyze_run.py',
             'intake/reference/instancedata.csv', 'intake/origin40779254550/results.jsonl',
             'intake/published-self40779254550/run.json', 'intake/published-self40779254550/instances.csv',
             'intake/published-self40779254550/summary.json', 'intake/published-self40779254550/report.md']
    inputs = {name: {'sha256': hashlib.sha256((P / name).read_bytes()).hexdigest(), 'bytes': (P / name).stat().st_size} for name in files}
    (I / 'calculator-inputs.json').write_text(json.dumps(inputs, indent=2, sort_keys=True) + '\n')
    brief = [
        '**Fresh official DATA-review brief — no vote supplied.** This is an unaccepted intake handoff. Neither this author nor its checks supplies an official DATA verdict, ROOT performance judgment, override, admission or default recommendation. ROOT must first create and check the complete actual results report; the existing queued-snapshot report proposal is untouched. All data remains PRELIMINARY / UNACCEPTED until the separate required gates pass.',
        '',
        'Review the entire exact final data/report chain for SCIP run 41097288193, not only favorable target data. Independently check all 3,218 records, all 1,609 CSV pairs and references, exact corrected BASE identity, the frozen prospective singleton, all source/profile/workflow/cache/noise roles, full-run and paired-limit calculations, all adverse and favorable lists, error explanations, process costs and report accuracy/completeness. Fresh reviewers should bind the final integrated report and source data hashes, preserve any adverse findings and prior failures, and avoid modifying canonical artifacts or authority records. Source reviews C/D and preflight are separate earlier gates, not DATA reviews.',
        '',
        'Authoritative source/control inputs are the unmodified source-r2 ready packet (ready SHA e94c41a2c9dadbbd11dd2b72fc7159fdee776b849ee46521585ca9060448b29b), ROOT dispatch seal (SHA 4cc2c31c08e7b8548ec26741cf32ad9634ff5098b9dca4d65e49a4a346539056), corrected AB5 overlay pinned from report b88359fc660a6f595e92334c5240b6a87ca0bff8, and normal harness 255831890a6a446257916e8f9e2df039976a9456. Full immutable input inventory is `pinned-inputs.json`; exact calculator inputs and scripts are in `calculator-inputs.json`. The final local `seal.json` and `ready.json` bind this preliminary packet without claiming report publication.',
        '',
        '| Input | SHA256 | Bytes |', '|---|---|---:|']
    for name in files[:6]:
        brief.append(f"| {name} | {inputs[name]['sha256']} | {inputs[name]['bytes']} |")
    brief += [
        '',
        'The candidate `d0faf8be54bb91c75d730d9d933c6daedda9af68` must match PR33 and exact `presolving/nuclear/enabled=TRUE`; the base is AB5 (`ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`) with empty options. The full run uses 1,609 instances, 60 seconds, 24 automatic workers, 16,000 MB, a one-second shift, recipe `ec76801e5129` and no fresh BASE. The actual BASE raw objects and lines match source/cache/noise origin `40779254550` exactly. A reused arm is not a fresh observation. Preserve naive measured timestamps and the absence of physical isolation or a cross-run noise distribution.',
        '',
        'The artifact ZIP digest, its five canonical members and workflow metadata/log are authenticated. Use `workflow-complete-job.log` or the preserved API ZIP, since the first gh view response omits benchmark stdout. The full log corroborates 1609 candidate-only progress lines. The normal harness `report` replay reproduces all three output bytes; ordinary analyze_run full-set and fixed-singleton views reconcile against independent stdlib calculations. Actual server dependencies/executable/native statistics are not attested by a matching run metadata recipe. The prior frozen local lock produces 3f62bdc1da4b, whereas actual current and origin metadata record ec76801e5129; this known local/server distinction remains explicit.',
        '',
        'Inspect all four inherited wrong identities and seven inherited errors, even though no candidate-only identity appears. Wrong: emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc, hybriddynamic_varcc. Errors: ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh, ann_peaks_tanh, batchs201210m, fuzzy, wastewater12m2. Numeric classifier reasons and tails are complete in `wrong-error-investigations.json`. Unsupported readers can return zero; native LPERROR −6 has return 255 and diagnostic counters 688/2021 and 1616/8016. Finite checker explanations do not establish original-point feasibility or global correctness. No causal attribution of a new wrong result is asserted.',
        '',
        'Keep finish counts ahead of timing: 798→796, no gains, losses `blend480` and `fo8` both borderline above 55 seconds. Raw net −2 and clear net zero after excluding borderline flips are distinct. Causes remain unknown. The full 1,609-instance rounded charged SGM ratio is 1.0136170626339949; the common 796-finish ratio is 1.0377194352567398. Raw-wall ratios differ slightly due to CSV rounding. No strict >2× AND >5-second pair exists. Retain uncapped +5-second costs on `autocorr_bern20-10`, `clay0205hfsg` and `truck`, and the extra candidate kill `acopf_caseactivsg25k_qcqp`. Total raw walls and every positive/negative delta remain in `paired-costs.csv`; all process tails remain in `all-overlimit-process-tails.json`. Numerical ON criteria do not hold; any official recommendation or ROOT judgment remains for the later authorized stage.',
        '',
        'The fixed prospective cohort is singleton `nuclearva` only. It remains unfinished: wall 60.041897336021066→60.0482965297997 seconds, nodes 7270→1831, objective missing→−1.00637474257509 and bound missing→−1.20202. Record quality; do not describe 60/60 charged times as equal-quality solves or singleton SGM as meaningful speed evidence. Source cap 1.2020200000000016 differs from stronger historical CW bound 1.2009658132060967; neither is an optimum or feasible-point claim. Feature activation, LP counters, feature runtime and RSS on the server remain unknown. Local qualification is not server evidence.',
        '',
        'Do not omit the noncohort `nuclearvb` improvement or `nuclearvc`’s mixed result: `nuclearvc` gains a bound but loses its incumbent and increases nodes 1393→4170. No scalar change proves actual activation or permits posthoc cohort expansion. The 800 both-limit and 802 any-limit populations include all missing patterns. Incumbents 633→633 mask one gain and one disappearance; bounds change 740→743. Both-limit comparisons are 2/29/603/166 for incumbents and 3/282/458/57 for bounds, ordered better/worse/same/both missing. The any-limit population adds two weaker-bound losses. Whole adverse/favorable lists are complete unions, and overlap is intentional. Causes and full native LP/feature costs remain unresolved.',
        '',
        'Required remaining publication gate: ROOT integrates the full theory/source/results/decision/limitations structure in the actual shared report; builds, checks and reads it back; obtains the required fresh whole-report and official DATA reviews on exact final bytes; then records its separate performance judgment and admission. The intake author has not done these steps and does not authorize them by this brief. No PR merge, baseline/tag/default movement or new experiment follows automatically.'
    ]
    (I / 'official-DATA-review-brief.md').write_text('\n'.join(brief) + '\n')
    (P / 'README.md').write_text(
        '**PRELIMINARY / UNACCEPTED.** Completed SCIP OT02 run41097288193 intake; no official DATA vote, ROOT judgment, admission or speed recommendation.\n\n'
        'Read [intake/report.md](intake/report.md), [fresh official DATA-review brief](intake/official-DATA-review-brief.md), '
        '[reconciliation](intake/reconciliation.json), [arithmetic](intake/arithmetic.json), '
        '[complete adverse list](intake/adverse-register.md), [complete favorable list](intake/favorable-register.md), '
        '[all3218 classifications](intake/classification-all3218.json), [all1609 pairs](intake/paired-all1609.json), '
        '[fixed native target](intake/native-target.json), and [ready receipt](ready.json).\n\n'
        'Canonical five files stay byte-identical to the successful workflow artifact. ROOT report integration, actual-report checks, independent official DATA reviews and final ROOT judgment remain pending. No children, native execution, solver/report mutation, dispatch, watch, PR or baseline/default/tag change occurred.\n')
    print(json.dumps({'report_bytes': (I / 'report.md').stat().st_size,
                      'review_brief_bytes': (I / 'official-DATA-review-brief.md').stat().st_size,
                      'calculator_input_hashes': len(inputs)}))

if __name__ == '__main__':
    main()
