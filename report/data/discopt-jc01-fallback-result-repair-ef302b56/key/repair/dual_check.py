"""Independent exact weak-duality reconstruction from the fresh native readback."""
import json
from fractions import Fraction as F
from pathlib import Path
O=Path(__file__).parent;d=json.loads((O/'native-final.json').read_text());s=d['source'];nodes=s['native_nodes']
def affine(i):
 n=nodes[i];t=n['type']
 if t=='constant':return {},F(n['value'])
 if t=='variable':return {n['index']:F(1)},F(0)
 if t=='unary_op':a,c=affine(n['arg']);return {i:-v for i,v in a.items()},-c
 if t=='sum_over':
  a={};c=F(0)
  for i in n['terms']:
   b,e=affine(i);c+=e
   for j,v in b.items():a[j]=a.get(j,F(0))+v
  return {i:v for i,v in a.items() if v},c
 assert t=='binary_op';op=n['op'];a,c=affine(n['left']);b,e=affine(n['right'])
 if op in ('+','-'):
  sign=1 if op=='+' else -1
  for j,v in b.items():a[j]=a.get(j,F(0))+sign*v
  return {i:v for i,v in a.items() if v},c+sign*e
 assert op=='*' and not (a and b)
 if not a:a,c,e=b,e,c
 return {i:v*e for i,v in a.items()},c*e
costs={}
def objective(i,sign=1):
 n=nodes[i];t=n['type']
 if t=='sum_over':
  for j in n['terms']:objective(j,sign)
 elif t=='unary_op':assert n['op']=='neg';objective(n['arg'],-sign)
 elif t=='binary_op' and n['op'] in ('+','-'):
  objective(n['left'],sign);objective(n['right'],sign if n['op']=='+' else -sign)
 else:
  assert t=='binary_op' and n['op']=='/';a,b=nodes[n['left']],nodes[n['right']];assert a['type']=='constant' and b['type']=='variable';j=b['index'];costs[j]=costs.get(j,F(0))+sign*F(a['value'])
objective(s['objective_id']);lengths=set(costs);groups={};hot=[];B=[]
for i,sense,rhs in s['native_rows']:
 a,c=affine(i);rhs=F(rhs)-c;ls=set(a)&lengths;ss=set(a)-lengths
 if sense=='==' and len(ls)==1 and ss and rhs==0:
  j=next(iter(ls));groups[j]={k:-v/a[j] for k,v in a.items() if k!=j}
 elif sense=='==' and not ls and len(set(a.values()))==1:hot.append((set(a),rhs/next(iter(a.values()))))
 elif ls==lengths and not ss:
  assert sense=='<=' and all(v==1 for v in a.values());B.append(rhs)
assert len(B)==1 and set(groups)==lengths
used=set();margins=[];h={}
for j,g in groups.items():
 assert not (used&set(g)) and (set(g),F(1)) in hot;used.update(g)
 h[j]=min(costs[j]/v+455*v for v in g.values())
 for k,v in g.items():margins.append({'length':j,'selector':k,'margin':str(costs[j]/v+455*v-h[j])})
assert used|lengths==set(range(len(s['variables']))) and all(F(e['margin'])>=0 for e in margins)
floor=sum(h.values())-455*B[0]
assert all(F(r['exact_objective'])==floor for r in d['activation'])
(O/'dual-final.json').write_text(json.dumps({'status':'PASS','inequalities':len(margins),'margins':margins,'h':{str(k):str(v) for k,v in h.items()},'budget':str(B[0]),'floor':str(floor),'no_speed_claim':True},indent=2)+'\n');print('PASS',len(margins),floor)
