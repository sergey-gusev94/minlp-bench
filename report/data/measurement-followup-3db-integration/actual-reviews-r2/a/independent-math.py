from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
import json,gzip,xml.etree.ElementTree as E,hashlib,random
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent
res={}
def check(c,s):
 if not c:raise ValueError(s)
# Full literal OT05 source, independent sparse-row reconstruction.
x=gzip.decompress((R/'report/data/ot05-calibration/packet/inputs/original/optcdeg2.osil.gz').read_bytes());root=E.fromstring(x);ns='{os.optimizationservices.org}';d=root.find(ns+'instanceData');find=lambda k:d.find(ns+k)
check([c.tag.removeprefix(ns) for c in d]==['variables','objectives','constraints','linearConstraintCoefficients','quadraticCoefficients'],'section closure')
vs=list(find('variables'));cs=list(find('constraints'));N=50000;h=Q(1,2500);a=Q(1,125000);b=Q(1,12500);w=Q(1,5000)
Y=lambda t:50001+t
V=lambda t:100002+t if t<N else 49999
U=lambda t:t if t<N-1 else 50000
ids=[Y(t) for t in range(N+1)]+[V(t) for t in range(N+1)]+[U(t) for t in range(N)]
check(sorted(ids)==list(range(150002)),'index bijection')
for t in range(N+1):
 yi=vs[Y(t)];vi=vs[V(t)];check(yi.get('type','C')=='C' and vi.get('type','C')=='C','continuous')
 if t==0:check(Q(yi.get('lb'))==Q(yi.get('ub'))==10,'y0')
 else:check(yi.get('lb')=='-INF' and yi.get('ub','INF')=='INF','free y')
 if t in [0,N]:check(Q(vi.get('lb','0'))==Q(vi.get('ub'))==0,'v endpoints')
 else:check(Q(vi.get('lb','0'))==-1 and vi.get('ub','INF')=='INF','v domains')
 if t<N:check(Q(vs[U(t)].get('lb'))==-Q(1,5) and Q(vs[U(t)].get('ub'))==Q(1,5),'u domains')
check(len(cs)==100000 and all(Q(c.get('lb'))==Q(c.get('ub'))==0 for c in cs),'equalities')
obj=list(find('objectives'));check(len(obj)==1 and obj[0].get('maxOrMin')=='min' and len(obj[0])==0,'objective linear closure')
def expand(node,typ):
 out=[]
 for z in node:
  q=typ(z.text);step=typ(z.get('incr','0'));out.extend(q+k*step for k in range(int(z.get('mult','1'))))
 return out
lin=find('linearConstraintCoefficients');starts=expand(lin.find(ns+'start'),int);cols=expand(lin.find(ns+'colIdx'),int);vals=expand(lin.find(ns+'value'),Q)
check(len(cols)==len(vals)==350000 and len(starts)==100001,'sparse sizes')
for t in range(N):
 z=dict(zip(cols[starts[t]:starts[t+1]],vals[starts[t]:starts[t+1]]));check(z=={Y(t):Q(-1),Y(t+1):Q(1),V(t):-h},'position row')
 k=N+t;z=dict(zip(cols[starts[k]:starts[k+1]],vals[starts[k]:starts[k+1]]));check(z=={V(t):Q(-1),V(t+1):Q(1),U(t):-h,Y(t):a},'velocity row')
terms={(int(q.get('idx')),int(q.get('idxOne')),int(q.get('idxTwo'))):Q(q.get('coef')) for q in find('quadraticCoefficients')};expect={(-1,Y(t),Y(t)):w for t in range(N+1)};expect.update({(N+t,V(t),V(t)):b for t in range(N)});check(terms==expect,'all quadratic terms')
res['OT05_source']={'sha256':hashlib.sha256(x).hexdigest(),'variables':len(vs),'rows':len(cs),'linear_terms':len(vals),'quadratic_terms':len(terms),'full_equations_objective_domains':'PASS'}
# Independent pointwise check of the completed square, includes signed q,r,A.
rng=random.Random(294981);count=0
for z in range(400):
 py,pv,q,c,ry,rv,r,dd,y,v,u=[Q(rng.randrange(-9,10),3) for _ in range(11)];A=w+r*a*a/2;D=ry-py-a*rv;e=v-b*v*v+h*u-dd
 S=lambda yy,vv,pp,rr,qq,cc:pp*yy+rr*vv+qq*(vv-cc)**2/2
 rho=w*y*y+S(y+h*v,v+h*u-a*y-b*v*v,ry,rv,r,dd)-S(y,v,py,pv,q,c)
 C=(h*ry-pv)*v-q*(v-c)**2/2+rv*dd+rv*e+r*e*e/2
 check(rho==A*y*y+(D-r*a*e)*y+C,'expanded residual')
 if A>0:
  K=r*w/(2*A);L=rv+D*r*a/(2*A);F=(h*ry-pv)*v-q*(v-c)**2/2+rv*dd-D*D/(4*A);ys=-(D-r*a*e)/(2*A)
  check(rho==A*(y-ys)**2+F+K*e*e+L*e,'completed square')
 count+=1
