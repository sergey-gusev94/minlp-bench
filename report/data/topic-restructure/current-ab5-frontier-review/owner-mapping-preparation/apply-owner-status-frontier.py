#!/usr/bin/env python3
"""Owner-only frontier status update after one approved master/ledger append.

Prepared externally. This helper is not executed or compiled during preparation.
It writes only three campaign-execution JSONs and introduction/features/README.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, copy, csv, hashlib, io, json, subprocess

W_DEFAULT = Path('/home/sgusev/worktrees/minlp-campaign-report')
RID = 40909287519
FID = 'scip-count-frontier'
CAND = 'f6a65b63666e5eddaf86b81e451dc85908f7b49b'
OLD = 'cf98703939f5b3e284e123ffaeb7102f8f743319'
BASE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
ROOT = '58407a17a511e40a4f51a91dad4adacbb1be584dd4400df7ada6e5abd061eb73'
ACCEPTED = '3378593fa538555cd61c685d8ae1f321eeebda36086319cf206bec1b15ed35d6'
BODY = 'a61dcae9d385abab5220b71324963f0f0686da0a8e33a9738effcd70c60da04e'
PUB = '950a49aba8f2ee43b59f2114e639ce7aaa9ec80f060f7c84c2919ceaf2ee0e18'
REG = '56f2d65c8a9823a9bd7b239bfd7e65d5f02056675551a05a468af4c717809848'
ACCOUNTING = {'original_path': '/home/sgusev/work/minlp-campaign/final-campaign-preparation/final-execution-accounting-20261029T1728/receipt.json', 'sha256': '587166488ecfbe91c4dbb091fb47a0908229459775b0f79819cd658e72d84f2f', 'role': 'Completed operational accounting only; not a new baseline/noise event or global correctness claim.'}
NAMES = ('checkpoint-validation.json', 'workflow-status.json', 'current-source-chapters.json')

def check(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def apply_owner_status(worktree, master_path, ledger_path, record, event):
    w = Path(worktree).resolve(); r = w / 'report'
    # The owner pins this exact post-alias parent after publication, not the older ec02 checkpoint.
    parent = json.loads(Path(__file__).with_name('frontier-status-parent.json').read_text())['parent_commit']
    check(isinstance(parent, str) and len(parent) == 40, 'Post-alias owner parent must be pinned before use.')
    check(subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=w, text=True).strip() == parent, 'Wrong owner parent HEAD.')
    def frozen(rel):
        return subprocess.check_output(['git', 'show', parent + ':' + rel], cwd=w)
    master_path = Path(master_path); ledger_path = Path(ledger_path)
    master = json.loads(master_path.read_text()); rows = list(csv.DictReader(io.StringIO(ledger_path.read_text())))
    old_master = json.loads(frozen('report/data/campaign-decisions/measured-decisions.json'))
    old_rows = list(csv.DictReader(io.StringIO(frozen('report/decisions.csv').decode())))
    check(len(old_master) == 59 and len(old_rows) == 67, 'Expected the published post-alias59/67 parent.')
    check(len(master) == 60 and master[:59] == old_master and master[-1] == record, 'Append exactly one approved frontier record; preserve all59 predecessors.')
    check(len(rows) == 68 and rows[:67] == old_rows, 'Append exactly one frontier ledger row; preserve all67 predecessors.')
    check(record['feature'] == FID and record['candidate'] == CAND and record['baseline'] == BASE and str(record['run']) == str(RID), 'Wrong source comparison.')
    check(record['accepted_recommendation'] == record['numerical_default'] == 'off' and record['judgment_override'] is False, 'Wrong advice/default/override.')
    check(record['root_receipt_sha256'] == ROOT and record['accepted_packet_sha256'] == ACCEPTED, 'Wrong final accepted packet.')
    check(rows[-1]['name'] == 'count-frontier' and rows[-1]['commit'] == CAND and rows[-1]['outcome'] == 'off' and rows[-1]['runs'].split() == record['runs'], 'Wrong final ledger identity or USED order.')
    required = {'feature': FID, 'run': RID, 'candidate': CAND, 'recommendation': 'off', 'root_sha256': ROOT, 'accepted_sha256': ACCEPTED, 'body_sha256': BODY, 'publication_sha256': PUB, 'registry_sha256': REG}
    for key, value in required.items(): check(event.get(key) == value, 'Wrong or missing exact event field: ' + key)
    prior = next(x for x in old_master if x['feature'] == FID)
    check(prior['candidate'] == OLD and prior['accepted_recommendation'] == 'off', 'Retain old a767 frontier OFF history.')
    topic_map = json.loads((r / 'data/campaign-execution/topic-map.json').read_text())
    ids = {f['id'] for t in topic_map['topics'] if t.get('document') == 'main' for f in t['features']}
    latest = {x['feature']:x for x in master}; main = {k:v for k,v in latest.items() if k in ids}
    epoch = [x for x in master if x.get('source_epoch') == 'scip-corrected-ab5d7f0d']
    ep_latest = {x['feature']:x for x in epoch}
    comparisons = {(x['feature'],x['candidate'],x['baseline'],str(x['run'])) for x in epoch}
    check(len(main) == 42 and sum(x['accepted_recommendation'] == 'on' for x in main.values()) == 14, 'Wrong final main view.')
    check(len(latest) == 43 and sum(x['accepted_recommendation'] == 'on' for x in latest.values()) == 14, 'Archived OFF must remain separate and stored.')
    check(len(epoch) == 22 and len(ep_latest) == 20 and len(comparisons) == 21 and sum(x['accepted_recommendation'] == 'on' for x in ep_latest.values()) == 6, 'Do not conflate topic, comparison and judgment counts.')
    paths = {name:r / 'data/campaign-execution' / name for name in NAMES}
    before = {p:p.read_bytes() for p in paths.values()}
    for name,p in paths.items(): check(before[p] == frozen(str(p.relative_to(w))), 'Status file differs from the pinned parent: ' + name)
    docs = {name:json.loads(before[p]) for name,p in paths.items()}
    cp = docs['checkpoint-validation.json']; flow = docs['workflow-status.json']; src = docs['current-source-chapters.json']
    controls = flow['supplementary_baseline_controls']['current_disposition']
    check(controls['logical_slots'] == 4 and controls['remaining_logical_slots'] == 0, 'All four controls must already be incorporated.')
    check(cp['completed_successful_runs'] == 68 and len(flow['completed_successful_runs']) == 68, 'Expected68 recorded successful workflows before frontier.')
    before_arrays = {k:copy.deepcopy(flow[k]) for k in ('completed_successful_runs','completed_successful_feature_runs','accepted_decision_runs')}
    for key,values in before_arrays.items():
        check(RID not in values, 'Do not add frontier twice: ' + key); flow[key].append(RID)
    cp['completed_successful_runs'] += 1; cp['completed_successful_feature_runs'] += 1
    frontier = next(x for x in src['features'] if x.get('solver') == 'scip' and x.get('feature') == 'count-frontier')
    historical = {k:copy.deepcopy(v) for k,v in frontier.items() if k.startswith('historical_')}
    check(frontier['candidate'] == OLD and frontier['corrected_published_candidate'] == CAND, 'Expected old owning binding and already qualified AB5 head.')
    frontier['historical_measured_candidate_a767'] = OLD
    frontier.update(candidate=CAND, current_performance_candidate=CAND, current_performance_run=RID, current_performance_source_epoch='scip-corrected-ab5d7f0d', current_performance_judgment_sha256=ROOT, current_measured_PR_body_sha256=BODY, corrected_published_body_sha256=BODY, current_measured_PR_publication_sha256=PUB)
    frontier['current_status'] = 'Current AB5 frontier OFF agrees with default; run40909287519 retains no target completion or scored timing gain, all303 adverse cases, three costs and new25k unknown risk. Old a767 OFF remains history; PR18 open/unmerged/default FALSE.'
    frontier['corrected_candidate_validation_status'] = 'Exact-source qualification, DATA and final independently reviewed OFF judgment are incorporated. Both descriptive controls retain separate roles; no further source revision or experiment is supported.'
    frontier['corrected_source_local_qualification'] = 'Current AB5 exact head remains qualified and published; source-specific measurement, DATA and final OFF advice are now incorporated. Old a767 qualification remains historical.'
    check(all(frontier[k] == v for k,v in historical.items()), 'Historical source/publication bindings changed.')
    for row in src['features']:
        for key in ('chapter','implementation','theory','results','discussion','provenance'):
            if row.get(key) and key + '_sha256' in row:
                bound = w / row[key]; check(bound.is_file(), 'Missing bound report file: ' + str(bound))
                row[key + '_sha256'] = digest(bound.read_bytes())
    scope = ('All42 current qualified-head recommendations are incorporated:14 ON/28 OFF, with22 Discopt and20 current AB5 native topics. '
             'AB5 topics20=6 ON/14 OFF retain21 distinct source comparisons and22 judgment records. '
             'Both controls, the aliases late-controls successor and frontier final OFF are incorporated; all historical source and prior judgments remain. '
             'There are no remaining executions, DATA reviews, performance judgments, controls or supported source variants to incorporate. Final report checks and readiness remain pending; no baseline/noise/default/merge change or global correctness claim.')
    historical_keys = ('remaining_benchmark_job_plan','active_submissions','active_submissions_scope','received_measurement_audits_pending','received_measurements_with_audit_pending','received_OP_only_completed_run_snapshots','later_final_DATA_pending_adjudication','frontier_completed_OP_reviews_pending')
    for name,d in docs.items():
        check(d['current_AB5_recommendations'] == 19 and d['current_AB5_on'] == 6 and d['current_AB5_off'] == 13 and d['current_AB5_feature_comparisons'] == 20 and d['current_AB5_judgment_records'] == 21, 'Wrong post-alias before state.')
        d['snapshot_utc'] = datetime.now(timezone.utc).isoformat()
        history = {k:copy.deepcopy(d[k]) for k in historical_keys if k in d}
        d['historical_pre_final_completion_snapshots'] = {'scope':'Historical recovery/job/received-audit observations; not the current remaining-work state.', 'parent_commit':parent, 'fields':history}
        for key in ('active_submissions','received_measurement_audits_pending','received_measurements_with_audit_pending','received_OP_only_completed_run_snapshots','later_final_DATA_pending_adjudication'):
            if key in d: d[key] = []
        d.pop('frontier_completed_OP_reviews_pending',None)
        d['remaining_benchmark_job_plan'] = {'remaining_executions':0,'remaining_performance_judgments':0,'remaining_DATA_reviews':0,'remaining_controls':0,'remaining_supported_source_variants':0,'scope':'All accepted source-specific results and both controls are incorporated. Final report checks and readiness remain pending.', 'final_execution_accounting':copy.deepcopy(ACCOUNTING)}
        for key in ('historical_scip_recommendations_pending_validation','historical_scip_on_pending_validation','historical_scip_off_pending_validation','scip_corrected_baseline_validation_pending','corrected_source_feature_measurements_pending'):
            if key in d: d[key] = 0
        for key in ('qualified_source_revision_comparisons_pending','pending_native_final_decisions','pending_report_integrations','unincorporated_root_recommendations','received_measurement_audits_pending','current_qualified_HEAD_performance_pending'):
            if key in d: d[key] = []
        for key,value in {'historical_master_performance_records':60,'chronological_feature_decision_events':62,'chronological_performance_decision_events':61,'total_ledger_rows':68}.items():
            if key in d: d[key] = value
        d['current_AB5_recommendations'] = 20; d['current_AB5_on'] = 6; d['current_AB5_off'] = 14
        d['current_AB5_feature_comparisons'] = 21; d['current_AB5_judgment_records'] = 22
        d['current_qualified_HEAD_recommendations'] = 42; d['current_qualified_HEAD_on'] = 14; d['current_qualified_HEAD_off'] = 28
        d['source_epoch_performance_scope'] = scope; d['known_recommendations_scope'] = scope
        d['source_approval_scope'] = 'All42 current qualified heads now have their own accepted performance advice. Qualification, DATA and advice remain distinct finite contracts; inherited errors, limits, losses, costs and risks are retained. No global bug-freedom claim.'
        if 'accepted_counts_scope' in d: d['accepted_counts_scope'] = 'Latest main42=14 ON/28 OFF across22 Discopt and20 current AB5 native topics. All60 master records remain append-only;21 AB5 comparisons carry22 judgments. Archived OFF is separate.'
        if 'root_accepted_counts_scope' in d: d['root_accepted_counts_scope'] = 'Overall latest43=14 ON/29 OFF includes archived OFF; main42=14 ON/28 OFF. All current heads match accepted advice; historical source and prior judgments remain append-only.'
        if 'scip_corrected_baseline_validation_pending_scope' in d: d['scip_corrected_baseline_validation_pending_scope'] = 'No corrected-source feature judgment or source revision remains unincorporated. Baseline/self/freeze and inherited diagnostics retain their exact source-scoped roles.'
        d['final_execution_accounting'] = copy.deepcopy(ACCOUNTING)
        d['remaining_executions'] = 0; d['remaining_performance_judgments'] = 0; d['remaining_controls'] = 0; d['remaining_source_variants'] = 0
        d['final_report_checks_complete'] = False; d['report_ready_for_review'] = False
        d['current_batch_source_events'] = [copy.deepcopy(event)]
    if 'active_dispatcher' in flow:
        flow['active_dispatcher']['service_status_during_report_closure'] = 'ACTIVE under coordinator/root ownership. Existing PID/session fields are historical observations; this helper performs no operator action or shutdown.'
    flow['active_submissions'] = []; flow['active_submissions_scope'] = 'No remaining server submissions. Earlier07:44 recovery observations are retained under historical_pre_final_completion_snapshots.'
    cp['decision_ledger_sha256'] = digest(ledger_path.read_bytes()); cp['measured_matrix_sha256'] = digest(master_path.read_bytes())
    cp['note'] = 'Final frontier OFF incorporated as one new source comparison/run. Master60/ledger68 preserve all59/67 predecessors. All42 current heads now match accepted advice14 ON/28 OFF. Historical plans stay snapshots; final report checks/readiness remain pending.'
    cp['decision_data_delta'] = 'Frontier adds only run40909287519: successful workflows68 to69, AB5 comparisons20 to21 and judgments21 to22. Native topics20=6 ON/14 OFF; main42=14 ON/28 OFF unchanged. Overall43 includes archived OFF; baseline events6 and scope event1 unchanged.'
    cp['frontier_AB5_accepted_packet_sha256'] = ACCEPTED
    cp['pdf_validation_scope'] = 'Owner must rebuild and bind the final PDF/indexes and complete final checks; this helper claims no new PDF validation or report-readiness action.'
    flow['note'] = scope
    check(all(flow[k] == v + [RID] for k,v in before_arrays.items()), 'Only frontier may be added to the three run arrays.')
    pairs = json.loads(Path(__file__).with_name('frontier-status-exact-replacements.json').read_text())
    output = {paths[name]:json.dumps(d,indent=2).encode()+b'\n' for name,d in docs.items()}
    for rel,replacements in pairs.items():
        p = r / rel; data = p.read_bytes(); before[p] = data
        check(data == frozen(str(p.relative_to(w))), 'Summary differs from the pinned parent: ' + rel)
        text = data.decode()
        for old,new in replacements:
            check(text.count(old) == 1, 'Expected one exact replacement in ' + rel + ': ' + old); text = text.replace(old,new)
        output[p] = text.encode()
    check(len(output) == 6, 'Only six authorized status files may be written.')
    for p,data in before.items(): check(p.read_bytes() == data, 'Concurrent status edit before write: ' + str(p))
    for p,data in output.items(): p.write_bytes(data)
    return {'status':'Final frontier accepted OFF incorporated in six status files','master':60,'ledger':68,'main':{'count':42,'on':14,'off':28},'AB5_topics':{'count':20,'on':6,'off':14},'AB5_comparisons':21,'AB5_judgments':22,'successful_workflows':69,'only_run_added':RID,'remaining_executions_and_advice':0,'final_report_checks_and_readiness':'Owner pending; no action performed here','written':[str(p.relative_to(w)) for p in output]}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--worktree',type=Path,default=W_DEFAULT); parser.add_argument('--master',type=Path); parser.add_argument('--ledger',type=Path); parser.add_argument('--event-json',required=True); args = parser.parse_args()
    master = args.master or args.worktree / 'report/data/campaign-decisions/measured-decisions.json'; ledger = args.ledger or args.worktree / 'report/decisions.csv'
    print(json.dumps(apply_owner_status(args.worktree,master,ledger,json.loads(master.read_text())[-1],json.loads(args.event_json)),indent=2))
