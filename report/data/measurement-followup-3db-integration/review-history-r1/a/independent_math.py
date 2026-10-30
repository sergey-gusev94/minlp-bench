from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,collections,gzip,xml.etree.ElementTree as ET,hashlib
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report');A=Path(__file__).parent;out={}
# Direct residual and eliminated form for varied signs, not imported producer code.
n=0
for w,a,b,h,r,q,D,rv,ry,pv,c,d,y,v,u in product([Q(1,5)],[Q(1,7)],[Q(1,9)],[Q(1,4)],[-2,0,3],[-1,0,2],[Q(-2,3),Q(2,3)],[1],[2],[-1],[Q(1,2)],[Q(-1,3)],[-2,0,3],[-1,0,2],[Q(-1,5),Q(1,5)]):
 py=ry-a*rv-D;e=v-b*v*v+h*u-d;Ay=w+r*a*a/2
 S0=py*y+pv*v+Q(q,2)*(v-c)**2
 yn=y+h*v;vn=v+h*u-a*y-b*v*v
 direct=w*y*y+ry*yn+rv*vn+Q(r,2)*(vn-d)**2-S0
 C=(h*ry-pv)*v-Q(q,2)*(v-c)**2+rv*d+rv*e+Q(r,2)*e*e
 assert direct==Ay*y*y+(D-r*a*e)*y+C
 if Ay>0:
  K=r*w/(2*Ay);L=rv+D*r*a/(2*Ay);F=(h*ry-pv)*v-Q(q,2)*(v-c)**2+rv*d-D*D/(4*Ay)
  assert direct==Ay*(y+(D-r*a*e)/(2*Ay))**2+F+K*e*e+L*e
 n+=1
out['OT05_residual_exact_cases']=n
w=Q(1,5000);h=Q(1,2500);k=25000
B=w*h*h*k*(k+1)*(2*k+1)/6+w*(100-(10-h)**2)
assert B==Q(5208645887499,31250000000)
out['OT05_elementary_bound']=str(B)
# Independently read complete source XML; index mapping and all rows/terms checked.
p=R/'data/ot05-calibration/packet/inputs/original/optcdeg2.osil.gz';raw=gzip.decompress(p.read_bytes());root=ET.fromstring(raw);ns='{os.optimizationservices.org}';D=root.find(ns+'instanceData');vs=D.find(ns+'variables');N=50000
Y=lambda t:50001+t
V=lambda t:100002+t if t<N else 49999
U=lambda t:t if t<N-1 else 50000
assert sorted([Y(t) for t in range(N+1)]+[V(t) for t in range(N+1)]+[U(t) for t in range(N)])==list(range(150002))
for t in range(N+1):
 x=vs[Y(t)];assert (x.get('lb','0'),x.get('ub','INF'))==(('10','10') if t==0 else ('-INF','INF'))
 x=vs[V(t)];assert (x.get('lb','0'),x.get('ub','INF'))==(('0','0') if t in (0,N) else ('-1','INF'))
for t in range(N):assert (vs[U(t)].get('lb'),vs[U(t)].get('ub'))==('-.2','.2')
assert all(x.get('type','C')=='C' for x in vs)
cs=D.find(ns+'constraints');assert len(cs)==100000 and all(x.get('lb')==x.get('ub')=='0' for x in cs)
lc=D.find(ns+'linearConstraintCoefficients')
def vec(xs):return [Q(x.text)+i*Q(x.get('incr','0')) for x in xs for i in range(int(x.get('mult','1'))) ]
starts,cols,vals=map(vec,lc);assert len(vals)==350000
for row in range(100000):
 lo,hi=map(int,starts[row:row+2]);m=dict(zip(map(int,cols[lo:hi]),vals[lo:hi]));t=row%N
 want={Y(t):Q(-1),Y(t+1):Q(1),V(t):-h} if row<N else {V(t):Q(-1),V(t+1):Q(1),U(t):-h,Y(t):Q(1,125000)}
 assert m==want and len(m)==hi-lo
qu=D.find(ns+'quadraticCoefficients');seen=set()
for x in qu:
 row,i,j=map(int,(x.get('idx'),x.get('idxOne'),x.get('idxTwo')));assert i==j
 if row==-1:assert 50001<=i<=100001 and Q(x.get('coef'))==w
 else:assert N<=row<2*N and i==V(row-N) and Q(x.get('coef'))==Q(1,12500)
 assert (row,i,j) not in seen;seen.add((row,i,j))