k=25000;elem=w*h*h*k*(k+1)*(2*k+1)/6+w*(100-(10-h)**2);check(elem==Q(5208645887499,31250000000),'elementary floor')
res['OT05_math']={'rational_expansions':count,'elementary_floor':str(elem),'N1_exact_optimum':str(200*w),'max_velocity_bound':str(a*h*N*(N-1)/2)}
# Reconstruct complete loaded IM02 tables, groups and capacities independently.
p=R/'report/data/im02-compact-threshold-followup/packet';loaded=json.loads((p/'inputs/pilot/results/loaded-source.json').read_text());check(loaded['domains']==[['integer','0','1']]*210,'binary domains');check(loaded['sense']=='minimize','sense')
rows=loaded['rows'];groups=[sorted(i for i,v in r[1]) for r in rows if r[0]=='==' and Q(r[2])==1 and all(Q(v)==1 for i,v in r[1])];check(len(groups)==30 and sorted(i for g in groups for i in g)==list(range(210)),'groups');owner={v:(i,k) for i,g in enumerate(groups) for k,v in enumerate(g)};tab=defaultdict(dict)
for ij,v in loaded['objective']:
 i,k=owner[ij[0]];j,l=owner[ij[1]];check(i!=j,'cross group');tab[i,j][k,l]=Q(v)
edges=[]
for (i,j),t in tab.items():
 check(len(t)==49,'complete pair');f=t[0,0]/8;check(f>0 and all(t[k,l]==f*(8+abs(k-l)) for k,l in product(range(7),repeat=2)),'line table');edges.append((i,j,int(f)))
check(len(edges)==57 and sum(f for i,j,f in edges)==1624,'edge counts')
degree=defaultdict(int)
for i,j,f in edges:degree[i]+=f;degree[j]+=f
caps=[r for r in rows if r[0]=='<='];check(len(caps)==14 and all(Q(r[2])==302 for r in caps),'14 caps')
for r in caps:
 check(all(Q(v)==degree[owner[i][0]] for i,v in r[1]),'capacity weights');check(sum(Q(v)/7 for i,v in r[1])-302==-70,'uniform feasibility')
cert=json.loads((p/'results/deferred-cut-certificate.json').read_text());check(sorted(map(tuple,cert['source_edges']))==sorted(edges),'full-source cut edges')
values=[]
for certi in cert['all_sinks_exact_flow_certificates']:
 div=defaultdict(int);flow=certi['flows'];check([(i,j) for i,j,f in flow]==[(i,j) for i,j,f in cert['source_edges']],'flow edge coverage')
 for (i,j,v),(ii,jj,cap) in zip(flow,cert['source_edges']):check(abs(v)<=cap,'edge capacity');div[i]+=v;div[j]-=v
 sink=certi['sink'];val=certi['value'];check(all(div[i]==(val if i==0 else -val if i==sink else 0) for i in range(30)),'conservation')
 cut=set(certi['reachable']);check(0 in cut and sink not in cut and sum(f for i,j,f in edges if (i in cut)!=(j in cut))==val,'matching cut');values.append(val)
check(len(values)==29 and min(values)==25,'mincut25');check(sum(f for i,j,f in edges if i==10 or j==10)==25,'upper mincut witness')
res['IM02_source_floor']={'groups':len(groups),'tables':len(tab),'objective_terms':len(loaded['objective']),'capacity_rows':len(caps),'floor_base':8*1624,'mincut':min(values),'integer_floor':8*1624+5*25,'flows':len(values),'flow_entries':29*57,'abs_floor_nnz':57*6,'hypo_floor_nnz':57*6+30*6,'max_aggregated_unary':max(degree.values())*6,'default_equalities':57*14,'default_fixed_rows':74+57*28,'inline_abs_nnz':2*57*sum(1+2*l for l in range(1,7)),'inline_hypo_nnz':2*57*sum(1+l for l in range(1,7))}
# Small exact quantile identity, including nonuniform positions, repeated values.
t=[Q(0),Q(1),Q(1),Q(5)];cases=0
for aa in product(range(5),repeat=4):
 if sum(aa)!=4:continue
 for bb in product(range(5),repeat=4):
  if sum(bb)!=4:continue
  la=[i for i,c in enumerate(aa) for _ in range(c)];lb=[i for i,c in enumerate(bb) for _ in range(c)];cost=sum(abs(t[i]-t[j]) for i,j in zip(la,lb))/4
  tails=sum((t[k+1]-t[k])*abs(Q(sum(aa[k+1:])-sum(bb[k+1:]),4)) for k in range(3));check(cost==tails,'common quantile');cases+=1
res['IM02_quantile']={'cases':cases,'capacity_counterexample_integer_cost':1,'uniform_local_cost':0}
# Exact examples for BT10 precision transfer and rebuilt-envelope failure.
for eta in [Q(0),Q(2,5),Q(1)]:
 L=-1-eta/2;L0=-1-eta;check(L-L0==eta/2,'price deletion')
check(Q(2,3)-Q(5,8)==Q(1,24) and Q(2,3)*Q(1,2)-Q(5,16)==Q(1,48),'BT10 counterexample')
res['BT10']={'robust_directions':2*174+1363,'all_directions':2*1537,'support_change':str(Q(1,24)),'violated_plane':str(Q(1,48)),'price_losses':['0','1/5','1/2']}
(O/'independent-math.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
