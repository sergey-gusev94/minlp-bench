#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-forest-ab5-off'
PARENT='a7424d366200cde0646b54f78988eaf694ceaaf6'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='binary-count-forest';FEATURE='scip-'+TOPIC
RUN='40823035585';SELF='40779254550';CONTROL='40817702688'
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
 target=D+'/'+alias;proposed_copies[target]={'source':ref['path'],'sha256':ref['sha256'],'status':'Proposed owner-copy destination; this task did not write it.'};return target
def pref(ref,alias): return {'path':portable(ref,alias),'sha256':ref['sha256']}
cp=C/TOPIC/EPOCH/('decision-delegated-final-'+RUN+'-v1.json')
ap=C/'campaign-adjudication'/(FEATURE+'-'+EPOCH+'-'+RUN)/'accepted-final-packet-v1.json'
d=read(cp);a=read(ap)
assert inputs[str(cp)]=='a7273ca834c805c547fbc696266f977ec2e1799bfbe9c220218e7047728898b8'
assert inputs[str(ap)]=='5ff3f98dfedac0f4275c8110cd44cf2b844dcb447c60b9f9a952debea7447747'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['numerical_default']==d['protocol_default']=='off' and not a['explicit_default_override']
assert a['candidate']==d['candidate']=='b2f13cdfa5f47a6656823b17965effc309f2e13c'
assert a['baseline']==d['baseline']==AB5 and a['used_runs']==[40823035585,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==4
q=d['paired_limit_quality'];Q=read(d['complete_DATA']['quality']['path'])
assert inputs[d['complete_DATA']['quality']['path']]==d['complete_DATA']['quality']['sha256']
reason=(
 'Keep exact b2f13cdf/AB5 binary-count-forest OFF, agreeing with the numerical default. '
 'All four original targets remain solved at rounded 0.03 seconds and zero nodes in both arms, so there is no measured completion, timing or node benefit. Four-case and common-four ratios are defined and equal 1. '
 'The st_test1 objective/bound changes from 0 to -1e-9; recorded native/reference tolerance accepts that finite difference. The producer fixes only binary coordinates, leaves the carrier native and installs no scalar objective bound, so this is neither an exact mathematical gain nor an identical-tuple claim. '
 'Full finished count falls 798 to 796 with no gains through two actual outside-cohort borderline proof losses. Full ratio 1.0159419123416271 exceeds 1.01 and common-796 ratio 1.0442209999458971 deteriorates. '
 'Retain all three actual elapsed costs above five seconds and all 314 adverse paired-limit cases (34 worse incumbents, 296 weaker bounds, 16 overlaps; 330 adverse directions), all outside the four. All three full mean gaps worsen; no paired-limit rows occur in the four, so only their paired-limit means are null. The polygon100 bound improvement remains a descriptive positive. '
 'The current new 25k watchdog risk and unknown cause remain, with initial UNRESOLVED and later own author/independent saved-consistency dispositions kept separate. No inherited-kill or control waiver applies. '
 'Own AB5 self 40779254550 supplies the sole cached BASE and matching four-case/full noise; control1 is descriptive and no control2 result is assumed. '
 'Complete full-cube count-forest DP and traceback must produce a feasible complete exact original/current attainer, followed by callback-free rounded RAW all-operand numerical replay, before binary-only fixing. An invalid constrained relaxed optimum causes refusal before fixing, not infeasibility or partial fixing. The continuous carrier and scalar result remain native; no native point-check callback or main-only policy is imported. '
 'The proven O(1) refusal when no ordinary original continuous carrier exists is unimplemented and unmeasured. Parent materiality review is separate, supplies no code or speed credit and is not a current source, queue or decision gate. No supported substantial revision is established, and any future justified change requires its own normal exact-head review, qualification and comparison. '
 'Preserve old-source OFF history, including the unmeasured held c890 witness correction without a demonstrated wrong optimum/status. Current activity, timing, quality and watchdog causes remain unknown; no override is justified.'
)
meta=d['actual_run_metadata'];noise=d['current_source_bound_self_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Binary interaction-count forests',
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
 'full':d['full_result'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'Retain the exact original FOUR structural screen, including numerical, DP and live-model refusals. Its timing/common ratios are defined and equal 1, with all four at rounded 0.03 seconds and zero nodes in both arms: no measured benefit. St_test1 has a finite tolerance-accepted scalar difference, so not all tuples are identical. This is not four runtime activations or proof of zero outside capture/copy cost. No paired-limit rows occur in the four, so only their paired-limit gap means are null.',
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
  'worse_incumbents':34,'weaker_bounds':296,'overlap':16,'directional_union':314,
  'directional_entries':330,'inside_original_cohort':0,'outside_original_cohort':314,
  'all_actual_wall_increases_over5_seconds':3,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':Q['incumbent_disappearances'],'gained_parsed_incumbents':Q['incumbent_appearances'],
  'lost_finite_bounds':Q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in Q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['all_adverse_rows'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 330 adverse directions and 314 adverse cases remain primary. All adverse cases are outside the original four; that supplies no causal exemption. All three full mean gaps worsen. The four-case paired-limit means alone are null because no such rows exist. Paired scalar availability is unchanged, separately from the two solved-to-limit losses and new watchdog final-field loss. Polygon100 is a descriptive bound positive, not a causal or original-point proof.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':d['completed_control1'],
 'default_gate_assessment':d['fixed_protocol_application'],
 'loss_assessment':{
  'actual_losses':d['full_result']['lost'],'all_outside_original_cohort':True,
  'clear_losses':[],'borderline_losses':['blend480','fo8'],
  'all_finish_flip_rows':d['all_actual_finish_flips'],
  'scope':'Both actual proof losses stay in the counts and tables. Own current control is descriptive; older source/profile loss history supplies no current cause, noise credit or automatic waiver.'
 },
 'new_process_and_warning_disposition':d['current_new_process_risk'],
 'publication_authority':d['mathematics_and_expected_speedup'],
 'native_tolerance_distinction':d['native_tolerance_distinction'],
 'bounded_source_investigation':d['bounded_source_investigation'],
 'owner_followup_status':a['owner_followup_status'],
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 count-forest OFF agrees with default; prior native OFF history remains. Original FOUR all stay solved at 0.03s and zero nodes in both arms, ratio 1 with no measured gain. The st_test1 0 to -1e-9 is native carrier tolerance, not an exact gain or source-installed scalar bound. Full 798 to 796/no gains retains two outside borderline losses, three elapsed costs, 330 adverse directions/314 cases and own new 25k unknown risk with initial UNRESOLVED/own dispositions. Complete cube DP then complete exact and rounded original/current RAW all-operand witness without callbacks precede binary-only fixing; invalid relaxed winner refuses, not infeasibility/partial fixing. Safe O(1) no-original-continuous-carrier screen is unimplemented/unmeasured; separate parent materiality follow-up is not a gate, code credit or topic completion. Own self 40779254550/noise, descriptive control1/no control2. PR17 open, unmerged/default off.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==53 and len(ledger)==61
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='2cf0392d952bf755dcb2b094d632c8e49599138f' and prior[0]['run']=='40596222927' and prior[0]['accepted_recommendation']=='off'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(54,62,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==16 and sum(z['accepted_recommendation']=='on' for z in ab5)==5 and sum(z['accepted_recommendation']=='off' for z in ab5)==11
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==4 and all(z['accepted_recommendation']=='off' for z in historical)
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':53,'parent_ledger_rows':61,
 'after_append':{'master_records':54,'ledger_rows':62,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':16,'on':5,'off':11},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':4,'on':0,'off':4},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; four native topics retain old-source advice pending AB5 repeats and the a61 revision comparison remains separate. The safe no-carrier screen has a separate owner materiality follow-up, not a completed implementation or current gate.'},
 'field_mapping':{
  'recommendation':'accepted OFF; numerical default OFF; judgment_override false',
  'full':'canonical.full_result',
  'affected':'canonical.original_cohort.metrics: original FOUR, defined timing/common ratios 1, all 0.03s/zero nodes in both arms; no measured gain',
  'self_comparison_full':'canonical.current_source_bound_self_noise.full',
  'self_comparison_affected':'canonical.current_source_bound_self_noise.original_cohort',
  'control':'canonical.completed_control1: descriptive full/four-case/loss context, not old-source noise or an activity census',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits; four-case paired-limit means alone are null',
  'affected_aggregate_meaningful':'true: FOUR is a distinct defined numeric aggregate, ratio1 remains visible with explicit no benefit; do not copy empty/singleton suppression.',
  'tolerance':'canonical.native_tolerance_distinction: st_test1 0 to -1e-9 accepted native carrier output, not exact objective improvement or source-installed scalar bound',
  'process':'canonical.current_new_process_risk: own new 25k/initial UNRESOLVED/later own saved-consistency dispositions, not the prior cover PASS state',
  'publication':'canonical.mathematics_and_expected_speedup: full-cube exact DP/traceback and complete original/current exact plus rounded RAW all-operand numerical witness without callbacks before binary-only fixing; invalid relaxed winner refuses, not infeasibility or partial fixing; carrier native/no installed scalar bound',
  'followup':'accepted.owner_followup_status and bounded_source_work_observation: safe original no-continuous-carrier O(1) screen is unimplemented/unmeasured, separate owner materiality follow-up not a source/run/result gate, no new code or performance credit.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'held_c890_role':a['used_run_roles']['held_c890'],'scope':'Preserve old master/ledger prefix. Current b2f/AB5 OFF is separate advice; no held-source benchmark, old-source promotion or historical rescore is invented.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only. Cached BASE counts once; no fresh base/control2 outcome or old-source noise credit.'},
 'owner_followup_status':a['owner_followup_status'],
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append one object from `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Keep the old measured OFF record and ledger row unchanged. Portable paths are proposed destinations; this task copied nothing into the report.\n\nParent is a7424d366200cde0646b54f78988eaf694ceaaf6. Current measured source is `b2f13cdfa5f47a6656823b17965effc309f2e13c`, run 40823035585, corrected AB5. Use own self 40779254550 and descriptive control1 40817702688; no control2 result is used. OFF agrees with the numerical default.\n\nThe original FOUR remain at rounded 0.03 seconds and zero nodes in both arms. Timing/common ratio 1 is defined and visible, with no measured benefit. St_test1 scalar 0 to -1e-9 is a tolerance-accepted native carrier difference, not an exact mathematical gain or source-installed scalar bound; the four are not literally identical tuples. Only their paired-limit gap means are null.\n\nRetain two actual outside borderline proof losses, three elapsed costs, 330 adverse directions/314 cases, the sole polygon100 bound positive and the current new 25k risk. Initial UNRESOLVED and later own individual dispositions remain separate; do not copy the preceding cover PASS/no-new-kill state.\n\nComplete cube DP/traceback must be followed by a complete exact and rounded RAW original/current all-operand witness without callbacks before binary-only fixing. An invalid relaxed winner refuses, not infeasibility or partial fixing. The carrier remains native and no scalar objective bound is installed. Do not import native solution-check callbacks or a main-only/copy policy.\n\nThe safe O(1) no-original-continuous-carrier refusal is unimplemented and unmeasured. Parent has a separate existing-evidence materiality follow-up; it does not gate this result or jobs and supplies no new-code or speed credit. Do not call that opportunity implemented or the topic complete.\n\nAfter the append: 54 master records, 62 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Sixteen current AB5 records are 5 ON / 11 OFF; four native topics retain old-source OFF advice pending AB5 repeats, with the a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