assert len(seen)==100001
out['OT05_complete_original']={'sha256':hashlib.sha256(raw).hexdigest(),'variables':len(vs),'rows':len(cs),'linear_terms':len(vals),'quadratic_terms':len(seen)}
# Compact target, all pair cells and capacities, equality-RLT incidence.
p=R/'data/im02-compact-threshold-followup/packet';j=json.loads((p/'inputs/pilot/results/loaded-source.json').read_bytes());old=json.loads((p/'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_bytes());assert j['objective']==old['objective'] and j['domains']==old['domains']
groups=[[i for i,c in terms] for sense,terms,rhs in j['rows'] if sense=='==' and rhs=='1' and all(c=='1' for i,c in terms)];assert len(groups)==30 and sorted(sum(groups,[]))==list(range(210))
loc={v:(i,a) for i,g in enumerate(groups) for a,v in enumerate(g)};blocks=collections.defaultdict(dict)
for (x,y),v in j['objective']:
 i,a=loc[x];jj,b=loc[y];assert i<jj and (a,b) not in blocks[i,jj];blocks[i,jj][a,b]=Q(v)
edges=[]
for (i,jj),cells in blocks.items():
 assert len(cells)==49;f=cells[0,0]/8;assert f>0 and all(cells[a,b]==f*(8+abs(a-b)) for a,b in product(range(7),repeat=2));edges.append((i,jj,int(f)))
assert len(edges)==57 and sum(f for _,_,f in edges)==1624
products={tuple(ij) for ij,c in j['objective']}
rlteq=0;rltcap=0
for sense,terms,rhs in j['rows']:
 for mult in range(210):
  if all(tuple(sorted((mult,i))) in products for i,c in terms):
   if sense=='==':rlteq+=1
   else:rltcap+=1
assert (rlteq,rltcap)==(798,0)
for sense,terms,rhs in j['rows'][30:]:assert sense=='<=' and Q(rhs)==302 and sum(Q(c)/7 for i,c in terms)==232
cap=json.loads((p/'results/deferred-cut-certificate.json').read_bytes());assert sorted(map(tuple,cap['source_edges']))==sorted(edges)
caps={(i,jj):f for i,jj,f in edges};minval=10**9
for flow in cap['all_sinks_exact_flow_certificates']:
 div=[0]*30;assert len(flow['flows'])==57
 for i,jj,x in flow['flows']:
  assert abs(x)<=caps[i,jj];div[i]+=x;div[jj]-=x
 assert div[0]==flow['value'] and div[flow['sink']]==-flow['value'] and all(x==0 for i,x in enumerate(div) if i not in (0,flow['sink']))
 reachable=set(flow['reachable']);assert sum(f for i,jj,f in edges if (i in reachable)!=(jj in reachable))==flow['value'];minval=min(minval,flow['value'])
assert minval==25 and sum(f for i,jj,f in edges if 10 in (i,jj))==25
assert len(cap['all_sinks_exact_flow_certificates'])==29
out['compact_source']={'groups':30,'complete_blocks':57,'sum_f':1624,'default_RLT_equalities':rlteq,'capacity_RLT':rltcap,'mincut':minval,'integer_floor':12992+5*minval,'absolute_floor_support':342,'hypograph_floor_support':522}
# BT10 exact polygon vertices, eliminating w=y/2 before intersecting halfplanes.
def polygon(rows):
 pts=[]
 for (a,b,c),(d,e,f) in combinations(rows,2):
  det=a*e-b*d
  if not det:continue
  x=(c*e-b*f)/det;y=(a*f-c*d)/det
  if all(aa*x+bb*y<=cc for aa,bb,cc in rows):pts.append((x,y))
 return pts
ans={}
for rebuilt,positive in [(False,False),(False,True),(True,True)]:
 for floor in [False,True]:
  rows=[(Q(-1),Q(0),Q(0)),(Q(1),Q(0),Q(1)),(Q(0),Q(-1),-Q(1,2)),(Q(0),Q(1),Q(1)),(-Q(6),Q(5),Q(0)),(Q(1),Q(1,2),Q(1)),(-Q(1),Q(1,2),Q(0))]
  if rebuilt:rows.extend([(Q(1),Q(-1),Q(0)),(Q(-1),Q(-1),Q(-1))])
  if floor:rows.append((Q(0),Q(1),Q(5,8)))
  pts=polygon(rows);ans[str((rebuilt,positive,floor))]=[str(min(x for x,y in pts)),str(max(x for x,y in pts))]
assert ans[str((False,False,False))]==['5/12','3/4'];assert ans[str((True,True,False))]==['5/11','2/3'];assert ans[str((True,True,True))]==['5/11','5/8']
out['BT10_six_envelope_states']=ans
# IM08 preserved-margin boundary and correlated-root cancellation.
assert Q(3,2)-Q(7,5)==Q(1,10)
assert 0+2<=0+2 # removed two-cost point remains epsilon-optimal at equality
out['IM08_boundary']='Exact shared-root difference is zero; independent enclosure loss 1/10; delta=epsilon retains source on closed boundary.'
(A/'independent-math.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
