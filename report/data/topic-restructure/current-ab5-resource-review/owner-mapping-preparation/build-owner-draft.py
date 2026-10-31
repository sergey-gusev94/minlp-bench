#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-resource-ab5-off'
PARENT='e9ea6651ad6b86e3bed334f6d1b22229ccd6525f'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='resource-band';FEATURE='scip-'+TOPIC
RUN='40823078294';SELF='40779254550';CONTROL='40817702688'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
D='report/data/'+EPOCH+'/'+FEATURE+'/local/decision-evidence'
inputs={};proposed_copies={}
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]=sha(b);return json.loads(b)
def old(path):
 b=subprocess.check_output(['git','show',PARENT+':'+path],cwd=W);inputs['git:'+PARENT+':'+path]=sha(b);return b
def write(name,obj): (O/name).write_text(json.dumps(obj,indent=2)+'\n')
def pointer(p):
 p=Path(p);return {'path':str(p),'sha256':sha(p.read_bytes())}
def portable(ref,alias):
 target=D+'/'+alias;proposed_copies[target]={'original_path':ref['path'],'sha256':ref['sha256'],'status':'Proposed owner-copy destination; this task did not write it.'};return target
def pref(ref,alias): return {'path':portable(ref,alias),'sha256':ref['sha256']}
cp=C/TOPIC/EPOCH/('decision-delegated-final-'+RUN+'-v1.json')
ap=C/'campaign-adjudication'/(FEATURE+'-'+EPOCH+'-'+RUN)/'accepted-final-packet-v1.json'
d=read(cp);a=read(ap)
assert inputs[str(cp)]=='399e0ff932212185b45b41e9d2ef4785df444cbe355f21b0ff76829362de4130'
assert inputs[str(ap)]=='862ea924f9f63e3d94c11eb2c3a5f3f12700c8c50d944ab1428b8fd7f42279f6'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['numerical_default']==d['numerical_default']=='off' and not a['explicit_default_override']
assert a['candidate']==d['candidate']=='c72ff8c16cedd9732163101e80eabb1bf10ca013'
assert a['baseline']==d['baseline']==AB5 and a['used_runs']==[40823078294,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==0
for empty in (d['original_cohort']['metrics'],d['current_source_bound_self_noise']['original_cohort'],d['completed_control1_context']['current_original_cohort_metrics']):
 assert empty['instances']==0 and empty['sgm_ratio'] is None and empty['both_finished_sgm_ratio'] is None
source_saved=read(d['source_opportunity_assessment']['assessment']['path'])
q=d['paired_limit_quality'];meta=d['actual_run_metadata'];noise=d['current_source_bound_self_noise']
reason=(
 'Keep exact c72ff8c1/AB5 resource-band OFF, agreeing with the numerical default and without an override. '
 'No instance newly finishes; full finished count falls 798 to 796 through two actual outside-cohort borderline proof losses. Full ratio 1.0146824436612805 exceeds 1.01 and common-796 ratio 1.0406970737210983 deteriorates. '
 'The original e3b0 affected declaration remains empty. For the feature, matching self and control, affected-subgroup and affected-common finished means and ratios remain null or N/A, never zero or one. Full-set common-finished metrics remain defined, and all 1,609 full observations stay primary; no post-outcome full-set or selected cohort is introduced. '
 'Retain both proof losses and both actual elapsed costs: approximately 8.323519 seconds on telecomsp_nor_sun and 7.286324 seconds on truck, with no strict greater-than-two-times-and-five-seconds slowdown. '
 'All 301 adverse paired-limit cases remain (29 worse incumbents, 287 weaker bounds, 15 overlaps; 316 adverse directions), all outside the empty declaration. All three full mean gaps worsen, availability is unchanged, and polygon100 remains a descriptive positive bound observation. '
 'The current new 25k watchdog risk and unknown cause remain, with initial UNRESOLVED f6440d15, separate own author/independent dispositions and final DATA roles. Saved consistency is not a risk waiver, global safety claim or timing explanation. '
 'Own AB5 self 40779254550 alone supplies current BASE and source-bound noise; control1 is descriptive. The historical first 24-worker resource comparison 40616061160 belongs to the a767 baseline epoch with its own fresh BASE. A common worker/harness profile does not bridge that source epoch into current AB5 noise or justify a rescore. No control2 result is used. '
 'This method retains ALL minimizing resources through inclusive mixed-radix/carry bounds and at most one local contraction, then evaluates at most three canonical points. Complete original/live exact attainment and raw all-child witness replay precede fixing every mapped binary coordinate and the exactly reconstructed integer-valued carrier. The source carrier is continuous; no explicit impltype-NONE requirement, callback proof authority, main-only or copy-depth rule is imported. Failed proof or witness work supplies no partial result, fixing or infeasibility claim. '
 'The old unmeasured 842 raw-expression admission/publication gap was corrected before historical measured 5b026 and remains corrected in the AB5 feature patch; it is not a demonstrated wrong optimum/status or held-source benchmark. Historical reachability/census evidence does not prove current activation or zero setup/copy/refusal cost. '
 'No concrete bug or supported substantial revision was established, so no source variant or extra experiment is justified. Prior source, measurements and OFF advice remain immutable.'
)
r={
 'feature':FEATURE,'solver':'scip','display_name':'Dense mixed-radix resource bands',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final after complete saved DATA, bounded source review and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':False,
 'declared_cohort_role':'Original EMPTY e3b0 stays unchanged. For feature, matching self and control, affected-subgroup and affected-common finished means and ratios are null or N/A, not zero or one. Full-set common-finished metrics remain defined and all full 1,609 cases remain primary. Historical source reachability/census is not current runtime or copy telemetry, inactivity or absence of setup/refusal cost; no post-outcome cohort is created.',
 'artifacts':'report/data/'+EPOCH+'/'+FEATURE+'/'+RUN,
 'root_receipt':portable({'path':str(cp),'sha256':inputs[str(cp)]},cp.name),
 'root_receipt_sha256':inputs[str(cp)],
 'accepted_packet':portable({'path':str(ap),'sha256':inputs[str(ap)]},ap.name),
 'accepted_packet_sha256':inputs[str(ap)],
 'execution_profile':{k:meta[k] for k in ('bench_commit','workers','cpus','results_recipe')},
 'base_reused_from':meta['base_reused_from'],
 'raw_review':portable(a['packet']['full_raw_DATA'],'author-final-data-receipt.json'),
 'quality_evidence':portable(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),
 'adverse_retention':{
  'worse_incumbents':29,'weaker_bounds':287,'overlap':15,'directional_union':301,
  'directional_entries':316,'inside_original_cohort':0,'outside_original_cohort':301,
  'all_actual_wall_increases_over5_seconds':2,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 316 adverse directions and 301 adverse cases remain primary. All are outside the empty declaration; that supplies no causal exemption. All three full mean gaps worsen. Parsed availability is unchanged, separately from the two solved-to-limit losses and new watchdog final-field loss. Empty subgroup means remain null; polygon100 is a descriptive bound positive without causal credit.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':d['completed_control1_context'],
 'default_gate_assessment':d['protocol_default_calculation'],
 'loss_assessment':{
  'actual_losses':d['full']['lost'],'all_outside_original_cohort':True,
  'clear_losses':[],'borderline_losses':['blend480','fo8'],
  'all_finish_flip_rows':d['finished_flips_all'],'interpretation':d['loss_interpretation']
 },
 'new_process_and_warning_disposition':d['individual_process_resolution'],
 'publication_authority':{
  'mathematics':source_saved['mathematics'],'source_and_publication':source_saved['source_and_publication'],
  'copy_and_resource_scope':a['copy_and_resource_scope']
 },
 'source_opportunity_assessment':d['source_opportunity_assessment'],
 'historical_source_separation':a['historical_source_separation'],
 'historical_admission_correction':d['historical_admission_correction'],
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 resource-band OFF agrees with default; prior native OFF history remains. Original e3b0 affected-subgroup AND affected-common finished means/ratios are null or N/A for feature/self/control; full common-finished metrics stay defined and all 1609 cases primary. Full 798 to 796/no gains retains two outside borderline losses, two elapsed costs, 316 adverse directions/301 cases, polygon positive and own new 25k unknown risk/initial UNRESOLVED/own dispositions. Own BASE/noise ONLY 40779254550; old first 24-worker 40616061160/a767 baseline epoch is historical despite profile match. ALL minimizing resources survive global bounds/one local contraction; <=3 canonical points and complete original/live/raw all-child witness precede all mapped binary plus exact integer-valued carrier fixing. No callback proof authority/main-only/copy-depth/impltype-NONE policy imported. Old 842 unmeasured admission gap corrected before measured 5b026, no wrong optimum/status. No source/default/baseline/merge or extra experiment change.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==56 and len(ledger)==64
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='5b026aa999f5fec5029928487342f79e13831bbc' and prior[0]['run']=='40616061160' and prior[0]['accepted_recommendation']=='off'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(57,65,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==19 and sum(z['accepted_recommendation']=='on' for z in ab5)==5 and sum(z['accepted_recommendation']=='off' for z in ab5)==14
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==1 and all(z['accepted_recommendation']=='off' for z in historical)
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':56,'parent_ledger_rows':64,
 'after_append':{'master_records':57,'ledger_rows':65,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':19,'on':5,'off':14},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':1,'on':0,'off':1},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; one native topic retains old-source advice pending an AB5 repeat and the a61 revision comparison remains separate.'},
 'field_mapping':{
  'recommendation':'accepted OFF; numerical default OFF; judgment_override false',
  'full':'canonical.full: all 1,609 observations remain primary, full common-finished metrics defined',
  'affected':'canonical.original_cohort.metrics: genuine EMPTY e3b0; affected-subgroup and affected-common finished means/ratios null or N/A',
  'self_comparison_full':'canonical.current_source_bound_self_noise.full: only source-bound AB5 self 40779254550',
  'self_comparison_affected':'canonical.current_source_bound_self_noise.original_cohort: empty affected-subgroup/affected-common means and ratios null, full common-finished remains defined',
  'control':'canonical.completed_control1_context: affected-subgroup and affected-common metrics empty/null; full context descriptive, not a noise refresh',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits; empty cohort gap means null',
  'affected_aggregate_meaningful':'false: original subgroup has no rows, no outcome-selected replacement',
  'process':'canonical.individual_process_resolution: own f644 initial UNRESOLVED + separate author/independent dispositions and final DATA; new 25k cause unknown, no prior/control waiver',
  'publication':'Bound saved source assessment: ALL minimizing resources retained; one local contraction; <=3 canonical points; complete original/live/raw all-child witness before every mapped binary coordinate AND exact integer-valued carrier fixing. Source carrier is continuous; no explicit impltype-NONE requirement or callback proof authority imported.',
  'copy':'Own source lacks private copied marker and public depth guard; no main-only/copy-depth/zero-cost inference.',
  'history':'Old 40616061160 first 24-worker a767-baseline comparison is historical, never current AB5 BASE/noise despite common profile; old842 admission gap unmeasured and corrected before historical5b026 with no wrong optimum/status claim.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'historical_source_separation':a['historical_source_separation'],'historical842_scope':a['historical842_scope'],'scope':'Preserve all old master/ledger bytes. Current c72/AB5 OFF is separately accepted; no automatic promotion, profile-based noise bridge or rescore.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'used_run_order':'Preserve accepted feature40823078294, self 40779254550, control40817702688 order. Historical 40616061160 is context only, not a current USED performance/noise run.',
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only. Cached BASE counts once; no fresh base/control2 result, old-source noise credit or baseline event.'},
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'alias_roles':'Proposed aliases retain original_path and sha256. Owner resolves copies and accepted roles directly; this task copies no file into W.',
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append one object from `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Preserve all 56 parent master objects and 64 ledger rows. Proposed aliases retain original paths/hashes; owner handles portable copies.\n\nParent is e9ea6651ad6b86e3bed334f6d1b22229ccd6525f. Current source is `c72ff8c16cedd9732163101e80eabb1bf10ca013`, run 40823078294, corrected AB5. OFF agrees with default. Accepted order is feature, own self 40779254550, then descriptive control1 40817702688. No control2 result is assumed.\n\nOriginal EMPTY e3b0 remains empty. Feature/self/control affected-subgroup and affected-common finished means/ratios are null or N/A. Full-set common-finished metrics remain defined and all 1,609 full observations stay primary. No post-outcome cohort, current activation or universal inactivity is claimed.\n\nOnly own AB5 self 40779254550 supplies current BASE/noise. Old 40616061160 was the a767-baseline epoch's first 24-worker resource comparison with its own fresh BASE; common profile does not bridge it into current source-bound noise. Historical measurements and advice remain unchanged.\n\nRetain both actual outside borderline losses, two actual costs (about 8.323519s and 7.286324s), 316 adverse directions / 301 cases, all worse full gap means, polygon100 positive and current new 25k risk. Initial f644 UNRESOLVED and own author/independent dispositions/final DATA remain separate and supply no cause or waiver.\n\nThe inclusive mixed-radix proof retains ALL minimizing resources, uses at most one local contraction and checks at most three canonical points. Complete original/live exact and RAW all-child witness checks precede all mapped binary coordinates and the exact integer-valued carrier fixing. Carrier source vartype is continuous and there is no explicit impltype-NONE check. Do not import callback proof authority, a private copy/public-depth/main-only rule or another fixing contract.\n\nThe old 842 unmeasured raw-expression admission/publication gap was corrected before historical measured 5b026 and stays corrected; no wrong optimum/status or held-source benchmark is asserted. Historical census remains historical reachability, not current runtime/copy telemetry. No new bug, supported material revision, source variant or extra run is established.\n\nAfter the append: 57 master records, 65 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Nineteen current AB5 records are 5 ON / 14 OFF; one native topic retains old-source OFF advice pending an AB5 repeat, with the a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
