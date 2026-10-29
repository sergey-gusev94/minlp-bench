#!/usr/bin/env python3
"""Owner-invoked six-file a61 status update, AFTER one master/ledger append.

This helper was prepared externally and has not been run in the worktree.
It changes only three campaign-execution JSONs and intro/features/README.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, copy, csv, hashlib, io, json, subprocess

PARENT='c06123d22935bda1bd734a978a30c8c1cabae839'
W_DEFAULT=Path('/home/sgusev/worktrees/minlp-campaign-report')
RID=40848954543
FID='scip-integer-aggregate-row'
CAND='a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7'
OLD='e304924ba00c79c40b74de83fdfbbc26e5b176de'
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
ROOT='5405135ff49dc94d0adda9a2f82329837e3712c2fb7254c15668f221106c0043'
ACCEPTED='ae88d2b49e62ab929bf7a980f921beec8873a6faafd6f771fde7ca09bdbf018a'
BODY='21d2ed0211c163151c25bb41916c9f1b11ef5d277aa55255b007d834e721f2a3'
PUB='f76a244d41d4af877f4d81c4eb2cb46764e56e18afbfefe7245ed1cfb3c87d0e'
REG='5b29a0a2478b71d71b2b3894fc3b01ca92389a38043ed4fa8d942a5641608d7a'
JSON_NAMES=('checkpoint-validation.json','workflow-status.json','current-source-chapters.json')

def check(ok,message):
    if not ok: raise ValueError(message)

def digest(data):return hashlib.sha256(data).hexdigest()

def apply_owner_status(worktree,master_path,ledger_path,record,event):
    w=Path(worktree).resolve();r=w/'report'
    master_path=Path(master_path);ledger_path=Path(ledger_path)
    master=json.loads(master_path.read_text());rows=list(csv.DictReader(io.StringIO(ledger_path.read_text())))
    old_master=json.loads(subprocess.check_output(['git','show',PARENT+':report/data/campaign-decisions/measured-decisions.json'],cwd=w))
    old_rows=list(csv.DictReader(io.StringIO(subprocess.check_output(['git','show',PARENT+':report/decisions.csv'],cwd=w).decode())))
    check(len(master)==58 and master[:57]==old_master and master[-1]==record,'Append exactly one approved a61 record before this helper.')
    check(len(rows)==66 and rows[:65]==old_rows,'Append exactly one ledger row; preserve all65 predecessors.')
    check(record['feature']==FID and record['candidate']==CAND and record['baseline']==BASE and str(record['run'])==str(RID),'Wrong record identity.')
    check(record['accepted_recommendation']=='off' and record['numerical_default']=='off' and not record['judgment_override'],'Wrong advice/default.')
    check(record['root_receipt_sha256']==ROOT and record['accepted_packet_sha256']==ACCEPTED,'Wrong accepted packet.')
    check(record['runs']==['40779254550','40817702688',str(RID)] and rows[-1]['runs'].split()==record['runs'],'USED order changed.')
    check(rows[-1]['commit']==CAND and rows[-1]['outcome']=='off','Wrong last ledger event.')
    for key,value in {'feature':FID,'run':RID,'candidate':CAND,'recommendation':'off','root_sha256':ROOT,'accepted_sha256':ACCEPTED,'body_sha256':BODY,'publication_sha256':PUB,'registry_sha256':REG}.items():
        check(event.get(key)==value,'Wrong or missing verified event field: '+key)
    topic_map=json.loads((r/'data/campaign-execution/topic-map.json').read_text())
    ids={f['id'] for t in topic_map['topics'] if t.get('document')=='main' for f in t['features']}
    latest={x['feature']:x for x in master};main={k:v for k,v in latest.items() if k in ids}
    epoch=[x for x in master if x.get('source_epoch')=='scip-corrected-ab5d7f0d'];ep_latest={x['feature']:x for x in epoch}
    comparison_keys={(x['feature'],x['candidate'],x['baseline'],str(x['run'])) for x in epoch}
    check(len(main)==42 and sum(x['accepted_recommendation']=='on' for x in main.values())==13,'Unexpected current-main advice.')
    check(len(epoch)==20 and len(comparison_keys)==20 and len(ep_latest)==19,'Do not conflate20 comparisons/judgments with19 topics.')
    files={name:r/'data/campaign-execution'/name for name in JSON_NAMES}
    docs={name:json.loads(path.read_text()) for name,path in files.items()}
    before={path:path.read_bytes() for path in files.values()}
    cp=docs['checkpoint-validation.json'];flow=docs['workflow-status.json'];src=docs['current-source-chapters.json']
    check(cp['historical_master_performance_records']==57 and cp['total_ledger_rows']==65,'Helper already applied or wrong checkpoint.')
    check(cp['completed_successful_runs']==len(flow['completed_successful_runs']) and cp['completed_successful_feature_runs']==len(flow['completed_successful_feature_runs']),'Existing run counters disagree with arrays.')
    for key in ('completed_successful_runs','completed_successful_feature_runs','accepted_decision_runs'):
        check(RID not in flow[key],'a61 must increment each run list exactly once.');flow[key].append(RID)
    cp['completed_successful_runs']+=1;cp['completed_successful_feature_runs']+=1
    agg=next(x for x in src['features'] if x.get('solver')=='scip' and x.get('feature')=='integer-aggregate-row')
    check(agg['candidate']==CAND and agg['corrected_published_candidate']==CAND,'Owning source is already a61; do not replace history.')
    check(agg['historical_qualified_candidate_a767']=='9bd4bf672f606ba5d05524170e52a9de11e34a4c','Historical a767 binding changed.')
    check(agg['current_performance_candidate']==OLD and agg['current_performance_run']==40822514230,'Expected measured e304 predecessor.')
    agg.update(current_performance_candidate=CAND,current_performance_run=RID,current_performance_source_epoch='scip-corrected-ab5d7f0d',current_performance_judgment_sha256=ROOT,current_measured_PR_body_sha256=BODY,current_PR_body_sha256=BODY,corrected_published_body_sha256=BODY,current_measured_PR_publication_sha256=PUB)
    agg['current_status']='Current exact a61/AB5 comparison is accepted OFF, agreeing with default. Original848 exposure remains unchanged, not admission/activity. E304 OFF stays prior-source history; no causal marginal guard saving or cure is inferred. PR20 open/unmerged/defaultFALSE.'
    agg['corrected_candidate_validation_status']='A61 qualification remains complete and its distinct comparison/DATA/independent OFF judgment are accepted. No new source/default/merge change; all losses, costs, quality and current process risk remain.'
    agg.pop('qualified_revision_comparison_pending',None)
    # Only existing path/hash pairs are refreshed; aggregate has no provenance key.
    agg_keys=set(agg)
    for x in src['features']:
        for key in ('chapter','implementation','theory','results','discussion','provenance'):
            if x.get(key) and key+'_sha256' in x:
                path=w/x[key];check(path.is_file(),'Missing bound report file: '+str(path));x[key+'_sha256']=digest(path.read_bytes())
    check('provenance' not in agg_keys and 'provenance' not in agg,'Do not invent aggregate provenance metadata.')
    shared_scope='Nineteen native AB5 topics supply5 ON/14 OFF, with twenty distinct source-specific comparisons and judgment records including e304 and a61. One historical native OFF awaits its running frontier comparison. Current expected qualified-HEAD advice is41=13 ON/28 OFF; current mixed-head main advice remains42=13 ON/29 OFF. Completed, independently audited control2 descriptive data await incorporation in the report; late-aliases original OFF remains current pending a separate accepted reassessment. No baseline/noise/default/merge event.'
    control_old='Both Discopt controls and corrected-SCIP control1 are incorporated as descriptive data. Only corrected-SCIP control2 remains. Reused BASE counts once; no noise, freeze or feature advice changes.'
    control_new='Both Discopt controls and corrected-SCIP control1 are incorporated as descriptive data. Completed, independently audited corrected-SCIP control2 descriptive data await incorporation in the report. Frontier is running with no accepted AB5 decision. Reused BASE counts once; no noise, freeze or feature advice changes.'
    for name,d in docs.items():
        check(d['current_AB5_recommendations']==19 and d['current_AB5_on']==5 and d['current_AB5_off']==14,'Wrong distinct-topic counts.')
        pending=d['qualified_source_revision_comparisons_pending']
        matched=[x for x in pending if int(x.get('run_id',0))==RID]
        check(len(matched)==1 and matched[0]['candidate']==CAND,'Expected one pending a61 comparison.')
        d['qualified_source_revision_comparisons_pending']=[x for x in pending if int(x.get('run_id',0))!=RID]
        d['snapshot_utc']=datetime.now(timezone.utc).isoformat()
        for key,value in {'accepted_decisions':42,'accepted_current_features':42,'accepted_on':13,'accepted_off':29,'historical_master_performance_records':58,'chronological_feature_decision_events':60,'chronological_performance_decision_events':59,'total_ledger_rows':66}.items():
            if key in d:d[key]=value
        d['current_AB5_feature_comparisons']=20;d['current_AB5_judgment_records']=20
        d['current_qualified_HEAD_recommendations']=41;d['current_qualified_HEAD_on']=13;d['current_qualified_HEAD_off']=28;d['current_qualified_HEAD_performance_pending']=['scip-count-frontier']
        d['source_epoch_performance_scope']=shared_scope
        check(d['supplementary_controls_current_state']==control_old,'Control status changed; rebind this narrow helper.')
        d['supplementary_controls_current_state']=control_new
        d['known_recommendations_scope']='A61 OFF is incorporated as a distinct comparison; e304 remains immutable source history. Frontier running is not a decision; completed, independently audited control2 descriptive data await report incorporation. Late-aliases exact2bae OFF remains current until a separate accepted successor. Saved current-HEAD inventory is not final fresh body/readiness PASS.'
        d['current_batch_source_events']=[copy.deepcopy(event)]
        if 'source_approval_scope' in d:d['source_approval_scope']='All corrected native heads remain separately qualified/published. Nineteen current AB5 topic judgments are represented by twenty source-specific comparisons/judgments; frontier performance remains pending. Source qualification does not replace DATA or advice.'
        if 'accepted_counts_scope' in d:d['accepted_counts_scope']='Latest main view:22 Discopt,19 AB5 native topics and one historical native OFF. All58 master records remain append-only;20 AB5 comparisons are not20 distinct native recommendations. The archive OFF is separate.'
        if 'scip_corrected_baseline_validation_pending_scope' in d:d['scip_corrected_baseline_validation_pending_scope']='One original native frontier source remeasurement remains pending; a61 revision is accepted and no longer pending. Core AB5 baseline/self are already frozen and unchanged.'
        if 'remaining_benchmark_job_plan' in d:d['remaining_benchmark_job_plan']['scope']='Earlier job/advice counts and release boundaries remain historical. A61 comparison is incorporated; frontier is running, control2 is complete and independently audited with report integration pending, and tentative late-aliases reassessment is a separate same-comparison judgment task. No new run, noise or baseline gate is added.'
    cp['decision_ledger_sha256']=digest(ledger_path.read_bytes());cp['measured_matrix_sha256']=digest(master_path.read_bytes())
    cp['note']='One distinct a61 OFF comparison appended; old57 master objects/65 ledger rows remain unchanged. Full/exposure deficits and current process risk retained; e304 history not rescored. Only408489 adds one successful/accepted feature run; independently audited control2 report integration is a separate status.'
    cp['decision_data_delta']='Master58/ledger66;main42=13 ON/29 OFF. AB5 latest topics19=5 ON/14 OFF;distinct comparisons20/judgments20. Expected current qualified-HEAD advice41;frontier pending. No baseline/noise/control/reassessment/source/default/merge event.'
    cp['a61_AB5_accepted_packet_sha256']=ACCEPTED
    cp['pdf_validation_scope']='Prior PDF validation remains historical. Owner must rebuild/rebind PDF, indexes and final checks after the a61 content update; this helper claims no new PDF validation.'
    flow['note']='A61 OFF is accepted and incorporated. Frontier is RUNNING without accepted corrected-source advice; independently audited control2 descriptive data await report integration. Exact2bae aliases OFF remains current pending separately accepted same-comparison reassessment. No source/noise/baseline/default/merge event.'
    replacements={
      'chapters/features.tex':[
        ('retains 57 measured recommendations','retains 58 measured recommendations'),('retains 58 performance-decision events','retains 59 performance-decision events'),
        ('Nineteen native AB5 measurements supply five ON and fourteen OFF recommendations;', 'Nineteen native AB5 topics supply five ON and fourteen OFF recommendations; twenty source-specific comparisons and judgment records are retained;'),
        ('aggregate-row OFF result measures e304; its separately qualified a61\nrevision has a submitted comparison and no performance result. Every prior\nrecord remains, and source publication supplies no performance advice.', 'aggregate-row current OFF result measures a61; e304 OFF remains prior-source history. The 848 exposure remains unchanged and no marginal guard-effect claim is made. Current expected qualified-HEAD advice covers 41 implementations, with frontier pending. Every prior\nrecord remains, and source publication supplies no performance advice.')],
      'chapters/introduction.tex':[
        ('The report incorporates nineteen native AB5 measurements: five ON and fourteen\nOFF recommendations.', 'The report incorporates nineteen native AB5 topic recommendations: five ON and fourteen\nOFF, across twenty distinct source-specific comparisons and judgment records.'),
        ('aggregate-row OFF result belongs to measured e304. Its separately qualified\nand published a61 revision has a submitted comparison, with performance\npending. Every earlier measurement, judgment and ledger row remains intact.', 'aggregate-row current OFF result belongs to measured a61; e304 OFF remains immutable prior-source history. The implemented refusal has no measured solver-speed benefit or isolated marginal-cost claim. Current expected qualified-HEAD advice covers 41 implementations; frontier remains pending. Every earlier measurement, judgment and ledger row remains intact.'),
        ('The second requested SCIP control remains pending.', 'The second requested SCIP control is complete and independently audited; its descriptive data await incorporation in the report. Frontier is running, without an accepted corrected-source performance decision. Neither stage refreshes noise or changes feature advice.')],
      'README.md':[
        ('retains 57 recommendations','retains 58 recommendations'),('all 58 performance events','all 59 performance events'),
        ('Nineteen native AB5 measurements are incorporated: five ON and fourteen OFF.', 'Nineteen native AB5 topics have accepted recommendations: five ON and fourteen OFF, across twenty distinct source-specific comparisons and judgment records.'),
        ('Aggregate e304 is measured\nOFF; qualified a61 has a separate submitted comparison with performance\npending, and receives no e304 timing or advice.', 'Current aggregate a61 is measured OFF; e304 OFF remains immutable prior-source history. The unchanged 848 exposure retains both losses and all current deficits. Static work elimination supplies no measured marginal elapsed saving or cure.'),
        ('some measured advice; one source remeasurement and the qualified\naggregate revision still await results, so the campaign remains incomplete.', 'some measured advice; one frontier source remeasurement remains pending. Current expected qualified-HEAD advice covers 41 implementations (13 ON and 28 OFF); frontier alone lacks current-head performance. Control2 report integration, the separate tentative late-aliases reassessment and final substantive checks remain pending, so the campaign remains incomplete.'),
        ('Count-frontier stays reserved until\nthe existing second SCIP control actually starts, after its four named\npredecessors complete with preserved, valid artifacts. Queue order is not\nassumed to be FIFO. Source, profile, BASE identity, correctness and review\ngates remain mandatory; the two existing SCIP controls gain no extra slot\nor outcome. The reviewed dispatcher is active; it handles the two remaining submissions\nwithout a model turn.', 'The recorded count-frontier release required the existing second SCIP control to start after its four named predecessors completed with preserved, valid artifacts. That boundary has executed: frontier is now running. Queue order is not assumed to be FIFO. Source, profile, BASE identity, correctness and review gates remain mandatory; the two existing SCIP controls gain no extra slot or outcome.'),
        ('The second SCIP control remains pending; this control changes no\nfeature advice, noise reference or baseline state.', 'The second SCIP control is complete and independently audited; its descriptive data await report incorporation and change no feature advice, noise reference or baseline state.')]
    }
    output={files[name]:json.dumps(d,indent=2).encode()+b'\n' for name,d in docs.items()}
    for rel,pairs in replacements.items():
        p=r/rel;data=p.read_bytes();before[p]=data;text=data.decode()
        for a,b in pairs:
            check(text.count(a)==1,'Expected exactly one summary replacement in '+rel+': '+a);text=text.replace(a,b)
        output[p]=text.encode()
    # Validate every intended change before any mutation; no master/ledger/impact/PDF writes.
    check(len(output)==6,'The helper write set must remain six files.')
    for p,data in before.items():check(p.read_bytes()==data,'Concurrent report change before status write: '+str(p))
    for p,data in output.items():p.write_bytes(data)
    return {'status':'a61 six-file owner status update applied','run_added_once':RID,'master_records':58,'ledger_rows':66,'main_latest':{'count':42,'on':13,'off':29},'AB5_latest_topics':{'count':19,'on':5,'off':14},'AB5_comparisons':20,'AB5_judgment_records':20,'qualified_HEAD_advice':{'count':41,'on':13,'off':28},'written':[str(p.relative_to(w)) for p in output],'PDF_and_final_checks':'owner pending; not performed by this helper'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--worktree',type=Path,default=W_DEFAULT);p.add_argument('--master',type=Path);p.add_argument('--ledger',type=Path);p.add_argument('--event-json',required=True);args=p.parse_args()
    master=args.master or args.worktree/'report/data/campaign-decisions/measured-decisions.json';ledger=args.ledger or args.worktree/'report/decisions.csv'
    record=json.loads(master.read_text())[-1]
    print(json.dumps(apply_owner_status(args.worktree,master,ledger,record,json.loads(args.event_json)),indent=2))
