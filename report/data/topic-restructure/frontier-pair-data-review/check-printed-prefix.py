#!/usr/bin/env python3
"""Saved frontier-pair values/profile/prefix review; no raw or formula replay."""
from pathlib import Path
import json,csv,io,collections,hashlib,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-frontier')
ANCHOR='01354aea098875882964643c0d074a4e4698eb9f'
ROOTS={'discopt':'b044d402e6ecf97f795ee3b6d569d558653e1d76c489771023e92bf3c10d206a','scip':'c7671187d4716071690e4f0da9ccd9298f630e6b6340f1bfe574bcbbf55f9531'}
RUNS={'discopt':'40616068911','scip':'40616153821'}
H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
m=js('report/data/campaign-decisions/measured-decisions.json')
assert len(prior)==29 and len(m)==31 and m[:-2]==prior
oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv')
assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())));pr=list(csv.DictReader(io.StringIO(oldledger.decode())))
assert len(pr)==35 and len(rows)==37 and rows[:-2]==pr
perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']]
scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']]
assert len(perf)==32 and len(scope)==1 and scope[0]['name']=='functional-repair' and scope[0]['outcome']=='not-merged'
latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==31
mapping=js('report/data/campaign-execution/topic-map.json');doc={f['id']:t['document'] for t in mapping['topics'] for f in t['features']}
active=[x for x in m if doc[x['feature']]=='main'];archive=[x for x in m if doc[x['feature']]=='heuristics']
assert len(active)==30 and len(archive)==1
assert collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':14}
assert collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':15}
for x in m:
 sol=x.get('solver',x['feature'].split('-',1)[0]);r=latest[sol,x['feature'].removeprefix(sol+'-')]
 assert r['commit']==x['candidate'] and r['baseline']==x['baseline'] and r['outcome']==x['accepted_recommendation'] and r['runs'].split()==x.get('runs',[x['run']])
 assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
