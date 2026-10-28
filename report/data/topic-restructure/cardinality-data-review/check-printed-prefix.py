#!/usr/bin/env python3
"""Saved cardinality data/profile/printed/history check; no raw or formulas."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-cardinality');A=Path('report/data/discopt-cardinality-core/local/decision-evidence');PARENT='d49a52c3ae9f1229ebf2e71fb378652613ded132';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==32 and len(m)==33 and m[:-1]==prior
oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv');assert ledger.startswith(oldledger);rows=list(csv.DictReader(io.StringIO(ledger.decode())));priorrows=list(csv.DictReader(io.StringIO(oldledger.decode())));assert len(priorrows)==38 and len(rows)==39 and rows[:-1]==priorrows
performance=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']];assert len(performance)==34 and len(scope)==1 and scope[0]['name']=='functional-repair' and len([r for r in rows if r['kind']=='baseline'])==4
latest={(r['solver'],r['name']):r for r in performance};assert len(latest)==33
mapping=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json');docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};active=[x for x in m if docs[x['feature']]=='main'];assert len(active)==32 and collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':16} and collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':17}
for x in m:
 sol=x.get('solver',x['feature'].split('-',1)[0]);r=latest[sol,x['feature'].removeprefix(sol+'-')];assert r['commit']==x['candidate'] and r['outcome']==x['accepted_recommendation'] and r['runs'].split()==x.get('runs',[x['run']]) and x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
x=m[-1];assert x['feature']=='discopt-cardinality-core';root=js(x['root_receipt']);assert H[x['root_receipt']]==x['root_receipt_sha256']=='a61978b1b8af2b8933a6518ecf276385e7107939f2f61c1932fb1960fd008c91'
assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='on' and x['judgment_override'] is root['explicit_default_override'] is True
assert x['run']==str(root['run'])=='40749185458' and x['candidate']==root['candidate']=='3971fe7e6cdda65d3edc451833fb1c47df9b0fba'
assert x['runs']==[str(v) for v in root['used_runs']]==['40644002760','40749185458'] and x['feature_runs']==['40749185458'] and x['temporal_control_runs']==['40644002760'] and x['diagnostic_runs']==[] and x['administrative_recovery_runs']==['40655812264'] and x['used_run_roles']==root['used_run_roles']
assert set(x['used_run_roles'])=={'40749185458','40644002760','40655812264','40616068911','40441271447'}
index=js(A/'evidence-index.json')
for path,h in index['sha256'].items():assert hashlib.sha256(rd(A/path)).hexdigest()==h,path
expected={'authority/root-predecision.json':'7ef02e9660895df1c01ee938c65e52c5ef05c42b7ff55b52ef9803b4495c9d0f','authority/root-quality.json':'44f97d4b6de87f43c2a44f2698e65ee50a296a7c49dbe01cf972ab829e51804b','authority/root-data-audit.json':'c878c08e96e164b5d60fd0e9d3e99b5113e16d62476889a39ebd872fbcca4eac','authority/author-facts.md':'00bc03d97f0ca4aa5d972187fa412fc34d384be0b485bed77d8c56c8e502425e','authority/scope-qualification-v1.md':'9fb31b08d1144d656bd148e2f12b6e7273215b5c92fd3aaf9ce3bce00ce71101'}
for path,h in expected.items():assert hashlib.sha256(rd(A/path)).hexdigest()==h
assert rd(root['prejudgment_frozen_source']['path'])==rd(A/'authority/root-predecision.json') and root['prejudgment_frozen_source']['sha256']==expected['authority/root-predecision.json']
an=js('report/features/generated/discopt-cardinality-core/analysis.json');run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
for mk,ak in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[mk]==an[ak]
for k in ['finished','sgm','sgm_ratio','both_finished','both_finished_sgm','both_finished_sgm_ratio','gained','lost','borderline_flips','large_slowdowns']:assert an['full'][k]==root['full'][k],k
for k in ['instances','finished','sgm','sgm_ratio','both_finished','both_finished_sgm','both_finished_sgm_ratio']:assert an['affected'][k]==root['prospective_cohort']['metrics'][k],k
assert an['affected']['instances']==1 and an['affected']['both_finished']==0 and x['affected_aggregate_meaningful'] is False
assert Path(an['affected_declaration']).read_text().split()==['cardqp_iqp'] and hashlib.sha256(Path(an['affected_declaration']).read_bytes()).hexdigest()==root['prospective_cohort']['selector']['sha256_of_original_text']
assert run['arms']==an['arms'] and run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={} and run['arms']['cand']['opts']==x['candidate_options']=={'DISCOPT_CARDINALITY_CORE':'1'} and run['arms']['cand']['sha']==x['candidate']
assert run['solver']==noise['solver']=='discopt' and run['set']=='full' and run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000 and run['host']==noise['host'] and run['shift']==noise['shift']==1
assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and run['base_reused_from']['run'].endswith('40616068911-discopt-full') and x['base_reused_from']==an['base_reused_from']==run['base_reused_from']
keys=['workers','cpus','results_recipe','bench_commit'];profile={k:run.get(k) for k in keys};refprofile={k:noise.get(k) for k in keys};note=an['historical_noise_reference'];assert x['execution_profile']==profile and x['historical_noise_reference']==note and note['measured_profile']==profile and note['reference_profile']==refprofile and note['differences']=={k:{'measured':profile[k],'reference':refprofile[k]} for k in keys if profile[k]!=refprofile[k]}
assert refprofile['workers']==48 and refprofile['cpus']==list(range(48)) and 'not a current-profile noise estimate or current base identity' in note['interpretation']
quality=js(A/'authority/root-quality.json');assert x['paired_limit_quality']==root['paired_limit_quality']==quality['summary'] and x['adverse_retention']==root['adverse_retention'] and root['adverse_retention']['directional_union']==44
pq=js(str(E/'quality-table-review.json'));assert pq['status'].upper()=='PASS' and pq['blocking_findings']==[] and pq['printed_entries']==pq['distinct_instances']==44 and pq['verified_cells']==352 and pq['all_eight_cells_match'] is True
for path,h in pq['inputs_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h
elapsed=js(str(E/'elapsed-and-cohort-review.json'));assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for path,h in elapsed['input_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h
# All quantitative inputs render once; appendix keeps links rather than duplicates.
for stem in ['summary','affected','quality']:
 token='\\input{features/generated/discopt-cardinality-core/'+stem+'}'
 found=[str(p.relative_to(W)) for directory in ['report/chapters','report/results','report/topics','report/provenance','report/features'] for p in (W/directory).rglob('*.tex') if token in p.read_text()]
 assert found==['report/results/discopt-cardinality-core.tex'],(stem,found)
leaf=js(A/'leaf-performance-wording-delta.json');assert leaf['parent_commit']==PARENT and leaf['substantive_method_unchanged_after_reversing_exact_replacement'] is True
leaftext=rd(leaf['path']).decode();oldleaf=old(leaf['path']);assert H[leaf['path']]==leaf['new_sha256'] and hashlib.sha256(oldleaf).hexdigest()==leaf['old_sha256'] and leaftext.replace(leaf['new_text'],leaf['old_text'],1).encode()==oldleaf
sm=js('report/data/campaign-execution/current-source-chapters.json');osm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
bodies=sorted({v[k] for v in sm['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for path in bodies:
 if path!=leaf['path']:assert rd(path)==old(path),path
for path in ['report/heuristics.tex','report/heuristics.pdf']:assert rd(path)==old(path),path
oldfiles=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines();oldroots=sorted({v['root_receipt'] for v in prior if 'root_receipt' in v}|{p for p in oldfiles if p.endswith('decision-root-independent.json')})
for path in oldroots:assert rd(path)==old(path),path
# Current data status only; replacement-source/API/native operations are separate reviews.
wf=js('report/data/campaign-execution/workflow-status.json');cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==32 and d['accepted_on']==d['accepted_off']==16 and d['root_accepted_current_features_known']==33 and d['chronological_performance_decision_events']==34 and d['chronological_feature_decision_events']==35
 assert d['current_discopt_recommendations']==17 and d['current_discopt_on']==8 and d['current_discopt_off']==9 and d['historical_scip_recommendations_pending_validation']==15
assert cv['total_ledger_rows']==39 and cv['baseline_ledger_events']==4 and cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
for new,previous in zip(sm['features'],osm['features']):
 for k in ['solver','feature','candidate','pr','implementation','theory','theory_sha256','document']:assert new[k]==previous[k]
 assert hashlib.sha256(rd(new['implementation'])).hexdigest()==new['implementation_sha256']
features=rd('report/chapters/features.tex').decode();assert '32 recorded performance recommendations: 16 on and sixteen off' in features and 'Of these 32 recorded recommendations, 17 concern Discopt' in features
for path in ['report/results/discopt-cardinality-core.tex','report/topics/discussion/cardinality-core.tex','report/provenance/discopt-cardinality-core.tex']:rd(path)
selected={k:cv[k] for k in ['accepted_current_features','accepted_on','accepted_off','root_accepted_current_features_known','chronological_performance_decision_events','chronological_feature_decision_events','total_ledger_rows','baseline_ledger_events','current_discopt_recommendations','current_discopt_on','current_discopt_off','measured_matrix_sha256','decision_ledger_sha256']}
out={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'comparison_commit':PARENT,'scope':'Focused saved root/tool/profile, printed adverse/cost/cohort/context values, exact append-only history and scoped performance wording. No raw3218 reclassification, formula replay, source/kernel/math/test/solve or API/replacement-baseline/operational/PDF review.','prior_master_records_exact':32,'prior_ledger_rows_and_byte_prefix_exact':38,'current_master_records':33,'current_active_main_records':32,'current_main_on':16,'current_main_off':16,'archived_records':1,'ledger_rows':39,'performance_events':34,'scope_events':1,'baseline_events':4,'final_root_sha256':H[x['root_receipt']],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,'chronological_used_measurements':['40644002760','40749185458'],'admin_cache_historical_self_are_role_only':['40655812264','40616068911','40441271447'],'actual_profile':profile,'historical_reference_profile':refprofile,'base_origin':40616068911,'one_member_cohort_retained':'cardqp_iqp','cohort_aggregate_meaningful':False,'cohort_time_score_one_not_raw_work_identity':True,'source_scope_note_sha256':expected['authority/scope-qualification-v1.md'],'quality_printed_entries':44,'quality_printed_cells':352,'display_rule':'Combined8-column table:scalar10 significant digits,saved gaps6;Reference explicitly feasible primal. Full dual references remain retained and are not claimed printed.','quality_tables_once':True,'elapsed_and_context_review_sha256':H[str(E/'elapsed-and-cohort-review.json')],'quality_review_sha256':H[str(E/'quality-table-review.json')],'method_conservation':{'literal_unchanged':64,'performance_only_leaf_changes':1,'whole_old_leaf_reconstructed_exactly':True,'substantive_methods_retained':65,'archive_unchanged':True},'old_copied_root_files_unchanged':len(oldroots),'selected_current_data_metadata':selected,'current_source_API_native_repair_and_PDF_fields_excluded':True,'input_sha256':H,'findings':[]}
(E/'printed-prefix-review.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS:Dcard saved/printed/root/profile;old32/38prefix;33master/32main16ON16OFF/39rows;44rows352cells;64exact+scopedleafcarry.')
