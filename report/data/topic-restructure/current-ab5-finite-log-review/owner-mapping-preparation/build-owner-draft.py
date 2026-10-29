#!/usr/bin/env python3
"""Prepare one saved-record integration outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-finite-log-off'
PARENT='96b38cd6615ddb671be022850558b758e62f0601'
EPOCH='scip-corrected-ab5d7f0d'
TOPIC='finite-log-images'
FEATURE='scip-'+TOPIC
RUN='40822547169';SELF='40779254550';CONTROL='40817702688'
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
assert inputs[str(cp)]=='594aa1eb3aa9117a937044112f0156176ae4b785ec935379f2344ab938b71afa'
assert inputs[str(ap)]=='5a8d3ffd7cd54379954dd0e68ef82d56d5584c693170f539d062fea6e5371b32'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['candidate']==d['candidate']=='18376ef338b945ed5240dfa8a4185d43ae37322c'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40822547169,40779254550,40817702688]
assert d['original_native_cohort']['selector']['count']==5
assert d['original_native_cohort']['selector']['sha256']=='b418a6919fff51e3522527ae2a3317a775becca1324e983434fe2c9862f8855f'
q=d['paired_limit_quality'];Q=read(d['complete_DATA']['quality']['path'])
assert inputs[d['complete_DATA']['quality']['path']]==d['complete_DATA']['quality']['sha256']
assert q['declared_cohort']['instances']==0 and q['declared_cohort']['final_gap']==[None,None]
snapshot=read(a['packet']['historical_ready_metadata_snapshot']['path'])
role=read(a['packet']['historical_ready_metadata_role']['path'])
assert inputs[a['packet']['historical_ready_metadata_snapshot']['path']]=='efb8bda9a5e50a4a6b2e9b13b19e826fe6f5c24158de30daf5b5bda0045acf35'
assert inputs[a['packet']['historical_ready_metadata_role']['path']]=='a1fbaea65160cb1a2c606cc01f0415b3f7bf454517757d74d491b887d42495b2'
reason=(
 'Keep exact 18376 native finite-log-images OFF, agreeing with the protocol default. '
 'The original native five-case declaration has no new finish or node reduction: all five status/objective/bound/node tuples match BASE, and only cvxnonsep_nsig30r changes rounded time from 0.36 to 0.41 seconds. '
 'The five-case and common-five timing ratio is 1.0378363943805236. Matching five-case self and control1 ratios are each 1.046499888482468, but they remain distinct labeled observations, not pooled evidence or a cost waiver. '
 'There are no full-set gains; finished count falls 798 to 796 through the actual borderline proof losses blend480 and fo8, both outside the five-case declaration. Full ratio 1.014088435811233 exceeds 1.01 and common-796 ratio 1.0390365120129794 is slower. '
 'Retain both actual losses, two raw elapsed costs above five seconds and all 298 adverse paired-limit cases (31 worse incumbents and 282 weaker bounds with 15 overlaps, all outside). All three full quality means worsen; the native cohort has no paired-limit rows, so its gap means remain null. '
 'The optmass incumbent and polygon100 bound improvements remain descriptive positives. '
 'The new 25k watchdog kill remains a real process/final-field risk with unknown cause. Preserve the initial UNRESOLVED mechanical screen separately from later author and independent saved-record dispositions; the rejected startup candidate was not an accepted final incumbent or certificate. '
 'Own AB5 self 40779254550 supplies the sole cached BASE and source-bound noise. Control1 is descriptive, no control2 result is assumed, and Discopt EMPTY/874-source results do not supply native cohort, noise or activation evidence. '
 'This method adds an exact finite-image selector link and outward logarithm enclosure while retaining original nonlinear rows and objective; SCIP retains incumbent and bound authority. It does not fix an optimizing attainer or publish its own attaining objective bound. '
 'The own current 128-variable/constraint caps precede planning. There is no all-original variable map, and inactive INTEGER/BINARY variables may be eligible, so the separate a61 active-counter shortcut cannot be imported without changing admissions. '
 'No concrete bug or supported material revision was identified; actual activity and the causes of time, quality and process changes remain unknown. No extra source variant or experiment is justified.'
)
meta=d['actual_run_metadata'];noise=d['current_source_bound_self_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Finite images of affine integer logarithms',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final after complete saved DATA, independent numerical/source review and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full_result'],'affected':d['original_native_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'Retain the exact native FIVE declaration with SHA b418a6919fff51e3522527ae2a3317a775becca1324e983434fe2c9862f8855f. It is a compact log-only structural screen, including refusals, not admissions or runtime activity; it differs from Discopt EMPTY. Five-case timing/common ratios are valid. No paired-limit rows fall in those five cases, so only their paired-limit gap means are null; full 1,609 remains primary.',
 'artifacts':'report/data/'+EPOCH+'/'+FEATURE+'/'+RUN,
 'root_receipt':portable({'path':str(cp),'sha256':inputs[str(cp)]},cp.name),
 'root_receipt_sha256':inputs[str(cp)],
 'accepted_packet':portable({'path':str(ap),'sha256':inputs[str(ap)]},ap.name),
 'accepted_packet_sha256':inputs[str(ap)],
 'execution_profile':{k:meta[k] for k in ('bench_commit','workers','cpus','results_recipe')},
 'base_reused_from':meta['base_reused_from'],
 'raw_review':portable(a['packet']['full_raw'],'author-final-data-receipt.json'),
 'quality_evidence':portable(a['packet']['quality'],'root-paired-limit-quality-v1.json'),
 'adverse_retention':{
  'worse_incumbents':31,'weaker_bounds':282,'overlap':15,'directional_union':298,
  'directional_entries':313,'inside_original_cohort':0,'outside_original_cohort':298,
  'all_actual_wall_increases_over5_seconds':2,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':Q['incumbent_disappearances'],
  'gained_parsed_incumbents':Q['incumbent_appearances'],
  'lost_finite_bounds':Q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in Q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['all_adverse_rows'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits and 298 adverse cases remain primary. All adverse cases lie outside the original five; that supplies no causal exemption. All three full mean gaps worsen, while native five-case paired-limit means are null because no paired-limit rows exist. Parsed paired-limit availability is unchanged, separately from the new watchdog loss of final fields. Optmass and polygon100 are descriptive positives, not causal or original-point proofs.'
 },
 'completed_control1_context':d['completed_control1'],
 'default_gate_assessment':d['fixed_protocol_application'],
 'loss_assessment':{
  'actual_losses':['blend480','fo8'],'both_outside_original_cohort':True,'both_borderline':True,
  'clear_gain_credit':0,'clear_loss_credit':0,'all_finish_flip_rows':d['all_actual_finish_flips'],
  'interpretation':'Both actual proof losses remain reported. Descriptive unchanged-source control repetition does not explain a unique cause, establish zero marginal feature work or create an override.'
 },
 'new_process_and_warning_disposition':d['new_process_risk'],
 'publication_authority':d['mathematics_and_expected_speedup'],
 'bounded_source_investigation':d['bounded_source_investigation'],
 'historical_readiness_metadata':{
  'immutable_snapshot':pref(a['packet']['historical_ready_metadata_snapshot'],'operational-ready-historical-snapshot-v1.json'),
  'role_sidecar':pref(a['packet']['historical_ready_metadata_role'],'operational-ready-snapshot-role-v1.json'),
  'scope':'The peer historical publication-metadata leaf resolves to this immutable snapshot and role sidecar. Do not freeze or rehash the mutable live ready entry; only the coordinator owns current operational readiness.'
 },
 'first_native_decision_scope':'First completed native finite-log-images performance event. Intermediate 820 source was never server measured; earlier source/local qualification is history, not prior native performance, current noise or an extra ledger event.',
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'First native AB5 finite-log-images OFF agrees with protocol default. Retain own native FIVE b418 declaration, not Discopt EMPTY: 5 to 5, no node or semantic changes, only nsig30r 0.36 to 0.41s. Five/common ratio 1.037836; own-five self and descriptive control1 each 1.046500 are separate observations. Full 798 to 796 retains both outside proof losses, two elapsed costs, 298 adverse cases and new 25k unknown watchdog risk with separate disposition stages. Native five paired-limit means are null, timing ratios valid. Redundant selector/log graph retains original rows/objective/native incumbent and bound authority; no attainer/fixing/own-bound or other-policy import. Own self 407792 supplies BASE/noise; immutable historical-ready snapshot/role retained. No prior native event, source/default/merge or extra run change.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==49 and len(ledger)==57 and not any(z['feature']==FEATURE for z in base)
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(50,58,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==12 and sum(z['accepted_recommendation']=='on' for z in ab5)==4 and sum(z['accepted_recommendation']=='off' for z in ab5)==8
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==8 and sum(z['accepted_recommendation']=='on' for z in historical)==1 and sum(z['accepted_recommendation']=='off' for z in historical)==7
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree writes, raw classification, statistical recalculation, source/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':49,'parent_ledger_rows':57,
 'after_append':{'master_records':50,'ledger_rows':58,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF, retaining measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':12,'on':4,'off':8},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':8,'on':1,'off':7},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice, but eight native topics still have old-source advice awaiting AB5 repeats and one separate a61 source-revision comparison remains pending. Do not call the campaign complete.'},
 'field_mapping':{
  'full':'canonical.full_result',
  'affected':'canonical.original_native_cohort.metrics: valid native five-case timing/common metrics, not Discopt EMPTY',
  'self_comparison_full':'canonical.current_source_bound_self_noise.full',
  'self_comparison_affected':'canonical.current_source_bound_self_noise.original_cohort',
  'control_five':'canonical.completed_control1.original_five: separate labeled control observation, despite its ratio matching the five-case self ratio',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits',
  'affected_aggregate_meaningful':'true for the exact five-case screen. Five-case timing/common ratios remain valid; only paired-limit gap means are null because those five have no paired-limit rows.',
  'process':'canonical.new_process_risk: own initial UNRESOLVED screen and later individual author/independent dispositions remain distinct',
  'publication':'canonical.mathematics_and_expected_speedup: exact finite-image selector link and outward log enclosure retain original nonlinear rows/objective; native incumbent/bound authority remains. No optimizing attainer, variable fixing or own attaining-bound publication.',
  'source_scope':'canonical.bounded_source_investigation: own current 128 inventory caps precede planning; no original all-variable map and inactive BINARY/INTEGER eligibility. No admission-preserving a61 active-counter shortcut or unrelated main/copy/callback/strong-dual policy imported.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False,'first_native_event':True,'scope':'Use native 18376/AB5 only; no intermediate820 native measurement or Discopt874 noise/EMPTY cohort transfer.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only; single cached BASE counted once. No fresh base, second-control outcome, old-source noise or rescore.'},
 'historical_ready_metadata':{
  'immutable_snapshot':a['packet']['historical_ready_metadata_snapshot'],
  'role_sidecar':a['packet']['historical_ready_metadata_role'],
  'scope':'Bind the immutable efb8 historical snapshot and a1fb role sidecar. Do not freeze live ready/registry state or gate coordinator updates. Existing static-peer receipt input is historical publication metadata only.'},
 'publication_status':'Actual final OFF PR-body publication and registry receipts remain owner/coordinator work. This task did not inspect or assert their completion. Accepted advice does not change source/default/merge state.',
 'producer_packet':'Preferred external report packet is being prepared separately; this schema task creates no new job, PDF, source or root gate.',
 'proposed_portable_file_copies':proposed_copies,
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map bytes unchanged. Append one master object and one CSV data row without its header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append the one object in `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Portable paths are proposed destinations, not claims that this task copied files into the report.\n\nThis is the first native finite-log-images measured event. Measured/current source is `18376ef338b945ed5240dfa8a4185d43ae37322c`; OFF agrees with the protocol default. Use run 40822547169, own AB5 self 40779254550 and descriptive control1 40817702688 in the accepted role order. Intermediate 820 has no native measurement event.\n\nThe original native declaration is FIVE, SHA b418a6919fff51e3522527ae2a3317a775becca1324e983434fe2c9862f8855f, not Discopt EMPTY. All five finish and retain status/objective/bound/node tuples; only nsig30r changes rounded time from 0.36 to 0.41 seconds. Five-case timing/common ratios are valid. Self and control five-case ratios happen to match, but remain distinct labeled observations. Those five have no paired-limit rows, so only their paired-limit gap means are null.\n\nRetain both outside-cohort proof losses, two actual elapsed costs, 298 adverse paired-limit cases, optmass and polygon100 positives, and the new 25k watchdog risk. Initial UNRESOLVED and later individual saved-record dispositions remain separate. None establishes zero cost, a unique cause or harmlessness.\n\nThe redundant finite-image selector/log extension keeps original nonlinear rows and objective; native SCIP retains incumbent and bound authority. Do not import optimizing-attainer/fixing/own-bound authority, a main-only/callback policy or the aggregate a61 active-counter shortcut. Current inventory caps are already checked before planning, there is no all-original map, and inactive INTEGER/BINARY variables may remain eligible.\n\nHistorical readiness is bound to immutable snapshot efb8bda9 and role sidecar a1fbaea6. Do not freeze or rehash live readiness; only the coordinator owns current operational state.\n\nAfter this append: 50 master records, 58 ledger rows, 42 latest main features (13 ON / 29 OFF), excluding archived functional-repair. Twelve measured AB5 records are 4 ON / 8 OFF; eight native main topics still retain historical-source advice pending AB5 repeats (1 ON / 7 OFF), and the a61 revision comparison is separate. All 42 having measured advice does not make the campaign complete.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
