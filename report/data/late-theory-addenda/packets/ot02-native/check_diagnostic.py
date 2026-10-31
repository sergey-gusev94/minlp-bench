"""Replay fresh captures only; no frozen checker or native execution."""
from pathlib import Path
import json,copy,itertools,time,hashlib
from fractions import Fraction as F
import diagnostic as d
P=Path(__file__).resolve().parent

def run():
 outputs=[];models={}
 def check(name,fun):
  t=time.perf_counter()
  try:fun()
  except d.Refuse as e:
   outputs.append({'case':name,'status':'REFUSED','reason':str(e),'wall_s':time.perf_counter()-t});return
  raise AssertionError('unsafe source accepted: '+name)
 for sol in ['discopt','scip']:
  raw=json.loads((P/f'raw/{sol}-original.json').read_text());vs,rs,obj,sense,_=d.from_raw(raw,sol);models[sol]=(vs,rs,obj,sense)
  S=d.recognize(vs,rs,obj,sense);C=d.caps(S);saved=json.loads((P/f'certificates/{sol}.json').read_text())
  assert d.encode(S)==saved['source_map'] and d.encode(C)==saved['caps']
  assert F(float.fromhex(C['lambda_upper_float']))>=C['best']
  assert F(float.fromhex(C['objective_lower_float']))<=-C['best']
  check(sol+':objective extra term',lambda:d.recognize(vs,rs,{**obj,(0,):d.Q(1)},sense))
  check(sol+':objective offset',lambda:d.recognize(vs,rs,{**obj,():d.Q(1)},sense))
  check(sol+':objective maximize',lambda:d.recognize(vs,rs,obj,'maximize'))
  for owner in ['normalization','eigen','burn','peaking','weighted type normalization','kappa average','binary copy']:
   ids=[rid for rid,kind in S['row_witnesses'].items() if kind==owner]
   if not ids:continue
   rr=[r for r in rs if r['id']!=ids[0]]
   check(sol+':missing '+owner,lambda rr=rr:d.recognize(vs,rr,obj,sense))
  vv=copy.deepcopy(vs);vv[S['phi'][0,0]]['lb']=d.Q(-1)
  check(sol+':negative flux lower bound',lambda:d.recognize(vv,rs,obj,sense))
  rr=copy.deepcopy(rs);r=next(r for r in rr if S['row_witnesses'].get(r['id'])=='eigen');term=next(k for k,c in r['p'].items() if len(k)==2 and c>0);r['p'][term]=-r['p'][term]
  check(sol+':negative matrix coefficient',lambda:d.recognize(vs,rr,obj,sense))
  # Replace one legitimate kappa average by a same-type self-reload average.
  rr=copy.deepcopy(rs);own=next(ty for ty,role in S['type_role'].items() if role!='fresh');ka=S['type_role'][own]
  selectors=S['type_selectors'][own]
  ymap={y:i for i in range(S['N']) for y in selectors if any((y,) in r['p'] and r['id']==S['reload_rows'][i] or any(y in term for term in r['p'] if len(term)==2) and r['id']==S['reload_rows'][i] for r in rs)}
  assert len(ymap)==S['N']
  r=next(r for r in rr if r['lin']=={ka:1} and r['lb']==r['ub']==0)
  r['p']={(ka,):d.Q(1),**{tuple(sorted((y,S['k'][i,S['T']-1]))):-S['V'][i] for y,i in ymap.items()}}
  check(sol+':self reload cycle',lambda:d.recognize(vs,rr,obj,sense))
  # Extra original side rows are allowed; they only restrict feasible states.
  rr=copy.deepcopy(rs)+[{'id':'extra','lb':d.Q(0),'ub':'inf','p':{(0,):d.Q(1)}}]
  assert d.caps(d.recognize(vs,rr,obj,sense))['best']==C['best']
  outputs.append({'case':sol+':extra side constraint','status':'ADMITTED lower-only'})
  outputs.append({'case':sol+':complete source and all cap replay','status':'PASS'})
 # Native models are normalized independently, then reconciled by NL slot suffix (SCIP iN versus Discopt xN).
 # Slot names are not used for recognition or certificate authority.
 def named(model):
  vs,rs,obj,sense=model
  def poly(p):return tuple(sorted((tuple(sorted(int(vs[j]['name'][1:]) for j in k)),str(v)) for k,v in p.items()))
  return sorted((str(r['lb']),str(r['ub']),poly(r['p'])) for r in rs),poly(obj)
 assert named(models['discopt'])==named(models['scip'])
 # Independent exact normalization-polytope vertex oracle (negative scores, nonuniform V, ties).
 V=list(map(d.Q,[1,2,3]));c=[d.Q(1,2),d.Q(1,2),d.Q(1,3)];verts=[]
 for free in range(3):
  others=[j for j in range(3) if j!=free]
  for bits in itertools.product([0,1],repeat=2):
   p=[F(0)]*3
   for j,b in zip(others,bits):p[j]=b*c[j]
   p[free]=(1-sum(V[j]*p[j] for j in others))/V[free]
   if 0<=p[free]<=c[free]:verts.append(p)
 for scores in itertools.product(map(d.Q,[-3,0,2]),repeat=3):
  vals=[sum(a*b for a,b in zip(scores,p)) for p in verts]
  assert d.knapsack(scores,V,c)==max(vals) and d.knapsack(scores,V,c,False)==min(vals)
 # Residual repair with arbitrary positive denominator, checked at all vertices.
 for A in itertools.product(map(F,[0,1,3]),repeat=3):
  B=list(map(F,[1,3,2]));m=min(sum(b*p for b,p in zip(B,v)) for v in verts)
  for beta0 in map(F,[0,1,4]):
   R=d.knapsack([d.Q(a-beta0*b) for a,b in zip(A,B)],V,c);beta=beta0+max(F(0),R)/m
   assert all(sum(a*p for a,p in zip(A,v))<=beta*sum(b*p for b,p in zip(B,v)) for v in verts)
 check('zero-capacity normalization',lambda:d.knapsack([d.Q(1)],[d.Q(1)],[d.Q(1,2)]))
 check('exact bit exhaustion',lambda:d.Q(1<<4096))
 auth=json.loads((P/'authentication.json').read_text());theory=P.parent.parent/'theory/nuclear-root-bounds'
 assert all(hashlib.sha256((theory/f).read_bytes()).hexdigest()==h for f,h in auth['sealed_before'].items())
 return {'status':'PASS','source_fixtures':outputs,'independent_knapsack_vertex_cases':27,'independent_residual_repairs':81,'native_rows_reconcile_by_NL_slot_suffix':True,'sealed_theory_unchanged':True,'ready_for_code':False}
if __name__=='__main__':
 result=run();print(json.dumps(result,indent=2))
