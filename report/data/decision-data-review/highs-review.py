import csv,json,math
from collections import Counter
from pathlib import Path
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report')
P=R/'data/discopt-highs-node-lp-v2/40526250898'
noise=list(csv.DictReader((R/'data/discopt-baseline/40441271447/instances.csv').open()))
rows=list(csv.DictReader((P/'instances.csv').open()))
names=(R/'data/discopt-highs-node-lp-v2/declaration/affected.txt').read_text().splitlines()
assert len(names)==1609 and len(set(names))==1609
refs={r['name']:r for r in csv.DictReader(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open(),delimiter=';')}
F={'solved','unverified'}
def num(s):
 try:v=float(s)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def minimize(name,value):return -value if value is not None and refs[name]['objsense']=='max' else value
def sgm(v):return math.exp(math.fsum(math.log1p(x) for x in v)/len(v))-1 if v else None
def metric(rs):
 both=[r for r in rs if all(r[a+'_class'] in F for a in ('base','cand'))]
 gained=[r for r in rs if r['base_class'] not in F and r['cand_class'] in F]
 lost=[r for r in rs if r['base_class'] in F and r['cand_class'] not in F]
 full=[sgm([float(r[a+'_time']) if r[a+'_class'] in F else 60 for r in rs]) for a in ('base','cand')]
 common=[sgm([float(r[a+'_time']) for r in both]) for a in ('base','cand')]
 return dict(n=len(rs),classes={a:dict(Counter(r[a+'_class'] for r in rs)) for a in ('base','cand')},finished=[sum(r[a+'_class'] in F for r in rs) for a in ('base','cand')],gained=[r['instance'] for r in gained],lost=[r['instance'] for r in lost],borderline=[r['instance'] for r in gained+lost if any(r[a+'_class'] in F and float(r[a+'_time'])>55 for a in ('base','cand'))],sgm=full,sgm_ratio=full[1]/full[0],common_n=len(both),common_sgm=common,common_ratio=common[1]/common[0],large_slowdowns=[r for r in rs if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5],wrong=[r for r in rs if 'wrong' in (r['base_class'],r['cand_class'])])
