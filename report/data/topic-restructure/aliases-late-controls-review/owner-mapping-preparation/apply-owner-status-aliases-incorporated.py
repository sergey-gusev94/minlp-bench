#!/usr/bin/env python3
"""Owner-only aliases status update after the approved same-comparison append.

Prepared externally; this script has not been executed against the report worktree.
It writes only the three campaign JSONs and introduction/features/report README.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, copy, csv, hashlib, io, json, subprocess

PARENT = 'ec02c27496ffa825a3569fc2c30012918bbcded7'
W_DEFAULT = Path('/home/sgusev/worktrees/minlp-campaign-report')
RID = 40809990538
FID = 'scip-binary-aliases'
CAND = '2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9'
BASE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
ROOT = '4db15bb51f08c045cebfde3849c66d822b2e97ae8bf8ff6e73f7900b4a53b1f7'
ACCEPTED = 'b6f777b10fb62deb2ca48ca8959f193baaf8ddea01b927f446bae2d81348704a'
BODY = '4fadea94cece5f37bc84f2eeb7c39eea6cda9cef4b354086bd1b8cbcf3926764'
PUB = 'f76971ef688a193ef03cee2fc218a62658f31c5aa66423f072a240d9e118e053'
REG = '5a1be830f10afa87e82de15ec3ce00ee29da292b63a233eadeabbf8f37e98caf'
NAMES = ('checkpoint-validation.json', 'workflow-status.json', 'current-source-chapters.json')

def check(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def apply_owner_status(worktree, master_path, ledger_path, record, event):
    w = Path(worktree).resolve(); r = w / 'report'
    master_path = Path(master_path); ledger_path = Path(ledger_path)
    def frozen(rel):
        return subprocess.check_output(['git', 'show', PARENT + ':' + rel], cwd=w)
    master = json.loads(master_path.read_text())
    rows = list(csv.DictReader(io.StringIO(ledger_path.read_text())))
    old_master = json.loads(frozen('report/data/campaign-decisions/measured-decisions.json'))
    old_rows = list(csv.DictReader(io.StringIO(frozen('report/decisions.csv').decode())))
    check(len(old_master) == 58 and len(old_rows) == 66, 'Wrong frozen parent counts.')
    check(len(master) == 59 and master[:58] == old_master and master[-1] == record, 'Append one approved judgment; preserve all 58 master predecessors.')
    check(len(rows) == 67 and rows[:66] == old_rows, 'Append one ledger row; preserve all 66 predecessors.')
    check(record['feature'] == FID and record['candidate'] == CAND and record['baseline'] == BASE and str(record['run']) == str(RID), 'Wrong same-comparison identity.')
    check(record['accepted_recommendation'] == record['numerical_default'] == 'on' and record['judgment_override'] is False, 'Wrong advice/default/override.')
    check(record['root_receipt_sha256'] == ROOT and record['accepted_packet_sha256'] == ACCEPTED, 'Wrong final accepted packet.')
    check(record['runs'] == ['40809990538', '40779254550', '40817702688', '40876751066'] and rows[-1]['runs'].split() == record['runs'], 'Preserve exact accepted USED order.')
    check(rows[-1]['name'] == 'binary-aliases' and rows[-1]['commit'] == CAND and rows[-1]['outcome'] == 'on', 'Wrong final ledger event.')
    required = {'feature': FID, 'run': RID, 'candidate': CAND, 'recommendation': 'on', 'root_sha256': ROOT, 'accepted_sha256': ACCEPTED, 'body_sha256': BODY, 'publication_sha256': PUB, 'registry_sha256': REG}
    for key, value in required.items():
        check(event.get(key) == value, 'Wrong or missing exact event field: ' + key)
    prior = [x for x in old_master if x['feature'] == FID and x.get('source_epoch') == 'scip-corrected-ab5d7f0d']
    check(len(prior) == 1 and prior[0]['accepted_recommendation'] == 'off' and prior[0]['candidate'] == CAND and prior[0]['run'] == str(RID), 'Preserve the original same-comparison OFF.')
    check(record['full'] == prior[0]['full'] and record['affected'] == prior[0]['affected'], 'Late controls do not revise feature metrics.')
    topic_map = json.loads((r / 'data/campaign-execution/topic-map.json').read_text())
    ids = {f['id'] for t in topic_map['topics'] if t.get('document') == 'main' for f in t['features']}
    latest = {x['feature']: x for x in master}; main = {k: v for k, v in latest.items() if k in ids}
    epoch = [x for x in master if x.get('source_epoch') == 'scip-corrected-ab5d7f0d']
    ep_latest = {x['feature']: x for x in epoch}
    comparisons = {(x['feature'], x['candidate'], x['baseline'], str(x['run'])) for x in epoch}
    check(len(main) == 42 and sum(x['accepted_recommendation'] == 'on' for x in main.values()) == 14, 'Wrong current main count.')
    check(len(latest) == 43 and sum(x['accepted_recommendation'] == 'on' for x in latest.values()) == 14, 'Archive must remain separate and stored.')
    check(len(epoch) == 21 and len(comparisons) == 20 and len(ep_latest) == 19 and sum(x['accepted_recommendation'] == 'on' for x in ep_latest.values()) == 6, 'Distinguish topic, comparison and judgment counts.')
    paths = {name: r / 'data/campaign-execution' / name for name in NAMES}
    before = {p: p.read_bytes() for p in paths.values()}
    for name, p in paths.items():
        check(before[p] == frozen(str(p.relative_to(w))), 'Status file differs from frozen parent: ' + name)
    docs = {name: json.loads(before[p]) for name, p in paths.items()}
    cp = docs['checkpoint-validation.json']; flow = docs['workflow-status.json']; src = docs['current-source-chapters.json']
    run_arrays = {k: copy.deepcopy(flow[k]) for k in ('completed_successful_runs', 'completed_successful_feature_runs', 'accepted_decision_runs')}
    check(all(RID in values for values in run_arrays.values()), 'The existing feature run must already be recorded.')
    run_counts = (cp['completed_successful_runs'], cp['completed_successful_feature_runs'])
    alias = next(x for x in src['features'] if x.get('solver') == 'scip' and x.get('feature') == 'binary-aliases')
    historical = {k: copy.deepcopy(v) for k, v in alias.items() if k.startswith('historical_')}
    check(alias['candidate'] == alias['corrected_published_candidate'] == CAND and alias['current_performance_run'] == RID, 'Owning candidate/run must stay unchanged.')
    check(alias['historical_measured_candidate_a767'] == 'a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a', 'Do not replace historical a767 source.')
    alias.update(current_performance_candidate=CAND, current_performance_source_epoch='scip-corrected-ab5d7f0d', current_performance_judgment_sha256=ROOT, current_measured_PR_body_sha256=BODY, corrected_published_body_sha256=BODY, current_measured_PR_publication_sha256=PUB)
    if 'current_PR_body_sha256' in alias:
        alias['current_PR_body_sha256'] = BODY
    alias['current_status'] = 'Current AB5 aliases ON/default ON after both audited late controls; unchanged 2bae/run40809990538. Original OFF remains history. All losses, quality deficits, costs and process risk remain; PR6 open/unmerged/default FALSE.'
    alias['corrected_candidate_validation_status'] = 'Same-source DATA and final independently reviewed late-controls ON successor are incorporated. Bounded loss explanation changes advice only, not source, metrics, BASE/noise or defaults. No new experiment or comparison.'
    check(all(alias[k] == v for k, v in historical.items()), 'Historical source/publication fields changed.')
    for row in src['features']:
        for key in ('chapter', 'implementation', 'theory', 'results', 'discussion', 'provenance'):
            if row.get(key) and key + '_sha256' in row:
                bound = w / row[key]; check(bound.is_file(), 'Missing bound report file: ' + str(bound))
                row[key + '_sha256'] = digest(bound.read_bytes())
    scope = ('Incorporated main view: 22 Discopt and 19 current AB5 native topics plus one historical native OFF; main42=14 ON/28 OFF. '
             'AB5 topics19=6 ON/13 OFF retain20 distinct source comparisons and21 accepted judgment records. '
             'Expected qualified-HEAD advice41=14 ON/27 OFF; frontier execution and independent DATA are complete, but no final accepted judgment is incorporated. '
             'Both corrected-SCIP controls and the aliases late-controls ON successor are incorporated. Original aliases OFF and all source history remain immutable. No new comparison, run, baseline/noise, source, default or merge event.')
    known = ('Aliases late-controls ON is incorporated for the unchanged measured comparison, retaining its original OFF. A61 OFF and both controls remain incorporated. '
             'Frontier execution and independent DATA are complete; its final judgment is not incorporated in this report view. All executions are complete, while final judgment, report checks and readiness remain separate.')
    for name, d in docs.items():
        check(d['current_AB5_recommendations'] == 19 and d['current_AB5_on'] == 5 and d['current_AB5_off'] == 14, 'Wrong preceding AB5 topic counts.')
        d['snapshot_utc'] = datetime.now(timezone.utc).isoformat()
        replacements = {'accepted_on': 14, 'accepted_off': 28, 'historical_master_performance_records': 59,
            'chronological_feature_decision_events': 61, 'chronological_performance_decision_events': 60, 'total_ledger_rows': 67,
            'root_accepted_on_known': 14, 'root_accepted_off_known': 29,
            'root_accepted_active_on_known': 14, 'root_accepted_active_off_known': 28}
        for key, value in replacements.items():
            if key in d: d[key] = value
        d['current_AB5_on'] = 6; d['current_AB5_off'] = 13
        d['current_AB5_feature_comparisons'] = 20; d['current_AB5_judgment_records'] = 21
        d['current_qualified_HEAD_on'] = 14; d['current_qualified_HEAD_off'] = 27
        d['source_epoch_performance_scope'] = scope; d['known_recommendations_scope'] = known
        if 'accepted_counts_scope' in d:
            d['accepted_counts_scope'] = 'Latest main view has42=14 ON/28 OFF:22 Discopt,19 current AB5 native topics and one historical native OFF. All59 master records remain append-only;20 AB5 comparisons carry21 judgment records. Archive OFF is separate.'
        if 'root_accepted_counts_scope' in d:
            d['root_accepted_counts_scope'] = 'Overall latest view43=14 ON/29 OFF includes the separately archived OFF. Main42=14 ON/28 OFF. Historical source and prior OFF judgments remain append-only.'
        d['source_approval_scope'] = 'All corrected native heads remain separately qualified/published. Nineteen AB5 topic recommendations retain20 distinct comparisons and21 judgments. Frontier execution and DATA are complete; final judgment is not incorporated. Source qualification and DATA do not themselves supply advice.'
        d['current_batch_source_events'] = [copy.deepcopy(event)]
        frontier = d['frontier_completed_OP_reviews_pending']
        check(frontier['run'] == 40909287519 and frontier['incorporated_feature_event'] is False, 'Unexpected frontier advice event.')
        frontier['execution_complete'] = True; frontier['independent_DATA_complete'] = True
        frontier.pop('DATA_or_judgment_approval', None)
        frontier['final_judgment_incorporated'] = False
        frontier['scope'] = 'Execution and independent DATA complete; no final accepted performance judgment incorporated. This status does not create a feature event.'
        if 'scip_corrected_baseline_validation_pending_scope' in d:
            d['scip_corrected_baseline_validation_pending_scope'] = 'One frontier current-source performance judgment remains unincorporated; execution and independent DATA are complete. A61 and late aliases are incorporated; core AB5 self/freeze are unchanged.'
        if 'remaining_benchmark_job_plan' in d:
            d['remaining_benchmark_job_plan']['scope'] = 'Historical job counts and release boundaries remain snapshots. All executions and both controls are complete; frontier independent DATA is complete with no accepted judgment incorporated. Late aliases successor adds one judgment only, no comparison/run/baseline/noise event.'
    cp['decision_ledger_sha256'] = digest(ledger_path.read_bytes()); cp['measured_matrix_sha256'] = digest(master_path.read_bytes())
    cp['note'] = 'Aliases late-controls ON successor incorporated as one new judgment on unchanged2bae/run40809990538; master59/ledger67 preserve all predecessors. No run/comparison/source/default/merge or baseline/noise increment. Both controls and all adverse evidence remain; frontier judgment alone is not incorporated.'
    cp['decision_data_delta'] = 'Main42=14 ON/28 OFF; overall43=14 ON/29 OFF with archive. Native AB5 topics19=6 ON/13 OFF,20 comparisons,21 judgments. Performance events60/scope1/baseline6 total67. Expected qualified-HEAD41=14 ON/27 OFF.'
    cp['aliases_late_controls_accepted_packet_sha256'] = ACCEPTED
    cp['pdf_validation_scope'] = 'Prior PDF validation is historical; owner must rebuild and bind current PDF/indexes after the aliases incorporation. This helper performs no PDF validation.'
    flow['note'] = known + ' Both controls remain incorporated descriptive data; no BASE/noise/default/source/merge change.'
    check(all(flow[k] == v for k, v in run_arrays.items()) and run_counts == (cp['completed_successful_runs'], cp['completed_successful_feature_runs']), 'Run arrays and successful-run counters must remain exactly unchanged.')
    pairs = json.loads(Path(__file__).with_name('aliases-status-exact-replacements-incorporated.json').read_text())
    output = {paths[name]: json.dumps(d, indent=2).encode() + b'\n' for name, d in docs.items()}
    for rel, replacements in pairs.items():
        p = r / rel; data = p.read_bytes(); before[p] = data
        check(data == frozen(str(p.relative_to(w))), 'Summary differs from frozen parent: ' + rel)
        text = data.decode()
        for old, new in replacements:
            check(text.count(old) == 1, 'Expected one exact replacement in ' + rel + ': ' + old)
            text = text.replace(old, new)
        output[p] = text.encode()
    check(len(output) == 6, 'The helper may write only six authorized status files.')
    for p, data in before.items(): check(p.read_bytes() == data, 'Concurrent status edit before write: ' + str(p))
    for p, data in output.items(): p.write_bytes(data)
    return {'status': 'Aliases late-controls successor incorporated in six status files', 'master':59, 'ledger':67,
        'main':{'count':42,'on':14,'off':28}, 'overall_including_archive':{'count':43,'on':14,'off':29},
        'AB5_topics':{'count':19,'on':6,'off':13}, 'AB5_comparisons':20, 'AB5_judgment_records':21,
        'successful_run_arrays_unchanged':True, 'qualified_HEAD_advice':{'count':41,'on':14,'off':27},
        'frontier': 'Execution and DATA complete; final accepted judgment not incorporated',
        'written':[str(p.relative_to(w)) for p in output], 'PDF_and_final_checks':'Owner pending; not performed here'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--worktree', type=Path, default=W_DEFAULT)
    parser.add_argument('--master', type=Path); parser.add_argument('--ledger', type=Path)
    parser.add_argument('--event-json', required=True); args = parser.parse_args()
    master = args.master or args.worktree / 'report/data/campaign-decisions/measured-decisions.json'
    ledger = args.ledger or args.worktree / 'report/decisions.csv'
    print(json.dumps(apply_owner_status(args.worktree, master, ledger, json.loads(master.read_text())[-1], json.loads(args.event_json)), indent=2))
