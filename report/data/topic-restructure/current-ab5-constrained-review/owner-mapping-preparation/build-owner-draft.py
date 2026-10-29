#!/usr/bin/env python3
"""Prepare one saved-record integration outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-constrained-off'
PARENT='5458c0669e35a493d735f20d67c6db946de5367e'
EPOCH='scip-corrected-ab5d7f0d'
TOPIC='constrained-counts'
FEATURE='scip-'+TOPIC
RUN='40822539609'
SELF='40779254550'
CONTROL='40817702688'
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
cp=C/TOPIC/EPOCH/('decision-delegated-final-'+RUN+'-v2.json')
ap=C/'campaign-adjudication'/(FEATURE+'-'+EPOCH+'-'+RUN)/'accepted-final-packet-v2.json'
d=read(cp);a=read(ap)
assert inputs[str(cp)]=='0c0bf5c6d66f5878e5c8e6c9d993830916cb39d1da087ab0b266c23bf21512f7'
assert inputs[str(ap)]=='d3c6e047cf7346b689d3f1ffadf69f13191f581914416886a9e3a5c65053db4b'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['candidate']==d['candidate']=='79281b5eeb511ea980046f4acd3418c8103dec24'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40822539609,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==0
assert d['original_cohort']['selector']['sha256']=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
for empty in (d['original_cohort']['metrics'],d['matching_current_self_noise']['original_cohort'],d['completed_control1_context']['current_original_cohort_metrics']):
 assert empty['instances']==0 and empty['sgm_ratio'] is None and empty['both_finished_sgm_ratio'] is None
reason=(
 'Keep exact 7928 constrained-counts OFF, agreeing with the numerical default. '
 'No completion gain or declared-cohort benefit is measured. Full finished count falls 798 to 796 through the actual borderline proof losses blend480 and fo8, both outside the original empty declaration. '
 'Full ratio 1.0150297108882242 exceeds 1.01; common-796 ratio 1.0416682944151727 and all three full quality means worsen. '
 'The original affected declaration is deliberately empty: feature, matching-self and control affected/common means and ratios remain null or N/A. This is not missing data, full-set coverage or evidence of global runtime inactivity. '
 'Retain both actual losses, two raw elapsed increases above five seconds and all 301 adverse paired-limit cases (32 worse incumbents and 284 weaker bounds with 15 overlaps, all outside the empty declaration). '
 'The one polygon100 bound improvement remains a descriptive positive observation. '
 'The new 25k watchdog kill remains a real process/final-field risk with unknown cause. The initial UNRESOLVED mechanical screen, later author disposition and independent saved-record disposition remain separate; the rejected startup point is not an accepted final incumbent or certificate. '
 'Own AB5 self 40779254550 supplies BASE and full noise; control1 is descriptive context, not a replacement noise reference, proof of zero cost or waiver of losses or the new kill. '
 'Complete exact original attainment and bounded-integer all-child original/live AST replay precede fixing all captured coordinates, including the epigraph, with strong-dual permission; no solution-check callbacks or direct incumbent/bound publication are used. '
 'V2 explicitly qualifies the static resource bound: stored linear-row entries are not independently capped or charged to the 500,000 checkpoints, each entry may scan up to 513 captured owners, and stored repeated entries are preserved. Thus 500,000 checkpoints do not bound all work or total elapsed time. '
 'No current-corpus trigger, answer defect, regression cause or supported material speed revision was established; no source variant or extra experiment is justified. V1 remains unpublished pre-review history, not a performance event.'
)
q=d['paired_limit_quality'];meta=d['execution_profile'];noise=d['matching_current_self_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Constrained assignment counts',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final v2 after complete saved DATA and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':False,
 'declared_cohort_role':'The exact original e3b0 declaration is empty. Feature, matching-self and control affected/common means and ratios are null or N/A, not missing observations or full-set coverage. Full 1,609 remains primary for every measured effect and reachable normalized or copied activity; the empty declaration does not prove runtime inactivity or zero overhead.',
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
  'worse_incumbents':32,'weaker_bounds':284,'overlap':15,'directional_union':301,
  'directional_entries':316,'inside_original_cohort':0,'outside_original_cohort':301,
  'all_actual_wall_increases_over5_seconds':2,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],
  'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['all_quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['adverse_tables'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits and 301 adverse cases are retained. All are outside the empty declaration; this supplies no causal exemption. All three full gap means worsen; empty affected mean gaps remain null. Parsed paired-limit availability is unchanged, separately from the new watchdog loss of final fields. Polygon100 is a descriptive bound improvement, not a causal or original-point proof.'
 },
 'completed_control1_context':d['completed_control1_context'],
 'default_gate_assessment':d['default_rule_evaluation'],
 'loss_assessment':{
  'actual_losses':['blend480','fo8'],'both_outside_original_cohort':True,'both_borderline':True,
  'clear_gain_credit':0,'clear_loss_credit':0,'all_finish_flip_rows':d['finished_flips_all'],
  'interpretation':d['loss_interpretation']
 },
 'new_process_and_warning_disposition':d['individual_process_resolution'],
 'publication_authority':d['mathematical_authority'],
 'resource_qualification':a['resource_qualification'],
 'first_native_decision_scope':'First completed native constrained-counts performance event; no earlier measured-native result or advice is invented. V1 is an unpublished pre-review draft, not an accepted performance event. V2 qualifies resource prose only; source, DATA, numerical metrics and OFF advice remain unchanged.',
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'First native AB5 constrained-counts OFF, accepted v2, agrees with numerical default. Original e3b0 declaration is empty; feature/self/control affected/common means and ratios stay null or N/A, not full coverage or inactivity evidence. Full 798 to 796 retains both outside-declaration borderline losses, two elapsed costs, 301 adverse cases and the new 25k watchdog/absent final fields with unknown cause and separate disposition stages. Own self 407792 supplies BASE/full noise; control1 remains descriptive. Original attainer and all-child original/live AST replay precede all mapped fixings including epigraph; no solution-check callbacks. Stored linear-row entries and owner lookups are not all charged: 500,000 checkpoints do not bound all work/time. No demonstrated corpus trigger or supported revision. V1 unpublished, no event; recommendation only, PR10 open, unmerged and default off.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==48 and len(ledger)==56 and not any(z['feature']==FEATURE for z in base)
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(49,57,41,{'on':13,'off':28})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==11 and sum(z['accepted_recommendation']=='on' for z in ab5)==4 and sum(z['accepted_recommendation']=='off' for z in ab5)==7
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==8 and sum(z['accepted_recommendation']=='on' for z in historical)==1 and sum(z['accepted_recommendation']=='off' for z in historical)==7
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree writes, raw classification, statistical recalculation, source/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':48,'parent_ledger_rows':56,
 'after_append':{'master_records':49,'ledger_rows':57,'latest_main_document_features':41,'latest_main_on':13,'latest_main_off':28,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership. Exclude archived functional-repair OFF, but retain measured e304 aggregate OFF despite separately published a61 performance pending.',
  'current_AB5_measured':{'count':11,'on':4,'off':7},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':8,'on':1,'off':7},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'original_unincorporated_measurements':{'count':9,'repeat':8,'first':1,'scope':'Parent-supplied remaining plan. Separately qualified a61 revision comparison remains distinct, not another completed decision.'}},
 'field_mapping':{
  'full':'canonical.full: all 1,609 observations remain primary',
  'affected':'canonical.original_cohort.metrics: genuinely empty e3b0 declaration, zero counts and null means/ratios',
  'self_comparison_full':'canonical.matching_current_self_noise.full: valid numeric full noise',
  'self_comparison_affected':'canonical.matching_current_self_noise.original_cohort: empty and null, no full-noise substitution',
  'control_affected':'canonical.completed_control1_context.current_original_cohort_metrics: empty and null',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits, not the empty affected summary',
  'affected_aggregate_meaningful':'false because no affected rows exist; unlike concave full-set duplicate coverage, these affected means/ratios are genuinely N/A.',
  'process':'canonical.individual_process_resolution: initial UNRESOLVED and later author/independent recorded-data dispositions are separate',
  'publication':'canonical.mathematical_authority.publication: exact original attainer and all-child pure bounded-integer original/live AST replay before ALL mapped fixings, including epigraph, with strong-dual permission. No solution-check callbacks or direct incumbent/bound publication.',
  'resource_qualification':'canonical.source_opportunity_assessment.resource_qualification and accepted.resource_qualification: uncharged stored linear-row entries and up-to-513-owner lookup; repeated entries preserved; 500,000 checkpoints are not a complete work/time bound.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'published_source_head':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False,'first_native_event':True,'scope':'No earlier native performance or imported aggregate counter, Boolean-only, first-refusal or generic copy policy.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only; cached BASE counted once. No fresh base, control2 outcome, historical-source noise credit or rescore.'},
 'publication_status':'Actual final OFF PR-body publication and registry receipts are owner/coordinator work. This task did not inspect or assert their completion. Existing measured/source identity is 7928; accepted recommendation does not change source/default/merge state.',
 'producer_packet':'Owner preparation is external and in progress. No extra packet, preview, root or job gate is created by these schema drafts.',
 'proposed_portable_file_copies':proposed_copies,
 'v2_and_history':{'revision_role':a['revision_role'],'unpublished_v1':d['unpublished_predecessor'],'accepted_v2_review':a['packet']['independent_judgment_review'],'scope':'Retain v1 as unpublished pre-review history only; append exactly one accepted v2 event. Resource prose qualification leaves source, DATA, metrics and advice unchanged.'},
 'owner_boundary':'Owner handles portable paths, source/method header, final publication receipts, inclusion/provenance, report views and artifact indexes. Leave topic-map bytes unchanged. Append one master object and one CSV data row without its header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append the one object in `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Proposed portable paths in the mapping are not claims that files were copied into the report.\n\nThis is the first native constrained-counts measured event. Measured/current source is `79281b5eeb511ea980046f4acd3418c8103dec24`; OFF agrees with the numerical default. Use run 40822539609, own AB5 self 40779254550 and descriptive control1 40817702688 in the accepted role order. V2 is accepted; v1 is unpublished pre-review history, not a second event.\n\nKeep the original e3b0 declaration empty. Feature, matching-self and control affected/common means and ratios remain null or N/A; full noise is numeric and cannot replace empty subgroup noise. Full 1,609 is primary. Empty declaration does not mean missing DATA, full coverage or global inactivity.\n\nRetain both outside-declaration proof losses, two elapsed costs, 301 adverse quality cases, the positive polygon100 bound observation and the new 25k watchdog risk. Preserve initial UNRESOLVED and later recorded-data dispositions separately. The rejected startup candidate is not an accepted final incumbent or certificate.\n\nPublication authority is the feature's exact original attainer plus pure all-child bounded-integer original/live AST replay before all mapped fixings, including the epigraph, with strong-dual permission. It uses no solution-check callbacks or direct incumbent/bound publication. Do not import Boolean-only fixing or another feature's main/copy policy.\n\nThe v2 resource caveat is material: stored linear-row entries are not independently capped or all charged, repeated entries are preserved, and each entry may scan up to 513 owners. The 500,000 checkpoints do not bound all work or elapsed time. No current-corpus trigger, answer defect, timing cause or supported material revision was established.\n\nAfter one append: 49 master records, 57 ledger rows, 41 latest main-document features (13 ON / 28 OFF). Exclude archived functional-repair by document membership and retain measured aggregate e304 OFF separately from a61 pending performance. The 11 measured AB5 records are 4 ON / 7 OFF; eight native topics with historical-source advice awaiting AB5 repeats remain 1 ON / 7 OFF.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
