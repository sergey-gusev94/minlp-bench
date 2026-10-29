#!/usr/bin/env python3
"""Finite-log delegated decision integration; saved data, no raw/formula/proof replay."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');E=C/'topic-restructure/next-data-discopt-finite-log';P=Path('report/data/discopt-finite-log-images/local/decision-evidence');Q=Path('report/data/topic-restructure/finite-log-data-review');B=C/'scip-baseline-transition/report-preparation/discopt-finite-log-40777038152';ANCHOR='40d91143ced18f38b2715b2a37c024d873f1f8e7';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==35 and len(m)==36 and m[:-1]==prior
ledger=rd('report/decisions.csv');oldledger=old('report/decisions.csv');assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())));before=list(csv.DictReader(io.StringIO(oldledger.decode())));assert len(before)==42 and len(rows)==43 and rows[:-1]==before
perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome']=='not-merged'];assert len(perf)==37 and len(scope)==1 and sum(r['kind']=='baseline' for r in rows)==5
latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==36
mapping=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json');docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};active=[r for r in m if docs[r['feature']]=='main'];assert len(active)==35 and collections.Counter(r['accepted_recommendation'] for r in active)=={'on':16,'off':19}
for v in m:
 sol=v.get('solver',v['feature'].split('-',1)[0]);r=latest[sol,v['feature'].removeprefix(sol+'-')];assert r['commit']==v['candidate'] and r['outcome']==v['accepted_recommendation'] and r['runs'].split()==v.get('runs',[v['run']]);assert v['merged'] is False and v['branch_switch_default']==('simplex' if v['feature']=='discopt-highs-node-lp-v2' else 'off')
x=m[-1];assert x['feature']=='discopt-finite-log-images';root=js(x['root_receipt']);assert H[x['root_receipt']]==x['root_receipt_sha256']=='4f6f45bec165ad861bb505338c6f72172ed41a965f5fa29356025639b93de2dc'
accepted=js(C/'campaign-adjudication/discopt-finite-log-40777038152/accepted-final-packet-v1.json');assert H[str(C/'campaign-adjudication/discopt-finite-log-40777038152/accepted-final-packet-v1.json')]=='12e630f850438ebeba24a99d078371c6c7f3a196e75d796010cd79477b8248d3'
for v in accepted['packet'].values():assert hashlib.sha256(rd(v['path'])).hexdigest()==v['sha256']
assert x['accepted_recommendation']==root['accepted_recommendation']==accepted['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='on' and x['judgment_override'] is root['explicit_default_override'] is True
assert x['candidate']==root['candidate']=='fb07c4b8fa65517722616e3d56b06ec6d22518a8' and x['run']==str(root['run'])=='40777038152'
assert x['judgment_author']==root['judgment_author']=='/root/campaign_adjudication' and root['delegated_by']=='/root'
assert x['runs']==[str(r) for r in root['used_runs']]==['40777038152','40644002760','40771856920'] and x['used_run_roles']==root['used_run_roles']
assert x['feature_runs']==['40777038152'] and x['temporal_control_runs']==['40644002760','40771856920'] and x['diagnostic_runs']==[] and x['administrative_recovery_runs']==['40655812264']
check=js(P/'checklist.json');assert H[str(P/'checklist.json')]=='6d972d54439fd3d324a4939dcb620b0aa1d2f429c58135019cd99f52527ae162' and rd(P/'checklist.json')==rd(B/'checklist.json')
assert check['peer_review']['status']=='PASS' and check['peer_review']['sha256']=='3805fa6c605181641eb33d25ad9ff60348ee9f28d7a6ed72ae3d486986f3d161'
for p,h in check['input_hash_manifest'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
for p,h in check['output_hash_manifest'].items():assert rd(P/Path(p).name)==rd(p) and hashlib.sha256(rd(P/Path(p).name)).hexdigest()==h
index=js(P/'evidence-index.json')
for p,h in index['sha256'].items():assert hashlib.sha256(rd(P/p)).hexdigest()==h,p
an=js('report/features/generated/discopt-finite-log-images/analysis.json');run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
for mk,ak in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[mk]==an[ak],mk
assert an['full']==root['full']==check['full'] and x['affected']==root['prospective_cohort']['metrics'] and x['affected']['instances']==0 and x['affected_aggregate_meaningful'] is False
assert (W/an['affected_declaration']).read_bytes()==rd('report/data/discopt-finite-log-images/declaration/affected.txt')==old('report/data/discopt-finite-log-images/declaration/affected.txt')==b''
for k in ['affected','self_comparison_affected']:assert an[k]['sgm_ratio'] is None and an[k]['both_finished_sgm_ratio'] is None and an[k]['sgm']=={'base':None,'cand':None}
assert run['arms']==an['arms'] and run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']==x['candidate'] and run['arms']['cand']['opts']==x['candidate_options']=={'DISCOPT_FINITE_LOG_IMAGES':'1'}
assert run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000 and run['host']==noise['host'] and run['shift']==noise['shift']==1
assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert x['base_reused_from']==run['base_reused_from'] and x['historical_noise_reference']==an['historical_noise_reference'] and x['historical_noise_reference']['reference_profile']['workers']==48
assert x['paired_limit_quality']==root['paired_limit_quality']==check['quality_summary'] and x['adverse_retention']==root['adverse_retention']
# Six preferred files contain five TeX outputs; each renders once, without an empty affected table.
active_tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for stem in ['results','summary','quality','control-context','actual-costs']:
 token='\\input{data/discopt-finite-log-images/local/decision-evidence/'+stem+'}'
 found=[str(p.relative_to(W)) for p in active_tex if token in p.read_text()];assert found==(['report/results/discopt-finite-log-images.tex'] if stem=='results' else [str(P/'results.tex')]),(stem,found)
assert not any('\\input{features/generated/discopt-finite-log-images/affected}' in p.read_text() for p in active_tex)
delta=js(Q/'method-performance-scope-delta.json');leaf=rd(delta['path']);assert hashlib.sha256(leaf).hexdigest()==delta['after_sha256']
reversed_leaf=leaf
for r in reversed(delta['replacements']):assert reversed_leaf.count(r['after'].encode())==1;reversed_leaf=reversed_leaf.replace(r['after'].encode(),r['before'].encode(),1)
assert reversed_leaf==old(delta['path']) and hashlib.sha256(reversed_leaf).hexdigest()==delta['before_sha256'] and delta['theory_algorithm_contract_body_unchanged'] is True
heading=b'\\subsection{Arithmetic and publication authority}';assert leaf.split(heading,1)[1]==old(delta['path']).split(heading,1)[1]
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','candidate','pr','implementation','theory','theory_sha256','document']:assert now[k]==then[k]
 assert hashlib.sha256(rd(now['implementation'])).hexdigest()==now['implementation_sha256']
methods=sorted({r[k] for r in sm['features'] if r['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:
 if p!=delta['path']:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf','report/data/scip-baseline-transition/promoted-ab5-baseline/feature-publication-complete-20.json']:assert rd(p)==old(p),p
for v in prior:
 if v.get('root_receipt'):assert rd(v['root_receipt'])==old(v['root_receipt'])
wf=js('report/data/campaign-execution/workflow-status.json');cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==35 and d['accepted_on']==16 and d['accepted_off']==19 and d['root_accepted_current_features_known']==36 and d['total_ledger_rows']==43
 assert d['chronological_performance_decision_events']==37 and d['chronological_feature_decision_events']==38 and d['baseline_ledger_events']==5
 assert d['current_discopt_recommendations']==20 and d['current_discopt_on']==8 and d['current_discopt_off']==12 and d['historical_scip_recommendations_pending_validation']==15
 assert d['corrected_baseline_frozen'] is False and d['pending_fresh_baseline_self_run']==40779254550
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
state={'status':'CORE SAVED/PREFIX PASS; printed/authority child attachments pending','reviewer':'/root/local_environment/decision16_check','anchor_commit':ANCHOR,'prior_master_records_exact':35,'prior_ledger_rows_and_byte_prefix_exact':42,'current_master_records':36,'current_main_recommendations':35,'main_on':16,'main_off':19,'ledger_rows':43,'performance_events':37,'scope_events':1,'baseline_events_unchanged':5,'accepted_recommendation':'off','numerical_default':'on','explicit_override':True,'root_equivalent_authority':'Accepted delegated final4f6+12e; independent4124 and narrativev2 only','approved_used_order':['40777038152','40644002760','40771856920'],'used_order_not_relabeled_chronological':True,'source':x['candidate'],'BASE':x['baseline'],'original_cohort_empty_null':True,'historical48_reference_separate':True,'preferred_outputs_byte_identical':6,'method_conservation':{'literal_identical':64,'performance_only_preface':1,'whole_old_preface_reverse_exact':True,'arithmetic_algorithm_publication_body_exact':True,'archive_exact':True},'original980_publication_record_unchanged':True,'no_new_self_DATA_noise_or_freeze':True,'input_sha256':H,'findings':[]}
(E/'core-integration-check.json').write_text(json.dumps(state,indent=2)+'\n');print('PASS:Dfinite36master/35main16ON19OFF/43ledger;old35/42prefix;6outputs exact;EMPTYnull;64exact+performanceprefaceonly;no source/noise/freeze changes.')
quality=js(E/'quality-table-review.json');assert quality['status'].upper()=='PASS' and quality['blocking_findings']==[] and quality['printed_entries']==39 and quality['distinct_cases']==39 and quality['verified_cells']==312 and quality['all_39_sense_cells_match_direct_canonical_rows'] is True
for p,h in quality['inputs_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
elapsed=js(E/'elapsed-context-review.json');assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for p,h in elapsed['input_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
roles=js(E/'authority-profile-review.json');assert roles['status']=='PASS' and roles['findings']==[] and roles['live_binding_complete'] is True
# Its D2/runtime/source status snapshots and the immutable publication-copy checks
# are scoped in the separate authority receipt; no live-ready/source audit is repeated.
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Independent saved/printed delegated finite-log decision integration: source/profile/BASE/cohort/control roles, root-equivalent final authority, append-only decision history, method-status-only reversibility and additive source-evidence bindings. No raw3218 reclassification, metric/gap formulas, source/kernel/math audit, tests or solves. No extra source, operator, freeze or runtime approval. Parent PDF/visual/staged-index bookkeeping is separate.','quality_directional_entries':39,'quality_printed_cells':312,'quality_distinct_cases':39,'quality_senses_direct_canonical_including_mpbp_33_max':True,'actual_wall_costs_over5':3,'strict_severe':0,'displayed_control_context_rows':4,'summary_views':2,'ndcc16persp_actual_cost_and_incumbent_disappearance_retained':True,'all_adverse_missing_and_finite_values_retained':True,'original_EMPTY_cohort_not_replaced_with_full_execution':True,'no_global_inactivity_zero_overhead_unique_cause_distribution_or_rescoring_claim':True,'narrative_v2_only_not_extra_decision_event':True,'actual_PR_publication_bound_by_authority_reader':True,'source_publication_additive_package':{'addendum_sha256':'c11efeac678340ff44520139b0d097d699e6ffb4d73e5e729de69c587d163c92','exact_immutable_copies_verified_by_authority_reader':61,'indexed_records':63,'original980_unchanged':True,'live_ready_inputs_not_read_or_written':True,'scope':'Immutable record/map binding only, no new source/core/feature correctness audit.'},'child_receipts':{n:H[str(E/n)] for n in ['quality-table-review.json','elapsed-context-review.json','authority-profile-review.json']},'authority_status_scope':'Current native counterpart performance still pending corrected-baseline self/freeze and first measurement. SCIP self in-progress observation grants no DATA, noise or freeze acceptance.','metadata_and_layout_bookkeeping_exclusions':['Later PDF/page/hash/log fields','Staged-data index, evidence counts and review pointers'],'input_sha256':H,'findings':[]})
(E/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('FINAL PASS:DfiniteOFFoverride;39rows312cells/3costs4controlrows2views;36master/35main16ON19OFF/43ledger;old35/42exact;64exact+preface-only;61copybinding;no source/noise/freeze change.')
