"""New portable stdlib arithmetic; reads frozen data only, never saved code.
Usage: python reconstruct.py EVIDENCE_ROOT OUTPUT_JSON
"""
from pathlib import Path
import collections,csv,hashlib,json,math,sys
D=Path(sys.argv[1]);out=Path(sys.argv[2]);I=D/'intake';A=I/'inputs/J/extracted/bench-41167673425'
def finite(v):
 try:x=float(v)
 except (TypeError,ValueError):return None
 return x if math.isfinite(x) else None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def gap(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tol(y):return 0.
 return 1. if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def sgm(v):return math.exp(sum(math.log(x+1) for x in v)/len(v))-1
refs={r['name']:r for r in csv.DictReader((I/'inputs/reference/instancedata.csv').open(),delimiter=';')}
rawlines=(A/'results.jsonl').read_text().splitlines();raw=[json.loads(l) for l in rawlines];rows={(r['name'],r['arm']):r for r in raw}
csvs=list(csv.DictReader((A/'instances.csv').open()));names=[r['instance'] for r in csvs]
assert len(raw)==len(rows)==3218 and len(names)==len(set(names))==1609
classes={};wrong={};quality=[]
for n in names:
 f=refs[n];sense=-1 if f['objsense']=='max' else 1;p=finite(f['primalbound']);d=finite(f['dualbound'])
 for a in ['base','cand']:
  r=rows[n,a];o=finite(r['objective']);b=finite(r['bound']);st=r['status'];kill=r['killed']
  try:infeasible_ref=sense*float(f['dualbound'])==math.inf
  except (TypeError,ValueError):infeasible_ref=False
  reasons=[]
  if st=='infeasible' and p is not None:reasons.append('infeasible_despite_reference_feasible')
  if infeasible_ref and o is not None:reasons.append('objective_despite_reference_infeasible')
  if p is not None and b is not None and sense*b>sense*p+tol(p):reasons.append('bound_beyond_reference_primal')
  if d is not None and o is not None and sense*o<sense*d-tol(d):reasons.append('objective_beyond_reference_dual')
  if st=='optimal' and p is not None and (o is None or sense*o>sense*p+tol(p)):reasons.append('optimal_objective_worse_than_reference_primal')
  if st=='error' or (st is None and not kill):c='error'
  elif reasons:c='wrong'
  elif st=='optimal':c='limit' if kill else 'unverified' if p is None else 'solved'
  elif st=='infeasible':c='limit' if kill else 'solved' if infeasible_ref else 'unverified'
  else:c='limit'
  classes[n,a]=c;wrong[n,a]=reasons
  row=csvs[names.index(n)]
  assert c==row[a+'_class'] and row[a+'_time']==str(round(r['wall'],2))
  if c=='limit':assert float(row[a+'_gap'])==round(gap(o,b),6)
  assert row['ref_primal']==f['primalbound'] and row['ref_dual']==f['dualbound']
 if all(classes[n,a]=='limit' for a in ['base','cand']):
  q={'instance':n,'finite_reference':p is not None}
  for a in ['base','cand']:
   r=rows[n,a];o=finite(r['objective']);b=finite(r['bound'])
   q[a]={'final_gap':gap(o,b),'primal_gap':None if p is None else gap(None if o is None else sense*o,sense*p),'dual_gap':None if p is None else gap(None if b is None else sense*b,sense*p)}
  quality.append(q)
counts={a:dict(collections.Counter(classes[n,a] for n in names)) for a in ['base','cand']};finished=[n for n in names if all(classes[n,a] in {'solved','unverified'} for a in ['base','cand'])]
metrics={}
for pop,ns in [('full',names),('finished',finished)]:
 for clock in ['raw','csv']:
  v=[sgm([rows[n,a]['wall'] if clock=='raw' and classes[n,a] in {'solved','unverified'} else float(csvs[names.index(n)][a+'_time']) if classes[n,a] in {'solved','unverified'} else 60 for n in ns]) for a in ['base','cand']]
  metrics[pop+'_'+clock]={'n':len(ns),'base_sgm':v[0],'cand_sgm':v[1],'ratio':v[1]/v[0]}
assert metrics==json.loads((D/'new-calculation/metrics.json').read_bytes())
known=[q for q in quality if q['finite_reference']];assert len(quality)==800 and len(known)==757
means={k:[sum(q[a][k] for q in (quality if k=='final_gap' else known))/len(quality if k=='final_gap' else known) for a in ['base','cand']] for k in ['final_gap','primal_gap','dual_gap']}
summary=json.loads((A/'summary.json').read_bytes());assert all(summary['limits'][k]==v for k,v in means.items())
assert summary['classes']=={c:[counts[a].get(c,0) for a in ['base','cand']] for c in summary['classes']}
old=(I/'inputs/AB5-self/results.jsonl').read_text().splitlines();assert [l for l in old if json.loads(l)['arm']=='base']==[l for l in rawlines if json.loads(l)['arm']=='base']
assert [n for n in names if classes[n,'base']=='wrong']==summary['wrong']
result={'pairs':1609,'raw_arms':3218,'finished_pairs':len(finished),'classes':counts,'metrics':metrics,'limit_pairs':800,'finite_reference_denominator':757,'quality_means':means,'BASE_raw_lines_equal_old_own_BASE':True,'wrong_flags_retained':summary['wrong'],'saved_program_execution':False,'official_DATA_vote':False}
out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('Complete data-only reconstruction passed from',D)
