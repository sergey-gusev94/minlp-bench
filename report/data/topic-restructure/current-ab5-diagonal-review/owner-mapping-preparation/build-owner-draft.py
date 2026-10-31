#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-diagonal-ab5-off'
PARENT='f9e85a81d50f0d0e829206f357c50ddbad76b9c6'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='diagonal-attainment';FEATURE='scip-'+TOPIC
RUN='40822555330';SELF='40779254550';CONTROL='40817702688'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
D='report/data/'+EPOCH+'/'+FEATURE+'/local/decision-evidence'
inputs={};proposed_copies={}
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]=sha(b);return json.loads(b)
def old(path):
 b=subprocess.check_output(['git','show',PARENT+':'+path],cwd=W)
 inputs['git:'+PARENT+':'+path]=sha(b)
 return b
def write(name,obj): (O/name).write_text(json.dumps(obj,indent=2)+'\n')
def pointer(p):
 p=Path(p);return {'path':str(p),'sha256':sha(p.read_bytes())}
def portable(ref,alias):
 target=D+'/'+alias
 proposed_copies[target]={'source':ref['path'],'sha256':ref['sha256'],'status':'Proposed owner-copy destination; this task did not write it.'}
 return target
def pref(ref,alias): return {'path':portable(ref,alias),'sha256':ref['sha256']}
cp=C/TOPIC/EPOCH/('decision-delegated-final-'+RUN+'-v1.json')
ap=C/'campaign-adjudication'/(FEATURE+'-'+EPOCH+'-'+RUN)/'accepted-final-packet-v1.json'
d=read(cp);a=read(ap)
assert inputs[str(cp)]=='f410525327005683ea3e13b4498a6a90cdd2b813183f3223e2b40516b090ba19'
assert inputs[str(ap)]=='2fd9625cace7b6e83f97ed1727431a8c2607ec56b1e16c12e8e291aacdf4f016'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['candidate']==d['candidate']=='5a43b4777b3904e3c018e5396284cd91b0420c0b'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40822555330,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==1 and d['original_cohort']['selector']['names']==['nvs09']
assert d['clear_loss_root_summary']['not_reproduced_by_current_control'] is True
source_saved=read(d['source_opportunity_assessment']['assessment']['path'])
q=d['paired_limit_quality'];meta=d['execution_profile'];noise=d['matching_current_self_noise']
reason=(
 'Keep exact 5a43 corrected-AB5 diagonal attainment OFF, agreeing with the numerical default. '
 'Retain the real but small individual nvs09 benefit: rounded time 0.11 to 0.06 seconds and 37 to 0 nodes. Its finite objective/bound outputs differ slightly and both pass the recorded reference checks; this is not an identical point or scalar claim. The valid singleton ratio stays diagnostic, not meaningful aggregate evidence. '
 'Full finished count falls 798 to 795 with no gains. The crudeoil_lee3_05 proof loss is CLEAR: BASE wall 52.234129945980385 seconds is below 55, while the feature returns a normal time limit at 60.10089082503691 seconds, 43 nodes and an open MAX upper bound 86.8475927425116 with the same incumbent. '
 'Current self CAND and unchanged-source control CAND both solve that instance at 413 nodes; control does not reproduce this clear loss. Older 48-worker/source crude-loss history cannot explain, reclassify or waive it. The cause remains unexplained after bounded saved-record and exact-source assessment. '
 'The additional blend480 and fo8 proof losses are borderline and are separately reproduced by current control. All three actual losses remain reported. '
 'Full ratio 1.0141355215200405 exceeds 1.01, and common-finished timing also deteriorates. Retain all three actual elapsed costs above five seconds and 298 adverse paired-limit cases (29 worse incumbents, 283 weaker bounds, 14 overlaps; 312 adverse directions), all outside nvs09. All three full quality means worsen; the singleton has no paired-limit rows and its paired-limit means are null. '
 'The new 25k watchdog kill remains a real process/final-field risk with unknown cause, with initial UNRESOLVED and later author/independent recorded-data dispositions kept separate. '
 'Own AB5 self 40779254550 supplies the sole cached BASE and matching singleton/full noise; control1 is descriptive and no control2 outcome is assumed. '
 'This method fixes only the uniquely optimizing integer coordinates after its own current/removed-owner and local-bound checks. Native SCIP retains the continuous carrier, epigraph/objective evaluation and result publication; no exact reported-objective guarantee or another method\'s callback/fixing policy is imported. '
 'Cheap main MAX refusal does not establish copied-solver inactivity, zero overhead or a cause for the clear loss. Recognition/ownership/template planning and diagonal evaluation have separate 200,000-visit budgets, not one combined total-work or hard-time guarantee. '
 'No new concrete defect or supported material revision was identified, so no default override, source variant or extra experiment is justified.'
)
r={
 'feature':FEATURE,'solver':'scip','display_name':'Diagonal attainment',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final after complete saved DATA, bounded source/loss assessment and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':False,
 'declared_cohort_role':'The exact original ONE nvs09 declaration remains unchanged, including interval refusals. Its timing/common ratios are valid but diagnostic only; show the individual 0.11 to 0.06 seconds / 37 to 0 nodes and the different reference-accepted finite outputs instead of a meaningful singleton aggregate. This is not runtime or copy telemetry. No paired-limit rows fall in the singleton, so only its paired-limit gap means are null.',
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
  'worse_incumbents':29,'weaker_bounds':283,'overlap':14,'directional_union':298,
  'directional_entries':312,'inside_original_cohort':0,'outside_original_cohort':298,
  'all_actual_wall_increases_over5_seconds':3,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],
  'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 312 adverse directions and 298 adverse cases remain primary. All adverse cases lie outside nvs09; that supplies no causal exemption. All three full mean gaps worsen, while singleton paired-limit means are null because no paired-limit rows exist. Paired scalar availability is unchanged, separately from the three solved-to-limit losses and the new watchdog loss of final fields.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':d['completed_control1_context'],
 'default_gate_assessment':d['default_rule_evaluation'],
 'loss_assessment':{
  'actual_losses':d['full']['lost'],'all_outside_original_cohort':True,
  'clear_losses':['crudeoil_lee3_05'],'borderline_losses':['blend480','fo8'],
  'clear_loss_not_reproduced_by_current_self_or_control':True,
  'old48_reclassification_or_waiver_allowed':False,
  'all_finish_flip_rows':d['finished_flips_all'],
  'clear_loss_summary':d['clear_loss_root_summary'],
  'clear_loss_investigation':pref(a['packet']['clear_loss_investigation'],'clear-loss-investigation-v1.json'),
  'interpretation':d['loss_interpretation']
 },
 'new_process_and_warning_disposition':d['individual_process_resolution'],
 'publication_authority':d['mathematical_authority'],
 'source_resource_scope':source_saved['observations']['resources'],
 'singleton_target_effect':a['positive_target_effect'],
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 diagonal OFF agrees with numerical default; old-source record remains immutable. Retain individual nvs09 0.11 to 0.06s / 37 to 0 nodes with different accepted finite outputs, not a meaningful singleton aggregate. Full 798 to 795 has no gains and three losses: crudeoil_lee3_05 is CLEAR (BASE 52.234 < 55; feature normal limit, 43 nodes/open upper), while current self/control solve it at 413 nodes. No old 48-worker waiver; blend480/fo8 are separate borderline losses. Retain three elapsed costs, 312 adverse directions/298 quality cases and new 25k unknown watchdog stages. Own integer-coordinate fixing leaves continuous carrier/epigraph/result authority native. Main MAX refusal proves no copied inactivity or timing cause; planning and evaluation budgets are separate. Own self 40779254550/noise, descriptive control1/no control2. PR7 open, unmerged and default off; no source or extra run change.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==50 and len(ledger)==58
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='8386e51a6c3f745a66ec283ad7ab838642eb0eb7' and prior[0]['run']=='40578050914'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(51,59,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==13 and sum(z['accepted_recommendation']=='on' for z in ab5)==4 and sum(z['accepted_recommendation']=='off' for z in ab5)==9
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==7 and sum(z['accepted_recommendation']=='on' for z in historical)==1 and sum(z['accepted_recommendation']=='off' for z in historical)==6
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':50,'parent_ledger_rows':58,
 'after_append':{'master_records':51,'ledger_rows':59,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':13,'on':4,'off':9},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':7,'on':1,'off':6},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; seven native topics still retain old-source advice pending AB5 repeats and the a61 revision comparison remains separate.'},
 'field_mapping':{
  'full':'canonical.full',
  'affected':'canonical.original_cohort.metrics: original ONE nvs09, valid singleton timing/common metrics',
  'self_comparison_full':'canonical.matching_current_self_noise.full',
  'self_comparison_affected':'canonical.matching_current_self_noise.original_cohort',
  'control':'canonical.completed_control1_context: descriptive current control; solves crudeoil_lee3_05 and reproduces only blend480/fo8 losses',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits',
  'affected_aggregate_meaningful':'false: retain valid singleton ratio as diagnostic data, but display the individual nvs09 time/nodes/scalars. Paired-limit cohort alone has zero rows/null gap means.',
  'clear_loss':'canonical.clear_loss_root_summary and accepted.clear_loss_scope: actual normal-limit clear proof loss, not reproduced by current self/control; no old 48-worker reclassification or waiver',
  'process':'canonical.individual_process_resolution: preserve initial UNRESOLVED and later individual current DATA dispositions separately',
  'publication':'canonical.mathematical_authority.publication: fix only uniquely optimizing integer coordinates; native continuous carrier/epigraph/objective evaluation and result authority remain. No other attainer/callback/fixing policy imported.',
  'resource_scope':'Saved source-assessment observations.resources: separate 200,000 planning visits and 200,000 shared evaluator visits, with bounded uncharged inner loops; not one combined work or hard-time guarantee.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'scope':'Preserve exact old master and ledger prefix. New corrected-AB5 advice becomes latest for the same feature; old source/profile/control evidence supplies no current loss waiver or noise credit.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Current self and control solve crude3, unlike feature CAND. Control is descriptive, cached BASE counts once, no fresh base/control2 outcome/historical-source noise or rescore.'},
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append the one object in `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Leave the old-source diagonal record and ledger row unchanged. Proposed portable paths are not claims that files were copied into the report.\n\nParent is f9e85a81d50f0d0e829206f357c50ddbad76b9c6. Current measured source is `5a43b4777b3904e3c018e5396284cd91b0420c0b`, run 40822555330, corrected AB5. Use own self 40779254550 and descriptive control1 40817702688; no control2 result is used. OFF agrees with the numerical default.\n\nRetain the individual nvs09 result: rounded 0.11 to 0.06 seconds, 37 to 0 nodes, and slightly different finite objective/bound outputs that both pass recorded reference checks. The singleton timing ratio remains valid diagnostic data, but should not be displayed as meaningful aggregate evidence. Only its paired-limit means are null because it has no paired-limit rows.\n\nCrudeoil_lee3_05 is a CLEAR loss: BASE wall 52.234129945980385 seconds is below 55, feature returns a normal time limit at 43 nodes with the incumbent unchanged and MAX upper bound 86.8475927425116 still open. Current self and current control both solve at 413 nodes. Current control does not reproduce this loss; older 48-worker/source history supplies no explanation, borderline relabeling or waiver. Blend480/fo8 are separate actual borderline losses reproduced by current control.\n\nRetain all three costs, 312 adverse directions/298 quality cases, the new 25k watchdog risk, initial UNRESOLVED and separate later individual recorded-data dispositions. Main MAX refusal does not establish copied inactivity, zero overhead or a unique cause. Planning and evaluation have separate 200,000-visit budgets, not one combined work or hard-time bound. Only uniquely optimizing integer coordinates are fixed; native SCIP retains continuous carrier/epigraph/objective/result authority.\n\nAfter the append: 51 master records, 59 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Thirteen current AB5 records are 4 ON / 9 OFF; seven native main topics retain old-source advice pending AB5 repeats (1 ON / 6 OFF), with the a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
