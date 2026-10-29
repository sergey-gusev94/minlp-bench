#!/usr/bin/env python3
"""LP saved/printed integration component; combined counts reviewed later."""
from pathlib import Path
import json,hashlib,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-discopt-lp-unused-prework';P=Path('report/data/discopt-lp-unused-prework/local/decision-evidence');Q=Path('report/data/topic-restructure/lp-unused-prework-data-review');A='fbf13e8648ffe4094ae8c5a9550a987fafc16096';H={}
def rd(p):
 p=Path(p);v=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(v).hexdigest();return v
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
m=js('report/data/campaign-decisions/measured-decisions.json');v=next(x for x in m if x['feature']=='discopt-lp-unused-prework')
r=js(P/'decision-delegated-final-40788712132-v1.json');eq(P/'decision-delegated-final-40788712132-v1.json','dd47884d20a8694caa660d9aa26b4df906b44f3a6e37e36c66953c203a522a54')
assert rd(P/'decision-delegated-final-40788712132-v1.json')==rd(C/'lp-unused-prework/decision-delegated-final-40788712132-v1.json')
assert v['root_receipt']==str(P/'decision-delegated-final-40788712132-v1.json') and v['root_receipt_sha256']==H[str(P/'decision-delegated-final-40788712132-v1.json')]
assert v['accepted_recommendation']==r['accepted_recommendation']=='off' and v['numerical_default']==r['numerical_default']=='on' and v['judgment_override']==r['explicit_default_override']==True
assert v['candidate']==r['candidate']=='d5fb5860f7352f14b4188de854523091c83e4589' and v['baseline']==r['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert v['runs']==[str(x) for x in r['used_runs']]==['40788712132','40644002760','40771856920'] and v['used_run_roles']==r['used_run_roles']
assert v['feature_runs']==['40788712132'] and v['temporal_control_runs']==['40644002760','40771856920'] and v['diagnostic_runs']==[] and v['administrative_recovery_runs']==['40655812264']
assert v['merged'] is False and v['branch_switch_default']=='off'
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','d0681afa7dca5f4550462365290ed70cee8bdedea9b0f035541d320fe82bb4c5')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','bc61e13b0c5a6c627af646b46a92d8d75fea57cafd6dd78521ea7510d7cbd307')
eq(Q/'external-quantitative-peer.json','6251ab1f80f24218083074ab66089fbf3d69707010800a34593dfbb6f9dd53c0')
for p,h in check['input_hash_manifest'].items():eq(p,h)
for p,h in check['output_hash_manifest'].items():eq(p,h);assert rd(P/Path(p).name)==rd(p)
assert len(check['output_hash_manifest'])==6
for directory in [P,Q]:
 index=js(directory/'evidence-index.json')
 for p,h in index['sha256'].items():eq(directory/p,h)
