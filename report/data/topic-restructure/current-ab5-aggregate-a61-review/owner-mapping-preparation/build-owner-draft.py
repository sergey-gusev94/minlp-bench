#!/usr/bin/env python3
"""Draft a distinct accepted a61 comparison outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-aggregate-a61-off'
PARENT='c06123d22935bda1bd734a978a30c8c1cabae839'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='integer-aggregate-row';FEATURE='scip-'+TOPIC
RUN='40848954543';SELF='40779254550';CONTROL='40817702688'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
D='report/data/'+EPOCH+'/'+FEATURE+'/local/revision-a61bd394/decision-evidence'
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
assert inputs[str(cp)]=='5405135ff49dc94d0adda9a2f82329837e3712c2fb7254c15668f221106c0043'
assert inputs[str(ap)]=='ae88d2b49e62ab929bf7a980f921beec8873a6faafd6f771fde7ca09bdbf018a'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['numerical_default']==d['protocol_default']=='off' and not a['explicit_default_override']
assert a['candidate']==d['candidate']=='a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7'
assert a['baseline']==d['baseline']==AB5 and a['used_runs']==[40779254550,40817702688,40848954543]
assert d['original_cohort']['selector']['count']==848
q=d['paired_limit_quality'];Q=read(a['packet']['quality']['path'])
assert inputs[a['packet']['quality']['path']]==a['packet']['quality']['sha256']
reason=(
 'Keep the implemented exact a61/AB5 aggregate-row revision OFF, agreeing with the numerical default and without an override. '
 'This distinct comparison has no new completion: full finished count falls 798 to 796 and the original 848 exposure falls 404 to 402 through two actual borderline proof losses inside that exposure. '
 'Full ratio 1.0151909421785694 exceeds 1.01; common-796 ratio is 1.0421193258020329. Original-848 ratio 1.0187366636815565 and common-402 ratio 1.0471006941966909 also deteriorate. '
 'Retain the unchanged 848-name b469 exposure, its fixed 761 complement and all 1,609 primary observations. This is an exposure/overhead screen including refusals, not admission, runtime activity or a new favorable guard-specific cohort. '
 'All four elapsed costs above five seconds and all 306 adverse paired-limit cases remain (34 worse incumbents, 289 weaker bounds, 17 overlaps; 323 adverse directions), with 190 inside and 116 outside the exposure. All three full and exposure mean gaps worsen, scalar availability is unchanged, and polygon100 remains an outside descriptive bound positive. '
 'The current new 25k risk remains with unknown cause: preserve own initial UNRESOLVED 53e0, separate current author/independent dispositions and final DATA roles. Prior e304 or other process occurrences supply no waiver. '
 'Own AB5 self 40779254550 supplies the sole current cached BASE and source-bound exposure noise; control1 is descriptive. Preserve the accepted chronological USED order self, control, a61 feature. Prior e304/run 40822514230 is historical support only, not a61 evidence, a baseline replicate or a causal comparator. '
 'The method adds exactly exportable affine interval consequences while retaining the original nonlinear row, any equality and other ranged side. No optimizer fixing, attaining point or global native exact-solver certificate is supplied. Integer vartypes remain eligible under supported implied annotations. '
 'The implemented and qualified EIGHT original/current ordinary/implied binary/integer-count refusal removes provably unproductive work on its matched class. It is now measured as part of this candidate, but terminal records establish neither guard use nor marginal elapsed saving. This run shows no speed benefit and does not isolate a cure, causal regression or head-to-head guard effect. '
 'Preserve e304 OFF, its 300 adverse cases, three costs, both inside losses and code/proof correction history as distinct source/execution evidence. No supported substantial further source revision, extra experiment, default change, merge, baseline/noise event or historical rescore is justified.'
)
meta=d['actual_profile'];noise=d['source_bound_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Exact affine aggregate-row cuts',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5 a61 measured OFF',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final for the distinct a61 comparison after complete saved DATA and independent bounded judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'The exact original 848-name b469 exposure remains unchanged, including refusals. Its timing/common and paired-limit quality views are valid exposure/overhead measurements, not admissions, guard-use telemetry, runtime activation or a new favorable subset. Both actual losses are inside; all 848, the fixed 761 complement and all full 1,609 observations stay primary.',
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
  'worse_incumbents':34,'weaker_bounds':289,'overlap':17,'directional_union':306,
  'directional_entries':323,'inside_original_cohort':190,'outside_original_cohort':116,
  'all_actual_wall_increases_over5_seconds':4,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':q['incumbent_disappearances'],'gained_parsed_incumbents':q['incumbent_appearances'],
  'lost_finite_bounds':Q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in Q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['all_adverse_rows'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 323 adverse directions and 306 adverse cases remain primary. Retain 190 inside the exposure and 116 outside; location supplies no causal exemption. All three full and exposure mean gaps worsen. Exposure has 442 paired limits and 405 finite-reference rows. Parsed scalar availability is unchanged, separately from both solved-to-limit losses and the new watchdog final-field loss. Polygon100 is an outside descriptive bound positive, not causal guard credit.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':{k:v for k,v in d['completed_control1'].items() if k!='original_848_rows'},
 'default_gate_assessment':d['fixed_protocol_application'],
 'loss_assessment':{
  'actual_losses':d['full']['lost'],'both_inside_original_exposure':True,
  'clear_losses':[],'borderline_losses':['blend480','fo8'],
  'all_finish_flip_rows':d['all_finished_flips'],
  'scope':'Both actual proof losses remain in counts/tables. Control is descriptive; no prior-code/control/noise waiver or unique timing cause is established.'
 },
 'new_process_and_warning_disposition':d['current_new_process_risk'],
 'publication_authority':d['mathematics_and_expected_speedup'],
 'implemented_revision_qualification':d['implemented_revision_qualification'],
 'bounded_source_result_assessment':d['bounded_source_result_assessment'],
 'prior_source_history':d['prior_source_history'],
 'preferred_note':pref(a['packet']['preferred_note'],'root-metrics-note-v2.md'),
 'history_filename_only_correction':pref(a['packet']['history_filename_only_correction'],'history-filename-prose-clarification-v1.json'),
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current measured a61/AB5 aggregate-row OFF agrees with default; prior e304 OFF/source/proof history stays immutable. Distinct source comparison, not a new feature or causal guard-effect estimate. Original 848 b469 EXPOSURE remains meaningful, not admission/activity: 404 to 402, both inside borderline losses; full 798 to 796/no gains. Full 1.015191/exposure 1.018737/common-402 1.047101 retain four elapsed costs, 323 adverse directions/306 cases (190 inside/116 outside), all worse full/exposure mean gaps, polygon outside positive and own 25k unknown risk/initial UNRESOLVED/own dispositions. Implemented eight-counter refusal is code-qualified static work saving, not measured marginal elapsed gain or cure. Original nonlinear/source rows remain; no optimizer fixings or attaining-point authority. USED chronological self 40779254550/control 40817702688/a61 feature 40848954543; own BASE/noise unchanged, no control2 or extra experiment/default/merge/baseline event.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
source_map=json.loads(old('report/data/campaign-execution/current-source-chapters.json'))
assert len(base)==57 and len(ledger)==65
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='e304924ba00c79c40b74de83fdfbbc26e5b176de' and prior[0]['run']=='40822514230' and prior[0]['accepted_recommendation']=='off'
agg_map=next(f for f in source_map['features'] if f['solver']=='scip' and f['feature']==TOPIC)
assert agg_map['candidate']==r['candidate'] and agg_map['current_performance_candidate']==prior[0]['candidate']
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(58,66,42,{'on':13,'off':29})
ep=[z for z in combined if z.get('source_epoch')==EPOCH];ep_latest={z['feature']:z for z in ep}
cmp={(z['feature'],z['baseline'],z['candidate'],str(z['run'])) for z in ep}
assert len(ep)==20 and len(cmp)==20 and len(ep_latest)==19
assert sum(z['accepted_recommendation']=='on' for z in ep_latest.values())==5 and sum(z['accepted_recommendation']=='off' for z in ep_latest.values())==14
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==1 and historical[0]['accepted_recommendation']=='off'
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':57,'parent_ledger_rows':65,
 'after_append':{'master_records':58,'ledger_rows':66,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership; archived functional-repair OFF stays outside main. The new a61 result is a second comparison for aggregate-row, not another feature.',
  'current_AB5_latest_topics':{'count':19,'on':5,'off':14},
  'AB5_source_specific_judgment_records':20,'AB5_distinct_feature_comparisons':20,'AB5_source_record_outcomes':{'on':sum(z['accepted_recommendation']=='on' for z in ep),'off':sum(z['accepted_recommendation']=='off' for z in ep)},
  'current_expected_HEAD_accepted_after_append':{'count':41,'on':13,'off':28,'pending':['scip-count-frontier'],'scope':'After actual accepted a61 source result; this is not final remote body/readiness verification or campaign completion.'},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':1,'on':0,'off':1},
  'not_campaign_complete':'Current expected HEAD advice still lacks frontier. Late-aliases reassessment/control2/final substantive/report work and fresh coordinator HEAD/body/readiness checks remain separate; no tentative alias event is included.'},
 'field_mapping':{
  'recommendation':'accepted OFF; numerical default OFF; judgment_override false',
  'full':'canonical.full: all 1,609 observations remain primary',
  'affected':'canonical.original_cohort.metrics: original 848 b469 exposure, not runtime admission/activity or a new guard cohort',
  'self_comparison_full':'canonical.source_bound_noise.full: only own407792 current self',
  'self_comparison_affected':'canonical.source_bound_noise.original_cohort: original exposure source-bound noise',
  'control':'canonical.completed_control1: descriptive original848/full/loss context; duplicate848-row list need not be embedded in the master, retained canonical snapshots/tables preserve it',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full800 pairs; declared_cohort has442 pairs/405 refs, all three full/exposure means worsen',
  'affected_aggregate_meaningful':'true: valid unchanged exposure/overhead statistics, never admission or activity',
  'process':'canonical.current_new_process_risk: current 53e0/2607/7908/5881/49cb stages; old e304/other runs no waiver',
  'publication':'canonical.mathematics_and_expected_speedup: exact affine interval cuts retain original nonlinear/equality/other ranged side; no optimizer fixing or attaining-point authority',
  'revision':'qualified implemented eight-counter refusal is measured as part of a61; no guard-use telemetry, isolated elapsed saving, cure or causal head-to-head claim'},
 'measured_and_current_source':{
  'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'master_run':RUN,
  'source_map_update':{'candidate':'LEAVE as existing a61','corrected_published_candidate':'LEAVE as existing a61','historical_qualified_candidate_a767':'LEAVE byte/value unchanged','current_performance_candidate':r['candidate'],'current_performance_run':RUN,'current_performance_judgment_sha256':inputs[str(cp)]},
  'preserve_historical_qualified_candidate_a767':agg_map.get('historical_qualified_candidate_a767'),
  'clear_only_accepted_revision_pending':'Remove40848954543 from current pending revision list after owner integration. Do not mark frontier or late reassessment complete.'},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'prior_history_packet':a['packet']['prior_e304_history'],'scope':'Preserve all 57 master objects/all 65 ledger rows. E304 OFF with 300 adverse/3 costs and its qualified proof/correction history is a distinct source/execution observation, not a61 performance or causal marginal comparator.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'used_run_order':'Preserve accepted chronological self 40779254550, control 40817702688, a61 feature 40848954543. Historical 40822514230 is support only, not current USED baseline/noise/performance.',
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Descriptive only; cached BASE counts once. No fresh base/control2 result or historical-source noise credit.'},
 'publication_status':'Actual source head already a61. Coordinator still supplies final measured-advice PR-body/registry receipts and later a fresh final HEAD/body/readiness snapshot. Neither prior inventory-v2 nor this draft is final campaign PASS.',
 'proposed_portable_file_copies':proposed_copies,
 'alias_roles':'Aliases retain original_path/sha256 for owner resolution; no file is copied or claimed present in W.',
 'owner_boundary':'Owner handles final portable paths, source/method/current-performance header, publication receipts, inclusion/provenance, views and indexes. Leave topic-map unchanged, append one object/one CSV data row, and preserve historical_a767 rather than replacing it with a61.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append one object from `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Preserve all 57 parent records and 65 ledger rows. Proposed E aliases are owner-copy destinations, not claims that files were copied into the report.\n\nParent is c06123d22935bda1bd734a978a30c8c1cabae839. Current a61/run 40848954543 is a distinct accepted OFF comparison, not a new topic and not a causal e304-to-a61 guard experiment. Accepted USED order is self 40779254550, control 40817702688, then a61 feature 40848954543; e304/run 40822514230 is historical support only.\n\nRetain original 848 b469 EXPOSURE and all 848 rows/761 complement/full 1609. Meaningful exposure statistics are not runtime admission, guard use or a new selected cohort. Both actual borderline proof losses are inside; four costs, 323 adverse directions/306 cases (190 inside/116 outside), worse full/exposure means, polygon outside positive and own 25k process stages remain.\n\nCurrent method adds affine cuts while keeping nonlinear/equality/ranged source rows. The safe eight-counter guard is implemented, reviewed and measured as part of a61, but the run supplies no measured speed benefit or isolated marginal guard cost. Preserve e304 OFF/300 adverse/3 costs, its accepted v2 root ab3f/accepted 9dbe and code/proof corrections as immutable distinct history.\n\nSource-map owning candidate ALREADY a61. Leave that and corrected publication head in place; update current_performance_candidate/run/judgment from e304 to a61. Do not overwrite historical_qualified_candidate_a767 with a61 or e304. The new native comparison adds an AB5 record/comparison, not another distinct topic.\n\nAfter append: 58 master/66 ledger, 42 main latest 13 ON/29 OFF. Current AB5 latest topics stay 19 = 5 ON/14 OFF, while AB5 source-specific records/comparisons become 20. Expected current qualified HEAD advice becomes 41 = 13 ON/28 OFF, frontier pending. Frontier/latealiases/C2/final docs and fresh final coordinator body/readiness snapshot remain; no tentative aliases event or campaign completion is implied.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
