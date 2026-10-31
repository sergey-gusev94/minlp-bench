#!/usr/bin/env python3
"""Status-only failure/hold binding and history conservation, no raw replay."""
from pathlib import Path
import json,hashlib,csv,io,subprocess,datetime,collections
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/next-progress-draft/blocked-integration-review');B=Path('report/data/scip-baseline-transition/failure-40742083242')
PARENT='f01e40317788ec7a98aa9dd4cf7591fffba03baf';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
def same(p):assert rd(p)==old(p),p
idx=js(B/'evidence-index.json')
for p,h in idx['sha256'].items():assert hashlib.sha256(rd(B/p)).hexdigest()==h,p
for p,source in idx['source_paths'].items():assert rd(B/p)==rd(source),p
hold=js(B/'root-hold.json');assert H[str(B/'root-hold.json')]=='0cfd3beb94e36f313a0b5f5894e26325f76a47460f7a95c2a7af5f029dd8fcb6'
assert hold['comparison_run']==40742083242 and hold['rejected_for_promotion_source']=='820448400fca8c211672399974035ce8f2b3eeac' and hold['current_tag_still']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' and hold['new_wrong_classes']==26 and hold['new_error_classes']==2
root=js(B/'root-data-audit.json');ind=js(B/'independent-raw-receipt.json');metrics=js(B/'root-metrics.json')
assert root['result']=='BLOCKED' and root['provenance_and_numeric_reconciliation']=='PASS' and root['historical_old_roots_overwritten'] is False
assert ind['data_integrity_result']=='PASS' and ind['overall_result']=='UNRESOLVED' and ind['new_WRONG_count']==26 and ind['new_ERROR_count']==2 and ind['old_to_candidate_WRONG_counts']==[5,30] and ind['old_to_candidate_ERROR_counts']==[7,9]
assert '26 new flags' in ind['net_wrong_count_explanation'] and 'sepasequ_convent' in ind['net_wrong_count_explanation']
expected={'base':{'solved':806,'unverified':1,'limit':790,'wrong':5,'error':7},'cand':{'solved':790,'unverified':1,'limit':779,'wrong':30,'error':9}}
assert metrics['full']['counts']==expected
status=js(B/'transition-status.json');assert status['formal_hold_sha256']==H[str(B/'root-hold.json')] and status['data_identity_result']=='PASS, separate from correctness' and status['comparison_state']=='FAILED VALIDATION / BLOCKED'
assert status['baseline_promotion_rejected'] is True and status['tag_moved'] is status['new_freeze'] is status['baseline_ledger_event_added'] is status['replacement_source_approved'] is status['corrected_feature_performance_claims'] is False and status['new_self_comparison'] is None
assert status['remaining_benchmark_plan']=={'total':31,'first_decisions':11,'historical_scip_repeats':15,'replacement_comparison':1,'new_source_self':1,'remaining_controls':3,'includes_two_submitted_discopt_jobs':True}
# No historical performance, freeze or body record is rewritten for the failed comparison.
for p in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/data/campaign-execution/topic-map.json','report/features/generated/decision-impact.tex','report/heuristics.tex','report/heuristics.pdf']:same(p)
m=js('report/data/campaign-decisions/measured-decisions.json');rows=list(csv.DictReader(io.StringIO(rd('report/decisions.csv').decode())));assert len(m)==32 and len(rows)==38
assert len([r for r in rows if r['kind']=='baseline'])==4 and len([r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']])==33
mp=js('report/data/campaign-execution/topic-map.json');doc={f['id']:t['document'] for t in mp['topics'] for f in t['features']};active=[x for x in m if doc[x['feature']]=='main'];assert len(active)==31 and collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':15}
tracked=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines();rootfiles=sorted({x['root_receipt'] for x in m if 'root_receipt' in x}|{p for p in tracked if p.endswith('decision-root-independent.json')})
for p in rootfiles:same(p)
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for x,y in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','candidate','pr','implementation','implementation_sha256','theory','theory_sha256','document']:assert x[k]==y[k],(x['feature'],k)
 if x['solver']=='scip':assert 'failed baseline validation' in x['current_status'] and 'replacement source' in x['corrected_candidate_validation_status']
bodies=sorted({x[k] for x in sm['features'] if x['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for p in bodies:same(p)
# The retained correction exposition changes only its status banner and two labels.
bc=rd('report/chapters/baseline-correctness.tex').decode();priorbc=old('report/chapters/baseline-correctness.tex').decode();a=bc.index('\\noindent\\textbf{Validation status:');z=bc.index('These corrections repair known shared-core defects',a);reconstructed=bc[:a]+bc[z:]
reconstructed=reconstructed.replace('unchanged in the locally approved candidate \\path{82044840}.','unchanged in final approved source \\path{82044840}.').replace('\\section{Seven correction families in the reviewed SCIP candidate}','\\section{Seven correction families in the approved SCIP source}')
assert reconstructed==priorbc
# Check the visible status/table and literal reference without re-proving the saved source failures.
prose=['report/README.md','report/chapters/introduction.tex','report/chapters/baselines.tex']
texts={p:rd(p).decode() for p in prose}
for p,t in texts.items():assert all(ord(c)>=32 or c in '\n\t' for c in t),(p,'control character')
bl=texts['report/chapters/baselines.tex'];assert 'Section~\\ref{sec:failed-baseline-820}' in bl
for row in ['Reference-verified solved & 806 & 790','Unverified & 1 & 1','Limit & 790 & 779','Wrong & 5 & 30','Error & 7 & 9']:assert row in bl,row
for p in ['report/README.md','report/chapters/introduction.tex']:assert 'validation failed; promotion is blocked' in texts[p]
assert 'Data identity passes while the' in bl and 'correctness gate fails' in bl and 'a successful workflow is not baseline approval' in bl
assert 'Four earlier wrong flags remain' in bl and '26 new flags therefore produce 30' in bl and 'all 90 distinct adverse' in bl
assert 'replacement' in bl.lower() and 'necessary' in bl.lower() and 'no tag move' in bl.lower()
# Only current-status metadata fields are bound; PDF/build bookkeeping is excluded.
wf=js('report/data/campaign-execution/workflow-status.json');cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
selected={}
for name,d in [('source_map',sm),('workflow',wf),('checkpoint',cv)]:
 for k,val in {'approved_corrected_scip_source':None,'locally_approved_rejected_scip_candidate':'820448400fca8c211672399974035ce8f2b3eeac','corrected_source_promotion_rejected':True,'corrected_baseline_tag_moved':False,'corrected_baseline_frozen':False,'baseline_comparison_run':40742083242,'baseline_comparison_state':'FAILED VALIDATION / BLOCKED','baseline_validation_new_wrong':26,'baseline_validation_new_errors':2,'correctness_hold_sha256':H[str(B/'root-hold.json')]}.items():assert d[k]==val,(name,k)
 assert d['baseline_transition_status']==str(B/'transition-status.json') and d['baseline_transition_status_sha256']==H[str(B/'transition-status.json')]
 selected[name]={k:d[k] for k in ['approved_corrected_scip_source','corrected_source_promotion_rejected','corrected_baseline_tag_moved','corrected_baseline_frozen','baseline_comparison_state','baseline_validation_new_wrong','baseline_validation_new_errors','correctness_hold_sha256','baseline_transition_status_sha256']}
for d in [wf,cv]:
 assert d['accepted_current_features']==31 and d['accepted_on']==16 and d['accepted_off']==15 and d['root_accepted_current_features_known']==32
 assert d['global_feature_dispatch_hold'] is False and d['scip_feature_dispatch_hold'] is True and d['remaining_benchmark_job_plan']==status['remaining_benchmark_plan']
assert wf['scip_feature_dispatch_hold'] is True and wf['completed_successful_baseline_self_comparisons']==[] and cv['completed_successful_baseline_self_comparisons']==0 and cv['baseline_ledger_events']==4
sub=js(B/'discopt-submission-snapshot.json');assert [(r['run_id'],r['status']) for r in sub['records']]==[(40749185458,'in_progress'),(40750817118,'queued')]
operational=js(B/'operational-hold.json');assert H[str(B/'operational-hold.json')]=='f837d97cb814d91e434cecdbeb7ec762d0f1a19b88a29652500bbdd0d18dc4be' and operational['active'] is True and operational['solver']=='scip' and operational['promotion_self_freeze_allowed'] is False
assert 'Dsource874 may continue' in operational['unaffected_work']
peer=js(str(E/'canonical-record-check.json'));assert str(peer.get('status',peer.get('verdict',''))).upper().startswith('PASS')
out={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'comparison_commit':PARENT,'scope':'Focused status-only failure/hold, copied authority/counts, current metadata and unchanged historical/body binding. No full raw or90-adverse audit, numerical formula replay, source/kernel/math/test review, replacement-source qualification, runtime/PROTOCOL-policy re-review or remote action. PDF/build fields excluded.','formal_hold_sha256':H[str(B/'root-hold.json')],'candidate_rejected':'820448400fca8c211672399974035ce8f2b3eeac','data_identity_pass_is_separate_from_correctness_blocked':True,'new_wrong':26,'new_errors':2,'class_table':expected,'net_wrong_increase25_explained_by_one_old_wrong_resolution':True,'current_approved_corrected_source':None,'baseline_tag_unchanged':status['baseline_tag_peeled'],'no_tag_self_freeze_or_baseline_event':True,'replacement_qualified_source_and_comparison_required':True,'historical_conservation':{'master_records':32,'ledger_rows':38,'root_files':len(rootfiles),'main_method_bodies':65,'archive_and_impact':True,'all_unchanged':True},'active_main_counts':{'features':31,'on':16,'off':15},'correction_method_body_preserved_by_exact_status_reversal':True,'remaining31_is_plan_including_two_discopt_submissions':True,'selected_current_metadata_fields':selected,'final_failure_packet_records_checked':len(idx['sha256']),'operational_scip_hold_sha256':H[str(B/'operational-hold.json')],'scip_hold_true_unaffected_discopt_global_hold_false':True,'canonical_packet_review_sha256':H[str(E/'canonical-record-check.json')],'resolved_presentation_finding':'Carriage-return escape in Section reference replaced by a literal LaTeX backslash-ref before final binding; no control characters remain in changed visible TeX.','protocol_current_status_review_separate_owner':True,'concurrent_declarations_and_pdf_outside_review':True,'input_sha256':H,'findings':[]}
(E/'blocked-integration-review.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: failure status/table/hold metadata; old32master/38ledger/65methods unchanged; no promotion or newevent.')
