#!/usr/bin/env python3
"""Saved aggregate/control record, display and history review; no raw/formula replay."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-aggregate-control')
PARENT='0a36b81daddacc8f020bd67c12927c1ef5e0991c';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==31 and len(m)==32 and m[:-1]==prior
ol=old('report/decisions.csv');now=rd('report/decisions.csv');assert now.startswith(ol);rows=list(csv.DictReader(io.StringIO(now.decode())));oldrows=list(csv.DictReader(io.StringIO(ol.decode())));assert len(oldrows)==37 and len(rows)==38 and rows[:-1]==oldrows
perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']];assert len(perf)==33 and len(scope)==1 and scope[0]['name']=='functional-repair' and scope[0]['outcome']=='not-merged'
assert len([r for r in rows if r['kind']=='baseline'])==4
latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==32
mapping=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json')
doc={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};active=[x for x in m if doc[x['feature']]=='main'];archive=[x for x in m if doc[x['feature']]=='heuristics'];assert len(active)==31 and len(archive)==1
assert collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':15} and collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':16}
for x in m:
 sol=x.get('solver',x['feature'].split('-',1)[0]);r=latest[sol,x['feature'].removeprefix(sol+'-')];assert r['commit']==x['candidate'] and r['baseline']==x['baseline'] and r['outcome']==x['accepted_recommendation'] and r['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
x=m[-1];assert x['feature']=='discopt-integer-aggregate-row';root=js(x['root_receipt']);assert H[x['root_receipt']]==x['root_receipt_sha256']=='e900db39a047e351915261916a8d42c2306c36516af30b82d36d728e9b003a46'
assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='on' and x['judgment_override'] is root['explicit_default_override'] is True
assert x['candidate']==root['candidate']=='32625d85c40617f7976871ee53bfb7a08f90db8b' and x['run']==str(root['run'])=='40623523333'
assert x['runs']==[str(v) for v in root['used_runs']]==['40623523333','40644002760'] and x['feature_runs']==['40623523333'] and x['diagnostic_runs']==[] and x['temporal_control_runs']==['40644002760'] and x['administrative_recovery_runs']==['40655812264']
assert x['used_run_roles']==root['used_run_roles'] and set(x['used_run_roles'])=={'40623523333','40644002760','40655812264','40616068911'}
assert 'zero new measurements' in x['used_run_roles']['40655812264'] and 'cachedBASE origin' in x['used_run_roles']['40616068911']
assert x['control_context']['measurement_run']=='40644002760' and x['control_context']['administrative_recovery_run']=='40655812264' and x['control_context']['base_origin_run']=='40616068911'
pre=js(str(E/'authority-records/feature-root-predecision.json'));assert H[str(E/'authority-records/feature-root-predecision.json')]==root['prejudgment_frozen_source']['sha256']=='df75cfda2310226bd406fefe83c3ebed610d84681507a531653e30a02df8b4c6'
for k in ['full','affected','noise_full','noise_affected','wrong_error_rows','individual_affected_rows']:assert root[k]==pre[k],k
assert rd(root['prejudgment_frozen_source']['path'])==rd(str(E/'authority-records/feature-root-predecision.json'))
assert rd('report/data/discopt-integer-aggregate-row/local/decision-evidence/authority/feature-root-predecision.json')==rd(str(E/'authority-records/feature-root-predecision.json'))
assert hashlib.sha256(rd(x['raw_review'])).hexdigest()=='7467a70987eee30af7a7da7cddb84b0d27824be8443878a3899de608202bd13c'
# Saved tool outputs and root values are reconciled without replaying their formulas.
f='discopt-integer-aggregate-row';c='discopt-baseline-control-1';an=js('report/features/generated/'+f+'/analysis.json');ca=js('report/features/generated/'+c+'/analysis.json')
for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==an[v]
for key in ['full','affected']:
 assert an[key]['sgm_ratio']==root[key]['full_ratio']['ratio'] and an[key]['both_finished_sgm_ratio']==root[key]['common_ratio']['ratio']
assert x['affected']['instances']==848 and x['affected_aggregate_meaningful'] is False and 'exposure screen' in x['declared_cohort_role']
assert ca['full']['finished']==root['baseline_control_context']['full_finished'] and ca['full']['sgm_ratio']==root['baseline_control_context']['full_ratio'] and ca['full']['both_finished_sgm_ratio']==root['baseline_control_context']['common_ratio']
assert ca['affected']['finished']==root['baseline_control_context']['affected848_finished'] and ca['affected']['sgm_ratio']==root['baseline_control_context']['affected848_ratio']
profiles=[]
for name,a,directory,expected_opts in [(f,an,x['artifacts'],{'DISCOPT_INTEGER_AGGREGATE_ROW':'1'}),(c,ca,x['control_context']['artifacts'],{})]:
 run=js(directory+'/run.json');noise=js(a['self_comparison_directory']+'/run.json');assert a['arms']==run['arms'] and a['base_reused_from']==run['base_reused_from']
 assert run['solver']=='discopt' and run['set']=='full' and run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000 and run['host']==noise['host'] and run['shift']==noise['shift']==1
 assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
 assert run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={}
 assert run['arms']['cand']['opts']==expected_opts and run['base_reused_from']['run'].endswith('40616068911-discopt-full')
 keys=['workers','cpus','results_recipe','bench_commit'];p={k:run.get(k) for k in keys};r={k:noise.get(k) for k in keys};note=a['historical_noise_reference'];assert note['measured_profile']==p and note['reference_profile']==r and note['differences']=={k:{'measured':p[k],'reference':r[k]} for k in keys if p[k]!=r[k]}
 assert 'not a current-profile noise estimate or current base identity' in note['interpretation'] and r['workers']==48 and r['cpus']==list(range(48))
 if name==f:assert x['execution_profile']==p and x['noise_reference_profile']==r and x['historical_noise_reference']==note
 profiles.append({'role':name,'profile':p,'historical_reference_profile':r,'base_reused_from':run['base_reused_from']})
# All 848 feature rows are the saved reviewed-tool output. Control 848 output is never rendered.
assert rd('report/features/generated/'+f+'/affected.tex')==rd(str(E/'generated-discopt/affected.tex'))
assert rd('report/features/generated/'+f+'/analysis.json')==rd(str(E/'generated-discopt/analysis.json'))
assert rd('report/features/generated/'+c+'/analysis.json')==rd(str(E/'generated-control/analysis.json'))
for folder in ['report/chapters','report/results','report/provenance','report/topics']:
 for p in (W/folder).rglob('*.tex'):assert 'features/generated/'+c+'/affected' not in p.read_text(),str(p)
q=js(str(E/'quality-transcription.json'));stats=x['paired_limit_quality']
for k,v in q['feature_quality_summary'].items():assert stats[k]==v
trusted=js(str(E/'feature-adverse-records.json'));assert stats['adverse_incumbent_rows']==[r for r in trusted if r['incumbent_change']=='worse'] and stats['adverse_bound_rows']==[r for r in trusted if r['bound_change']=='worse'] and stats['all_adverse_union_count']==50
peer=js(str(E/'quality-table-review.json'));assert peer['status'].upper()=='PASS' and peer['blocking_findings']==[] and peer['total_printed_entries']==89 and peer['total_verified_cells']==534 and peer['all_89_entries_and_534_cells_match'] is True
for role in peer['roles'].values():
 for path,h in role['inputs_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h
# Read-only conservation: the stable 65 mathematical implementation/theory bodies and archive.
sm=js('report/data/campaign-execution/current-source-chapters.json');bodies=sorted({v[k] for v in sm['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for p in bodies+['report/heuristics.tex','report/heuristics.pdf']:assert rd(p)==old(p),p
paths=['report/results/'+f+'.tex','report/chapters/discopt-control1.tex','report/provenance/'+f+'.tex','report/topics/discussion/integer-aggregate-row.tex']
for p in paths:rd(p)
disc=rd('report/topics/discussion/integer-aggregate-row.tex').decode();old_disc=old('report/topics/discussion/integer-aggregate-row.tex').decode();assert disc.split('\n\n')[:2]==old_disc.split('\n\n')[:2]
assert 'feasibility tolerance' in disc and 'do not create an independent rational' in disc
control_text=rd('report/chapters/discopt-control1.tex').decode();assert 'no feature ON/OFF outcome or' in control_text and 'outcome-selected descriptive' in control_text and '\\input{features/generated/'+c+'/affected}' not in control_text
result=rd('report/results/'+f+'.tex').decode();assert 'overriding the numerical default' in result and 'not rejection of the exact row implication' in result and 'finite lower bound to finite zero' in result
elapsed=js(str(E/'elapsed-tables-review.json'));assert str(elapsed.get('status',elapsed.get('verdict',''))).upper().startswith('PASS')
# Current data counts and roles only. API/source-progress proof/publication is separately reviewed.
wf=js('report/data/campaign-execution/workflow-status.json')
cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for z in [wf,cv]:
 assert z['accepted_current_features']==31 and z['accepted_on']==16 and z['accepted_off']==15 and z['chronological_feature_decision_events']==34 and z['chronological_performance_decision_events']==33
 assert z['root_accepted_current_features_known']==32 and z['root_accepted_on_known']==16 and z['root_accepted_off_known']==16
 assert z['current_discopt_recommendations']==16 and z['current_discopt_on']==z['current_discopt_off']==8
 assert z['historical_scip_recommendations_pending_validation']==15 and z['historical_scip_on_pending_validation']==8 and z['historical_scip_off_pending_validation']==7
 assert z['unincorporated_root_recommendations']==[]
assert cv['total_ledger_rows']==38 and cv['baseline_ledger_events']==4 and cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
assert cv['supplementary_controls_executed_in_this_checkpoint']==cv['supplementary_controls_completed_in_this_checkpoint']==1 and cv['supplementary_controls_running_in_this_checkpoint']==0
oldwf=json.loads(old('report/data/campaign-execution/workflow-status.json'));cd=wf['supplementary_baseline_controls']['current_disposition'];assert wf['supplementary_baseline_controls']['historical_original_plan']==oldwf['supplementary_baseline_controls']['historical_original_plan']
assert cd['logical_slots']==4 and cd['remaining_logical_slots']==3 and cd['discopt_1']['measurement_run']==40644002760 and cd['discopt_1']['administrative_recovery_run']==40655812264 and cd['discopt_1']['new_measurement_from_recovery'] is False
assert 'Control has no ON/OFF judgment' in cd['discopt_1']['control_or_aggregate_final_judgment'] and 'e900' in cd['discopt_1']['control_or_aggregate_final_judgment']
oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==len(oldsm['features'])==43
for new,priorfeature in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','candidate','pr','implementation','implementation_sha256','theory','theory_sha256','document']:assert new[k]==priorfeature[k],(new['feature'],k)
 if new['feature']=='integer-aggregate-row':
  for k in ['results','discussion','provenance']:
   if k in new:assert hashlib.sha256(rd(new[k])).hexdigest()==new[k+'_sha256']
 if new['solver']=='scip':assert new['corrected_published_base']=='820448400fca8c211672399974035ce8f2b3eeac' and 'no corrected-source performance result' in new['corrected_source_local_qualification']
features=rd('report/chapters/features.tex').decode();readme=rd('report/README.md').decode();assert '31 recorded performance recommendations: 16 on and fifteen off' in features and 'Of these 31 recorded recommendations, 16 concern Discopt' in features and '32 measured recommendations' in features
assert '31 incorporated performance recommendations: 16 `on` and fifteen `off`' in readme
assert '\\hyperref[ch:topic-integer-aggregate-row]{Integer aggregate-row cuts} & Off & Pending' in features
oldfiles=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines();oldrootfiles=sorted({v['root_receipt'] for v in prior if 'root_receipt' in v}|{p for p in oldfiles if p.endswith('decision-root-independent.json')})
for path in oldrootfiles:assert rd(path)==old(path),path
selected_cv={k:cv[k] for k in ['accepted_current_features','accepted_on','accepted_off','chronological_feature_decision_events','chronological_performance_decision_events','total_ledger_rows','baseline_ledger_events','measured_matrix_sha256','decision_ledger_sha256','current_discopt_recommendations','current_discopt_on','current_discopt_off','historical_scip_recommendations_pending_validation','historical_scip_on_pending_validation','historical_scip_off_pending_validation','supplementary_controls_executed_in_this_checkpoint','supplementary_controls_running_in_this_checkpoint','supplementary_controls_completed_in_this_checkpoint']}
out={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'comparison_commit':PARENT,'scope':'Focused saved root/tool/profile, printed original-sense values, exact historical prefix and body conservation. No raw/reclassification or formula replay, source/kernel/math reproof, tests/solves or operational review. Current data counts/measurement roles are included; API/407420/source-publication graph, prospective control schedule and PDF/build remain outside this data receipt.','old_master_records_unchanged':31,'old_ledger_rows_and_byte_prefix_unchanged':37,'master_records':32,'active_main_records':31,'active_main_on':16,'active_main_off':15,'archived_performance_records':1,'ledger_rows':38,'feature_performance_events':33,'scope_events':1,'baseline_events':4,'new_feature':f,'root_sha256':H[x['root_receipt']],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,'chronological_used_measurements':['40623523333','40644002760'],'administrative_recovery_role_only':'40655812264','cached_base_origin_role_only':'40616068911','immutable_predecision_metrics_sha256':root['prejudgment_frozen_source']['sha256'],'feature_exposure_rows_saved_tool_byte_exact':848,'control_exposure_table_not_rendered':True,'profiles':profiles,'printed_adverse_entries':89,'printed_original_sense_value_reference_cells':534,'distinct_adverse_instances':[50,38],'quality_table_peer_sha256':H[str(E/'quality-table-review.json')],'all65_method_bodies_archive_unchanged':True,'shared_discussion_first2_paragraphs_unchanged':True,'tolerance_cut_contract_explicit':True,'elapsed_table_review_sha256':H[str(E/'elapsed-tables-review.json')],'sum_of_per_run_distinct_adverse_instances_not_global_union':88,'old_copied_root_files_unchanged':len(oldrootfiles),'selected_checkpoint_data_fields':selected_cv,'selected_checkpoint_data_fields_sha256':hashlib.sha256(json.dumps(selected_cv,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'metadata_source_candidate_PR_and65body_bindings_remain_historical':True,'new_corrected_publication_API_progress_review_owned_by_separate_peer':True,'input_sha256':H,'findings':[]}
(E/'printed-prefix-review.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: saved aggregate/control data, original31/37 prefix, new32master/31main16ON15OFF/38rows;89printed entries;65bodies unchanged.')
