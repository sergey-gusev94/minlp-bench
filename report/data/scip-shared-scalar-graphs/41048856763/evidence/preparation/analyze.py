#!/usr/bin/env python3
"""PRELIMINARY / UNACCEPTED saved-record derivations; never execute a solver."""
import collections,contextlib,csv,hashlib,importlib.util,json,math,re,shutil,subprocess,sys
from fractions import Fraction
from pathlib import Path
from intake import ROOT,PILOT,INTAKE,HARNESS_REPO,HARNESS,REPORT,BASE,CAND,ARTIFACT,FILES,binding,dump,read_json
OUT=ROOT/'analysis';HROOT=INTAKE/'harness'/HARNESS;ARMS=('base','cand');FINISHED={'solved','unverified'}
def load_module(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def read_rows(p):return list(csv.DictReader(p.open(newline='')))
def save_csv(p,rows):
 if not rows:p.write_text('');return
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 run=read_json(ARTIFACT/'run.json');rows=read_rows(ARTIFACT/'instances.csv');bycsv={r['instance']:r for r in rows};names=sorted(bycsv);lines=(ARTIFACT/'results.jsonl').read_bytes().splitlines(keepends=True);records=[json.loads(s) for s in lines];raw={(r['name'],r['arm']):r for r in records}
 bench=load_module('jc04_measured_bench',HROOT/'bench.py');bench.DATA=INTAKE/'reference';ref=bench.reference()
 for r in records:r['class']=bench.classify(r,ref.get(r['name'],{}))
 cohort=(INTAKE/'prospective9.txt').read_text().splitlines();assert len(cohort)==9
 scopes=[('full1609',names),('prospective9',cohort),('target_waterno2_06',['waterno2_06'])];commands=[]
 for label,affected,summarize in [('full1609',HROOT/'sets/full.txt',True),('prospective9',INTAKE/'prospective9.txt',True),('target-waterno2-06',INTAKE/'target-waterno2_06.txt',False)]:
  cmd=[sys.executable,str(INTAKE/'calculator/analyze_run.py'),str(ARTIFACT),'--affected',str(affected),'--self-comparison',str(INTAKE/'origin40779254550'),'--label','scip-jc04-'+label,'--out',str(OUT/'calculator'/label)]
  if summarize:cmd.append('--summarize-affected')
  p=subprocess.run(cmd,capture_output=True,text=True);log=OUT/('calculator-'+label+'.log');log.write_text(p.stdout+p.stderr);commands.append({'argv':cmd,'returncode':p.returncode,'log':binding(log),'historical_override':False});assert p.returncode==0
 replay=OUT/'measured-harness-report';replay.mkdir(exist_ok=True)
 for f in ['run.json','results.jsonl']:shutil.copyfile(ARTIFACT/f,replay/f)
 with (OUT/'measured-harness-report.log').open('w') as f,contextlib.redirect_stdout(f):bench.report(replay)
 equality={f:(ARTIFACT/f).read_bytes()==(replay/f).read_bytes() for f in ['summary.json','instances.csv','report.md']};assert all(equality.values()),equality
 commands.append({'python_call':'bench.report(analysis/measured-harness-report); bench.DATA=intake/reference','module':binding(HROOT/'bench.py'),'generated_bytes_equal':equality,'solver_execution':False})
 mismatch=[]
 for n in names:
  row=bycsv[n]
  for k,s in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
   if row[k]!=ref[n].get(s,''):mismatch.append([n,k,row[k],ref[n].get(s,'')])
  for a in ARMS:
   r=raw[n,a];expected={'class':r['class'],'status':r.get('status'),'time':round(r['wall'],2),'objective':r.get('objective'),'bound':r.get('bound'),'nodes':r.get('nodes'),'gap':round(bench.gap(bench.fnum(r.get('objective')),bench.fnum(r.get('bound'))),6) if r['class']=='limit' else None}
   for k,v in expected.items():
    if row[a+'_'+k]!=('' if v is None else str(v)):mismatch.append([n,a+'_'+k,row[a+'_'+k],v])
 assert not mismatch,mismatch[:10]
 origin=INTAKE/'origin40779254550';originrun=read_json(origin/'run.json');originlines=(origin/'results.jsonl').read_bytes().splitlines(keepends=True);currentbase=[s for s in lines if json.loads(s)['arm']=='base'];originbase=[s for s in originlines if json.loads(s)['arm']=='base'];objects=lambda ls:{json.loads(s)['name']:json.loads(s) for s in ls}
 originrows={r['instance']:r for r in read_rows(origin/'instances.csv')};basekeys=['instance','ref_primal','ref_dual']+[k for k in rows[0] if k.startswith('base_')];diff=[n for n in names if any(bycsv[n][k]!=originrows[n][k] for k in basekeys)]
 profile=('solver','set','time_limit','workers','cpus','memory_mb','host','shift','results_recipe','bench_commit')
 baseidentity={'current_origin_descriptor':run['base_reused_from'],'actual_origin_run':originrun,'profile_equality':{k:run[k]==originrun[k] for k in profile},'base_source_opts_match':run['arms']['base']['sha']==originrun['arms']['base']['sha']==BASE and run['arms']['base']['opts']==originrun['arms']['base']['opts']=={},'origin_is_corrected_AB5_self':originrun['arms']['base']['sha']==originrun['arms']['cand']['sha']==BASE and originrun['arms']['base']['opts']==originrun['arms']['cand']['opts']=={},'origin_was_fresh':originrun['base_reused_from'] is None and all(originrun['arms'][a]['build'] for a in ARMS),'descriptor_measured_equals_origin_naive_finished':run['base_reused_from']['measured']==originrun['finished'],'base_records_each':[len(currentbase),len(originbase)],'raw_base_original_line_sequence_byte_equal':currentbase==originbase,'raw_base_full_objects_keyed_equal':objects(currentbase)==objects(originbase),'raw_base_joined_sha256':hashlib.sha256(b''.join(currentbase)).hexdigest(),'csv_base_and_reference_fields_checked':len(names)*len(basekeys),'csv_base_and_reference_mismatch_names':diff,'canonical_four_equal_origin':{f:(origin/f).read_bytes()==(INTAKE/'canonical40779254550'/f).read_bytes() for f in FILES if (INTAKE/'canonical40779254550'/f).exists()},'limitation':'Cached BASE is the origin BASE observation, never a new independent sample. Self noise is the earlier fresh AB5-vs-AB5 experiment, not a767 and not newly measured in JC04.'}
 assert all(baseidentity['profile_equality'].values()) and all(baseidentity[k] for k in ['base_source_opts_match','origin_is_corrected_AB5_self','origin_was_fresh','descriptor_measured_equals_origin_naive_finished','raw_base_original_line_sequence_byte_equal','raw_base_full_objects_keyed_equal']) and not diff and all(baseidentity['canonical_four_equal_origin'].values());dump(OUT/'base-identity.json',baseidentity)
 sgm=lambda v:math.expm1(math.fsum(math.log1p(x) for x in v)/len(v)) if v else None
 def metric(ns,csvtime=False):
  cls=lambda n,a:bycsv[n][a+'_class'] if csvtime else raw[n,a]['class'];wall=lambda n,a:float(bycsv[n][a+'_time']) if csvtime else raw[n,a]['wall'];both=[n for n in ns if all(cls(n,a) in FINISHED for a in ARMS)];gain=[n for n in ns if cls(n,'cand') in FINISHED and cls(n,'base') not in FINISHED];lost=[n for n in ns if cls(n,'base') in FINISHED and cls(n,'cand') not in FINISHED];allsgm={a:sgm([wall(n,a) if cls(n,a) in FINISHED else run['time_limit'] for n in ns]) for a in ARMS};bothsgm={a:sgm([wall(n,a) for n in both]) for a in ARMS};slow=[n for n in ns if Fraction(str(wall(n,'cand')))>2*Fraction(str(wall(n,'base'))) and Fraction(str(wall(n,'cand')))-Fraction(str(wall(n,'base')))>5]
  return {'instances':len(ns),'class_counts':{a:dict(collections.Counter(cls(n,a) for n in ns)) for a in ARMS},'finished':{a:sum(cls(n,a) in FINISHED for n in ns) for a in ARMS},'gained':gain,'lost':lost,'net_finished':len(gain)-len(lost),'borderline_flips':[n for n in gain+lost if any(cls(n,a) in FINISHED and wall(n,a)>55 for a in ARMS)],'all_sgm':allsgm,'all_sgm_ratio':allsgm['cand']/allsgm['base'] if allsgm['base'] else None,'both_finished':len(both),'both_finished_sgm':bothsgm,'both_finished_sgm_ratio':bothsgm['cand']/bothsgm['base'] if bothsgm['base'] else None,'strict_large_slowdown_names':slow,'killed':{a:sum(bool(raw[n,a].get('killed')) for n in ns) for a in ARMS}}
 metrics={scope:{kind:metric(ns,kind=='csv') for kind in ['raw','csv']} for scope,ns in scopes}
 calc=read_json(OUT/'calculator/prospective9/analysis.json')
 for scope,section in [('full1609','full'),('prospective9','affected')]:
  mine=metrics[scope]['csv'];other=calc[section];assert mine['finished']==other['finished'] and mine['gained']==other['gained'] and mine['lost']==other['lost'] and math.isclose(mine['all_sgm_ratio'],other['sgm_ratio'],rel_tol=1e-14) and mine['strict_large_slowdown_names']==[r['instance'] for r in other['large_slowdowns']]
 dump(OUT/'independent-metrics.json',metrics)
 # Final quality uses the measured harness objective sense, missing policy and tolerances.
 norm=lambda n,v:None if bench.fnum(v) is None else (-1 if ref[n].get('objsense')=='max' else 1)*bench.fnum(v);neg=lambda v:None if v is None else -v;lab={1:'better',-1:'worse',0:'same'};quality=[];finalquality=[]
 for n in names:
  b,c=raw[n,'base'],raw[n,'cand'];ob,oc=norm(n,b.get('objective')),norm(n,c.get('objective'));bb,bc=norm(n,b.get('bound')),norm(n,c.get('bound'));ci='missing' if ob is None and oc is None else lab[bench.compare(ob,oc)];cd='missing' if bb is None and bc is None else lab[bench.compare(neg(bb),neg(bc))]
  q={'instance':n,'prospective9':n in cohort,'objsense':ref[n].get('objsense'),'base_class':b['class'],'cand_class':c['class'],'incumbent_change':ci,'bound_change':cd,**{a+'_'+k:bycsv[n][a+'_'+k] for a in ARMS for k in ['objective','bound','gap','nodes']}}
  if any(raw[n,a]['class']=='limit' for a in ARMS):finalquality.append(q)
  if all(raw[n,a]['class']=='limit' for a in ARMS):quality.append(q)
 save_csv(OUT/'paired-limit-quality-all.csv',quality);save_csv(OUT/'final-quality-any-limit.csv',finalquality);save_csv(OUT/'paired-limit-quality-directional.csv',[q for q in quality if q['incumbent_change'] in ['better','worse'] or q['bound_change'] in ['better','worse']]);qualitymap={q['instance']:q for q in finalquality};qcounts={}
 def ownlimits(ns,a):
  ns=[n for n in ns if raw[n,a]['class']=='limit'];vals=[raw[n,a] for n in ns];referred=[n for n in ns if bench.fnum(ref[n].get('primalbound')) is not None and bench.fnum(ref[n].get('dualbound')) is not None];avg=lambda vs:math.fsum(vs)/len(vs) if vs else None
  return {'instances':len(ns),'with_finite_reference_pair':len(referred),'finite_incumbents':sum(bench.fnum(r.get('objective')) is not None for r in vals),'finite_bounds':sum(bench.fnum(r.get('bound')) is not None for r in vals),'mean_final_gap':avg([bench.gap(bench.fnum(r.get('objective')),bench.fnum(r.get('bound'))) for r in vals]),'mean_primal_reference_gap':avg([bench.gap(bench.fnum(raw[n,a].get('objective')),bench.fnum(ref[n].get('primalbound'))) for n in referred]),'mean_dual_reference_gap':avg([bench.gap(bench.fnum(raw[n,a].get('bound')),bench.fnum(ref[n].get('dualbound'))) for n in referred])}
 for scope,ns in scopes:
  qs=[q for q in quality if q['instance'] in ns];qcounts[scope]={'paired_limits':len(qs),'incumbent_change':dict(collections.Counter(q['incumbent_change'] for q in qs)),'bound_change':dict(collections.Counter(q['bound_change'] for q in qs)),'own_arm_final_limits':{a:ownlimits(ns,a) for a in ARMS}}
 for k in ['incumbent_change','bound_change']:assert qcounts['full1609'][k]==read_json(ARTIFACT/'summary.json')['limits'][k]
 dump(OUT/'quality-counts.json',qcounts)
 # Explain every authentic wrong/error label, retaining original tails and references.
 investigations=[];process=[];missing=[];status=[];walls=[];adverse=[];adverseobjects=[]
 slowraw=set(metrics['full1609']['raw']['strict_large_slowdown_names']);slowcsv=set(metrics['full1609']['csv']['strict_large_slowdown_names']);lost=set(metrics['full1609']['raw']['lost']);gained=set(metrics['full1609']['raw']['gained'])
 def wrong_reasons(n,r):
  rr=ref[n];sgn=-1 if rr.get('objsense')=='max' else 1;pb,db=bench.fnum(rr.get('primalbound')),bench.fnum(rr.get('dualbound'));o,d=bench.fnum(r.get('objective')),bench.fnum(r.get('bound'));reasons=[]
  try:infeasible=sgn*float(rr.get('dualbound'))==math.inf
  except (ValueError,TypeError):infeasible=False
  if r.get('status')=='infeasible' and pb is not None:reasons.append('claims infeasible although finite reference primal exists')
  if infeasible and o is not None:reasons.append('finite objective although reference proves infeasible')
  if pb is not None and d is not None and sgn*d>sgn*pb+bench.tol(pb):reasons.append({'reason':'bound cuts off reference feasible value','normalized_bound':sgn*d,'normalized_reference_primal':sgn*pb,'tolerance':bench.tol(pb),'excess_beyond_reference':sgn*(d-pb)})
  if db is not None and o is not None and sgn*o<sgn*db-bench.tol(db):reasons.append({'reason':'objective exceeds reference proven bound in favorable direction','normalized_objective':sgn*o,'normalized_reference_dual':sgn*db,'tolerance':bench.tol(db),'favorable_excess':sgn*(db-o)})
  if r.get('status')=='optimal' and pb is not None and (o is None or sgn*o>sgn*pb+bench.tol(pb)):reasons.append({'reason':'optimal claim lacks acceptable objective against reference primal','tolerance':bench.tol(pb)})
  if r['class']=='error':reasons.append('reported error status or missing final status without hard kill')
  return reasons
 for n in names:
  b,c=raw[n,'base'],raw[n,'cand'];q=qualitymap.get(n);reasons=[];delta=c['wall']-b['wall'];nodechange=None if bench.fnum(b.get('nodes')) is None or bench.fnum(c.get('nodes')) is None else c['nodes']-b['nodes']
  if n in lost:reasons.append('lost_finish')
  if n in slowraw:reasons.append('strict_large_slowdown_raw')
  if n in slowcsv:reasons.append('strict_large_slowdown_csv')
  if delta>5:reasons.append('uncapped_raw_wall_increase_over5s')
  if q and q['incumbent_change']=='worse':reasons.append('final_limit_incumbent_worse')
  if q and q['bound_change']=='worse':reasons.append('final_limit_bound_worse')
  if nodechange is not None and nodechange>0:reasons.append('nodes_increase')
  if b.get('status')!=c.get('status'):reasons.append('status_change_requires_review')
  if (not b.get('killed')) and c.get('killed'):reasons.append('new_hard_kill')
  if c['class'] in ['wrong','error']:reasons.append('candidate_'+c['class'])
  if any(r.get('rc')!=0 or r.get('killed') or r.get('status') in [None,'error'] for r in [b,c]):
   process.append({'instance':n,'csv':bycsv[n],'base_raw':b,'cand_raw':c});reasons.append('process_risk_in_either_arm')
  if any(r['class'] in ['wrong','error'] for r in [b,c]):
   investigations.append({'instance':n,'csv':bycsv[n],'reference':ref[n],'base_raw':b,'cand_raw':c,'classification_reasons':{a:wrong_reasons(n,raw[n,a]) for a in ARMS},'interpretation':'Authentic pinned-harness labels retained; source-specific causality and correctness repair are not established by this intake.'})
  for a in ARMS:
   r=raw[n,a];missing.append({'instance':n,'arm':a,'class':r['class'],'status_missing':r.get('status') is None,'objective_missing_or_nonfinite':bench.fnum(r.get('objective')) is None,'bound_missing_or_nonfinite':bench.fnum(r.get('bound')) is None,'nodes_missing_or_nonfinite':bench.fnum(r.get('nodes')) is None,'solver_time_missing_or_nonfinite':bench.fnum(r.get('solver_time')) is None,'load_time_marker':'ABSENT','native_LP_calls_marker':'ABSENT','native_LP_iterations_marker':'ABSENT','feature_activation_marker':'ABSENT','output_tail_present':'output_tail' in r})
  status.append({'instance':n,'prospective9':n in cohort,**{a+'_'+k:raw[n,a].get(k) for a in ARMS for k in ['class','status','rc','killed','nodes','solver_time']},'node_delta':nodechange,'native_LP_calls':'ABSENT','native_LP_iterations':'ABSENT'})
  cost={'instance':n,'prospective9':n in cohort,**{a+'_'+k:raw[n,a].get(k) for a in ARMS for k in ['class','status','wall','solver_time','nodes','rc','killed']},'raw_wall_delta':delta,'node_delta':nodechange,'native_LP_iterations':'ABSENT','load_time':'ABSENT'};walls.append(cost)
  if reasons:
   adverse.append({**cost,'reasons':';'.join(reasons),'incumbent_change':q['incumbent_change'] if q else 'not_final_limit','bound_change':q['bound_change'] if q else 'not_final_limit'});adverseobjects.append({'instance':n,'reasons':reasons,'csv':bycsv[n],'base_raw':b,'cand_raw':c,'final_limit_quality':q})
 dump(OUT/'wrong-error-investigations.json',investigations);dump(OUT/'process-risks.json',process);save_csv(OUT/'all-raw-missing-markers.csv',missing);save_csv(OUT/'all-status-node-LP-markers.csv',status);save_csv(OUT/'all-uncapped-wall-costs.csv',sorted(walls,key=lambda r:r['raw_wall_delta'],reverse=True));save_csv(OUT/'uncapped-wall-increases-over5s.csv',[r for r in walls if r['raw_wall_delta']>5]);save_csv(OUT/'all-adverse-union.csv',adverse);dump(OUT/'all-adverse-union.json',adverseobjects)
 save_csv(OUT/'prospective9-rows.csv',[bycsv[n] for n in cohort]);dump(OUT/'prospective9-original-records.json',{n:{'csv':bycsv[n],'base_raw':raw[n,'base'],'cand_raw':raw[n,'cand'],'paired_limit_quality':qualitymap.get(n),'adverse_reasons':next((r['reasons'] for r in adverseobjects if r['instance']==n),[])} for n in cohort})
 save_csv(OUT/'gains-losses-and-strict-slowdowns.csv',[{'instance':n,'gained':n in gained,'lost':n in lost,'strict_raw':n in slowraw,'strict_csv':n in slowcsv,**bycsv[n],'base_wall_raw':raw[n,'base']['wall'],'cand_wall_raw':raw[n,'cand']['wall']} for n in sorted(gained|lost|slowraw|slowcsv)])
 # Actual SCIP execution/parsing lives in bench.py; there is no SCIP worker module.
 lock=INTAKE/'build-context/local-scip-deps.lock';recipehash=hashlib.sha256(f'{bench.SOPLEX_REF} {bench.PAPILO_REF}'.encode())
 for f in bench.RECIPES['scip']:recipehash.update(f.encode()+b'\0'+(HROOT/f).read_bytes())
 if lock.exists():recipehash.update(b''.join(l for l in lock.read_bytes().splitlines(keepends=True) if not l.startswith((b'#',b'@'))))
 localrecipe=recipehash.hexdigest()[:12] if lock.exists() else None
 key={'solver':run['solver'],'sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':run['arms']['base']['opts'],'instances':names,'time_limit':run['time_limit'],'workers':run['workers'],'memory_mb':run['memory_mb'],'cpus':run['cpus'],'host':run['host'],'parse':bench.SCIP_PARSE}
 log=(INTAKE/'workflow-log.stdout').read_text();markers={s:len(re.findall(re.escape(s),log,re.I)) for s in ['sharedscalar','LP iterations','primal LP','SCIP Status','out.txt',run['results_recipe']]}
 contract={'status':'PRELIMINARY_UNACCEPTED','measured_harness':HARNESS,'parser':'bench.py parse_scip; SCIP_PARSE=2. This parser records final status, objective, bound, nodes, solver_time; no native LP calls/iterations or separator counters. Progress-table fallback only if no final status; infinity and abs>=1e20 become missing.','execution':'bench.py solve; scip -s work/scip.set -c read INSTANCE -c optimize -c quit; no display statistics command. clean_env forces external thread counts to 1 and supplies scip_deps/lib.','settings':{'limits/time':run['time_limit'],'limits/memory':run['memory_mb'],'lp/threads':1,'parallel/maxnthreads':1,'candidate_extra':run['arms']['cand']['opts']},'hard_wall_limit_seconds':1.5*run['time_limit']+30,'memory_limit':'SCIP limits/memory=16000; no measured RSS or OS-level memory cap claim.','cache_key':key,'cache_key_prefix':hashlib.sha256(json.dumps(key,sort_keys=True).encode()).hexdigest()[:16],'recorded_recipe':run['results_recipe'],'origin_recipe':originrun['results_recipe'],'local_lock_context_recipe':localrecipe,'local_context_recipe_matches_recorded':localrecipe==run['results_recipe'],'recipe_limit':'Recipe source and local lock context preserved. Equality with recorded recipe does not attest remote full runtime dependency closure, current server binaries or transitive runtime. No builds were run.','workflow_marker_counts':markers,'native_evidence_limit':'Only five artifact files and workflow job log are available; server work/*/out.txt is not included. Native LP counters, feature row counts, per-instance activation and root persistence are absent. sharedscalar workflow occurrences are option strings, not activation.','time_interpretation':'Naive host run timestamps are not UTC; workflow Z timestamps are UTC. No invented arm timing boundaries.'}
 dump(OUT/'harness-contract.json',contract)
 dump(OUT/'raw-csv-reconciliation.json',{'status':'PRELIMINARY_UNACCEPTED','fields_checked':len(names)*16,'mismatches':mismatch,'measured_harness_replayed_bytes_equal':equality,'raw_only_strict_slowdowns':sorted(slowraw-slowcsv),'csv_only_strict_slowdowns':sorted(slowcsv-slowraw),'classification_source':binding(HROOT/'bench.py'),'reference':binding(INTAKE/'reference/instancedata.csv')})
 summary={'status':'PRELIMINARY_UNACCEPTED','adverse_union_count':len(adverse),'adverse_reason_counts':dict(collections.Counter(reason for r in adverseobjects for reason in r['reasons'])),'strict_csv_slowdowns':sorted(slowcsv),'strict_raw_slowdowns':sorted(slowraw),'raw_wall_increase_over5s':[r['instance'] for r in walls if r['raw_wall_delta']>5],'wrong_error_names':[r['instance'] for r in investigations],'process_risk_names':[r['instance'] for r in process],'status_transition_counts':dict(collections.Counter(str(raw[n,'base']['status'])+' -> '+str(raw[n,'cand']['status']) for n in names)),'missing_counts':{a:{k:sum(r[k] for r in missing if r['arm']==a) for k in ['status_missing','objective_missing_or_nonfinite','bound_missing_or_nonfinite','nodes_missing_or_nonfinite','solver_time_missing_or_nonfinite','output_tail_present']} for a in ARMS},'native_LP_counters_absent_all_records':True,'feature_activation_absent_all_records':True,'local_source_qualification_only':read_json(INTAKE/'source-packet/ready.json')['native']};dump(OUT/'adverse-summary.json',summary);dump(OUT/'commands.json',commands)
 print(json.dumps({'metrics':metrics,'quality_counts':qcounts,'adverse_summary':summary,'base_identity_checked':True,'report_replay_bytes_equal':equality},indent=2))
if __name__=='__main__':main()
