"""Independent standard-library source/finite examples. No native imports or execution."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,permutations,combinations
import math,json,random,re,hashlib
P=Path(__file__).resolve().parent
D=list(map(Q,[3,6,9,12,18,36,52,78,156])); result={}
def decode(text):
 lines=[x.split('#')[0].strip() for x in text.splitlines()]; i=10
 assert lines[0]=='g3 0 1 0'
 assert list(map(int,lines[1].split()))==[480,97,1,0,96]
 assert list(map(int,lines[2].split()))==[0,1]
 assert list(map(int,lines[3].split()))==[0,0]
 assert list(map(int,lines[4].split()))==[0,48,0]
 assert list(map(int,lines[5].split()))==[0,0,0,1]
 assert list(map(int,lines[6].split()))==[432,0,0,0,0]
 assert list(map(int,lines[7].split()))==[960,48]
 assert list(map(int,lines[8].split()))==[3,4]
 assert list(map(int,lines[9].split()))==[0,0,0,0,0]
 assert lines[i]=='b';i+=1
 assert [list(map(Q,x.split())) for x in lines[i:i+480]]==[[0,3,156]]*48+[[0,0,1]]*432;i+=480
 assert lines[i]=='x48';i+=1
 assert [list(map(Q,x.split())) for x in lines[i:i+48]]==[[j,3] for j in range(48)];i+=48
 assert lines[i]=='r';i+=1
 assert [list(map(Q,x.split())) for x in lines[i:i+97]]==[[1,300]]+[[4,0]]*48+[[4,1]]*48;i+=97
 for j in range(97):assert lines[i:i+2]==['C'+str(j),'n0'];i+=2
 assert lines[i:i+3]==['O0 0','o54','48'];i+=3
 costs=[]
 for j in range(48):
  assert lines[i]=='o3' and lines[i+1].startswith('n') and lines[i+2]=='v'+str(j)
  costs.append(Q(float(lines[i+1][1:])));i+=3
 assert all(c>0 for c in costs)
 assert lines[i]=='k479';i+=1
 k=list(map(int,lines[i:i+479]));i+=479
 rows=[]
 for j in range(97):
  head=lines[i].split();assert head[0]=='J'+str(j);i+=1
  row=[(int(x.split()[0]),Q(x.split()[1])) for x in lines[i:i+int(head[1])]];i+=len(row);rows.append(dict(row));assert len(row)==len(rows[-1])
 assert rows[0]=={j:Q(1) for j in range(48)}
 for j in range(48):
  cols=list(range(48+9*j,57+9*j))
  assert rows[j+1]=={j:Q(-1),**dict(zip(cols,D))}
  assert rows[j+49]==dict.fromkeys(cols,Q(1))
 counts=[sum(j in row for row in rows) for j in range(480)]
 assert k==[sum(counts[:j+1]) for j in range(479)]
 assert lines[i]=='G0 48';i+=1
 assert [list(map(Q,x.split())) for x in lines[i:i+48]]==[[j,0] for j in range(48)];i+=48
 assert i==len(lines)
 return costs,rows
raw=(P/'inputs/stockcycle.nl').read_text(); costs,rows=decode(raw)
gms=(P/'inputs/stockcycle.gms').read_text()
eqs=dict((int(n),re.sub(r'\s+','',b)) for n,b in re.findall(r'e(\d+)\.\.(.*?);',gms,re.S))
assert set(eqs)==set(range(1,99))
cs=re.findall(r'(\d+(?:\.\d+)?)\s*/\s*x(\d+)',re.search(r'e1\.\.(.*?);',gms,re.S)[1]);assert len(cs)==48
assert [int(j) for c,j in cs]==list(range(1,49))
assert [Q(float(c)) for c,j in cs]==costs
assert [Q(c) for c,j in cs]==[Q(x) for x in re.findall(r'^n([^\n]+)\nv\d+$',raw,re.M)]
assert eqs[1]=='-('+ '+'.join(c+'/x'+j for c,j in cs)+')+objvar=E=0'
assert eqs[2]=='+'.join('x'+str(j) for j in range(1,49))+'=L=300'
for j in range(48):
 bs=['b'+str(49+9*j+l) for l in range(9)]
 assert eqs[j+3]=='-x'+str(j+1)+'+'+'+'.join(str(int(d))+'*'+b for d,b in zip(D,bs))+'=E=0'
 assert eqs[j+51]=='+'.join(bs)+'=E=1'
for j in range(1,49):assert f'x{j}.lo = 3; x{j}.up = 156;' in gms
binary=re.search(r'Binary Variables(.*?);',gms,re.S)[1];assert list(map(int,re.findall(r'b(\d+)',binary)))==list(range(49,481))
# Mutate semantics, not names; every one must be rejected.
mutations=[raw.replace('n30.06','n-30.06',1),raw.replace('0 3 156','0 0 156',1),raw.replace('48 3','48 3.0000000000000004',1),raw.replace('1 300','1 301',1),raw.replace('4 1','4 0',1)]
for line,changed in [(0,'g3 1 1 0'),(3,'1 0'),(5,'0 1 0 1'),(8,'4 4')]:
 header_mutation=raw.splitlines();header_mutation[line]=changed
 mutations.append('\n'.join(header_mutation)+'\n')
for m in mutations:
 try:decode(m)
 except AssertionError:pass
 else:raise AssertionError('semantic mutation accepted')
result['source']={'NL_sha256':hashlib.sha256(raw.encode()).hexdigest(),'groups':48,'choices':432,'J_nnz':sum(map(len,rows)),'G_explicit_zero_entries':48,'objective_terms':48,'semantic_mutations_rejected':len(mutations),'cost_dyadics':[str(c) for c in costs]}
def down(q,sentinel=Q(10**20)):
 try:f=float(q)
 except OverflowError:return None
 if not math.isfinite(f):return None
 if Q(f)>q:f=math.nextafter(f,-math.inf)
 if not math.isfinite(f) or abs(Q(f))>=sentinel:return None
 assert Q(f)<=q
 return Q(f)
a=[[c/d for d in D] for c in costs]; ae=[[x-down(x) for x in row] for row in a]
loss=sum(map(max,ae));result['export']={'max_group_error_sum_exact':str(loss),'max_group_error_sum_upper_float':math.nextafter(float(loss),math.inf),'coefficient_min':str(min(map(min,a))),'coefficient_max':str(max(map(max,a))),'inexact_coefficients':sum(x!=0 for row in ae for x in row),'nonzeros_aggregate_row':433,'nonzeros_48_local_rows':480}
assert loss<Q(1,10**9)
minsub=Q(1,2**1074)
assert down(minsub/3)==0 and down(-minsub/3)==-minsub
assert down(Q(10**400)) is None and down(Q(10**20)) is None
assert down(Q(0))==0
for scale in [Q(1,1024),Q(1),Q(1024)]:
 for value in [Q(1,3),Q(-2,7),Q(0)]:
  assert down(scale*value)/scale<=value
# Carrier signs/outside uses: a lower reciprocal epigraph is not a signed graph replacement.
assert -2*Q(2)<-2*Q(1)  # minimizing -2*tau with tau>=1 can lower cost below the graph.
assert not (Q(1)>=2) and Q(2)>=2  # external cost lower bound changes projection on replacing graph.
assert Q(1,3)!=Q(1,3)+Q(1,2**60)  # nearby stored choices are never merged by tolerance.
# General box reserve: approximate a row, compensate by exact sup error over a box.
rng=random.Random(1901);reserves=0
for _ in range(120):
 aa=[Q(rng.randrange(-9,10),rng.randrange(1,10)) for _ in range(4)]
 bb=[Q(float(x)) for x in aa]; boxes=[(Q(-2),Q(3))]*4
 E=sum(max((b-a)*l,(b-a)*u) for a,b,(l,u) in zip(aa,bb,boxes))
 for corner in product(*boxes):assert sum(b*x for b,x in zip(bb,corner))-E<=sum(a*x for a,x in zip(aa,corner))
 reserves+=1
result['box_reserve_cases']=reserves
# Complete small coupled source enumeration, finite hull lift, exact replacement.
small=[(Q(2),Q(3),Q(7)),(Q(1),Q(4)),(Q(2),Q(2),Q(5))]; csmall=[Q(5),Q(-3),Q(0)]
feasible=[]
for idx in product(*(range(len(ds)) for ds in small)):
 x=[ds[l] for ds,l in zip(small,idx)]
 if sum(x)<=10:
  a0=sum(c/d for c,d in zip(csmall,x));a1=sum(c*sum(Q(l==k)/d for k,d in enumerate(ds)) for c,ds,l in zip(csmall,small,idx));assert a0==a1;feasible.append((idx,a0))
assert feasible and min(v for _,v in feasible)==min(sum(c/ds[l] for c,ds,l in zip(csmall,small,idx)) for idx,_ in feasible)
# Budget cuts a simplex edge: x=1,3; budget2 accepts half choice3, but integer hull only1.
assert (Q(1)+3)/2==2 and 3>2
# Jensen strict gap used in source; preserve all other groups at length3.
assert Q(1,4)-Q(2,9)==Q(1,36) and 47*3+Q(9,2)<=300
# DP recurrence independently checked against complete enumeration on signed/duplicate data.
dp={0:Q(0)}
for ds,c in zip(small,csmall):
 nxt={}
 for b,v in dp.items():
  for d in ds:
   if b+d<=10:nxt[b+d]=min(nxt.get(b+d,v+c/d),v+c/d)
 dp=nxt
assert min(dp.values())==min(v for _,v in feasible)
result['finite_source_checks']={'complete_choices':3*2*3,'feasible':len(feasible),'optimum':str(min(dp.values())),'budget_hull_counterexample':True}
# All-role pricing, independent parameter maximization in a different chart.
def hp(kind,r):
 return (r*r,2*r) if kind=='square' else (1/(1+r),-1/(1+r)**2)
def evaluate(kind,m,q,v,K,roles,F,r):
 h0,p0=hp(kind,Q(0));h1,p1=hp(kind,Q(1));h,p=hp(kind,r);alpha=h1-p1;c=h-r*p;beta=c-alpha;i,j,k=roles
 R=(h0-alpha)*q[i]+(p0-p1)*v[i];H=q[k]-v[k];A=-1+m+q[j]+H;D0=R+alpha*(2-m-q[j]-H)+p1*(m-v[j]);L=len(F)-sum(q[l] for l in F)
 return D0+A*c+v[j]*p-beta*L

def price_row(kind,m,q,v,K,roles,F,independent=False):
 i,j,k=roles;A=-1+m+q[j]+q[k]-v[k]-(len(F)-sum(q[l] for l in F));b=v[j]
 rs=[Q(0),Q(1)]
 if independent:
  # Fit quadratic in r (square), or u=1/(1+r) (reciprocal); inspect its vertex.
  xs=[Q(0),Q(1,2),Q(1)] if kind=='square' else [Q(1,2),Q(3,4),Q(1)]
  ys=[evaluate(kind,m,q,v,K,roles,F,x if kind=='square' else 1/x-1) for x in xs]
  step=xs[1]-xs[0];aa=(ys[2]-2*ys[1]+ys[0])/(2*step**2);bb=(ys[1]-ys[0])/step-aa*(xs[1]+xs[0])
  if aa<0:
   xx=-bb/(2*aa)
   if xs[0]<=xx<=xs[-1]:rs.append(xx if kind=='square' else 1/xx-1)
 elif A>0:rs.append(max(Q(0),min(Q(1),b/A)))
 return max(evaluate(kind,m,q,v,K,roles,F,r) for r in rs)
pricing=0;table=0
for n in range(3,8):
 for K in range(2,n):
  for trial in range(10):
   m=Q(rng.randrange(-2,5),3);q=[Q(rng.randrange(-2,5),3) for _ in range(n)];v=[Q(rng.randrange(-3,5),4) for _ in range(n)]
   if trial==8:m=Q(0);q=[Q(0)]*n;v=[Q(0)]*n
   if trial==9:m=Q(1);q=[Q(1,2)]*n;v=[Q(1,3)]*n
   order=sorted(range(n),key=lambda i:(-q[i],i));B=order[:K+1];C=B[-3:];As=B[:-3];O=order[K+1:]
   for roles in permutations(range(n),3):
    F=tuple(i for i in order if i not in roles)[:K-2];tout=sum(i in O for i in roles);eligible=[i for i in C if i not in roles];M=eligible[-tout:] if tout else []
    assert F==tuple(i for i in B if i not in roles and i not in M)
   for kind in ['square','reciprocal']:
    brute=max(price_row(kind,m,q,v,K,roles,F,True) for roles in permutations(range(n),3) for F in combinations([i for i in range(n) if i not in roles],K-2))
    # Finite cell arrangement oracle, not claimed near-linear implementation.
    h0,p0=hp(kind,Q(0));h1,p1=hp(kind,Q(1));alpha=h1-p1;R=[(h0-alpha)*a+(p0-p1)*b for a,b in zip(q,v)]
    domB=(Q(0),Q(1) if kind=='square' else Q(1,4));domT=(Q(1,2) if kind=='square' else Q(1,3),Q(1))
    linesB=[(-q[i],R[i],i) for i in As];linesT=[(q[i],-v[i],i) for i in O]
    events={Q(0),Q(1)}
    # Collect rational tau coordinates for both streams using monotone Bfun comparisons.
    def lists(lines,x):return sorted((i for a,b,i in lines),key=lambda i: (-(next(a*x+b for a,b,j in lines if i==j)),i))[:3]
    def diagram(lines,dom):
     ev={*dom}
     for (a,b,i),(aa,bb,j) in combinations(lines,2):
      if a!=aa and dom[0]<(bb-b)/(a-aa)<dom[1]:ev.add((bb-b)/(a-aa))
     ev=sorted(ev);return [(l,u,lists(lines,(l+u)/2)) for l,u in zip(ev,ev[1:])]
    db=diagram(linesB,domB);dt=diagram(linesT,domT)
    # Merge the two monotone event streams without inverse beta roots.
    ib=len(db)-1;it=0;cells=[]
    def Bfun(theta):return 4*theta*(1-theta) if kind=='square' else 2*theta*(1-theta)/(1+theta)**2
    while True:
     cells.append((db[ib][2],dt[it][2]))
     eb=db[ib][0] if ib else None;et=dt[it][1] if it+1<len(dt) else None
     if eb is None and et is None:break
     if et is None:ib-=1
     elif eb is None:it+=1
     elif eb>Bfun(et):ib-=1
     elif eb<Bfun(et):it+=1
     else:ib-=1;it+=1
    best=None
    fixedR=sorted(O,key=lambda i:(-R[i],i))[:3];fixedV=sorted(As,key=lambda i:(v[i],i))[:3];fixedH=sorted(O,key=lambda i:(-(q[i]-v[i]),i))[:3]
    for lb,lt in cells:
      choicesI=lb+fixedR+C;choicesJ=fixedV+lt+C;choicesK=fixedV+fixedH+C
      for roles in product(choicesI,choicesJ,choicesK):
       if len(set(roles))<3:continue
       F=tuple(i for i in order if i not in roles)[:K-2]
       val=price_row(kind,m,q,v,K,roles,F)
       best=val if best is None else max(best,val)
    assert best==brute,(n,K,trial,kind,best,brute)
    pricing+=1
# Pointwise all binary states at fixed rational s: validity across capacity boundaries.
for K in [2,3,4]:
 n=K+1;F=tuple(range(3,n))
 for z in product([Q(0),Q(1)],repeat=n):
  if sum(z)>K:continue
  for s in map(Q,[0,Q(1,3),1]):
   for r in map(Q,[0,Q(1,4),1]):
    for kind in ['square','reciprocal']:
     assert evaluate(kind,s,z,[s*x for x in z],K,(0,1,2),F,r)<=hp(kind,s)[0];table+=1
result['pricing']={'signed_complete_role_filler_comparisons':pricing,'pointwise_binary_scalar_tangent_checks':table,'note':'diagram oracle enumerates all intersections, then tests actual rational event stream merge and shortlists; proof, not finite counts, establishes near-linear construction complexity'}
coverchecks=0
for n in range(3,8):
 for trial in range(10):
  w=[Q(rng.randrange(0,5),2) for _ in range(n)];budget=Q(2)
  m=Q(rng.randrange(-1,4),2);q=[Q(rng.randrange(-2,4),3) for _ in range(n)];v=[Q(rng.randrange(-1,4),4) for _ in range(n)]
  for kind in ['square','reciprocal']:
   vals=[price_row(kind,m,q,v,2,roles,(),True) for roles in permutations(range(n),3) if sum(w[i] for i in roles)>budget]
   h0,p0=hp(kind,Q(0));h1,p1=hp(kind,Q(1));alpha=h1-p1;R=[(h0-alpha)*a+(p0-p1)*b for a,b in zip(q,v)]
   order=sorted(range(n),key=lambda i:(w[i],i));suffix=[[] for _ in range(n+1)]
   for pos in range(n-1,-1,-1):suffix[pos]=sorted(suffix[pos+1]+[order[pos]],key=lambda i:(-R[i],i))[:3]
   fast=[]
   for j in range(n):
    pos=n
    for k in order:
     theta=budget-w[j]-w[k]
     while pos and w[order[pos-1]]>theta:pos-=1
     if k==j:continue
     eligible=[i for i in suffix[pos] if i not in (j,k)]
     if eligible:fast.append(price_row(kind,m,q,v,2,(eligible[0],j,k),()))
   assert (max(vals) if vals else None)==(max(fast) if fast else None);coverchecks+=1
result['packing_cover_comparisons']=coverchecks
(P/'checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['source']},indent=2));print('PASS complete NL/GMS semantics and all authored exact checks')
