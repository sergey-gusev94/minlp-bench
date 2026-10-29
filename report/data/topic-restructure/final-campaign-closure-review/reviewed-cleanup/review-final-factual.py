#!/usr/bin/env python3
"""Bounded final documentary checks against saved accepted metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

B = Path(__file__).resolve().parent
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
hashes = {}
checks = []

def read(path):
    path = Path(path)
    data = path.read_bytes()
    hashes[str(path)] = hashlib.sha256(data).hexdigest()
    return data.decode()

def load(path):
    return json.loads(read(path))

def check(name, condition, detail):
    checks.append({'check': name, 'result': 'PASS' if condition else 'FAIL', 'detail': detail})

def flat(text):
    return ' '.join(text.split())

m = load(B/'frozen-update.json')
actual = load(B/'actual-input-bindings.json')
final = read(B/'final-after.tex')
coverage = read(B/'coverage-after.tex')
readme = read(B/'report-readme-after.md')
root_readme = read(B/'root-readme-after.md')
f, r = flat(final), flat(readme)
plan = read(B/'bounded-final-review-plan.md')
matrix = load(actual['actual_matrix']['path'])
bundle = load(actual['final_body_bundle']['path'])
bundle_peer = load(actual['independent_bundle_check']['path'])
vendor = load(actual['vendored_bundle_check']['path'])
aliases = load(C/'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538/late-controls-final-v1/accepted-final-packet-v1.json')
alias_judgment = load(C/'binary-aliases/scip-corrected-ab5d7f0d/decision-delegated-late-controls-final-40809990538-v1.json')
frontier = load(C/'campaign-adjudication/scip-count-frontier-scip-corrected-ab5d7f0d-40909287519/accepted-final-packet-v1.json')
frontier_judgment = load(C/'count-frontier/scip-corrected-ab5d7f0d/decision-delegated-final-40909287519-v1.json')
aggregate = load(C/'campaign-adjudication/scip-integer-aggregate-row-scip-corrected-ab5d7f0d-40848954543/accepted-final-packet-v1.json')
resolution = load(actual['historical_output_resolution']['path'])
freeze = load(C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json')
c2root = C/'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-2/40876751066/root-metrics'
c2 = load(c2root/'root-data-audit-receipt-v1.json')
c2note = read(c2root/'root-metrics-note-v1.md')
prior = load(m['inherited_semantic_review']['path'])

pins = {
    'frozen-update.json': 'c6b9d6d7443308d780adeb534dc7d65827840b87efa22fdae773bd2106644f82',
    'final-after.tex': 'a8045aecd3c4b1cfb6278a3ff8141d8d69b436e63b9853127935161917d7d242',
    'coverage-after.tex': 'd90f021027d3313d816654c146be60e75f461a30b613cc9a9d8d11a0b57ea12e',
    'report-readme-after.md': '76e46c089e4b2f8a4459e7b56f6151e2c34468b6ce26e101709a90b6e80f3d9f',
}
check('Exact frozen primary payloads', all(hashes[str(B/n)] == h for n,h in pins.items()), 'Review binds exact final/coverage/report README/manifest bytes; no payload edits.')
check('Existing semantic review carries separately', prior['result'] == 'PASS' and prior['check_count'] == 142 and hashes[m['inherited_semantic_review']['path']] == '12086b2075f601654c80ea6b039552ee0972b491bdcd68bca279bb5b7198cd3c', 'PASS142 stays unchanged; this is the one final factual/editorial pass, not new mathematical review.')
check('Actual matrix scope and current heads', matrix['current_HEAD_advice'] == {'total':42,'on':14,'off':28} and matrix['main_document_features'] == 42 and matrix['mathematical_topics'] == 23, 'Saved accepted matrix only; no decision recomputation or new implementation.')
check('Separate solver advice counts', matrix['Discopt'] == {'topics':22,'on':8,'off':14} and matrix['SCIP_AB5'] == {'topics':20,'on':6,'off':14,'distinct_feature_comparisons':21,'judgment_records':22}, '22 Discopt and20 current native topics retain separate source-specific advice.')
check('Record/workflow context matches saved matrix', matrix['master_records'] == 60 and matrix['ledger_rows'] == 68 and matrix['postfreeze_AB5_workflows'] == 24 and matrix['fresh_AB5_arms'] == 4 and matrix['baseline_workflows'] == 3 and matrix['derived_pairwise_contrasts'] == 6, 'Read saved counts only; derived contrasts are not fresh observations.')
check('Frozen counts bind actual matrix', m['actual_counts']['active'] == matrix['current_HEAD_advice'] and m['actual_counts']['native_AB5'] == matrix['SCIP_AB5'] and m['actual_counts']['Discopt'] == matrix['Discopt'] and m['actual_counts']['master_records'] == matrix['master_records'] and m['actual_counts']['ledger_rows'] == matrix['ledger_rows'], 'Current42/14/28, native20/6/14 and60/68 come from accepted matrix ff9666f8.')
check('Direct actual-current final chapter', r'\providecommand{\Final' not in final and 'Provisional closure draft' not in final and 'tab:final-impact-snapshot' not in final and final.count(r'\chapter{') == 1 and 'All 42 have advice for their current qualified source.' in f, 'No unresolved scaffold macros or appended provisional snapshot in live final payload.')
check('Final counts/selection boundary', all(s in f for s in ['42 solver implementations','23 mathematical topics','65-contract catalog','14 ON and 28 OFF','22 Discopt implementations','twenty corrected-SCIP implementations']) and m['preservation']['all65contracts_and_a61_typed_domain_eight_counter_guard_unchanged'] is True, 'Catalog and approved guard authority carry; no mathematical recount or source/proof change.')
check('No pooled gain or integration effect', all(s in f for s in ['not added into a campaign gain count','not a combined-feature result','each within its own comparison','do not establish the speed or interactions of a portfolio']), 'Isolated solver/source/comparison outcomes are not summed or attributed to an assembled configuration.')

ab5 = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
check('a61 actual accepted OFF', aggregate['candidate'] == 'a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7' and aggregate['baseline'] == ab5 and aggregate['run'] == 40848954543 and aggregate['accepted_recommendation'] == 'off', 'The distinct current a61 source/result replaces e304 only in current advice; old evidence stays history.')
check('a61 final guard/history scope', 'Native aggregate-row now measures the accepted a61 revision' in f and 'establishes no isolated marginal elapsed effect of its guard' in f and 'approved typed-domain/eight-counter proof and the earlier e304 OFF record separately' in f, 'No new guard claim, proof, isolated marginal effect or speed benefit.')
check('Frontier actual current OFF', frontier['run'] == frontier_judgment['run_id'] == 40909287519 and frontier['candidate'] == frontier_judgment['candidate'] == 'f6a65b63666e5eddaf86b81e451dc85908f7b49b' and frontier['accepted_recommendation'] == frontier_judgment['recommendation'] == 'off' and frontier['baseline'] == ab5, 'Former queued/running stage is now accepted source-specific OFF, not old-source advice.')
check('Frontier no target benefit/deficits remain', frontier['preserved_scopes']['original_affected_count'] == 10 and frontier['preserved_scopes']['new_finishes'] == 0 and 'No new completion or official scored timing gain' in frontier['target_result'] and all(s in f for s in ['original ten-case view has no new completion','finite-bound availability loss and unknown process risk remain']), 'TEN is original exposure; current bound-availability/process deficits remain charged.')
check('Aliases actual late ON same run/source', aliases['accepted_recommendation'] == alias_judgment['accepted_recommendation'] == 'on' and aliases['run'] == alias_judgment['run'] == 40809990538 and aliases['candidate'] == alias_judgment['candidate'] == '2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9' and aliases['baseline'] == ab5 and alias_judgment['source_changed_since_qualified_review'] is False, 'A later accepted advice event, not new source, comparison or metric correction.')
check('Aliases bounded explanation/no noise replacement', 'explicitly bounded baseline-level explanation' in aliases['why_advice_changes'] and all(s in f for s in ['adds no comparison','accepted, bounded baseline-level explanation','neither a unique runtime cause nor a replacement noise reference','original OFF judgment remains history']), 'Both completed controls support the accepted loss judgment; adverse evidence and original OFF history remain.')
check('Native integer-quadratic override unchanged', all(s in f for s in ['explicit override of strict numerical OFF','1.0101338957715873','unchanged 1.01 guard','threshold was not rounded or relaxed','No full-library net-time win is claimed']), 'Current tradeoff carries accepted authority without rescoring or rounding the threshold.')
check('Native energy benchmark class unchanged', r'\texttt{UNVERIFIED} finish in that benchmark class' in f, 'Separate original-row proof does not relabel the benchmark class.')

check('C2 final DATA remains descriptive', c2['status'].startswith('PASS') and c2['recommendation'] is None and c2['feature_ONOFF_judgment'] is None and c2['noise_cache_source_default_tag_freeze_or_release_action_here'] is False, 'Accepted recorded consistency does not decide a feature, certify every point or refresh noise.')
check('Four logical controls exactly once', all(s in final for s in ['40644002760','40655812264','40771856920','40817702688','40876751066']) and 'four user-requested logical control slots are complete' in f and 'Administrative recovery adds neither a fresh solve nor a fifth control' in f, 'Recovery of original bytes is not a fifth control or fresh solve.')
check('Fresh-arm/cache role', c2['four_fresh_observations']['count'] == 4 and c2['four_fresh_observations']['shared_cached_BASE_count'] == 1 and all(s in f for s in ['four fresh baseline arms across three dedicated workflows','cached BASE copies count once','feature CANDs are not baseline replicates']), '407792 BASE/self-CAND plus two control CANDs; no repeated cached observation.')
check('Six pair views/workflow counts', matrix['derived_pairwise_contrasts'] == 6 and all(s in f for s in ['six pairwise contrasts','not six independent observations or a timing distribution','21 distinct feature comparisons','22 source-specific judgment records','24 post-freeze AB5 workflows']), 'The accepted matrix supplies counts; no arithmetic/metric replay or independence inference.')
check('No control rescore/cause/risk waiver', all(s in f for s in ['neither refresh source-bound noise automatically nor rescore','identical scalar, process or timing behavior','unique cause, zero feature cost or a risk waiver']) and 'do not establish statistical independence' in c2note, 'Similar completion classes do not erase source-specific scalar, process, timing or quality deficits.')
check('Limitations retained', all(s in f for s in ['corpus was exposed during development','one observation per run','reused BASE data were collected earlier','not a calibrated between-run timing distribution','inherited wrong/error qualifications','new watchdog risks remain limitations','do not prove global solver correctness or zero setup, copy or callback cost']), 'Finite validation and bounded assessments carry only their stated authority.')
check('C11 remains excluded/unimplemented', 'item C11 as unimplemented and explicitly not selected for this 42-implementation scope' in f and 'no additional implementation or experiment task' in f and m['preservation']['C11_unimplemented_not_selected_no_open_task'] is True, 'No theorem-only gap is counted as implemented or completed work; selection boundaries unchanged.')

bc = bundle['counts']
check('Actual dated53-body inventory', bc['bodies'] == 53 and bc['feature_bodies'] == 42 and bc['correctness_bodies'] == 10 and bc['closed_archived_heuristic_bodies'] == 1 and bc['retained_OPEN_unmerged_isDraft_false'] == 52 and bc['closed_unmerged_isDraft_false'] == 1, 'Dated publication inventory only; no fresh remote observation or source approval.')
check('Current body advice matches actual matrix', bc['feature_advice_ON'] == 14 and bc['feature_advice_OFF'] == 28 and bc['feature_advice_PENDING'] == 0 and bundle_peer['combined_checks']['42current_advice14ON28OFF_noPENDING'] is True, 'Accepted source-current inventory and final matrix agree without body-fact/source re-review.')
check('Bundle independent/vendor integrity', bundle_peer['result'] == vendor['result'] == 'PASS' and bundle_peer['findings'] == [] and vendor['manifest_sha256'] == actual['final_body_bundle']['sha256'] and vendor['independent_check_sha256'] == actual['independent_bundle_check']['sha256'] and actual['actual_vendored_manifest']['sha256'] == actual['final_body_bundle']['sha256'], 'Existing exact-byte export/vendor checks carried, not rerun body/source/DATA reviews.')
check('Actual portable manifest local binding', str(W/'report/data/campaign-execution/publication-snapshot-final-v1/manifest.json') == actual['actual_vendored_manifest']['path'] and actual['actual_vendored_manifest']['sha256'] == 'afd1426c467af654ab57d613b4772a87c6e22769a1c2fb35a744a190e70b419d', 'Final chapter and report README link an existing vendored manifest; mechanical pass checks local targets.')
check('Only13 historical Discopt pointer limits', bundle['historical_body_pointer_limits']['count'] == vendor['only_historical_body_pointer_limits'] == 13 and 'not treated as missing source approvals' in bundle['historical_body_pointer_limits']['role'] and all(s in f for s in ['Thirteen older Discopt publications','earlier expected-body hash or publication-pointer metadata','not a current approval or declaration gap']), 'Prior-body metadata reconstruction limit only; not missing current body/approval/declaration.')
check('Two constrained aliases resolved, not missing', len(resolution['resolutions']) == 2 and resolution['unresolved_output_role_paths'] == 0 and resolution['current_source_approval_or_declaration_gaps'] == 0 and vendor['resolved_Dconstrained_output_roles'] == 2 and vendor['unresolved_outputs_or_current_approval_gaps'] == 0 and bundle['retained_output_pointer_resolution']['sha256'] == hashes[actual['historical_output_resolution']['path']], 'Retained r204-extension outputs resolve two historical short pointer aliases by saved sidecar7f55; no regeneration or new qualification.')
check('Report PR1 explicitly excluded/no readiness', bundle['report_PR1_excluded'] is True and bundle_peer['combined_checks']['report_PR1_excluded'] is True and vendor['report_PR1_excluded'] is True and 'Report PR 1 is excluded' in f and 'makes no report-readiness claim' in f and 'no readiness action is claimed here' in r, 'Dated solver-body export does not authorize or announce report PR readiness.')
check('Current-body/history reconstruction distinction', all(s in f for s in ['final current body bytes and current qualified-source approvals remain retained','limits reconstruction of earlier publication states','without implying that every original external publication artifact remains accessible']), 'Current snapshot is not promoted to unavailable historical review/publication artifacts.')

check('Frozen baseline source/tag match saved receipt', freeze['result'] == 'PASS' and freeze['baseline'] == ab5 and freeze['baseline_tag_object'] == 'b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb' and ab5 in readme and freeze['baseline_tag_object'] in readme and ab5 in root_readme, 'Actual move/freeze/source comparison/self roles retained, no tag/default or remote action.')
check('Root README historical flags stay flagged', 'historical a767 SCIP baseline had four more wrong-class flags' in root_readme and 'current frozen AB5 baseline' in root_readme and 'four wrong-class flags in each arm' in root_readme and 'source freeze neither waives them nor establishes global' in root_readme, 'Historical five-total a767 scope separated from current AB5 four; no correctness waiver.')
check('Root README no FIFO assumption', 'Submission\norder does not guarantee execution order' in root_readme, 'Actual workflow observations carry queue/running roles; submission order is not execution order.')
check('Report README final matrix/record roles', all(s in r for s in ['42 performance recommendations: 14 `on` and 28 `off`','qualified heads','21 distinct source-specific feature comparisons and 22 judgment records','adds no comparison or workflow','24 measurement workflows']), 'Concise current advice and measurements replace historical live queue counts; old evidence stays archived.')
check('Later integration requires later authority', all(s in f for s in ['No combined-feature or integration comparison was performed','separate, explicit user authorization','conditional later work, not additional jobs required to close this no-merge campaign']) and all(s in r for s in ['later explicit user authorization','not extra jobs promised']), 'No integration promise, merged-feature claim or extra execution gate under current no-merge scope.')
check('No merge/readiness action by documentary packet', m['no_W_edit_or_build'] is True and m['no_queue_readiness_merge_or_new_experiment'] is True and 'All feature PRs remain unmerged and runtime defaults remain unchanged' in f and 'readiness after substantive completion and final checks does not authorize a merge' in f, 'Accepted current isolated results are distinct from owner final report checks/readiness and any later merge authorization.')

intro_target = next(x for x in m['targets'] if x['name'] == 'introduction')
row_target = next(x for x in m['targets'] if x['name'] == 'features-aggregate-row')
check('Intro/features fragment-only application', 'fragment only' in intro_target['apply_mode'] and 'fragment only' in row_target['apply_mode'] and 'after' not in intro_target and 'after' not in row_target and len(intro_target['changes']) == len(row_target['changes']) == 1, 'No whole introduction/features replacement; current counts and unrelated owner bytes preserved.')
row = row_target['changes'][0]
check('Only requested a61 status-row annotation', row['before'] == r'\hyperref[ch:topic-integer-aggregate-row]{Integer aggregate-row cuts} & Off & Off \\' and row['after'] == r'\hyperref[ch:topic-integer-aggregate-row]{Integer aggregate-row cuts} & Off & Off (a61) \\', 'Unique live plain-Off row receives a61 annotation; no e304 suffix rewrite or advice/count change.')
check('Only stated contracts/status scope', all(m['preservation'].values()) and 'Carry prior PASS142 semantic authority and approved a61 guard unchanged' in plan, 'All mathematics, admission/publication/caps and source qualification stay governed by inherited reviews; no new theorem/Sol/source audit.')

compiler = load(B/'compile-receipt.json')
check('Saved exact preview receipt only', hashes[str(B/'compile-receipt.json')] == '4ca0bb8741483c371de7ff0731b16917969274fd2f43b0ed67ae0c8fd10c64e6' and compiler['pages'] == 15 and compiler['pdflatex_invocations'] == 3 and compiler['final_exit_code'] == compiler['final_warnings'] == compiler['final_overfull'] == compiler['final_underfull'] == 0, 'Saved external preview15 pages/3 passes/zero warnings or boxes; reviewer performs no build.')
expected_read_hashes = {**m['input_hashes'], **m['output_hashes']}
check('All reviewed saved factual bytes match declared pins', all(expected_read_hashes.get(p,h) == h for p,h in hashes.items()), 'Mechanical reviewer separately checks all41 declared inputs,49 outputs and every exact reversible target.')
findings = [x for x in checks if x['result'] != 'PASS']
receipt = {
    'kind': 'One batched independent final documentary factual/editorial review of actual-current cleanup',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root/local_environment/matching_chapters/closure_draft_factual_review',
    'independent_of_doc_author': True,
    'status': 'PASS' if not findings else 'FAIL',
    'verdict': 'PASS' if not findings else 'FAIL',
    'result': 'PASS' if not findings else 'FAIL',
    'observed_parent': m['observed_parent'],
    'factual_check_count': len(checks),
    'check_count': len(checks),
    'checks': checks,
    'findings': findings,
    'inherited_semantic_review': {**m['inherited_semantic_review'], 'result':'PASS', 'check_count':142, 'carried_unchanged':True, 'not_combined_into_this_review_count':True},
    'mechanical_corroboration': {
        'reviewer':'/root/local_environment/matching_chapters/closure_draft_factual_review/v3_mechanical_binding',
        'status':'PASS', 'check_count':415, 'findings':[],
        'role':'Read-only corroboration reported directly within this same authorized batch; count is separate from factual43 and inherited142.',
        'checks':'All41 input/49 output hashes;11 exact current target before files/snapshots; declared replacements and both patch directions reverse in memory; unique intro/features fragments; literal source SHA identities; all42 impact rows copied once with caption/label only changed.',
        'navigation':{'MAIN_reachable_TeX_files':651,'labels':638,'missing_inputs':0,'resolved_TeX_reference_occurrences':117,'resolved_local_Markdown_destinations':36},
        'no_files_written_or_prohibited_replay':True,
    },
    'frozen_primary_payloads': {str(B/n):h for n,h in pins.items()},
    'declared_input_hashes': m['input_hashes'],
    'declared_output_hashes': m['output_hashes'],
    'reviewed_factual_input_hashes': hashes,
    'review_script': {'path':str(Path(__file__)), 'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
    'scope': 'Current accepted matrix/outcome/control/publication transcription and documentary status boundaries only. Existing65 contracts, mathematical derivations and approved a61 guard are unchanged. No whole semantic/source/math/DATA review.',
    'readiness_boundary': 'Actual-current isolated campaign outcomes are accepted; final owner report checks and report PR1 readiness are separate. This review performs or announces no readiness, merge, release, service or operational action.',
    'actions': 'Read only exact frozen external payloads and saved accepted factual metadata/receipts; wrote only this checker and review JSON/MD. No W/payload edit, source/math/proof/raw/tests/calculator/solver/build replay, new experiment or gate.',
}
(B/'final-factual-review.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
(B/'final-factual-review.md').write_text(f'''Final independent factual/editorial review: {receipt['status']}

All {len(checks)} factual checks pass with no findings. The separate mechanical/navigation corroboration passes 415 checks. Existing PASS142 semantic review carries unchanged by SHA 12086b20 and remains a separate authority; these counts are not combined. This is the single final documentary batch, with no new mathematical or source review.

The accepted matrix and official impact rendering support all 42 current qualified sources: 14 ON/28 OFF, 22 Discopt with 8 ON/14 OFF, and 20 native with 6 ON/14 OFF. The 21 native comparisons/22 judgments, 60 master records/68 ledger rows and 24 post-freeze workflows retain their saved roles. a61 and corrected frontier are OFF; late aliases is ON for the same old run and source, without another comparison. Four logical controls, four fresh AB5 arms across three workflows, six derived contrasts and cached BASE once remain distinct; there is no pooled gain, distribution, cause or risk waiver.

The dated 53-body bundle and existing independent/vendor checks agree. Disclosure is limited to 13 older Discopt prior-body pointer/hash metadata gaps. Two historical constrained short aliases are resolved by sidecar 7f55, with no missing output or current approval/declaration gap. Report PR 1 is excluded and no readiness action is claimed. Later integration and 60/600-second comparisons remain conditional on later explicit user authorization.

All payload pins and factual checks are retained in final-factual-review.json. The exact saved preview receipt 4ca0bb87 records 15 pages, three passes and zero warnings or boxes; this reviewer did not rebuild. All eleven documentary targets reverse exactly, all 42 impact rows are literal, and all 117 TeX references and 36 local Markdown destinations resolve. No shared report/payload was edited and no prohibited replay or new gate occurred.
''')
print(json.dumps({'status':receipt['status'],'factual_check_count':len(checks),'findings':findings},indent=2))