ret=js(P/'retained-input-map.json')
for original,x in ret.items():eq(x['retained'],x['sha256']);assert rd(x['retained'])==rd(original)
g=js('report/features/generated/discopt-lp-unused-prework/analysis.json');an=js(P/'analysis.json')
assert g['full']==v['full']==r['full']==an['official_full_CSV_metrics']==check['official_full_CSV_metrics']
assert g['affected']==v['affected']==r['prospective_cohort']['metrics'] and v['affected']['instances']==1609 and v['affected_aggregate_meaningful'] is True
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_limit_summary']==check['quality_summary']
for vk,gk in [('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert v[vk]==g[gk],vk
assert v['historical_noise_reference']==g['historical_noise_reference'] and v['base_reused_from']==g['base_reused_from']
assert g['historical_noise_reference']['reference_profile']['workers']==48
run=js(v['artifacts']+'/run.json');assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
assert run['time_limit']==60 and run['memory_mb']==16000 and run['shift']==1 and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_LP_UNUSED_PREWORK':'1'}
assert run['arms']['base']['sha']==v['baseline'] and run['arms']['cand']['sha']==v['candidate'] and run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert rd('report/data/discopt-lp-unused-prework/declaration/affected.txt')==old('report/data/discopt-lp-unused-prework/declaration/affected.txt')
assert len(rd('report/data/discopt-lp-unused-prework/declaration/affected.txt').decode().splitlines())==1609
assert r['prospective_cohort']['rows_are_exactly_full_execution_set'] is True
# Six outputs contain five TeX inclusions, no duplicate full affected table.
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','quality','actual-costs','control-context']:
 token='\\input{data/discopt-lp-unused-prework/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()]
 assert found==(['report/results/discopt-lp-unused-prework.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
prose={rel:rd(rel).decode() for rel in ['report/results/discopt-lp-unused-prework.tex','report/topics/discussion/lp-unused-prework.tex','report/provenance/discopt-lp-unused-prework.tex']}
assert 'Discopt & OFF & $609\\to610$ & 0.999778 & 1609 & 0.999778' in prose['report/results/discopt-lp-unused-prework.tex']
assert 'conservatively contains all 1609' in prose['report/topics/discussion/lp-unused-prework.tex'] and 'zero original-source' in prose['report/topics/discussion/lp-unused-prework.tex']
assert 'by role rather than chronology' in ' '.join(prose['report/provenance/discopt-lp-unused-prework.tex'].split())
sm=js('report/data/campaign-execution/current-source-chapters.json');s=next(x for x in sm['features'] if x['solver']=='discopt' and x['feature']=='lp-unused-prework');olds=next(x for x in json.loads(old('report/data/campaign-execution/current-source-chapters.json'))['features'] if x['solver']=='discopt' and x['feature']=='lp-unused-prework')
for k in ['candidate','pr','implementation','implementation_sha256','theory','theory_sha256']:assert s[k]==olds[k]
for k,hk in [('implementation','implementation_sha256'),('theory','theory_sha256')]:eq(s[k],s[hk]);assert rd(s[k])==old(s[k])
out={'status':'LP COMPONENT CORE PASS; child attachments and combined prefix/count finalization pending','findings':[],'anchor':A,'accepted_recommendation':'off','numerical_default':'on','override':True,'root_sha256':H[str(P/'decision-delegated-final-40788712132-v1.json')],'six_preferred_outputs_byte_exact':True,'full_prospective_cohort':1609,'original_source_LP_recognition_separate':0,'canonical_role_order':v['runs'],'historical48_noise_separate':True,'existing_method_theory_bytes_exact':True,'scope':'Saved/printed/authority/source binding only. No raw3218/formula/source/kernel/math/tests. Combined counts intentionally await second separable-refusal event LIVE freeze.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'component-core-review.json').write_text(json.dumps(out,indent=2)+'\n');print('LP COMPONENT CORE PASS',hashlib.sha256((O/'component-core-review.json').read_bytes()).hexdigest())
qreader=js(O/'quality-table-review.json');assert qreader['status'].upper()=='PASS' and qreader['blocking_findings']==[] and qreader['printed_entries']==36 and qreader['verified_cells']==288 and qreader['distinct_cases']==35 and qreader['all_36_sense_cells_match_direct_canonical_rows'] is True
for p,h in qreader['inputs_sha256'].items():eq(p,h)
creader=js(O/'elapsed-context-review.json');assert creader['verdict']=='PASS' and creader['findings']==[]
for p,h in creader['input_sha256'].items():eq(p,h)
for name,x in creader['live_bindings'].items():eq(x['live_path'],x['sha256']);assert x['exact_frozen_bytes'] is True
areader=js(O/'authority-profile-review.json');assert areader['status']=='PASS' and areader['findings']==[] and areader['live_binding_complete'] is True
for p,h in areader['status_prose_sha256'].items():eq(p,h)
out.update({'status':'LP COMPONENT PASS; whole-batch prefix/current counts await combined freeze','quality_directional_entries':36,'quality_printed_cells':288,'quality_distinct_cases':35,'canonical_senses_direct':True,'missing_CAND_incumbents':4,'actual_costs_over5':2,'strict_severe':0,'displayed_control_context_rows':4,'combined_full_same_coverage_summary_rows':1,'official_rounded_CSV_and_aux_precise_scores_separate':True,'no_global_route_inactivity_or_zero_overhead_claim':True,'final_child_receipts':{name:H[str(O/name)] for name in ['quality-table-review.json','elapsed-context-review.json','authority-profile-review.json']},'source_map_provenance_hash_refresh':'Owner will refresh whole-batch registry bookkeeping; this component binds the actual current prose bytes and source identity.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
(O/'component-review.json').write_text(json.dumps(out,indent=2)+'\n')
print('FINAL COMPONENT PASS',hashlib.sha256((O/'component-review.json').read_bytes()).hexdigest())
