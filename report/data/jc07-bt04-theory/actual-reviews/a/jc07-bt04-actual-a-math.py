from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
import json
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/budget-star-support')
# Independently recover each three-branch minimum from its quadratic coefficients.
branches=[]
for slope,intercept in [(Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1))]:
 a=slope-Q(1,2);b=intercept-Q(1,8)
 quadratic=(a*a+1)/2;linear=a*b-Q(1,2);constant=(b*b+Q(1,4))/2
 y=-linear/(2*quadratic);v=quadratic*y*y+linear*y+constant
 assert 0<=y<=1;branches.append((str(v),str(y)))
assert branches==[('9/160','7/20'),('1/160','9/20'),('5/32','3/4')]
means=[Q(1,2),Q(3,8)]+[Q(25,56)]*7
mom=[[u*v for v in means] for u in means]
for i in range(2,9):
 for j in range(2,9):mom[i][j]+=Q(2,49)*(7*(i==j)-1)
assert mom[2][2]==Q(199,448) and mom[2][3]==Q(71,448)
a=[Q(-1)]+[Q(1)]*8
assert sum(x*y for x,y in zip(a,means))==3
assert all(sum(mom[i][j]*a[j] for j in range(9))==3*means[i] for i in range(9))
assert 3+mom[0][0]-sum(mom[i][i] for i in range(1,9))==0
q=Q(401,128)-Q(7,16)*means[0]+Q(13,8)*mom[0][0]-Q(1,2)*mom[1][1]-sum(mom[i][i] for i in range(2,9))-Q(1,2)*mom[0][1]-Q(1,8)*means[1]
assert q==0
literal=0
for i,j in product(range(9),repeat=2):
 for bi,bj in product([0,1],repeat=2):
  si,sj=1-2*bi,1-2*bj
  assert bi*bj+bi*sj*means[j]+bj*si*means[i]+si*sj*mom[i][j]>=0;literal+=1
projected=0
base=[(bits,[Q(37207,277207),Q(35625,277207),Q(44375,277207),Q(0)][sum(bits)]) for bits in product([0,1],repeat=3)]
for size in [1,2,3]:
 for inds in combinations(range(9),size):
  varying=[i for i in inds if i>=2];atoms=[]
  for bits,mass in base:
   vals={i:(Q(199,200)*bits[varying.index(i)] if i in varying else means[i]) for i in inds};atoms.append((mass,vals))
   y=vals.get(0,Q(0));rest=[i for i in range(1,9) if i not in vals];b=3+y-sum(v for i,v in vals.items() if i)
   assert 0<=b<=len(rest)
  assert sum(mass for mass,_ in atoms)==1
  for i in inds:
   assert sum(mass*v[i] for mass,v in atoms)==means[i]
   for j in inds:assert sum(mass*v[i]*v[j] for mass,v in atoms)==mom[i][j]
  projected+=1
src=next(x for x in json.loads((P/'source/default-read-models.json').read_text()) if x['name']=='ex2_1_8')
ob=json.loads((P/'source/discopt-observation.json').read_text());cert=json.loads((P/'source/lp-certificate.json').read_text());lp=ob['lp_matrix']
A=[[Q(v) for v in row] for row in lp['A']];b=list(map(Q,lp['b']));c=list(map(Q,lp['c']));x=list(map(Q,cert['primal']));y=list(map(Q,cert['inequality_dual']));zl=list(map(Q,cert['lower_dual']));zu=list(map(Q,cert['upper_dual']));bounds=[tuple(map(Q,pair)) for pair in lp['bounds']]
assert len(A)==116 and len(c)==48
assert all(sum(v*w for v,w in zip(row,x))<=r for row,r in zip(A,b))
assert all(l<=z<=u for z,(l,u) in zip(x,bounds))
assert all(v<=0 for v in y+zu) and all(v>=0 for v in zl)
assert all(sum(A[i][j]*y[i] for i in range(len(A)))+zl[j]+zu[j]==c[j] for j in range(len(c)))
lo=sum(v*w for v,w in zip(y,b))+sum(l*v+u*w for (l,u),v,w in zip(bounds,zl,zu));hi=sum(v*w for v,w in zip(c,x))
assert hi==14439 and hi-lo==Q(70947,175921860444160)
obj={tuple(k):Q(v) for k,v in src['objective_min']};saved=json.loads((P/'checks/source-bounds.json').read_text());rowmins=[]
for rid,row in enumerate(src['rows']):
 poly={tuple(k):Q(v) for k,v in row['polynomial']};ids=[k[0] for k in poly if k];total=-poly[()]
 assert row['sense']=='==' and all(poly[(i,)]==1 for i in ids)
 outcomes=[]
 for free in ids:
  others=[i for i in ids if i!=free]
  for bits in product([0,1],repeat=len(others)):
   vals={i:Q(ob['box']['ub'][i])*bit for i,bit in zip(others,bits)};vals[free]=total-sum(vals.values())
   if 0<=vals[free]<=Q(ob['box']['ub'][free]):outcomes.append(sum(obj[(i,)]*vals[i]+obj[(i,i)]*vals[i]**2 for i in ids))
 minimum=min(outcomes);assert minimum==Q(saved['rows'][rid]['tight_support']);rowmins.append(minimum)
assert sum(rowmins[:6])==14115 and sum(rowmins[6:])==13875 and rowmins[1]==6387
# Reconstruct the explicit BT04 tree and cyclic counterexamples directly, without its flow code.
half=Q(1,2);tree_singletons=[(Q(1,4),half),(half,Q(1,4))]
assert all(sum(v)==Q(3,4) and all(0<=z<=half for z in v) for v in tree_singletons)
assert 2*Q(1,4)!=Q(3,4)
Aflow=[Q(3,10)]*2+[Q(7,10)]*2;Bflow=[Q(7,10)]*2;Cflow=[Q(3,10)]*2
assert sum(Aflow)==2 and sum(Bflow)==Q(7,5) and sum(Cflow)==Q(3,5)
assert all(Aflow[j]+(Bflow[j] if j<2 else Cflow[j-2])==1 for j in range(4))
for target in range(4):
 af=Aflow.copy();af[target]=half;other=target^1;af[other]=(Q(3,5) if target<2 else Q(7,5))-half
 bf=[1-v for v in af[:2]];cf=[1-v for v in af[2:]]
 assert all(0<=v<=1 for v in af) and all(Q(2,5)<=v<=1 for v in bf) and all(0<=v<=Q(3,5) for v in cf)
 assert sum(af)==2 and sum(bf)==Q(7,5) and sum(cf)==Q(3,5)
assert 2*half!=Q(3,5) and 2*half!=Q(7,5)
print(json.dumps({'status':'PASS','scope':'Independent exact saved-data mathematics only; no author checker/source imports or runs. General proofs reviewed separately.','JC07_branch_minima':branches,'JC07_literal_products':literal,'JC07_projected_laws':projected,'JC07_strong_witness_q':'0 < 1/160','native_equivalent_LP_rows':116,'native_equivalent_LP_columns':48,'exact_LP_upper':str(hi),'exact_LP_bracket_width':str(hi-lo),'exact_source_row_minima':[str(v) for v in rowmins],'row_partition_floor':14115,'column_partition_floor':13875,'BT04_tree_singleton_witnesses':2,'BT04_cyclic_A_singleton_extensions':4,'BT04_union_and_star_failures':'PASS','no_native_publication_or_speed_claim':True},indent=2))