checks=[]
for sol in ['discopt','scip']:
 f=sol+'-count-frontier';x=next(v for v in m if v['feature']==f);root=js(x['root_receipt'])
 assert H[x['root_receipt']]==x['root_receipt_sha256']==ROOTS[sol]
 assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='off' and x['judgment_override'] is False
 assert x['run']==RUNS[sol]==str(root['run']) and x['candidate']==root['candidate']
 assert x['runs']==[str(v) for v in root['used_runs']]==[x['run']] and x['feature_runs']==[x['run']] and x['diagnostic_runs']==[] and set(x['used_run_roles'])=={x['run']}
 an=js('report/features/generated/'+f+'/analysis.json');run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
 assert an['arms']==run['arms'] and run['solver']==noise['solver']==sol and run['set']=='full' and run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000 and run['host']==noise['host'] and run['shift']==noise['shift']==1
 assert run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline'] and run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={}
 expected_opts={'DISCOPT_COUNT_FRONTIER':'1'} if sol=='discopt' else {'presolving/countfrontier/enabled':'TRUE'}
 assert run['arms']['cand']['sha']==x['candidate'] and run['arms']['cand']['opts']==x['candidate_options']==expected_opts
 for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==an[v]
 assert x['full']['sgm_ratio']==root['full']['full_ratio']['ratio'] and x['full']['both_finished_sgm_ratio']==root['full']['common_ratio']['ratio']
 assert x['affected']['sgm_ratio']==root['affected']['full_ratio']['ratio'] and x['affected']['both_finished_sgm_ratio']==root['affected']['common_ratio']['ratio']
 assert x['full']['gained']==x['full']['lost']==x['full']['borderline_flips']==x['full']['large_slowdowns']==[]
 assert x['affected']['instances']==10 and x['affected']['both_finished']==9
 keys=['workers','cpus','results_recipe','bench_commit'];profile={k:run.get(k) for k in keys};reference={k:noise.get(k) for k in keys}
 assert x['execution_profile']==profile and x['noise_reference_profile']==reference
 assert profile['workers']==24 and profile['cpus'] is None and profile['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and reference['workers']==48 and reference['cpus']==list(range(48))
 note=an['historical_noise_reference'];assert x['historical_noise_reference']==note and note['measured_profile']==profile and note['reference_profile']==reference
 assert note['differences']=={k:{'measured':profile[k],'reference':reference[k]} for k in keys if profile[k]!=reference[k]}
 assert 'not a current-profile noise estimate or current base identity' in note['interpretation'] and root['historical_noise_reference'] is True
 assert x['base_reused_from']==an['base_reused_from']==run['base_reused_from']
 if sol=='discopt':assert run['base_reused_from'] is None
 else:assert run['base_reused_from']['run'].endswith('40616061160-scip-full')
 for p in ['report/results/'+f+'.tex','report/provenance/'+f+'.tex','report/features/generated/'+f+'/summary.tex','report/features/generated/'+f+'/quality.tex','report/features/generated/'+f+'/affected.tex']:rd(p)
 rd(x['raw_review'])
 assert x['affected_aggregate_meaningful'] is False
 saved_csv={v['instance']:v for v in csv.DictReader(io.StringIO(rd(x['artifacts']+'/instances.csv').decode()))}
 assert len(root['individual_affected_rows'])==10
 for v in root['individual_affected_rows']:
  assert all(saved_csv[v['instance']][k]==val for k,val in v.items()),v['instance']
 q=root['paired_limit_quality'];norm=x['paired_limit_quality']
 summary=q if sol=='discopt' else q['paired_limit_quality']
 for k in ['instances','with_reference','incumbents','incumbent_change','bound_change','final_gap','primal_gap','dual_gap']:assert norm[k]==summary[k]
 for kind in ['incumbent','bound']:
  expected=[v for v in q['changed_'+('incumbents' if kind=='incumbent' else 'bounds')] if v['change']=='worse'] if sol=='discopt' else [{**v,'instance':v['name'],'sense':v['objsense']} for v in q['paired_limit_instance_rows'] if v[kind+'_comparison']==-1]
  assert norm['adverse_'+kind+'_rows']==expected
 assert norm['all_adverse_union_count']==(38 if sol=='discopt' else 67)
 assert rd('report/features/generated/'+f+'/affected.tex')==rd(str(E/('generated-'+sol)/'affected.tex'))
 result=rd('report/results/'+f+'.tex').decode();assert x['run'] in result and x['candidate'] in result and 'off' in result.lower()
 checks.append({'feature':f,'run':x['run'],'candidate':x['candidate'],'root_sha256':ROOTS[sol],'recommendation':'off','numerical_default':'off','execution_profile':profile,'historical_reference_profile':reference,'base_reused_from':run['base_reused_from'],'cohort_instances':10,'cohort_both_finished':9})
# Bind saved identity/elapsed records, never reproduce raw or old-profile identity work.
proof='report/data/scip-count-frontier/local/decision-evidence/decision-comparison-base-identity.json'
assert hashlib.sha256(rd(proof)).hexdigest()=='3d10fd22b3375b21ecead45f46cb0fc8f26e252d4adfb6cfcec428880bdf5086'
for name,expect in [('decision-actual-elapsed-context.json','71338aabc020c7ac8793a1351c70ec906bb51255789b1d0eb2f87f4d27ce91bc'),('decision-actual-elapsed-review-independent.md','0c8049fc220e7fb6e468a6e199b755d7fadb5d678271e8e2813ecee59b4afffe')]:
 p='report/data/discopt-count-frontier/local/decision-evidence/'+name;assert hashlib.sha256(rd(p)).hexdigest()==expect
for name,expected in [('decision-review-evidence.json','78fc6c7641678fec03e2e473ab95bb9f1d093aef397c11b2e74efa38733250e3'),('decision-review-independent.md','c3753b8559241724bb604ea772b9f86153d5c0f42f2da6be42e7d61638e653d7')]:
 p='report/data/discopt-count-frontier/local/decision-evidence/'+name;assert hashlib.sha256(rd(p)).hexdigest()==expected
rd('report/topics/discussion/count-frontier.tex')
quality=js(str(E/'quality-table-review.json'))
assert quality['status'].upper()=='PASS' and quality['blocking_findings']==[] and quality['total_printed_rows']==108 and quality['total_verified_cells']==648 and quality['all_108_rows_and_648_cells_match'] is True
for v in quality['solvers'].values():
 for path,h in v['inputs_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h
source=js('report/data/campaign-execution/current-source-chapters.json')
bodies=sorted({x[k] for x in source['features'] if x['document']=='main' for k in ['theory','implementation']})
assert len(bodies)==65
for p in bodies+['report/heuristics.tex','report/heuristics.pdf','PROTOCOL.md','report/chapters/baselines.tex']:
 assert rd(p)==old(p),p
readme=rd('report/README.md').decode();prior_readme=old('report/README.md').decode()
start='The supplementary temporal controls are described in the';stop='Preserve the decision gates:'
assert readme.split(start,1)[1].split(stop,1)[0]==prior_readme.split(start,1)[1].split(stop,1)[0]
out={'status':'PASS','scope':'Focused saved root/tool/profile values, original-sense printed quality and exact historical prefix/current-view preservation. No raw, statistical/formula, source/math, operational probes, tests/solves, build/PDF or new control-result work.','comparison_commit':ANCHOR,'old_master_records_unchanged':29,'old_ledger_rows_unchanged':35,'old_ledger_byte_prefix_sha256':hashlib.sha256(oldledger).hexdigest(),'master_records':31,'active_main_records':30,'active_main_on':16,'active_main_off':14,'archived_performance_records':1,'ledger_rows':37,'performance_events':32,'scope_events':1,'new_records':checks,'native_base_origin':40616061160,'old48_base_identity_required_or_replayed':False,'all_20_cohort_rows_match_saved_csv':True,'all_65_method_bodies_and_archive_unchanged':True,'supplementary_control_docs_unchanged':True,'printed_adverse_list_rows':108,'distinct_adverse_instances':[38,67],'printed_name_sense_reference_value_cells':648,'discopt_first24_base_own_measurement':True,'historical_noise_interpretation_only':True,'quality_table_review_sha256':H[str(E/'quality-table-review.json')],'input_sha256':H,'resolved_metadata_finding':'New Discopt raw_review path initially pointed to a nonexistent nested facts.md. Owner changed only the new record pointer to the retained flat decision-investigation.md before final binding; values, root hash and historical prefix were unchanged.','findings':[]}
(E/'printed-prefix-review.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: saved record/profile/prefix checks; 29 prior records/35-row byte prefix; 31 master/30 main, 16 ON/14 OFF, 37 ledger rows.')
