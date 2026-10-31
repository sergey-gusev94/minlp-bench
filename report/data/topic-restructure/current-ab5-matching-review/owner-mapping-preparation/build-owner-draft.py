#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-matching-ab5-off'
PARENT='6b1f30a29de8ed8054915cfa43b04ae5c4e44fb6'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='matching-certificate';FEATURE='scip-'+TOPIC
RUN='40823044067';SELF='40779254550';CONTROL='40817702688'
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
assert inputs[str(cp)]=='37929a8b834aafa035cf46369ffde9bcf23f89394b7c78260010ca3cc08e8bce'
assert inputs[str(ap)]=='4c158c9e369d4bad408597f6b56dbaa502eff534557c2f810082120d61395648'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['numerical_default']==d['numerical_default']=='off' and not a['explicit_default_override']
assert a['candidate']==d['candidate']=='8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c'
assert a['baseline']==d['baseline']==AB5 and a['used_runs']==[40823044067,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==9
source_saved=read(d['source_opportunity_assessment']['assessment']['path'])
q=d['paired_limit_quality'];meta=d['actual_run_metadata'];noise=d['current_source_bound_self_noise']
inside_adverse=[z for z in q['all_adverse_rows'] if z['in_original_cohort']]
assert len(inside_adverse)==4 and all(z['bound_change']=='worse' for z in inside_adverse)
reason=(
 'Keep exact 8a6f171d/AB5 matching-certificate OFF, agreeing with the numerical default and without an override. '
 'The unchanged original nine-case declaration retains five solved and four limited cases, with no target completion, solved-node or aggregate timing benefit. All five finished scalar/node tuples remain; two finished times increase. '
 'Nine-case timing ratio 1.008363999431765 and common-five ratio 1.0218042801234295 are compared with matching nine-case self 0.9963915686492768 and common-self 0.9906338383993425, without changing the declaration or noise reference. '
 'All four limited incumbents remain and all four proof bounds weaken. For hadamard_6, MAX incumbent 4 and saved primal/dual references 9/25 remain explicit while the upper bound rises 95.8839211330186 to 105.824561403509. The reference gap is not an exact optimum claim. '
 'Full finished count falls 798 to 796 with no gains through the two actual outside-cohort borderline proof losses. Full ratio 1.014838987645328 exceeds 1.01 and common-796 ratio 1.041134849527894 deteriorates. '
 'Retain both actual losses, two elapsed costs above five seconds and all 298 adverse paired-limit cases (32 worse incumbents, 282 weaker bounds, 16 overlaps; 314 adverse directions), four inside the nine and 294 outside. All three full mean gaps worsen; polygon100 remains the sole descriptive positive bound observation. '
 'The current new 25k watchdog risk and unknown cause remain. Preserve own initial UNRESOLVED screen dcabb36d, separate author/independent dispositions and final author/independent DATA roles; a saved-consistency PASS is not a risk or cause waiver. '
 'Own AB5 self 40779254550 supplies the sole cached BASE and nine-case noise. Control1 is descriptive; cached BASE counts once and no control2 result or historical source/noise rescore is assumed. '
 'This method requires complete matching support, an authoritative original count row and a checked complete attainer. Both native original/current solution checks and a fresh source/live rebind precede only a redundant carrier bound and checked solution. No binary coordinate is fixed and no source row is removed; failed or interrupted proposals publish no partial result. '
 'Pinned stock/static semantics, own public-depth and fresh-depth-zero/resource limits remain. The original Hadamard free-carrier projection does not supply the sparse full-count premise, and representation alone cannot repair that mismatch. No concrete bug or supported substantial revision was established, so no source variant or extra experiment is justified. '
 'Prior native OFF history remains immutable and is not automatically promoted to current advice.'
)
r={
 'feature':FEATURE,'solver':'scip','display_name':'Attaining determinant and permanent bounds',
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
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'Original NINE metadata superset is retained, including count, source, carrier and resource refusals. Five solve and four remain limited; it is not nine activations, a runtime count-cap proof or a new census. Valid nine/common-five timing metrics and four paired-limit quality rows remain meaningful measured views; no target benefit is shown. All four limited bounds weaken, including hadamard_6 MAX with a nonzero saved reference gap.',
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
  'worse_incumbents':32,'weaker_bounds':282,'overlap':16,'directional_union':298,
  'directional_entries':314,'inside_original_cohort':4,'outside_original_cohort':294,
  'all_actual_wall_increases_over5_seconds':2,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 314 adverse directions and 298 adverse cases remain primary. Four adverse bounds are inside the nine and 294 adverse cases outside; location supplies no causal exemption. All three full mean gaps worsen. Native cohort primal-gap mean stays equal while final/dual means worsen; four finite-reference limited rows are retained with their exact objective senses. Paired scalar availability is unchanged, separately from the two solved-to-limit losses and new watchdog final-field loss. Polygon100 is a descriptive bound positive, not a causal or original-point proof.'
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
  'mathematics':source_saved['mathematical_authority'],
  'publication_contract':source_saved['source_and_publication_contract'],
  'hoped_for_speedup_and_limits':a['hoped_for_speedup_and_limits']
 },
 'source_opportunity_assessment':d['source_opportunity_assessment'],
 'original_target_result':a['original_target_result'],
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 matching-certificate OFF agrees with default; prior native OFF history remains. Original NINE retains five solved/four limited, no completion or solved-node benefit, ratio 1.008364/common-five 1.021804 versus own-nine self 0.996392/common 0.990634. All four limited bounds weaken, including hadamard_6 MAX with saved primal 9/dual 25 gap. Full 798 to 796/no gains retains two outside borderline losses, two elapsed costs, 314 adverse directions/298 cases (4 inside/294 outside) and own new 25k unknown risk/initial UNRESOLVED/separate saved-consistency dispositions. Own complete source/attainer checks permit only redundant carrier bound plus checked solution, no binary fixing or row removal. Own self 40779254550 supplies BASE/noise; control1 descriptive/no control2, no baseline/source/default/merge change.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==54 and len(ledger)==62
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='4e726d940cb81fa494a79b45b2be44faa890a079' and prior[0]['run']=='40601721396' and prior[0]['accepted_recommendation']=='off'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(55,63,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==17 and sum(z['accepted_recommendation']=='on' for z in ab5)==5 and sum(z['accepted_recommendation']=='off' for z in ab5)==12
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==3 and all(z['accepted_recommendation']=='off' for z in historical)
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':54,'parent_ledger_rows':62,
 'after_append':{'master_records':55,'ledger_rows':63,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':17,'on':5,'off':12},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':3,'on':0,'off':3},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; three native topics retain old-source advice pending AB5 repeats and the a61 revision comparison remains separate.'},
 'field_mapping':{
  'recommendation':'accepted OFF; numerical default OFF; judgment_override false',
  'full':'canonical.full: all 1,609 primary observations',
  'affected':'canonical.original_cohort.metrics: NINE prospective metadata screen retains five solved/four limited, ratio 1.008363999431765/common-five 1.0218042801234295',
  'self_comparison_full':'canonical.current_source_bound_self_noise.full',
  'self_comparison_affected':'canonical.current_source_bound_self_noise.original_cohort: own nine-case ratio 0.9963915686492768/common 0.9906338383993425',
  'control':'canonical.completed_control1_context: descriptive temporal/target/loss context, no current noise replacement or source/runtime equivalence',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits; cohort_summary has four actual finite-reference limited rows, not null cohort means',
  'affected_aggregate_meaningful':'true: meaningful measured nine/common-five views, not a benefit or activation list',
  'objective_sense':'Copy canonical quality sense independently of reference availability. In particular hadamard_6 is MAX with primal9/dual25 saved reference gap, not known exact optimum9.',
  'process':'canonical.individual_process_resolution: own initial dcabb36d UNRESOLVED,457244ac/c6720066 dispositions and final82f4589b/92c17079 receipts, no inherited new-risk waiver',
  'publication':'Bound saved source-assessment contract: complete support/count/source/live/attainer checks; native original/current checks and rebind before only redundant carrier bound plus checked solution. No binary fixing or source-row removal.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'scope':'Preserve old master and ledger prefix. Current 8a6f/AB5 OFF is separately accepted, not automatic historical promotion or rescore.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only. Cached BASE counts once; no fresh base/control2 outcome or old-source noise credit.'},
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'alias_roles':'Each proposed portable alias maps to its original_path and sha256. Owner may normalize retained accepted roles to portable path/original_path/sha256 without reopening decisions. No file is copied or claimed present in W by this task.',
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append one object from `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Keep all 54 parent master objects and 62 ledger rows unchanged. Proposed aliases map to original source paths and hashes; owner handles portable copies.\n\nParent is 6b1f30a29de8ed8054915cfa43b04ae5c4e44fb6. Current source is `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c`, run 40823044067, corrected AB5. OFF agrees with the numerical default. Own self 40779254550 supplies BASE/noise; control1 40817702688 is descriptive, no control2 result assumed.\n\nPreserve original NINE, five solved/four limited, meaningful measured timing/common views and all source/count/carrier/resource refusals. All finished scalar/node tuples remain, two finished clocks worsen, and all four limited bounds weaken. The hadamard_6 row is MAX with incumbent 4 and saved references 9/25, not a known exact optimum 9. Keep those objective senses and reference gaps.\n\nRetain all full 1,609 effects: two actual outside borderline proof losses, two elapsed costs, 314 adverse directions / 298 cases (four inside / 294 outside), sole polygon100 bound positive and current new 25k unknown risk. Initial dcabb36d UNRESOLVED and later own 457244ac/c6720066 dispositions/final 82f4589b/92c17079 receipts remain separate. No saved-consistency acceptance proves harmlessness or a timing cause.\n\nComplete matching support, original count authority and checked attainer precede only a redundant carrier bound plus checked solution. No binary coordinate is fixed and no source row is removed. Preserve this method's own native-check/rebind/copy/resource/static-lifecycle contract.\n\nAfter the append: 55 master records, 63 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Seventeen measured AB5 records are 5 ON / 12 OFF; three native topics retain historical-source OFF advice pending AB5 repeats, with the a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
