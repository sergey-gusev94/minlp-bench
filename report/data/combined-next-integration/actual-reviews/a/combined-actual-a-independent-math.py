from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
import json,hashlib
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge/inputs/corpus/crossdock_15x7/source.json')
s=json.loads(P.read_text())
assert s['sense']=='minimize' and len(s['names'])==210 and all(d==['integer','0','1'] for d in s['domains'])
rows=[(r['sense'],{tuple(m):F(v) for m,v in r['polynomial']}) for r in s['rows']]
groups=[]
for sense,row in rows:
 if sense=='==' and row.get(())==-1 and all(len(m)==1 and v==1 for m,v in row.items() if m):
  groups.append(sorted(m[0] for m in row if m))
assert len(groups)==30 and all(len(g)==7 for g in groups)
assert sorted(i for g in groups for i in g)==list(range(210))
owner={v:(g,i) for g,group in enumerate(groups) for i,v in enumerate(group)}
blocks={}
for mon,value in s['objective']:
 assert len(mon)==2
 (g,i),(h,j)=map(owner.__getitem__,mon)
 assert g!=h
 if g>h:g,h,i,j=h,g,j,i
 key=g,h
 blocks.setdefault(key,{})[i,j]=F(value)
assert len(blocks)==57 and sum(map(len,blocks.values()))==2793
edges=[];floor=F(0)
for (g,h),b in blocks.items():
 assert len(b)==49
 f=b[0,0]/8
 assert f>0 and all(b[i,j]==f*(8+abs(i-j)) for i in range(7) for j in range(7))
 floor+=min(b.values());edges.append((f,g,h))
capacities=[r for sense,r in rows if sense=='<=']
assert len(capacities)==14
uniform=[F(1,7)]*210
for sense,row in rows:
 val=sum(v*(uniform[m[0]] if m else 1) for m,v in row.items())
 assert val==0 if sense=='==' else val<=0
components=list(range(30))
def find(i):
 while components[i]!=i:i=components[i]
 return i
selected=[]
for f,g,h in sorted(edges,reverse=True):
 a,b=find(g),find(h)
 if a!=b:components[a]=b;selected.append((f,g,h))
assert len(selected)==29 and len({find(i) for i in range(30)})==1
bottleneck=min(f for f,_,_ in selected)
# Group all source capacity rows by their half-set and require identical itemweights.
cap_families={}
for row in capacities:
 assert row[()]==-302 and all(len(m)==1 and v>0 for m,v in row.items() if m)
 covered=tuple(sorted({owner[m[0]][0] for m in row if m}))
 labels={owner[m[0]][1] for m in row if m};assert len(labels)==1
 label=next(iter(labels));weights=tuple(row[(groups[g][label],)] for g in covered)
 cap_families.setdefault(covered,[]).append((label,weights))
assert len(cap_families)==2
for covered,rs in cap_families.items():
 assert len(covered)==15 and sorted(x[0] for x in rs)==list(range(7))
 assert all(x[1]==rs[0][1] for x in rs) and sum(rs[0][1])==1624
assert floor==12992 and bottleneck==20 and floor+5*bottleneck==13092
# Independent source coarea identity on a connected weighted four-vertex fixture.
coarea=0
E=[(0,1,F(3)),(1,2,F(5)),(2,3,F(4)),(0,3,F(2))]
for labels in product(range(4),repeat=4):
 val=sum(w*abs(labels[g]-labels[h]) for g,h,w in E)
 cut=sum(sum(w for g,h,w in E if (labels[g]>k)!=(labels[h]>k)) for k in range(3))
 assert val==cut and val>=2*(max(labels)-min(labels));coarea+=1
# Nuclear residual-repair formula checked against all exact box-slice vertices.
V=[F(1),F(2),F(3)];c=[F(1,2),F(1,3),F(1,5)];G=[[F(1),F(1,2),0],[0,F(2),F(1,5)],[F(1,4),0,F(3,2)]]
h=[F(2),F(3),F(1)];y=[F(2),0,F(4)]
verts=[]
for free in range(3):
 others=[j for j in range(3) if j!=free]
 for bits in product((0,1),repeat=2):
  p=[F(0)]*3
  for j,b in zip(others,bits):p[j]=b*c[j]
  p[free]=(1-sum(V[j]*p[j] for j in others))/V[free]
  if 0<=p[free]<=c[free]:verts.append(p)
B=[y[i]/h[i] for i in range(3)];A=[sum(y[i]*G[i][j] for i in range(3)) for j in range(3)]
den=min(sum(B[j]*p[j] for j in range(3)) for p in verts);assert den>0
for beta0 in map(F,(0,1,2,5,10)):
 residual=max(sum((A[j]-beta0*B[j])*p[j] for j in range(3)) for p in verts)
 beta=beta0+max(F(0),residual)/den
 assert all(sum((A[j]-beta*B[j])*p[j] for j in range(3))<=0 for p in verts)
# Source-graph identities and published JC04 exact fixtures.
m,v,t,q,w=F(2),F(43,10),F(13,23),F(1,2),F(5,4)
assert F(3,13)*1+F(10,13)*F(23,10)==m
assert F(3,13)+F(10,13)*F(23,10)**2==v
assert F(3,13)+F(10,13)/F(23,10)==t
left=v-F(529,100)*t
right=F(28,5)*m+F(154,625)*w-F(74,125)*q-F(989,100)
assert right-left==F(3,250)
assert -F(1,4)+F(9,5)*F(3,10)-F(24,25)*F(1,2)+F(4,25)==-F(3,100)
# BT05 rank-one obstruction at its worst permitted objective excess6.
first=(F(150,23)-F(25,49)*6)*(F(10,3)-F(3,7)*6)
second=(F(6,37)*6)*(F(230,599)*6)
assert first==F(20800,7889) and second==F(49680,22163) and first>second
out={'status':'PASS','scope':'Independent exact mathematical/source checks authored by actual reviewerA; no frozen checker/native source imported or run. Proof reading remains primary authority.',
 'crossdock_source_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'full_integer_source_variables':210,'affine_rows':len(rows),'complete_objective_blocks':57,'block_floor':str(floor),'tree_edges':29,'integer_floor':'13092','independent_coarea_labelings':coarea,'exact_nuclear_vertices':len(verts),'nuclear_repair_proposals':5,'JC04_star_violation':'3/250','JC04_cubic_violation':'3/100','BT05_gap_obstruction':'20800/7889 > 49680/22163'}
Path('/tmp/combined-actual-a-independent-math.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
