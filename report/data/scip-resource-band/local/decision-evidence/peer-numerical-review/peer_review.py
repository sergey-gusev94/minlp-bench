"""Separate read-only numeric/profile peer staging; no canonical decision writes."""
from pathlib import Path
from decimal import Decimal
import collections,csv,datetime,hashlib,json,math,subprocess
C=Path('/home/sgusev/work/minlp-campaign')
F=C/'resource-band/scip'
A=F/'decision-audit-40616061160'
S=F/'peer-numerical-review'
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-resource-band/40616061160')
P={'csv':R/'instances.csv','summary':R/'summary.json','run':R/'run.json','report':R/'report.md','raw':C/'downloads/40616061160/bench-40616061160/results.jsonl','affected':F/'affected.txt','declaration_affected':R.parent/'declaration/affected.txt','raw_audit':A/'raw-audit.json','audit_note':A/'investigation.md','audit_receipt':A/'receipt.json','measured_bench':A/'measured-bench.py','historical_run':Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline/40077599340/run.json'),'script':Path(__file__)}
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
read=lambda k:json.loads(P[k].read_text())
run,summary,audit,receipt,historical=map(read,['run','summary','raw_audit','audit_receipt','historical_run'])
rows=list(csv.DictReader(P['csv'].open()))
byname={r['instance']:r for r in rows}
assert len(rows)==len(byname)==1609
raw_lines=P['raw'].read_text().splitlines()
raws=[json.loads(line) for line in raw_lines]
raw={(r['name'],r['arm']):r for r in raws}
precise={(r['name'],r['arm']):r for r in (json.loads(line,parse_float=Decimal) for line in raw_lines)}
assert len(raws)==len(raw)==3218
assert set(raw)=={(n,a) for n in byname for a in ['base','cand']}
assert run['solver']=='scip' and run['set']=='full' and run['time_limit']==60 and run['shift']==1
assert run['memory_mb']==16000 and run['workers']==24 and run['cpus'] is None
assert run['base_reused_from'] is None
assert run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
assert run['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' and run['arms']['base']['opts']=={}
assert run['arms']['cand']['sha']=='5b026aa999f5fec5029928487342f79e13831bbc'
assert run['arms']['cand']['opts']=={'presolving/resourceband/enabled':'TRUE'}
assert all('cpu' in r and r['cpu'] is None for r in raws)
assert audit['run_metadata']==run and audit['records']==3218 and audit['instances']==1609
for path,digest in audit['input_sha256'].items():assert sha(path)==digest,path
for name,digest in receipt['files_sha256'].items():assert sha(A/name)==digest,name
bench=subprocess.check_output(['git','show',run['bench_commit']+':bench.py'],cwd='/home/sgusev/repo/minlp-bench')
assert hashlib.sha256(bench).hexdigest()==sha(P['measured_bench'])
counts={a:dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ['base','cand']}
assert counts==audit['classes']
assert all([counts[a].get(k,0) for a in ['base','cand']]==v for k,v in summary['classes'].items())
fields=['status','objective','bound','nodes']
for r in rows:
 for a in ['base','cand']:
  v=raw[r['instance'],a]
  assert (v.get('status') or '')==r[a+'_status']
  assert Decimal(format(v['wall'],'.2f'))==Decimal(r[a+'_time'])
  for k in ['objective','bound','nodes']:
   assert (v[k] is None and r[a+'_'+k]=='') or (v[k] is not None and Decimal(str(v[k]))==Decimal(r[a+'_'+k]))
finished={'solved','unverified'}
shift=run['shift'];limit=run['time_limit']
def sgm(selected,actual_raw=False):
 if not selected:return {'n':0,'base':None,'cand':None,'ratio':None}
 means=[]
 for a in ['base','cand']:
  values=[(raw[r['instance'],a]['wall'] if actual_raw else float(r[a+'_time'])) if r[a+'_class'] in finished else limit for r in selected]
  means.append(math.exp(math.fsum(math.log(t+shift) for t in values)/len(values))-shift)
 return {'n':len(selected),'base':means[0],'cand':means[1],'ratio':means[1]/means[0]}
common=[r for r in rows if all(r[a+'_class'] in finished for a in ['base','cand'])]
verified=[r for r in rows if all(r[a+'_class']=='solved' for a in ['base','cand'])]
full_sgm,common_sgm,verified_sgm,raw_sgm=sgm(rows),sgm(common),sgm(verified),sgm(rows,True)
assert all(abs(raw_sgm[a]-summary['sgm'][i])<1e-10 for i,a in enumerate(['base','cand']))
class_changes=[r['instance'] for r in rows if r['base_class']!=r['cand_class']]
gains=[r['instance'] for r in rows if r['cand_class'] in finished and r['base_class'] not in finished]
losses=[r['instance'] for r in rows if r['base_class'] in finished and r['cand_class'] not in finished]
borderline=[n for n in gains+losses if any(byname[n][a+'_class'] in finished and precise[n,a]['wall']>55 for a in ['base','cand'])]
severe=[];csv_severe=[]
for r in rows:
 n=r['instance'];b,c=precise[n,'base']['wall'],precise[n,'cand']['wall']
 if c>2*b and c-b>5:severe.append(n)
 b,c=Decimal(r['base_time']),Decimal(r['cand_time'])
 if c>2*b and c-b>5:csv_severe.append(n)
assert gains==summary['gained']==audit['gains']==[] and losses==summary['lost']==audit['losses']==[]
assert severe==audit['actual_wall_severe_slowdowns']==[]
assert not class_changes and not csv_severe
assert P['affected'].read_bytes()==P['declaration_affected'].read_bytes()==b''
assert audit['cohort']['count']==0 and audit['cohort']['no_sgm']
assert historical['workers']==48 and historical['cpus']==list(range(48))
assert historical['arms']['base']['sha']==historical['arms']['cand']['sha']==run['arms']['base']['sha']
assert historical['bench_commit']!=run['bench_commit']
large=[]
for n in byname:
 b,c=precise[n,'base']['wall'],precise[n,'cand']['wall']
 if c-b>5:
  large.append({'instance':n,'base_wall':str(b),'cand_wall':str(c),'increase_seconds':str(c-b),'ratio':str(c/b),'crosses_twofold':c>2*b,'records':{a:{k:raw[n,a][k] for k in ['status','objective','bound','nodes','solver_time','rc','killed']} for a in ['base','cand']}})
large.sort(key=lambda x:Decimal(x['increase_seconds']),reverse=True)
quality=summary['limits'];assert quality==audit['paired_limit_quality']
assert len(audit['all_adverse_incumbents'])==1 and len(audit['all_adverse_bounds'])==93 and not audit['incumbent_disappearances']
result={
 'scope':'Frozen pre-judgment peer staging only: independent CSV counts/SGM/flips and all-class wall arithmetic, profile/base-origin reconciliation against retained raw audit; no independent repetition of source/proof or full reference classification audit.',
 'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'run':'40616061160','candidate':run['arms']['cand']['sha'],'baseline':run['arms']['base']['sha'],'inputs':[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in P.values()],
 'sgm_formula':'exp(mean(log(t+shift)))-shift; shift=1; t=CSV rounded wall for solved/unverified, time_limit otherwise. The subtraction occurs before computing candidate/base ratio.',
 'csv_counts':counts,'csv_finished_counts':{'base':sum(r['base_class'] in finished for r in rows),'cand':sum(r['cand_class'] in finished for r in rows)},'unverified_names':[r['instance'] for r in rows if r['base_class']=='unverified' or r['cand_class']=='unverified'],
 'csv_full_sgm':full_sgm,'csv_common_finished_sgm':common_sgm,'csv_common_verified_solved_sgm':verified_sgm,'raw_reconstruction_of_summary_sgm':raw_sgm,'summary_raw_sgm':summary['sgm'],'csv_raw_sgm_rounding_difference':{a:full_sgm[a]-raw_sgm[a] for a in ['base','cand']},
 'class_changes':class_changes,'gains':gains,'losses':losses,'borderline_flips':borderline,'all_class_actual_raw_wall_severe':severe,'all_class_csv_wall_severe':csv_severe,'wall_increases_over_five_seconds':large,
 'cohort':{'n':0,'affected_sha256':sha(P['affected']),'sgm':sgm([]),'noise_ratio':None,'status':'N/A; prospective empty declaration preserved; no inactivity or zero-cost inference'},
 'profile':{'workers':24,'cpus':None,'raw_cpu_keys_all_present_and_null':True,'set':run['set'],'time_limit':run['time_limit'],'memory_mb':run['memory_mb'],'harness':run['bench_commit'],'bench_py_sha256':sha(P['measured_bench']),'results_recipe':run['results_recipe'],'base_options':run['arms']['base']['opts'],'candidate_options':run['arms']['cand']['opts'],'base_reused_from':None,'base_records':1609,'candidate_records':1609,'comparison_base':'This run own measured 24-worker automatic-placement base arm, per metadata and both-arm records; no historical raw substitution.','placement_limit':'cpus:null and raw cpu:null record no explicit CPU selection; they do not identify actual per-process core placement.'},
 'historical_reference':{'run':'40077599340','workers':48,'cpus':historical['cpus'],'role':'historical reference only; neither this comparison base nor matching-profile execution-variation evidence','no_matching_24_worker_self_comparison_bound_by_this_review':True,'no_new_self_comparison_freeze_or_baseline_change':True},
 'retained_quality_context':quality,'retained_adverse_incumbent':audit['all_adverse_incumbents'],'retained_adverse_bound_count':len(audit['all_adverse_bounds']),
 'checks':{'all_saved_raw_audit_input_hashes_reverified':True,'all_saved_audit_receipt_output_hashes_reverified':True,'measured_bench_git_object_hash_matches_saved_copy':True,'all_raw_scalar_status_rounded_wall_match_csv':True,'CSV_counts_match_summary_and_saved_raw_audit':True,'actual_raw_wall_severe_matches_saved_raw_audit':True,'profile_and_base_origin_match_saved_raw_audit':True,'summary_SGM_matches_raw_reconstruction':True,'paired_limit_summary_matches_saved_raw_audit':True},
 'judgment':'None. Root remains final decision owner after resumption; no accepted recommendation or canonical root/report state written.'}
out=S/'prejudgment-numerical-profile.json';assert not out.exists(),'Frozen output exists; do not overwrite it.'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['csv_counts','csv_full_sgm','csv_common_finished_sgm','csv_common_verified_solved_sgm','raw_reconstruction_of_summary_sgm','csv_raw_sgm_rounding_difference','class_changes','gains','losses','all_class_actual_raw_wall_severe','wall_increases_over_five_seconds']},indent=2))
print('Frozen output',out,'SHA256',sha(out))