def gap(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=tol(b):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def pair_counts(pairs,higher=False):
 out=Counter()
 for b,c in pairs:
  if b is None and c is None:out['missing']+=1
  elif b is None:out['better']+=1
  elif c is None:out['worse']+=1
  elif abs(c-b)<=tol(b):out['same']+=1
  elif (c>b)==higher:out['better']+=1
  else:out['worse']+=1
 return dict(out)
def limits(rs):
 rs=[r for r in rs if r['base_class']==r['cand_class']=='limit']; known=[r for r in rs if num(r['ref_primal']) is not None]
 objs={a:[minimize(r['instance'],num(r[a+'_objective'])) for r in rs] for a in ('base','cand')}
 bnds={a:[minimize(r['instance'],num(r[a+'_bound'])) for r in rs] for a in ('base','cand')}
 def mean(v):return math.fsum(v)/len(v) if v else None
 return dict(instances=len(rs),with_reference=len(known),incumbents=[sum(x is not None for x in objs[a]) for a in ('base','cand')],incumbent_change=pair_counts(zip(objs['base'],objs['cand'])),bound_change=pair_counts(zip(bnds['base'],bnds['cand']),True),final_gap=[mean([gap(o,b) for o,b in zip(objs[a],bnds[a])]) for a in ('base','cand')],primal_gap=[mean([gap(minimize(r['instance'],num(r[a+'_objective'])),minimize(r['instance'],num(r['ref_primal']))) for r in known]) for a in ('base','cand')],dual_gap=[mean([gap(minimize(r['instance'],num(r[a+'_bound'])),minimize(r['instance'],num(r['ref_primal']))) for r in known]) for a in ('base','cand')])
by={r['instance']:r for r in rows}; nb={r['instance']:r for r in noise}
assert len(by)==len(rows)==1609
out={'metadata':json.loads((P/'run.json').read_text()),'full':metric(rows),'affected':metric([by[n] for n in names]),'noise_full':metric(noise),'noise_affected':metric([nb[n] for n in names]),'limits':limits(rows),'noise_limits':limits(noise),'affected_rows':[by[n] for n in names],'noise_affected_rows':[nb[n] for n in names],'all_base_fields_match_noise':all(all(r[k]==nb[r['instance']][k] for k in r if k.startswith('base_')) for r in rows)}
out['exact_field_differences_finished']={k:[r for r in rows if r['base_class'] in F and r['cand_class'] in F and r['base_'+k]!=r['cand_'+k]] for k in ('status','objective','bound','nodes')}
out['material_objective_bound_changes_finished']={k:[r for r in rows if r['base_class'] in F and r['cand_class'] in F and num(r['base_'+k]) is not None and num(r['cand_'+k]) is not None and abs(float(r['cand_'+k])-float(r['base_'+k]))>tol(float(r['base_'+k]))] for k in ('objective','bound')}
anomalies=[]
for r in rows:
 for arm in ('base','cand'):
  n=r['instance']; obj=minimize(n,num(r[arm+'_objective'])); bnd=minimize(n,num(r[arm+'_bound'])); pb=minimize(n,num(r['ref_primal'])); db=minimize(n,num(r['ref_dual']))
  reasons=[]
  if obj is not None and bnd is not None and bnd>obj+tol(obj): reasons.append('dual exceeds incumbent')
  if pb is not None and bnd is not None and bnd>pb+tol(pb): reasons.append('dual excludes known feasible value')
  if db is not None and obj is not None and obj<db-tol(db): reasons.append('incumbent beats known bound')
  if r[arm+'_status']=='optimal' and pb is not None and (obj is None or obj>pb+tol(pb)): reasons.append('claimed optimum worse than known feasible value')
  if r[arm+'_status']=='infeasible' and pb is not None: reasons.append('infeasible despite known feasible value')
  if reasons:anomalies.append(dict(instance=n,arm=arm,reasons=reasons,row=r))
out['objective_bound_anomalies_beyond_tolerance']=anomalies
inversions=[]
for row in rows:
 for arm in ('base','cand'):
  obj=minimize(row['instance'],num(row[arm+'_objective'])); bnd=minimize(row['instance'],num(row[arm+'_bound']))
  if obj is not None and bnd is not None and bnd>obj:
   inversions.append(dict(instance=row['instance'],arm=arm,gap_inversion=bnd-obj,objective=num(row[arm+'_objective']),bound=num(row[arm+'_bound'])))
out['strict_dual_primal_inversions']=inversions
out['noise_for_gains_and_slowdowns']={name:nb[name] for name in set(out['full']['gained'])|{r['instance'] for r in out['full']['large_slowdowns']}}
out['large_slowdowns_common_finished']=[r for r in out['full']['large_slowdowns'] if r['base_class'] in F and r['cand_class'] in F]
out['affected_equals_full']=set(names)==set(by)
shared_limit_names={r['instance'] for r in rows if r['base_class']==r['cand_class']=='limit'}
out['noise_limits_same_candidate_cohort']=limits([r for r in noise if r['instance'] in shared_limit_names])
expected=dict(solver='discopt',set='full',time_limit=60.0,workers=48,memory_mb=16000,results_recipe='c83b22f43a69')
assert all(out['metadata'][key]==value for key,value in expected.items())
assert out['metadata']['arms']['cand']['sha']=='1e36857ba96807ac8d025385532cb2fb89ee3278'
assert out['metadata']['arms']['cand']['opts']=={'DISCOPT_NATIVE_LP':'highs'}
assert out['metadata']['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert out['metadata']['arms']['base']['opts']=={}
assert out['metadata']['base_reused_from']['run'].endswith('/40441271447-discopt-full')
out['metadata_validation']='PASS'

Path('/home/sgusev/work/minlp-campaign/report-data-review-highs.json').write_text(json.dumps(out,indent=2)+'\n')
for k in ('full','affected','noise_full','noise_affected','limits','noise_limits','all_base_fields_match_noise','material_objective_bound_changes_finished','objective_bound_anomalies_beyond_tolerance'):print(k,json.dumps(out[k],indent=2))
print('slowdown noise rows',json.dumps([nb[r['instance']] for r in out['full']['large_slowdowns']],indent=2))
print('gain rows',json.dumps([by[n] for n in out['full']['gained']],indent=2))
print('exact field differences counts',{k:len(v) for k,v in out['exact_field_differences_finished'].items()})
