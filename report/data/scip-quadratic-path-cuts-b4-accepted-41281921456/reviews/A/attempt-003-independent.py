"""Fresh DATA reader. No saved implementation is imported or executed."""
from pathlib import Path
import json, csv, io, math, collections, hashlib, re, datetime
O=Path(__file__).parent; S=O.parent/'DATA-intake-quadratic-path-cuts'
D=O/'attempt-003-independent'; D.mkdir(exist_ok=False)
A=S/'attempt-006-safe-extraction/benchmark'; I=S/'attempt-008-custody'
checks={}; differences=[]
def write(n,x):
 with (D/n).open('x') as f: json.dump(x,f,indent=2,allow_nan=False);f.write('\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def pairs_hook(items):
 d={}
 for k,v in items:
  if k in d: raise ValueError('duplicate JSON key '+k)
  d[k]=v
 return d
def parse(b):return json.loads(b,object_pairs_hook=pairs_hook,parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
def finite(x):
 try: v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tolerance(x):return .000001+.0001*max(1,abs(x))
refs={r['name']:r for r in csv.DictReader((I/'self-archive-members/inputs/instancedata.csv').read_text().splitlines(),delimiter=';')}
raw=(A/'results.jsonl').read_bytes(); lines=raw.splitlines(keepends=True);records=[parse(x) for x in lines]
lookup={(r['name'],r['arm']):r for r in records}; names=sorted({r['name'] for r in records}); arms=('base','cand')
checks['unique_complete']=len(lookup)==len(records)==3218 and len(names)==1609 and all((n,a) in lookup for n in names for a in arms)
checks['original_set']=names==sorted((S/'attempt-007-inputs/pinned/sets/full.txt').read_text().split())
cohort=(I/'prospective.txt').read_text().splitlines(); co=set(cohort)
census=parse((I/'census.json').read_bytes())
lead=[r['name'] for r in census['instances'] if r.get('lead')]
checks['prospective_original']=cohort==lead and len(co)==295 and sha((''.join(n+'\n' for n in lead)).encode())=='eec531a6cc5e783f4cbe8c5f06347928ed0e1919a4d628b3aa1b7e3b160a5e14'
def classification(r,f):
 st=r['status']; killed=r['killed']; p=finite(f.get('primalbound')); d=finite(f.get('dualbound')); o=finite(r['objective']); b=finite(r['bound']); s=-1 if f.get('objsense')=='max' else 1
 if st=='error' or (st is None and not killed):return 'error'
 try: infeasible=s*float(f.get('dualbound'))==math.inf
 except (TypeError,ValueError):infeasible=False
 violation=(st=='infeasible' and p is not None) or (infeasible and o is not None)
 violation=violation or (p is not None and b is not None and s*b-s*p>tolerance(p)) or (d is not None and o is not None and s*d-s*o>tolerance(d))
 if violation:return 'wrong'
 if st=='optimal':
  if p is not None and (o is None or s*o-s*p>tolerance(p)):return 'wrong'
  return 'limit' if killed else ('solved' if p is not None else 'unverified')
 if st=='infeasible':return 'limit' if killed else ('solved' if infeasible else 'unverified')
 return 'limit'
cls={(n,a):classification(lookup[n,a],refs.get(n,{})) for n in names for a in arms}
finished=lambda n,a:cls[n,a] in ('solved','unverified')
def distance(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tolerance(y):return 0.
 if x*y<0:return 1.
 return abs(x-y)/max(abs(x),abs(y))
def direction(x,y,sign):
 if x is None:return 'missing' if y is None else 'better'
 if y is None:return 'worse'
 delta=(y-x)*sign
 return 'better' if delta < -tolerance(x) else ('worse' if delta>tolerance(x) else 'same')
def avail(x,y):return ('missing' if x is None else 'finite')+'->'+('missing' if y is None else 'finite')
def mean(v):return sum(v)/len(v) if v else None
def sgm(v):return math.exp(sum(math.log(1+x) for x in v)/len(v))-1 if v else None
def compare(x,y,path=''):
 if isinstance(x,dict) and isinstance(y,dict):
  if set(x)!=set(y):differences.append({'path':path,'keys_expected':sorted(x),'keys_actual':sorted(y)})
  for k in x.keys()&y.keys():compare(x[k],y[k],path+'/'+str(k))
 elif isinstance(x,list) and isinstance(y,list):
  if len(x)!=len(y):differences.append({'path':path,'lengths':[len(x),len(y)]})
  for k,(a,b) in enumerate(zip(x,y)):compare(a,b,path+'/'+str(k))
 elif isinstance(x,float) and isinstance(y,(float,int)) and math.isclose(x,y,rel_tol=1e-13,abs_tol=1e-13):pass
 elif x!=y:differences.append({'path':path,'expected':x,'actual':y})
P=[]
for n in names:
 b,c=(lookup[n,a] for a in arms); f=refs.get(n,{});sgn=-1 if f.get('objsense')=='max' else 1
 p={'name':n,'cohort':n in co,'BASE':b,'CAND':c,'reference':f,'sense':f.get('objsense','min'),'BASE_class':cls[n,'base'],'CAND_class':cls[n,'cand']}
 p.update(charged_BASE=b['wall'] if finished(n,'base') else 60.,charged_CAND=c['wall'] if finished(n,'cand') else 60.,wall_delta=c['wall']-b['wall'],wall_ratio=c['wall']/b['wall'])
 p['charged_delta']=p['charged_CAND']-p['charged_BASE']
 for label,key,sign in [('incumbent','objective',sgn),('bound','bound',-sgn)]:
  x,y=finite(b[key]),finite(c[key]);p[label+'_change']=direction(x,y,sign);p[label+'_availability']=avail(x,y);p[label+'_BASE_relative_tolerance']=None if x is None else tolerance(x)
 p['changed_raw_fields']=[k for k in sorted(b.keys()|c.keys()) if k!='arm' and (k not in b or k not in c or b[k]!=c[k])]
 for a,r in zip(arms,[b,c]):
  x,y=finite(r['objective']),finite(r['bound']);pb,db=finite(f.get('primalbound')),finite(f.get('dualbound'))
  for field,u,v in [('final_gap',x,y),('primal_reference_gap',x,pb),('dual_reference_primal_gap',y,pb),('supplemental_dual_reference_dual_gap',y,db)]:p[a+'_'+field]=None if field!='final_gap' and v is None else distance(u,v)
 P.append(p)
for n in ['all-pairs','full-endpoints','paired-limits','neither-finished','positive-wall-cost','wall-cost-over5s','charged-cost-over5s','severe-slowdowns','quality-adverse-union','exceptions','finish-gains','finish-losses','status-kill-rc-changes','nonclock-changes','cohort-endpoints','complement-endpoints']:
 predicates={'all-pairs':lambda p:True,'full-endpoints':lambda p:True,'paired-limits':lambda p:p['BASE_class']==p['CAND_class']=='limit','neither-finished':lambda p:not finished(p['name'],'base') and not finished(p['name'],'cand'),'positive-wall-cost':lambda p:p['wall_delta']>0,'wall-cost-over5s':lambda p:p['wall_delta']>5,'charged-cost-over5s':lambda p:p['charged_delta']>5,'severe-slowdowns':lambda p:p['wall_delta']>5 and p['wall_ratio']>2,'quality-adverse-union':lambda p:'worse' in (p['incumbent_change'],p['bound_change']),'exceptions':lambda p:p['BASE_class'] in ('wrong','error') or p['CAND_class'] in ('wrong','error') or p['BASE']['killed'] or p['CAND']['killed'],'finish-gains':lambda p:not finished(p['name'],'base') and finished(p['name'],'cand'),'finish-losses':lambda p:finished(p['name'],'base') and not finished(p['name'],'cand'),'status-kill-rc-changes':lambda p:any(k in p['changed_raw_fields'] for k in ('status','killed','rc')),'nonclock-changes':lambda p:any(k not in ('wall','solver_time') for k in p['changed_raw_fields']),'cohort-endpoints':lambda p:p['cohort'],'complement-endpoints':lambda p:not p['cohort']}
 pp=[p for p in P if predicates[n](p)];actual=[parse(x) for x in (S/'attempt-009-calculation/tables'/f'{n}.jsonl').read_bytes().splitlines()]
 compare(pp,actual,'tables/'+n)
 if n in ('all-pairs','positive-wall-cost','quality-adverse-union','exceptions'):
  with (D/(n+'.jsonl')).open('x') as out:
   for p in pp:out.write(json.dumps(p,sort_keys=True)+'\n')
# Reconstruct CSV with exact CRLF and all original fields from genuine raw records.
original=list(csv.DictReader(io.StringIO((A/'instances.csv').read_text(),newline=''))); rows=[];csv_by={r['instance']:r for r in original}
for n in names:
 f=refs[n];r={'instance':n,'ref_primal':f.get('primalbound'),'ref_dual':f.get('dualbound')}
 for a in arms:
  v=lookup[n,a];r.update({a+'_class':cls[n,a],a+'_status':v['status'],a+'_time':round(v['wall'],2),a+'_objective':v['objective'],a+'_bound':v['bound'],a+'_gap':round(distance(finite(v['objective']),finite(v['bound'])),6) if cls[n,a]=='limit' else None,a+'_nodes':v['nodes']})
 rows.append(r)
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(original[0]));w.writeheader();w.writerows(rows);cb=buf.getvalue().encode()
checks['CSV_byte_exact']=cb==(A/'instances.csv').read_bytes();(D/'instances-recomputed.csv').write_bytes(cb)
# BASE objects, original bytes and reference CSV first, before recommendations.
base=b''.join(l for l in lines if parse(l)['arm']=='base'); selfraw=(I/'self/results.jsonl').read_bytes();selfbase=b''.join(l for l in selfraw.splitlines(keepends=True) if parse(l)['arm']=='base')
checks['BASE_original_LF_equal']=base==selfbase
checks['BASE_original_objects_equal']={r['name']:r for r in records if r['arm']=='base'}=={r['name']:r for r in map(parse,selfraw.splitlines()) if r['arm']=='base'}
canonical=b''.join((json.dumps(lookup[n,'base'],sort_keys=True,separators=(',',':'))+'\n').encode() for n in names)
basecols=[k for k in original[0] if k in ('instance','ref_primal','ref_dual') or k.startswith('base_')];b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=basecols);w.writeheader();w.writerows({k:r[k] for k in basecols} for r in original)
golden=[sha(canonical),sha(base),sha(b.getvalue().encode())]
checks['BASE_three_golden']=golden==['836656d868ea40e56ae7ce7eca631372bb0a1f292aa6047b78f525537ef696dc','5776632c68f369a912047dd8947fb388078e987c8c87dad82dfe6f63374d43d6','855f2e22737ab8e486e6909c69ab3c770b09b4c66082ed93b796a9288bf4b4a7']
run=parse((A/'run.json').read_bytes());selfrun=parse((I/'self/run.json').read_bytes());checks['BASE_origin']=run['base_reused_from']=={'run':selfrun['dir'],'measured':selfrun['finished']}
key={k:run[k] for k in ('solver','time_limit','workers','memory_mb','cpus','host')};key.update(sha=run['arms']['base']['sha'],recipe=run['results_recipe'],opts=run['arms']['base']['opts'],instances=names,parse=2)
write('BASE-binding.json',{'golden':golden,'origin':run['base_reused_from'],'key':key,'cache_id':sha(json.dumps(key,sort_keys=True).encode())[:16],'checks':{k:v for k,v in checks.items() if k.startswith('BASE')}})
groups={'full':names,'cohort':[n for n in names if n in co],'complement':[n for n in names if n not in co]}
def metrics(ns,value):
 vv=[[value(n,a) for n in ns] for a in arms];m=list(map(mean,vv));g=list(map(sgm,vv))
 return {'n':len(ns),'BASE_mean':m[0],'CAND_mean':m[1],'mean_ratio':m[1]/m[0] if m[0] else None,'BASE_SGM':g[0],'CAND_SGM':g[1],'SGM_ratio':g[1]/g[0] if g[0] else None}
views={};qualities={};gapmeans={}
for group,ns in groups.items():
 for mode in ('raw','originalCSV'):
  wall=lambda n,a:lookup[n,a]['wall'] if mode=='raw' else float(csv_by[n][a+'_time'])
  charge=lambda n,a:wall(n,a) if finished(n,a) else 60.
  common=[n for n in ns if finished(n,'base') and finished(n,'cand')];gained=[n for n in ns if not finished(n,'base') and finished(n,'cand')];lost=[n for n in ns if finished(n,'base') and not finished(n,'cand')]
  v={'n':len(ns),'classes':{c:[sum(cls[n,a]==c for n in ns) for a in arms] for c in ('solved','unverified','limit','wrong','error')},'class_transitions':dict(collections.Counter(cls[n,'base']+'->'+cls[n,'cand'] for n in ns)),'common_finished':common,'gained':gained,'lost':lost}
  for label,nn,arm in [('gains',gained,'cand'),('losses',lost,'base')]:
   v['borderline_'+label]=[n for n in nn if lookup[n,arm]['wall']>55];v['clear_'+label]=[n for n in nn if lookup[n,arm]['wall']<=55]
  v.update(all_charged=metrics(ns,charge),all_wall=metrics(ns,wall),common_finished_time=metrics(common,wall),finished_arm_levels={a:{'n':sum(finished(n,a) for n in ns),'mean':mean([wall(n,a) for n in ns if finished(n,a)]),'SGM':sgm([wall(n,a) for n in ns if finished(n,a)])} for a in arms})
  views[group+'/'+mode]=v
 pop=[p for p in P if p['name'] in set(ns)]
 for context,pp in [('all',pop),('paired-limit',[p for p in pop if p['BASE_class']==p['CAND_class']=='limit']),('neither-finished',[p for p in pop if not finished(p['name'],'base') and not finished(p['name'],'cand')])]:
  q={'n':len(pp),'with_reference_primal':sum(p['base_primal_reference_gap'] is not None for p in pp),'with_reference_dual':sum(p['base_supplemental_dual_reference_dual_gap'] is not None for p in pp)}
  for label in ('incumbent','bound'):
   q[label+'_change']={v:sum(p[label+'_change']==v for p in pp) for v in ('better','worse','same','missing')};q[label+'_availability']=dict(collections.Counter(p[label+'_availability'] for p in pp));q[label+'_adverse_names']=[p['name'] for p in pp if p[label+'_change']=='worse']
  q['adverse_overlap']=[p['name'] for p in pp if p['incumbent_change']==p['bound_change']=='worse'];q['adverse_union']=[p['name'] for p in pp if 'worse' in (p['incumbent_change'],p['bound_change'])]
  for field in ('final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap'):
   q[field]={a:{'n':sum(p[a+'_'+field] is not None for p in pp),'mean':mean([p[a+'_'+field] for p in pp if p[a+'_'+field] is not None])} for a in arms}
  qualities[group+'/'+context]=q
 gapmeans[group]={}
 for a in arms:
  vv=[float(csv_by[n][a+'_gap']) for n in ns if csv_by[n][a+'_gap']!=''];gapmeans[group][a]={'displayed_gap_nonblank_n':len(vv),'displayed_gap_mean':mean(vv),'blank_n':len(ns)-len(vv)}
 # All expanded originalCSV/precise CSV/readable endpoints, including every reference and missing marker.
 for suffix in ('originalCSV-endpoints.csv','raw-endpoints.csv'):
  f=S/'attempt-014-completeness'/f'{group}-{suffix}'; rr=list(csv.DictReader(f.open(newline='')))
  exp=[]
  for p in pop:
   n=p['name']
   if suffix.startswith('originalCSV'):exp.append(csv_by[n]);continue
   r={'instance':n,'cohort':str(p['cohort']),'objective_sense':p['sense'],'reference_primal':p['reference'].get('primalbound'),'reference_dual':p['reference'].get('dualbound')}
   for k in ('incumbent_change','bound_change','incumbent_availability','bound_availability'):r[k]=p[k]
   for a in arms:
    for k in ('status','rc','killed','cpu','wall','solver_time','objective','bound','nodes'):r[a+'_'+k]=lookup[n,a].get(k)
    r[a+'_class']=cls[n,a];r[a+'_charged_seconds']=p['charged_BASE' if a=='base' else 'charged_CAND']
    for k in ('final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap'):r[a+'_'+k]=p[a+'_'+k]
   exp.append({k:'' if v is None else str(v) for k,v in r.items()})
  compare(exp,rr,'expanded/'+group+'/'+suffix)
 md=(S/'attempt-014-completeness'/f'{group}-complete-endpoints.md').read_text().splitlines()[2:]
 expected=[]
 for p in pop:
  vals=[p['name'],str(p['cohort']),p['sense'],p['reference'].get('primalbound')+' / '+p['reference'].get('dualbound')]
  for a in arms:vals.append('; '.join(str(x) for x in [cls[p['name'],a]]+[lookup[p['name'],a].get(k) for k in ('status','rc','killed','wall','solver_time','objective','bound','nodes')]+[p[a+'_final_gap']]))
  vals.append(p['incumbent_change']+'; '+p['bound_change']);expected.append('|'+('|'.join(vals))+'|')
 compare(expected,md,'expanded/'+group+'/complete-md')
for k,v in views.items():
 # Validate the author's per-population flag as printed, then compute the actual full/cohort protocol predicate independently below.
 ratio=v['all_charged']['SGM_ratio'];net=len(v['gained'])-len(v['lost']);v['numerical_default_ON_threshold']=(net>0 and ratio<=1.01) or (net>=0 and ratio<=.98 and ratio<=1.01)
compare(views,parse((S/'attempt-009-calculation/views.json').read_bytes()),'views')
compare(qualities,parse((S/'attempt-009-calculation/quality.json').read_bytes()),'quality')
compare(gapmeans,parse((S/'attempt-014-completeness/originalCSV-gap-means.json').read_bytes()),'CSV-gap-means')
write('views.json',views);write('quality.json',qualities)
q=qualities['full/paired-limit'];v=views['full/raw']
summary={'names':len(names),'wrong':[n for n in names if any(cls[n,a]=='wrong' for a in arms)],'gained':v['gained'],'lost':v['lost'],'classes':v['classes'],'killed':[sum(lookup[n,a]['killed'] for n in names) for a in arms],'sgm':[v['all_charged']['BASE_SGM'],v['all_charged']['CAND_SGM']],'limits':{'instances':q['n'],'with_reference':q['with_reference_primal'],'incumbents':[sum(lookup[p['name'],a]['objective'] is not None for p in P if p['BASE_class']==p['CAND_class']=='limit') for a in arms],'final_gap':[q['final_gap'][a]['mean'] for a in arms],'primal_gap':[q['primal_reference_gap'][a]['mean'] for a in arms],'dual_gap':[q['dual_reference_primal_gap'][a]['mean'] for a in arms],'incumbent_change':q['incumbent_change'],'bound_change':q['bound_change']}}
compare(summary,parse((A/'summary.json').read_bytes()),'original-summary');checks['summary_byte_exact']=json.dumps(summary,indent=1).encode()==(A/'summary.json').read_bytes()
write('summary.json',summary)
fields={}
for k in sorted(set().union(*(r.keys() for r in records))):
 def category(r):
  if k not in r:return 'absent'
  x=r[k]
  if x is None:return 'null'
  if isinstance(x,bool):return 'bool'
  if isinstance(x,(float,int)):return 'finite_zero' if x==0 else ('finite_nonzero' if math.isfinite(x) else 'nonfinite')
  return type(x).__name__
 fields[k]=dict(collections.Counter(category(r) for r in records))
compare(fields,parse((S/'attempt-009-calculation/fields.json').read_bytes())['field_categories'],'fields')
write('field-census.json',fields)
# Complete original workflow parsed freshly. Every log line is read, preserved original remains authoritative.
log=(S/'attempt-006-safe-extraction/logs/0_bench.txt').read_text(encoding='utf-8-sig');logs=log.splitlines();progress=[]
for l in logs:
 m=re.match(r'(\S+) \[(\d+)/(\d+)\] (\S+) (\w+): (.*?) ([\d.]+)s$',l)
 if m:
  stamp,k,total,n,a,st,wall=m.groups();progress.append(n)
  if a!='cand' or st!=str(lookup[n,a]['status']) or wall!=format(lookup[n,a]['wall'],'.1f') or int(k)!=len(progress) or total!='1609':differences.append({'workflow_progress':l})
checks['all_progress']=len(progress)==len(set(progress))==1609 and sorted(progress)==names
stripped=[re.sub(r'^\S+Z ','',l) for l in logs];start=next(i for i,l in enumerate(stripped) if l.startswith('## scip benchmark:'));report=(A/'report.md').read_text();export='\n'.join(stripped[start:start+len(report.splitlines())])+'\n';checks['complete_exported_report']=export==report
for r in rows:
 line='| '+' | '.join(str(r[k]) for k in ('instance','base_class','cand_class','base_time','cand_time','base_objective','cand_objective'))+' |'
 if line not in report.splitlines():differences.append({'original_report_row':r['instance']})
checks['original_report_SGM']=f"{summary['sgm'][0]:.2f} s → {summary['sgm'][1]:.2f} s, ratio **{summary['sgm'][1]/summary['sgm'][0]:.3f}**" in report
catalog=parse((S/'attempt-002-artifact-catalog/body').read_bytes())['artifacts'][0];checks['catalog_upload_digest']=catalog['digest']=='sha256:'+sha((S/'attempt-005-benchmark-zip/body').read_bytes()) and sha((S/'attempt-005-benchmark-zip/body').read_bytes()) in log
numeric={}
for mode in ('raw','originalCSV'):
 f=views['full/'+mode];c=views['cohort/'+mode];net=len(f['gained'])-len(f['lost']);fr=f['all_charged']['SGM_ratio'];cr=c['all_charged']['SGM_ratio']
 numeric[mode]={'net':net,'full_ratio':fr,'cohort_ratio':cr,'full_le_1_01':fr<=1.01,'positive_net':net>0,'nonnegative_net':net>=0,'full_le_0_98':fr<=.98,'cohort_le_0_98':cr<=.98,'ON_numeric_predicate':fr<=1.01 and ((net>0) or (net>=0 and (fr<=.98 or cr<=.98)))}
write('numerical-predicates.json',numeric)
costs={g:{'positive':[p['name'] for p in P if p['name'] in ns and p['wall_delta']>0],'over5':[p['name'] for p in P if p['name'] in ns and p['wall_delta']>5],'severe':[p['name'] for p in P if p['name'] in ns and p['wall_delta']>5 and p['wall_ratio']>2]} for g,ns in groups.items()};write('costs.json',costs)
write('reconciliation.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'differences':differences,'pair_count':len(P),'cohort_count':len(co),'original_csv_CRLF':(A/'instances.csv').read_bytes().count(b'\r\n'),'all_saved_programs_data_only':True})
print(json.dumps({'checks':checks,'difference_count':len(differences),'first_differences':differences[:4],'numeric':numeric,'cost_counts':{g:{k:len(v) for k,v in x.items()} for g,x in costs.items()}},indent=2))
