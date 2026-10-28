#!/usr/bin/env python3
"""Saved Discopt concave data/history check. No raw or metric formulas."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-concave')
A=Path('report/data/discopt-concave-cardinality/local/decision-evidence')
PARENT='9ba5fd58564225e11c2bcaa88d9e05cecf18d79b'
H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
m=js('report/data/campaign-decisions/measured-decisions.json')
assert len(prior)==33 and len(m)==34 and m[:-1]==prior
oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv')
assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())))
priorrows=list(csv.DictReader(io.StringIO(oldledger.decode())))
assert len(priorrows)==39 and len(rows)==40 and rows[:-1]==priorrows
performance=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']]
scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']]
assert len(performance)==35 and len(scope)==1 and scope[0]['name']=='functional-repair'
assert len([r for r in rows if r['kind']=='baseline'])==4
latest={(r['solver'],r['name']):r for r in performance};assert len(latest)==34
mapping=js('report/data/campaign-execution/topic-map.json')
assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json')
docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']}
active=[x for x in m if docs[x['feature']]=='main']
assert len(active)==33 and collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':17}
assert collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':18}
for x in m:
 sol=x.get('solver',x['feature'].split('-',1)[0]);r=latest[sol,x['feature'].removeprefix(sol+'-')]
 assert r['commit']==x['candidate'] and r['outcome']==x['accepted_recommendation']
 assert r['runs'].split()==x.get('runs',[x['run']]) and x['merged'] is False
 assert x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
x=m[-1];assert x['feature']=='discopt-concave-cardinality'
root=js(x['root_receipt'])
assert H[x['root_receipt']]==x['root_receipt_sha256']=='d9bbf83699ba526e866a9be27773772c5434b8ec7212ae11e9ab3a5077a30e5b'
assert x['accepted_recommendation']==root['accepted_recommendation']=='off'
assert x['numerical_default']==root['numerical_default']=='on'
assert x['judgment_override'] is root['explicit_default_override'] is True
assert x['run']==str(root['run'])=='40750817118'
assert x['candidate']==root['candidate']=='efc711c59354eaa56cc56eb9a3890396a82bd999'
assert x['runs']==[str(v) for v in root['used_runs']]==['40644002760','40750817118']
assert x['feature_runs']==['40750817118'] and x['temporal_control_runs']==['40644002760']
assert x['diagnostic_runs']==[] and x['administrative_recovery_runs']==['40655812264']
assert x['used_run_roles']==root['used_run_roles']
assert set(x['used_run_roles'])=={'40750817118','40644002760','40655812264','40616068911','40441271447'}
index=js(A/'evidence-index.json')
for path,h in index['sha256'].items():assert hashlib.sha256(rd(A/path)).hexdigest()==h,path
expected={'authority/root-predecision.json':'b390c80912e01ad4a432ba74bdea6bdaaa9edd7e4e59f1c9870650279e18826a','authority/root-quality.json':'352d2005403ed1a32eb9c5432de37ba3b4a23d628422d8a91b90050a228da0b0','authority/root-data-audit.json':'08cfe54c002fe12259c20062fdfb2fa5e9915265fdf1fdc3c44bbaf01e9ef21d','authority/author-facts.md':'fc993caa6fd4d6db60948a0e918d4424ca78585cd7efa8febfdb0f240fef6570','authority/source-opportunity.json':'553a32e06e87bca7037f26e9601b6d8d9787d212c94655727b99f0af09f36535','authority/source-opportunity-sol-review.json':'5ca934c307f727afd737d768ce910ea0c5a034960965b3c189fae381605e997c','authority/source-opportunity-independent-review.json':'58dcc88b635f94b5d6485ee6566eebf4e50be6f83f24bf013e0c464c951adebd'}
for path,h in expected.items():assert hashlib.sha256(rd(A/path)).hexdigest()==h
assert rd(root['prejudgment_frozen_source']['path'])==rd(A/'authority/root-predecision.json')
assert root['prejudgment_frozen_source']['sha256']==expected['authority/root-predecision.json']
# The e7 formatting draft is retained but is not an extra decision/event.
assert H[str(A/'authority/decision-root-independent-prepublication-e7d02c0a.json')]==root['prepublication_formatting']['sha256']
an=js('report/features/generated/discopt-concave-cardinality/analysis.json')
run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
for mk,ak in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[mk]==an[ak],mk
assert an['full']==root['full']==an['affected']==root['prospective_cohort']['metrics']
assert an['self_comparison']==an['self_comparison_affected']
assert x['affected_aggregate_meaningful'] is False
assert an['affected']['instances']==root['prospective_cohort']['selector']['count']==1609
names=Path(an['affected_declaration']).read_text().split()
assert names==root['prospective_cohort']['selector']['names']
assert hashlib.sha256(Path(an['affected_declaration']).read_bytes()).hexdigest()==root['prospective_cohort']['selector']['source_list_sha256']=='db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a'
assert 'maxcsp-geo50-20-d4-75-36' in names
csvrows=list(csv.DictReader(io.StringIO(rd(x['artifacts']+'/instances.csv').decode())))
assert len(csvrows)==1609 and {v['instance'] for v in csvrows}==set(names)
# This checks saved CSV transcription only, not the raw records or classifications.
assert csvrows==[v['csv'] for v in root['prospective_cohort']['all_rows']]
assert run['arms']==an['arms']
assert run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={}
assert run['arms']['cand']['opts']==x['candidate_options']=={'DISCOPT_CONCAVE_CARDINALITY':'1'}
assert run['arms']['cand']['sha']==x['candidate']
assert run['solver']==noise['solver']=='discopt' and run['set']=='full'
assert run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000
assert run['host']==noise['host'] and run['shift']==noise['shift']==1
assert run['workers']==24 and run['cpus'] is None
assert run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
assert run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert x['base_reused_from']==an['base_reused_from']==run['base_reused_from']
keys=['workers','cpus','results_recipe','bench_commit'];profile={k:run.get(k) for k in keys};refprofile={k:noise.get(k) for k in keys};note=an['historical_noise_reference']
assert x['execution_profile']==profile and x['historical_noise_reference']==note
assert note['measured_profile']==profile and note['reference_profile']==refprofile
assert note['differences']=={k:{'measured':profile[k],'reference':refprofile[k]} for k in keys if profile[k]!=refprofile[k]}
assert refprofile['workers']==48 and refprofile['cpus']==list(range(48))
assert 'not a current-profile noise estimate or current base identity' in note['interpretation']
quality=js(A/'authority/root-quality.json')
assert x['paired_limit_quality']==root['paired_limit_quality']==quality['summary']
assert x['adverse_retention']==root['adverse_retention']
assert len(quality['all_worse_incumbents'])==4 and len(quality['all_weaker_bounds'])==33 and len(quality['all_adverse_rows'])==36
# Summary/quality occur only in the result; full1609 affected table occurs only in provenance.
for stem,dest in [('summary','report/results/discopt-concave-cardinality.tex'),('quality','report/results/discopt-concave-cardinality.tex'),('affected','report/provenance/discopt-concave-cardinality.tex')]:
 token='\\input{features/generated/discopt-concave-cardinality/'+stem+'}'
 found=[str(p.relative_to(W)) for directory in ['report/chapters','report/results','report/topics','report/provenance','report/features'] for p in (W/directory).rglob('*.tex') if token in p.read_text()]
 assert found==[dest],(stem,found)
leaf=js(A/'leaf-performance-wording-delta.json');assert leaf['parent_commit']==PARENT and leaf['substantive_method_unchanged_after_reversing_exact_replacement'] is True
leaftext=rd(leaf['path']).decode();oldleaf=old(leaf['path'])
assert H[leaf['path']]==leaf['new_sha256'] and hashlib.sha256(oldleaf).hexdigest()==leaf['old_sha256']
assert leaftext.replace(leaf['new_text'],leaf['old_text'],1).encode()==oldleaf
sm=js('report/data/campaign-execution/current-source-chapters.json');osm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
bodies=sorted({v[k] for v in sm['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for path in bodies:
 if path!=leaf['path']:assert rd(path)==old(path),path
for path in ['report/heuristics.tex','report/heuristics.pdf']:assert rd(path)==old(path),path
oldfiles=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines()
oldroots=sorted({v['root_receipt'] for v in prior if 'root_receipt' in v}|{p for p in oldfiles if 'decision-root-independent' in p})
for path in oldroots:assert rd(path)==old(path),path
wf=js('report/data/campaign-execution/workflow-status.json')
cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==33 and d['accepted_on']==16 and d['accepted_off']==17
 assert d['root_accepted_current_features_known']==34 and d['root_accepted_on_known']==16 and d['root_accepted_off_known']==18
 assert d['chronological_performance_decision_events']==35 and d['chronological_feature_decision_events']==36
 assert d['current_discopt_recommendations']==18 and d['current_discopt_on']==8 and d['current_discopt_off']==10
 assert d['historical_scip_recommendations_pending_validation']==15
 assert d['historical_scip_on_pending_validation']==8 and d['historical_scip_off_pending_validation']==7
 assert d['approved_corrected_scip_source'] is None and d['corrected_source_promotion_rejected'] is True
 assert d['corrected_baseline_tag_moved'] is False and d['corrected_baseline_frozen'] is False
 assert d['baseline_validation_new_wrong']==26 and d['baseline_validation_new_errors']==2
 assert d['remaining_benchmark_job_plan']=={'total':29,'first_decisions':9,'historical_scip_repeats':15,'replacement_comparison':1,'new_source_self':1,'remaining_controls':3,'includes_running_discopt_constrained_counts':True}
assert cv['total_ledger_rows']==40 and cv['baseline_ledger_events']==4
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json']
assert cv['decision_ledger_sha256']==H['report/decisions.csv']
for new,previous in zip(sm['features'],osm['features']):
 for k in ['solver','feature','candidate','pr','implementation','theory','theory_sha256','document']:assert new[k]==previous[k]
 assert hashlib.sha256(rd(new['implementation'])).hexdigest()==new['implementation_sha256']
for k in ['approved_corrected_scip_source','locally_approved_rejected_scip_candidate','corrected_source_promotion_rejected','corrected_baseline_tag_moved','corrected_baseline_frozen','baseline_comparison_run','baseline_comparison_state','baseline_validation_new_wrong','baseline_validation_new_errors','correctness_hold_sha256']:assert sm[k]==osm[k]
features=rd('report/chapters/features.tex').decode()
assert '33 recorded performance recommendations: 16 on and seventeen off' in features
assert 'Of these 33 recorded recommendations, 18 concern Discopt' in features
for path in ['report/results/discopt-concave-cardinality.tex','report/topics/discussion/concave-cardinality.tex','report/provenance/discopt-concave-cardinality.tex']:rd(path)
selected={k:cv[k] for k in ['accepted_current_features','accepted_on','accepted_off','root_accepted_current_features_known','chronological_performance_decision_events','chronological_feature_decision_events','total_ledger_rows','baseline_ledger_events','current_discopt_recommendations','current_discopt_on','current_discopt_off','measured_matrix_sha256','decision_ledger_sha256','remaining_benchmark_job_plan']}
state={'status':'CORE CHECKS PASS; printed child receipts must still be attached','comparison_commit':PARENT,'prior_master_records_exact':33,'prior_ledger_rows_and_byte_prefix_exact':39,'current_master_records':34,'current_active_main_records':33,'current_main_on':16,'current_main_off':17,'archived_records':1,'ledger_rows':40,'performance_events':35,'scope_events':1,'baseline_events':4,'final_root_sha256':H[x['root_receipt']],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,'chronological_used_measurements':['40644002760','40750817118'],'admin_cache_historical_self_are_role_only':['40655812264','40616068911','40441271447'],'actual_profile':profile,'historical_reference_profile':refprofile,'base_origin':40616068911,'full_and_coverage_views_identical_saved_observations':True,'coverage_count':1609,'maxcsp_inside_coverage':True,'coverage_activation_distinct':True,'affected_aggregate_meaningful':False,'quality_directional_entries':37,'quality_distinct_instances':36,'old_copied_root_files_unchanged':len(oldroots),'method_conservation':{'literal_unchanged':64,'performance_only_leaf_changes':1,'whole_old_leaf_reconstructed_exactly':True,'substantive_methods_retained':65,'archive_unchanged':True},'selected_current_data_metadata':selected,'input_sha256':H,'findings':[]}
(E/'core-checks.json').write_text(json.dumps(state,indent=2)+'\n')
print('PASS:core saved/root/profile/coverage/prefix/method-wording checks; child receipts pending attachment.')
pq=js(str(E/'quality-table-review.json'))
assert pq['status'].upper()=='PASS' and pq['blocking_findings']==[]
assert pq['printed_entries']==37 and pq['distinct_instances']==36 and pq['verified_cells']==296
assert pq['all_eight_cells_match'] is True and pq['overlap_instances']==['oil']
for path,h in pq['inputs_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h,path
elapsed=js(str(E/'elapsed-and-scope-review.json'))
assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for path,h in elapsed['input_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h,path
state.update({'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Independent saved root/tool/profile/cohort/source-binding, printed adverse/cost/context values, exact append-only history and performance-header-only wording review. No raw3218 reclassification, metric/gap-formula replay, source/kernel/mathematical reproof, tests or solves. Repaired-source mathematical review remains a separate receipt. PDF, visual and operational/harness/source-clearance claims are excluded.','quality_printed_entries':37,'quality_printed_cells':296,'quality_display_rule':'Combined8-column table; original-sense scalar/reference primal10 significant digits and saved gaps6. Both reference conventions retained; dual reference context is not claimed printed.','quality_missing_candidate_cells':4,'quality_printed_finite_zero_gap_retained':True,'quality_review_sha256':H[str(E/'quality-table-review.json')],'elapsed_and_scope_review_sha256':H[str(E/'elapsed-and-scope-review.json')],'raw_elapsed_costs_retained':5,'full_coverage_table_once_in_provenance':True,'summary_and_quality_once_in_result':True,'current_source_rejected820_status_preserved':True,'prepublication_e7_draft_not_extra_event':True,'layout_only_coefficient_sentence_change':'Final result sentence is reflowed from the external draft. The same three positive coefficient displays, necessary triangle identity and diagonal-only/count-slice limits are preserved; no new source or mathematical reproof is claimed.','metadata_pdf_build_fields_excluded':True,'input_sha256':H,'findings':[]})
(E/'printed-prefix-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('FINAL PASS:Dconc34master/33main16ON17OFF/40rows;37entries296cells;5costs;all1609coverage;64exact+1performanceheaderreversal.')
