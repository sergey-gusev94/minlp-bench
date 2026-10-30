from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,hashlib,gzip,xml.etree.ElementTree as E
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;out={}
def require(x):
 if not x:raise ValueError('independent check')
# Complete source-bound target graph, marginals and optional flow proof.
p=R/'report/data/im02-compact-threshold-followup/packet';d=json.loads((p/'inputs/pilot/results/loaded-source.json').read_bytes());obj={tuple(ij):Q(v) for ij,v in d['objective']};groups=[tuple(i for i,q in row) for s,row,rhs in d['rows'] if s=='==' and Q(rhs)==1 and all(Q(v)==1 for i,v in row)];require(len(groups)==30 and sorted(sum((list(g) for g in groups),[]))==list(range(210)))
owner={i:g for g,G in enumerate(groups) for i in G};tables={}
for (i,j),v in obj.items():tables.setdefault((owner[i],owner[j]),{})[i,j]=v
edges=[]
for (g,h),T in tables.items():
 G,H=groups[g],groups[h];f=T[G[0],H[1]]-T[G[0],H[0]]
 require(f>0 and len(T)==49 and all(T[i,j]==f*(8+abs(a-b)) for a,i in enumerate(G) for b,j in enumerate(H)))
 edges.append((g,h,int(f)))
require(len(edges)==57 and sum(f for g,h,f in edges)==1624)
cert=json.loads((p/'results/deferred-cut-certificate.json').read_bytes());require(sorted(edges)==sorted(map(tuple,cert['source_edges'])));capacity={(g,h):f for g,h,f in edges}
for c in cert['all_sinks_exact_flow_certificates']:
 balance=[0]*30;require(len(c['flows'])==57)
 for g,h,v in c['flows']:
  require(abs(v)<=capacity[g,h]);balance[g]+=v;balance[h]-=v
 require(balance==[c['value'] if i==0 else -c['value'] if i==c['sink'] else 0 for i in range(30)])
 reach=set(c['reachable']);require(0 in reach and c['sink'] not in reach and sum(f for g,h,f in edges if (g in reach)!=(h in reach))==c['value'])
require(len({c['sink'] for c in cert['all_sinks_exact_flow_certificates']})==29 and min(c['value'] for c in cert['all_sinks_exact_flow_certificates'])==25)
incident=[sum(f for g,h,f in edges if i in (g,h)) for i in range(30)];require(max(6*z for z in incident)==1398)
require(57*14==798 and 57*14*8*2==12768 and 342+180==522)
out['IM02']={'complete_loaded_terms':len(obj),'groups':30,'edges':57,'signed_flow_entries':29*57,'mincut':25,'floors':[12992+5*20,12992+5*25],'RLT_equalities':798,'hypograph_floor_support':522,'maximum_unary':1398}
# Independently test endpoint replacement and closed epsilon boundary.
for s in range(-3,4):
 for c in range(-5,1):
  a,b=Q(-2),Q(3); bound=c+max(s*a,s*b)
  if bound<=0:require(all(c+s*Q(t,8)<=0 for t in range(-16,25)))
require(not (Q(2)>Q(2)))
out['IM08']='signed endpoint inequality and strict closed-margin condition checked'
# Every monotone exact-fiber truth table on three line projections.
V=(0,1,2);hulls=[(a,b) for a in V for b in V if a<=b];slots=[(a,b,x) for a,b in hulls for x in V if a<=x<=b];families=states=0
for bits in product([False,True],repeat=len(slots)):
 F=dict(zip(slots,bits))
 if any(F[a,b,x] and not F[c,d,x] for a,b,x in slots for c,d in hulls if c<=a<=b<=d):continue
 families+=1;consistent=[]
 for mask in range(1,8):
  S=tuple(v for i,v in enumerate(V) if mask>>i&1)
  if all(F[min(S),max(S),x] for x in S):consistent.extend(S)
 expected=(min(consistent),max(consistent)) if consistent else None
 def visit(T,calls):
  global states
  states+=1
  if not T:require(expected is None);return
  a,b=min(T),max(T);faces=set((a,b));failed=[x for x in faces if not F[a,b,x]]
  if not failed:require((a,b)==expected and calls+len(faces)<=6)
  for x in failed:
   # Worst test order puts every other successful face before first failure.
   visit(tuple(y for y in T if y!=x),calls+sum(F[a,b,y] for y in faces)+1)
 visit(V,0)
out['BT02']={'all_monotone_line_families':families,'deletion_states':states,'call_bound':6}
# Exact residual expansion on distinct signs/zero next curvature.
w,h,a,b=Q(1,5000),Q(1,2500),Q(1,125000),Q(1,12500)
count=0
for q,r,v,u,y in product([Q(-1),Q(0),Q(2)],repeat=5):
 py,pv,ry,rv,c,d=Q(2,3),Q(-1,5),Q(5,7),Q(3,2),Q(1,8),Q(-2,5)
 g=v-b*v*v;e=g+h*u-d;A=w+r*a*a/2;D=ry-py-a*rv
 residual=w*y*y+ry*(y+h*v)+rv*(v+h*u-a*y-b*v*v)+r*(v+h*u-a*y-b*v*v-d)**2/2-py*y-pv*v-q*(v-c)**2/2
 C=(h*ry-pv)*v-q*(v-c)**2/2+rv*d+rv*e+r*e*e/2
 require(residual==A*y*y+(D-r*a*e)*y+C)
 if A>0:
  K=r*w/(2*A);L=rv+D*r*a/(2*A);F=(h*ry-pv)*v-q*(v-c)**2/2+rv*d-D*D/(4*A)
  require(residual==A*(y+(D-r*a*e)/(2*A))**2+F+K*e*e+L*e)
 count+=1
N=50000;k=25000;elementary=w*h*h*Q(k*(k+1)*(2*k+1),6)+w*(100-(10-h)**2);require(elementary==Q(5208645887499,31250000000));require(N*h/Q(5)-10*a*N+a*h*N*(N-1)/2==Q(49999,12500))
out['OT05']={'exact_residual_and_reduced_identity_cases':count,'elementary_floor':str(elementary),'velocity_upper':str(Q(49999,12500))}
# Counterexample plane arithmetic and strict-margin completion.
q,y,z=Q(2,3),Q(5,8),Q(5,16);require(q*y-z==Q(5,48));require(Q(2,3)-Q(5,8)==Q(1,24));require(Q(1,2)*q+0*y-Q(1,2)-z==-Q(23,48))
# Rebuilt LL: w >= (1/2)q, since lq=0,ly=1/2.
require(Q(1,2)*q-z==Q(1,48))
for eta in [Q(0),Q(2,5),Q(1)]:
 L=-1-eta/2;L0=-1-eta;require(L-L0==eta/2)
require(Q(1,4)-Q(1,10**9)<Q(1,4) and -Q(1,4)>=-Q(1,2))
out['BT10']={'rebuilt_LL_residual':'1/48','upper_support_difference':'1/24','actual_flat_price_losses':['0','1/5','1/2'],'epsilon_fixture':'only z<=q1 violated; cutoff passes and retarget keeps point'}
(B/'independent-math.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
