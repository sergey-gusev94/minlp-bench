#!/usr/bin/env python3
"""Additive admin status rebind; preserve prior D2 data approval unchanged."""
from pathlib import Path
import json,hashlib,subprocess,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-discopt-control2');Q=W/'report/data/topic-restructure/discopt-control2-review';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
prior=E/'integration-review.json';review=E/'runtime-status-review.json';assert sha(prior)=='454921b6a2bfadbd2a32ea08c9c10e008ed65d31cfa1e5d96539dacc12e5dd28' and sha(review)=='448f76c436619402446ea1bc785ec1392e210cd7c8fac8eaceef7e78056aff46'
before=json.loads(prior.read_text());admin=json.loads(review.read_text());assert admin['status']=='PASS' and admin['findings']==[]
conserved={}
for rel,h in before['input_sha256'].items():
 p=Path(rel)
 if not p.is_absolute() and (rel.startswith('report/data/supplementary-baseline-controls/discopt-2-40771856920/') or rel in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/heuristics.tex','report/heuristics.pdf','report/chapters/discopt-control1.tex']):
  assert sha(W/p)==h,rel;conserved[rel]=h
sm=json.loads((W/'report/data/campaign-execution/current-source-chapters.json').read_text())
oldsm=json.loads(subprocess.check_output(['git','show','d7fce9c025f9c492c83975062f16f9ca9c1db06a:report/data/campaign-execution/current-source-chapters.json'],cwd=W))
assert sm['features']==oldsm['features'] and len(sm['features'])==43
methods=sorted({r[k] for r in sm['features'] if r['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for rel in methods:assert sha(W/rel)==before['input_sha256'][rel]
state=json.loads((Q/'current-runtime-status.json').read_text());assert state['self_run']==40779254550 and state['self_workflow_status']=='in_progress' and state['self_data_approval'] is state['new_freeze'] is state['startedAt_claimed'] is False
assert state['running_observation_sha256']=='aae05bf7825964619c6d40033808332f8025e808be69909f4cc961c2711b4236'
assert state['finite_log_workflow']['run']==40777038152 and state['finite_log_workflow']['DATA_approval'] is state['finite_log_workflow']['performance_judgment'] is False
assert state['finite_log_workflow']['OP_receipt_sha256']=='7973900318d913699af38e68612891e178e4cd7397f6e1cc13902167872f8b20'
delta=json.loads((Q/'runtime-status-delta.json').read_text());assert delta['normative_protocol_bytes_unchanged'] is True
for rel,d in delta['changes'].items():
 current=(W/rel).read_bytes();assert hashlib.sha256(current).hexdigest()==d['after_sha256'],rel
 for change in reversed(d['replacements']):
  assert current.count(change['after'].encode())==1
  current=current.replace(change['after'].encode(),change['before'].encode(),1)
 assert hashlib.sha256(current).hexdigest()==d['before_sha256'],rel
peer=Q/'protocol-running-status-review.json';assert sha(peer)=='1099c50479dbde9663fa81c896eae3bf963d191f07ceeb5f745fb5107630a29a'
assert json.loads(peer.read_text())['result']=='PASS'
# Its separate scheduler owns the narrow protocol status review.
wf=json.loads((W/'report/data/campaign-execution/workflow-status.json').read_text());cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==34 and d['accepted_on']==16 and d['accepted_off']==18 and d['total_ledger_rows']==42
 assert d['corrected_baseline_frozen'] is False and d['pending_fresh_baseline_self_run']==40779254550
 assert d['remaining_benchmark_job_plan']['total']==25 and d['remaining_benchmark_job_plan']['first_decisions']==7
record={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Separate administrative runtime/prose/metadata rebind. No D2 quantitative review, raw classification, source/method/math/test review, new data acceptance or operator action. Future PDF/build/evidence-index-count/review-pointer bookkeeping excluded.','prior_D2_data_receipt':{'path':str(prior),'sha256':sha(prior),'unchanged':True},'independent_runtime_review':{'path':str(review),'sha256':sha(review),'status':'PASS'},'runtime_delta':{'path':str(Q/'runtime-status-delta.json'),'sha256':sha(Q/'runtime-status-delta.json'),'all4file_reversals_match_declared_before_bytes':True},'current_runtime_status':{'path':str(Q/'current-runtime-status.json'),'sha256':sha(Q/'current-runtime-status.json')},'protocol_scheduler_review':{'path':str(peer),'sha256':sha(peer),'scope':'Separate scheduler narrow Current status review; no normative process change or reproof here.'},'SCIP_self':{'run':40779254550,'observed_workflow_status':'in_progress','observation_is_not_start_time':True,'DATA_approval':False,'freeze':False,'new_noise_reference':False},'Discopt_finite_log':{'run':40777038152,'workflow':'SUCCESS and preserved','DATA_and_performance_judgment':'PENDING'},'remaining_workflow_vs_judgment_counts':{'workflows':25,'first_feature_workflows':7,'SCIP_repeats':15,'self':1,'controls':2,'first_performance_judgments_pending':8,'reason':'The completed finite-log workflow is still awaiting DATA review and final judgment.'},'following_submission_scope':'Saved d88e result supports queued DLP submission only, no runtime, profile or DATA claim.','conservation':{'master_records':35,'main_feature_recommendations':34,'ledger_rows':42,'feature_entries_unchanged':43,'method_files_unchanged':65,'D2_results_tables_D1_archive_matrix_ledger_hashes_unchanged':conserved},'resolved_admin_findings':admin['resolved_findings'],'findings':[]}
p=E/'runtime-integration-addendum.json';p.write_text(json.dumps(record,indent=2)+'\n');print('PASS:separate runtime/4reversals;D2data/master/ledger/D1/archive/65methods unchanged;in_progress is not DATA/freeze.')
