import csv,json,math
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[2]
F={'solved','unverified'}
rows=list(csv.DictReader((root/'data/discopt-diagonal-attainment/40457775266/instances.csv').open()))
noise=list(csv.DictReader((root/'data/discopt-baseline/40441271447/instances.csv').open()))
meta=json.loads((root/'data/discopt-diagonal-attainment/40457775266/run.json').read_text())
refs={r['name']:r for r in csv.DictReader(Path(__file__).with_name('objective-senses.csv').open(),delimiter=';')}

def sgm(v): return math.exp(math.fsum(math.log1p(x) for x in v)/len(v))-1 if v else None

def metrics(rs):
 both=[r for r in rs if all(r[a+'_class'] in F for a in ('base','cand'))]
 gain=[r for r in rs if r['cand_class'] in F and r['base_class'] not in F]
 lost=[r for r in rs if r['base_class'] in F and r['cand_class'] not in F]
 allm=[sgm([float(r[a+'_time']) if r[a+'_class'] in F else 60 for r in rs]) for a in ('base','cand')]
 bothm=[sgm([float(r[a+'_time']) for r in both]) for a in ('base','cand')]
 return dict(instances=len(rs),classes={a:dict(Counter(r[a+'_class'] for r in rs)) for a in ('base','cand')},finished={a:sum(r[a+'_class'] in F for r in rs) for a in ('base','cand')},gained=[r['instance'] for r in gain],lost=[r['instance'] for r in lost],borderline=[r['instance'] for r in gain+lost if any(r[a+'_class'] in F and float(r[a+'_time'])>55 for a in ('base','cand'))],sgm=allm,sgm_ratio=allm[1]/allm[0],both_finished=len(both),both_sgm=bothm,both_sgm_ratio=bothm[1]/bothm[0],large_slowdowns_all=[r['instance'] for r in rs if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5],wrong=[r for r in rs if 'wrong' in (r['base_class'],r['cand_class'])])

def num(v):
 try:x=float(v)
 except (TypeError,ValueError):return None
 return x if math.isfinite(x) else None

def tol(v):return 1e-6+1e-4*max(1,abs(v))

def gap(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=tol(b):return 0.0
 return 1 if a*b<0 else abs(a-b)/max(abs(a),abs(b))

def sense(name,x):
 if x is None:return x
 return -x if refs[name]['objsense']=='max' else x

def changes(pairs,higher=False):
 c=Counter()
 for b,a in pairs:
  if b is None and a is None:c['missing']+=1
  elif b is None:c['better']+=1
  elif a is None:c['worse']+=1
  elif abs(a-b)<=tol(b):c['same']+=1
  elif (a>b)==higher:c['better']+=1
  else:c['worse']+=1
 return dict(c)

def limdiag(rs):
 rs=[r for r in rs if r['base_class']==r['cand_class']=='limit']
 known=[r for r in rs if num(r['ref_primal']) is not None]
 obj={a:[sense(r['instance'],num(r[a+'_objective'])) for r in rs] for a in ('base','cand')}
 bound={a:[sense(r['instance'],num(r[a+'_bound'])) for r in rs] for a in ('base','cand')}
 def mean(v):return math.fsum(v)/len(v)
 return dict(instances=len(rs),with_reference=len(known),incumbents=[sum(x is not None for x in obj[a]) for a in ('base','cand')],incumbent_change=changes(zip(obj['base'],obj['cand'])),bound_change=changes(zip(bound['base'],bound['cand']),True),final_gap=[mean([gap(o,b) for o,b in zip(obj[a],bound[a])]) for a in ('base','cand')],primal_gap=[mean([gap(sense(r['instance'],num(r[a+'_objective'])),sense(r['instance'],num(r['ref_primal']))) for r in known]) for a in ('base','cand')],dual_gap=[mean([gap(sense(r['instance'],num(r[a+'_bound'])),sense(r['instance'],num(r['ref_primal']))) for r in known]) for a in ('base','cand')])
nb={r['instance']:r for r in noise}
r=next(r for r in rows if r['instance']=='nvs09'); n=nb['nvs09']
out=dict(metadata=meta,full=metrics(rows),noise_full=metrics(noise),unaffected=metrics([r for r in rows if r['instance']!='nvs09']),affected=r,noise_affected=n,limits=limdiag(rows),noise_limits=limdiag(noise),all_base_fields_match_noise=all(all(r[k]==nb[r['instance']][k] for k in r if k.startswith('base_')) for r in rows),target_raw_speedup=float(r['base_time'])/float(r['cand_time']),target_saving_seconds=float(r['base_time'])-float(r['cand_time']))
(Path(__file__).resolve().parents[2]/'data/report-calculator/report-data-review-diagonal.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
