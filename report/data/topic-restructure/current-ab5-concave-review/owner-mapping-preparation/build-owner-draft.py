#!/usr/bin/env python3
"""Draft one saved-record integration outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-concave-off'
PARENT='0b7c09b0a7bb7608a91ae983c0179cf18478fce5'
EPOCH='scip-corrected-ab5d7f0d'
TOPIC='concave-cardinality'
FEATURE='scip-'+TOPIC
RUN='40822530083'
SELF='40779254550'
CONTROL='40817702688'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
D='report/data/'+EPOCH+'/'+FEATURE+'/local/decision-evidence'
P=C/'scip-baseline-transition/report-preparation/scip-concave-cardinality-corrected-40822530083'
inputs={}
proposed_copies={}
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
assert inputs[str(cp)]=='e4a8b62c0739af0bc958ba90ad3f8d74e79a451c480f776ec8e55c6f9bbef02f'
assert inputs[str(ap)]=='9a6b60ee41ea6b2ccfc9d53de6d5c4633508c117ff1a2aad16a99ad890b20ed6'
check=read(P/'checklist.json');handoff=read(P/'handoff.json');im=read(P/'input-manifest.json')
pubpath=C/'measured-decisions'/EPOCH/'scip-concave-cardinality-final-40822530083-publication.json'
regpath=C/'measured-decisions'/EPOCH/'registry-final-off-concave-cardinality-40822530083/receipt.json'
pub=read(pubpath);registry=read(regpath)
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['candidate']==d['candidate']=='7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40822530083,40779254550,40817702688]
assert d['full']==d['original_cohort']['metrics']
assert d['original_cohort']['outside_metrics']['instances']==0
assert len(check['portable_saved_record_hashes'])==33
reason=(
 'Keep exact 7b1a concave-cardinality OFF, agreeing with the numerical default. '
 'There are no new finished instances or full/common speed gains: finished count falls 798 to 796 through the actual borderline proof losses blend480 and fo8, both inside the unchanged 1,609-case coverage. '
 'Full ratio 1.0134284775400102 exceeds 1.01 and common-796 ratio 1.0371926673050547 is slower. '
 'The declared 1,609-case coverage and full set are the same observations, including refusals; they are not independent corroboration or an activity census. '
 'Retain all six actual elapsed increases over five seconds and all 299 adverse paired-limit cases (31 worse incumbents, 283 weaker bounds, 15 overlaps; all inside coverage), with all three full/coverage gap means worsening. '
 'The one optmass incumbent improvement remains descriptive. '
 'The new 25k watchdog kill remains a real process/final-field risk with unknown cause; the initial UNRESOLVED screen, later author disposition and independent saved-record disposition are separate stages. '
 'A rejected startup candidate before presolving is not an accepted final incumbent or infeasibility certificate. '
 'The accepted own AB5 self 40779254550 supplies BASE and noise; unchanged-source control1 is descriptive context, not a replacement baseline, zero-cost proof or waiver of either loss or the new kill. '
 'No concrete publication defect or supported substantial speed revision was identified, and no override or extra experiment is justified. '
 'Publication uses this method\'s strong-dual permission and original/live checked complete witness to fix only optimizing Boolean coordinates; SCIP retains carrier, bounds and incumbent publication. '
 'No other method\'s main-only, copy, early-refusal or counter policy is imported.'
)
q=d['paired_limit_quality'];meta=d['execution_profile'];noise=d['matching_current_self_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Concave rank-one cardinality optimization',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final after complete saved DATA and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':False,
 'declared_cohort_role':'All 1,609 original conservative coverage, including refusals and both proof losses. Full and affected aggregates retain the same valid ratio and are identical observations, not separate samples, admission or activation telemetry. The outside view has zero cases and null means/ratios.',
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
  'worse_incumbents':31,'weaker_bounds':283,'overlap':15,'directional_union':299,
  'directional_entries':314,'inside_original_cohort':299,'outside_original_cohort':0,
  'all_actual_wall_increases_over5_seconds':6,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],
  'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits and 299 adverse cases are retained. Full/cohort are identical views; all three mean gaps worsen. The outside set is empty with null means, not a positive result. No paired parsed incumbent or finite-bound availability changes; the new watchdog separately lacks final scalars. Optmass is a descriptive positive incumbent observation, not a causal or original-point proof.'
 },
 'completed_control1_context':{k:v for k,v in d['completed_control1_context'].items() if k!='current_original_cohort_rows'},
 'default_gate_assessment':d['default_rule_evaluation'],
 'loss_assessment':{
  'actual_losses':['blend480','fo8'],'both_inside_original_cohort':True,'both_borderline':True,
  'clear_gain_credit':0,'clear_loss_credit':0,'all_finish_flip_rows':d['finished_flips_all'],
  'interpretation':d['loss_interpretation']
 },
 'new_process_and_warning_disposition':d['individual_process_resolution'],
 'publication_authority':d['mathematical_authority'],
 'first_native_decision_scope':'First completed native concave-cardinality performance event; no earlier measured-native result or advice is invented. Old-source qualification/local evidence is history, not current performance or noise.',
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'First native AB5 concave-cardinality OFF agrees with numerical default. No gain; both actual borderline proof losses are inside the unchanged 1,609-case full-set coverage. Full/coverage ratio 1.013428 and common-796 ratio 1.037193 fail to supply a speed benefit. Retain all six >5s elapsed costs, 299 adverse quality cases / 314 adverse directions and the new 25k watchdog/absent final fields with unknown cause. Initial UNRESOLVED and later saved-record dispositions remain separate. Own self 40779254550 supplies BASE/noise; control1 is descriptive, not a waiver or marginal-cost proof. Strong-dual/original+live witness authority fixes only Boolean coordinates; no other method policy imported. Recommendation only, PR22 open, unmerged and default off; no prior native event, source or extra run change.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==47 and len(ledger)==55 and not any(z['feature']==FEATURE for z in base)
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(48,56,40,{'on':13,'off':27})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==10 and sum(z['accepted_recommendation']=='on' for z in ab5)==4 and sum(z['accepted_recommendation']=='off' for z in ab5)==6
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==8 and sum(z['accepted_recommendation']=='on' for z in historical)==1 and sum(z['accepted_recommendation']=='off' for z in historical)==7
mapping={
 'scope':'External draft/mapping only. No report worktree writes, raw classification, statistical calculation, source/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':47,'parent_ledger_rows':55,
 'after_append':{'master_records':48,'ledger_rows':56,'latest_main_document_features':40,'latest_main_on':13,'latest_main_off':27,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership. The archived functional-repair OFF is excluded; measured e304 aggregate OFF remains included despite separately published a61 performance pending.',
  'current_AB5_measured':{'count':10,'on':4,'off':6},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':8,'on':1,'off':7},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())}},
 'field_mapping':{
  'full':'canonical.full','affected':'canonical.original_cohort.metrics (exactly equal to full)',
  'self_comparison_full':'canonical.matching_current_self_noise.full',
  'self_comparison_affected':'canonical.matching_current_self_noise.original_cohort (same observation)',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary',
  'affected_aggregate_meaningful':'false: avoid presenting the identical 1,609-case full/coverage view as a separate targeted-speed result; retained statistics stay unadjusted.',
  'outside_view':'canonical.original_cohort.outside_metrics and paired_limit_quality.outside_summary: zero cases, null means/ratios, not a benefit.',
  'process':'canonical.individual_process_resolution, retaining initial UNRESOLVED and separate later individual saved-record dispositions',
  'publication':'canonical.mathematical_authority.publication: strong-dual permission, complete original/live checked witness, Boolean coordinate fixings only; SCIP retains carrier/bounds/incumbents.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'published_head':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False,'first_native_event':True,'scope':'No earlier measured-native fields, imported aggregate follow-up, counter shortcut, main-only/copy or first-refusal policy.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only; cachedBASE counted once, no control2 result/noise refresh/historical source rescore.'},
 'source_packet':{'path':str(P),'checklist':pointer(P/'checklist.json'),'handoff':pointer(P/'handoff.json'),'input_manifest':pointer(P/'input-manifest.json'),'portable_saved_records':33,'peer_checks':5152,'peer_status':'PASS','peer_receipt':check['peer_review'],'publication':pointer(pubpath),'registry':pointer(regpath)},
 'proposed_portable_file_copies':proposed_copies,
 'compact_record_choice':'Do not embed the control1 copy of all 1,609 rows in the master. Preserve its immutable snapshot/DATA pointers, aggregate metrics and flip-context rows; the canonical final record and packet retain the complete view.',
 'owner_boundary':'Owner handles final portable paths, source/method header, inclusion/provenance, report views and artifact indexes. Leave topic-map bytes unchanged. Append exactly one master object and the one CSV data row; do not append its header or create a duplicate historical native event.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append the one object in `master-record-draft.json` to the existing master array, and append only the data row from `ledger-row-draft.csv` to the existing ledger. Paths in the mapping are proposed portable destinations; this task copied nothing into the report worktree.\n\nThis is the first native concave-cardinality measured event. Current source, measured source and published source are all `7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a`; OFF agrees with the numerical default. Use run 40822530083, own AB5 self 40779254550 and descriptive control 40817702688 in the accepted role order.\n\nRetain all 1,609 original coverage rows. Full and coverage are identical observations, and the outside view is empty with null means and ratios. The meaningful-affected flag is false so the same observation is not displayed as independent targeted evidence. Its affected ratio remains valid and equals the full ratio; only outside metrics are empty or null. Neither full-set coverage nor historical local census establishes runtime activation or inactivity.\n\nRetain both inside-coverage proof losses, six elapsed costs, all 299 adverse cases / 314 directions, and the new 25k watchdog risk. Preserve the initial UNRESOLVED mechanical screen separately from later individual saved-record dispositions; the rejected pre-presolve startup point was not an accepted final incumbent. No control or inherited-kill waiver applies. Publication authority is this method's strong-dual permission plus original/live complete checked witness for Boolean coordinate fixings only.\n\nAfter the one append: 48 master records, 56 ledger rows, 40 latest main-document features (13 ON / 27 OFF). Filter document==main to exclude archived functional-repair, while retaining measured e304 aggregate OFF despite separately pending a61 performance. The 10 measured AB5 features are 4 ON / 6 OFF; the 8 native topics with historical-source advice awaiting AB5 repeats remain 1 ON / 7 OFF.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
