#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-q03-ab5-on'
PARENT='fab4ef7fb1bc1fcebaa3f791134316cf7cf213b1'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='integer-quadratic';FEATURE='scip-'+TOPIC
RUN='40823027721';SELF='40779254550';CONTROL='40817702688'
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
assert inputs[str(cp)]=='7b44209d8808a93ca999b94d8275c518ca4f1be0cf4d85ff9a8d44afee786d59'
assert inputs[str(ap)]=='e8ef63d0875f63fffddaea00754db692cd597a71370aa6d9904a0b3d8766d211'
assert a['accepted_recommendation']==d['recommendation']=='on'
assert a['numerical_default']==d['numerical_default']=='off'
assert a['explicit_default_override'] is True and d['explicit_default_override'] is True
assert a['candidate']==d['candidate']=='848168cec8078789386ca6741e0134217fcef0d0'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40823027721,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==15
assert d['full']['sgm_ratio']==1.0101338957715873
role=read(a['packet']['independent_receipt_role_addendum']['path'])
assert inputs[a['packet']['independent_receipt_role_addendum']['path']]=='aaecf622e9c4058b35b7338d87361c013b227d07e739e5cc3f50f809c1abd640'
assert role['active_independent_receipt']['sha256']==a['packet']['ACTIVE_independent_raw_v2']['sha256']=='05c037217935176b4cc9f595981f226fd60d9d8832da065324801300f363b6cc'
source_saved=read(d['source_opportunity_assessment']['assessment']['path'])
q=d['paired_limit_quality'];meta=d['execution_profile'];noise=d['matching_current_self_noise'];target=a['positive_target_effect']
reason=(
 'Recommend current exact 848168/AB5 integer-quadratic ON as an explicit topic-specific override of the strict numerical OFF default. '
 'Full ratio 1.0101338957715873 is strictly above 1.01 by 0.0001338957715873; neither threshold nor rounding changes. '
 'The original 15-case family has a material, concentrated benefit: summed rounded recorded times fall 23.10 to 0.62 seconds, a descriptive 22.48-second saving, and nine positive node counts become zero. Two cases were already at zero and four retain positive nodes; all 15 rows and refusals remain. '
 'Nvs24 drops 11.48 to 0.06 seconds and nvs23 drops 5.42 to 0.06, while current control retains 986/343 nodes at 12.38/5.72 seconds. The cohort ratio 0.058221617982342544 is compared with own matching self 1.0004405673695942 and descriptive control 1.0369789789297308, each with its own role. '
 'Nvs11 has a small finite scalar difference, -431.000000000003 to -431; no universal identical-point or tuple claim is made. '
 'Full finished count remains an actual decline from 798 to 796 with no gains. Both outside-cohort proof losses are borderline. Current unchanged-source control reproduces their classes, and all 1,594 outside candidate classes match that control. This is accepted only as a bounded baseline-execution explanation; it does not establish scalar, process, time or execution equality, a unique cause, marginal cost or zero overhead. '
 'The current control full ratio is also slower, but it does not replace BASE/noise, rebase the feature ratio or waive any outcome. '
 'Retain all five elapsed costs above five seconds, 304 adverse paired-limit cases (33 worse incumbents, 289 weaker bounds, 18 overlaps), all three worsening full mean gaps and common-796 ratio 1.028005045310299. No full-library net-time improvement is established. '
 'The new 25k watchdog risk and unknown cause remain, with initial UNRESOLVED and later author/independent saved-record dispositions separate. Active independent raw receipt v2 and its role addendum replace v1 only as the current receipt; v1 remains inactive metadata history and underlying raw calculations are unchanged. '
 'Complete exact rational LDL enumeration establishes the mathematical optimum. Separate callback-free original/current all-operand AST and linear numerical replay validates the operational witness before exactly representable INTEGER/BINARY coordinate fixings; the carrier is not fixed and no own rounded objective bound or incumbent is submitted. '
 'Private copied provenance and public depth guards bound ordinary copied proof work, while independently initialized depth-zero factories can retain registration, capture or refusal costs. No universal main-only, zero-cost or native bit-identity claim follows. '
 'The independently reviewed material family benefit justifies this narrow judgment despite the guard miss and retained counterevidence; historical ON is not automatically promoted. No new concrete bug or supported further material revision was identified, and no source variant or extra run is justified.'
)
r={
 'feature':FEATURE,'solver':'scip','display_name':'Integer quadratic',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5; explicit ON override of strict numerical OFF',
 'accepted_recommendation':'on','numerical_default':'off','judgment_override':True,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final with independently reviewed explicit default override, complete saved DATA and bounded source/loss assessment.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'Original FIFTEEN prospective coverage is retained, including seed, resource and publication refusals. Nine positive node counts become zero, two were already zero, and four remain positive. This is not all-case activation telemetry; nvs11 finite tuple differs slightly. All original rows remain primary. Cohort timing/common ratios are valid; paired-limit cohort means alone are null because all 15 solve.',
 'artifacts':'report/data/'+EPOCH+'/'+FEATURE+'/'+RUN,
 'root_receipt':portable({'path':str(cp),'sha256':inputs[str(cp)]},cp.name),
 'root_receipt_sha256':inputs[str(cp)],
 'accepted_packet':portable({'path':str(ap),'sha256':inputs[str(ap)]},ap.name),
 'accepted_packet_sha256':inputs[str(ap)],
 'execution_profile':{k:meta[k] for k in ('bench_commit','workers','cpus','results_recipe')},
 'base_reused_from':meta['base_reused_from'],
 'raw_review':portable(a['packet']['full_raw_DATA'],'author-final-data-receipt.json'),
 'quality_evidence':portable(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),
 'data_acceptance_roles':{
  'active_independent_raw_v2':pref(a['packet']['ACTIVE_independent_raw_v2'],'independent-data-receipt-v2.json'),
  'role_addendum':pref(a['packet']['independent_receipt_role_addendum'],'independent-receipt-role-addendum-v1.json'),
  'preserved_inactive_independent_raw_v1':pref(d['data_acceptance']['preserved_superseded_raw_v1'],'history/independent-data-receipt-v1.json'),
  'scope':'Use v2 for active complete DATA. V1 remains inactive receipt metadata history; v2 fixes cohort/label prose only and leaves underlying raw/class/quality/process calculations unchanged. No new decision gate or raw/source correction is implied.'
 },
 'adverse_retention':{
  'worse_incumbents':33,'weaker_bounds':289,'overlap':18,'directional_union':304,
  'directional_entries':322,'inside_original_cohort':0,'outside_original_cohort':304,
  'all_actual_wall_increases_over5_seconds':5,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],
  'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 322 adverse directions and 304 adverse cases remain primary. All are outside the original 15; that supplies no causal exemption. All three full mean gaps worsen, and no directional paired-limit improvements occur. Paired scalar availability is unchanged, separately from the two solved-to-limit losses and new watchdog final-field loss. Original 15 paired-limit means are null because no such rows exist.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':d['completed_control1_context'],
 'default_gate_assessment':d['default_rule_evaluation'],
 'explicit_override':d['override'],
 'prospective_benefit':{k:target[k] for k in ('positive_to_zero_nodes','already_zero_nodes','remaining_positive_nodes','rounded_BASE_sum_seconds','rounded_CAND_sum_seconds','rounded_saving_seconds','rounded_control_CAND_sum_seconds','target_score_ratio','target_matching_self_ratio','target_control_ratio','full_guard','limits')},
 'prospective_benefit_context':pref(a['packet']['prospective_benefit_context'],'prospective-benefit-context-v1.json'),
 'outside_class_control_context':pref(a['packet']['current_outside_class_context'],'current-control-outside-class-context-v1.json'),
 'loss_assessment':{
  'actual_losses':d['full']['lost'],'all_outside_original_cohort':True,'both_borderline':True,
  'clear_losses':[],'borderline_losses':['blend480','fo8'],
  'bounded_baseline_execution_explanation_accepted':True,
  'all_1594_outside_classes_match_control':True,
  'outside_scalar_process_time_execution_equality_established':False,
  'all_finish_flip_rows':d['finished_flips_all'],'interpretation':d['loss_interpretation']
 },
 'new_process_and_warning_disposition':d['individual_process_resolution'],
 'publication_authority':d['mathematical_authority'],
 'source_deployment_scope':{k:source_saved['observations'][k] for k in ('raw_numerical_witness','publication','resources','copy_factory_limit')},
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'on',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 Q03 ON is an explicit override of strict numerical OFF: full ratio 1.0101338957715873 remains above 1.01, not rounded or changed. Original 15 recorded times 23.10 to 0.62s save 22.48s; nine positive node counts become zero, two were already zero, four remain positive, and nvs11 finite tuple differs. Full 798 to 796/no gains, common deterioration, both outside borderline losses, five elapsed costs, 304 adverse cases and new 25k unknown risk remain. Current control matches only all 1,594 outside CLASSES, not scalar/process/time/cause or zero cost; no full-library net-time win. Active peer v2 plus role addendum, inactive v1 preserved. Own exact LDL proof, callback-free all-operand numerical witness, integer-only fixings/copy-depth/fresh-factory limits separate. Old ON history is retained, not promoted; own self 40779254550/noise and descriptive control1/no control2. PR3 open, unmerged/default off.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==52 and len(ledger)==60
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='e7656bcdfcac49d6eeed20e714bc23d7b609976e' and prior[0]['run']=='40558754978' and prior[0]['accepted_recommendation']=='on'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(53,61,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==15 and sum(z['accepted_recommendation']=='on' for z in ab5)==5 and sum(z['accepted_recommendation']=='off' for z in ab5)==10
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==5 and sum(z['accepted_recommendation']=='on' for z in historical)==0 and sum(z['accepted_recommendation']=='off' for z in historical)==5
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':52,'parent_ledger_rows':60,
 'after_append':{'master_records':53,'ledger_rows':61,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':15,'on':5,'off':10},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':5,'on':0,'off':5},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; five native topics retain old-source advice pending AB5 repeats and the a61 revision comparison remains separate.'},
 'field_mapping':{
  'recommendation':'accepted ON; numerical_default OFF; judgment_override true. Strict full threshold remains 1.01 and measured 1.0101338957715873 remains a failure.',
  'full':'canonical.full: actual 798 to 796 finished, no gains, common796 deterioration; no net-library time-win claim',
  'affected':'canonical.original_cohort.metrics: original FIFTEEN retained with meaningful concentrated timing benefit and refusals',
  'self_comparison_full':'canonical.matching_current_self_noise.full',
  'self_comparison_affected':'canonical.matching_current_self_noise.original_cohort',
  'control':'canonical.completed_control1_context and outside_class_control_context: descriptive; all 1,594 outside candidate CLASSES match, not scalar/process/time/execution equality or a unique cause',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits; original15 paired-limit means alone are null',
  'affected_aggregate_meaningful':'true: multiple prospective multi-second targets; retain all15 rows, nine positive-to-zero/two already-zero/four positive and nvs11 finite tuple difference',
  'process':'canonical.individual_process_resolution: initial UNRESOLVED, new 25k unknown risk and later individual author/independent recorded-data dispositions remain distinct',
  'active_DATA_role':'canonical.data_acceptance ACTIVE_independent_raw_v2 and role addendum aaec; v1 remains inactive metadata history, not active complete DATA',
  'publication':'canonical.mathematical_authority: exact LDL optimality distinct from callback-free raw original/current all-operand AST and linear numerical witness replay; exactly representable integer-only fixings, carrier not fixed, no own bound/incumbent publication',
  'deployment':'saved source assessment copy_factory_limit: private copied provenance/public-depth refusal bounds ordinary copies but not all fresh depth-zero factories; residual registration/capture/refusal cost unknown.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'scope':'Preserve old master/ledger prefix. The new ON is separately accepted for current 848168/AB5, not automatic promotion of old ON or a historical rescore.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive target/cutoff/outside-class context. Cached BASE counts once; no fresh base/control2 outcome, feature-CAND baseline replicate, old noise bridge or rescore.'},
 'independent_receipt_roles':{'active_v2':a['packet']['ACTIVE_independent_raw_v2'],'role_addendum':a['packet']['independent_receipt_role_addendum'],'preserved_inactive_v1':d['data_acceptance']['preserved_superseded_raw_v1'],'scope':'The v2 fixes cohort and label prose only. Raw/class/quality/process calculations remain unchanged. No new gate is introduced.'},
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append one object from `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Keep the old measured ON record and ledger row unchanged. Portable paths are proposed owner destinations, not claims that this task copied files into the report.\n\nParent is fab4ef7fb1bc1fcebaa3f791134316cf7cf213b1. Current measured source is `848168cec8078789386ca6741e0134217fcef0d0`, run 40823027721, corrected AB5. Use own self 40779254550 and descriptive control1 40817702688; no control2 result is used.\n\nCurrent ON is an explicit override of strict numerical OFF. Full ratio 1.0101338957715873 remains strictly greater than 1.01; no threshold or rounding change occurs. The original 15 recorded rounded times fall 23.10 to 0.62 seconds, a descriptive 22.48-second saving. Nine positive node counts become zero, two were already zero, four stay positive; nvs11 finite outputs differ. All 15 rows and refusals remain. No full-library net-time win is established.\n\nRetain actual full 798 to 796/no gains, two outside borderline losses, five elapsed costs, 304 adverse quality cases and new 25k unknown process risk. Current control matches all 1,594 outside candidate CLASSES only: no scalar/process/time/execution equality, unique cause, zero cost or adjusted-score claim follows.\n\nBind active independent receipt v2 (05c03721...) and role addendum aaecf622; preserve v1 (903abb99...) only as inactive metadata history. Underlying raw/class/quality/process calculations were unchanged. Initial UNRESOLVED and later individual process dispositions remain separate.\n\nExact rational LDL enumeration proves the mathematical optimum. Separate callback-free all-operand original/current AST and linear replay checks the operational numerical witness before integer-only fixings; the carrier is not fixed or rounded into a bound/incumbent. Private copied provenance and public depth checks do not imply universal main-only or fresh-factory inactivity; marginal registration/capture/refusal costs remain unknown.\n\nAfter one append: 53 master records, 61 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Fifteen current AB5 records are 5 ON / 10 OFF; five native topics retain old-source OFF advice pending AB5 repeats, with a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
