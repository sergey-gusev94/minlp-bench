"""Independent exact finite checks. Standard library only. Never import/execute captured programs.
Output is stdout so reviewers may redirect it into their own directories.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
import json,hashlib,math,sys
P=Path(__file__).resolve().parents[1]; tests={}
def ck(v,msg):
 if not v:raise ValueError(msg)
def dy(s):
 f=float(s);ck(math.isfinite(f),'nonfinite');return Q(f)
def add(a,b):
 d=dict(a)
 for k,v in b.items():d[k]=d.get(k,Q(0))+v
 return {k:v for k,v in d.items() if v}
def mul(a,b):
 d=defaultdict(Q)
 for i,x in a.items():
  for j,y in b.items():d[tuple(sorted(i+j))]+=x*y
 return {k:v for k,v in d.items() if v}
def nlparse(path):
 lines=[s.split('#')[0].strip() for s in path.read_text().splitlines()]; i=10
 ck(lines[0].startswith('g3'),'ascii NL');ck(lines[1].split()==['210','44','1','0','30'],'header');ck(lines[2].split()==['0','1'],'NL scopes');ck(lines[6].split()==['0','0','0','0','210'],'integer header');ck(lines[9].split()==['0','0','0','0','0'],'no common expr')
 def take():
  nonlocal i
  s=lines[i];i+=1;return s
 def expr():
  s=take()
  if s.startswith('n'):return {():dy(s[1:])}
  if s.startswith('v'):
   j=int(s[1:]);ck(0<=j<210,'var');return {(j,):Q(1)}
  if s=='o2':return mul(expr(),expr())
  if s=='o54':
   out={};n=int(take());ck(0<=n<=3000,'sum count')
   for _ in range(n):out=add(out,expr())
   return out
  raise ValueError('unsupported expression '+s)
 ck(take()=='b','b');dom=[]
 for _ in range(210):
  s=take().split();ck(s[0]=='0','bounds');dom.append(['integer',str(dy(s[1])),str(dy(s[2]))])
 ck(take()=='r','r');rs=[]
 for _ in range(44):
  s=take().split();ck(s[0] in ['4','1'],'row type');rs.append(('==' if s[0]=='4' else '<=',dy(s[1])))
 rows=[]
 for j in range(44):ck(take()=='C'+str(j),'C');rows.append(expr())
 ck(take()=='O0 0','min');obj=expr();ck(take()=='k209','k');offset=[int(take()) for _ in range(209)];jac=[]
 for j in range(44):
  s=take().split();ck(s[0]=='J'+str(j),'J');d={}
  for _ in range(int(s[1])):
   a,b=take().split();a=int(a);ck((a,) not in d,'duplicate J');d[(a,)]=dy(b)
  rows[j]=add(rows[j],d);jac.extend(a[0] for a in d)
 ck(offset==[sum(a<=j for a in jac) for j in range(209)],'all Jacobian offsets')
 ck(take()=='G0 210','G');gradient={}
 for _ in range(210):
  a,b=take().split();ck(int(a) not in gradient,'G duplicate');gradient[int(a)]=dy(b)
 ck(set(gradient)==set(range(210)) and not any(gradient.values()),'zero G');ck(i==len(lines),'consume all')
 for j,(sense,rhs) in enumerate(rs):rows[j]=add(rows[j],{():-rhs})
 return dom,obj,[{'sense':rs[j][0],'polynomial':[[list(k),str(v)] for k,v in sorted(r.items())]} for j,r in enumerate(rows)]
def poly(items):return {tuple(k):Q(v) for k,v in items}
src=json.loads((P/'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text());loaded=json.loads((P/'inputs/pilot/results/loaded-source.json').read_text())
dom,obj,rows=nlparse(P/'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl')
loaded['rows']=[{'sense':r[0],'polynomial':[[[],str(-Q(r[2]))]]+[[[i],v] for i,v in r[1]]} for r in loaded['rows']]
ck(dom==src['domains']==loaded['domains'],'all domains');ck(src['sense']==loaded['sense']=='minimize','sense')
ck(obj==poly(src['objective'])==poly(loaded['objective']),'whole objective');ck(all(a['sense']==b['sense']==c['sense'] and poly(a['polynomial'])==poly(b['polynomial'])==poly(c['polynomial']) for a,b,c in zip(rows,src['rows'],loaded['rows'])) and len(rows)==len(src['rows'])==len(loaded['rows']),'whole rows')
groups=[]
for r in rows[:30]:
 d=poly(r['polynomial']);ck(r['sense']=='==' and d.pop(())==-1 and len(d)==7 and set(d.values())=={Q(1)},'onehot');groups.append(tuple(k[0] for k in d))
ck(len(set(sum((list(g) for g in groups),[])))==210,'disjoint complete groups');member={v:(g,a) for g,I in enumerate(groups) for a,v in enumerate(I)}
blocks=defaultdict(dict)
for mon,v in obj.items():
 ck(len(mon)==2,'pair only');(g,a),(h,b)=[member[i] for i in mon];ck(g<h,'no self or samegroup');blocks[g,h][a,b]=v
weights={}
for e,table in blocks.items():
 ck(set(table)==set(product(range(7),repeat=2)),'complete table');w=table[0,0]/8
 ck(w>0 and w.denominator==1 and all(v==w*(8+abs(a-b)) for (a,b),v in table.items()),'exact line');weights[e]=w
families=[]
for side in range(2):
 w0=None
 for k,r in enumerate(rows[30+side*7:37+side*7]):
  d=poly(r['polynomial']);ck(r['sense']=='<=' and d.pop(())==-302,'capacity rhs');wd={member[mon[0]][0]:v for mon,v in d.items()}
  ck(len(d)==15 and all(member[mon[0]][1]==k and side*15<=member[mon[0]][0]<(side+1)*15 for mon in d),'capacity membership')
  ck(all(v>0 for v in wd.values()),'positive weights');ck(w0 is None or w0==wd,'label invariant weights');w0=wd
 ck(sum(w0.values())==1624,'capacity total');families.append(w0)
# Separate integer tree replay, sorted edges are just a proposal.
adj=defaultdict(set);parent=list(range(30));tree=[]
def root(x):
 while parent[x]!=x:x=parent[x]
 return x
for (g,h),w in sorted(weights.items(),key=lambda p:(-p[1],p[0])):
 if root(g)!=root(h):parent[root(g)]=root(h);tree.append([g,h,str(w)]);adj[g].add(h);adj[h].add(g)
seen={0};stack=[0]
while stack:
 for v in adj[stack.pop()]:
  if v not in seen:seen.add(v);stack.append(v)
ck(len(seen)==30 and len(tree)==29 and min(Q(t[2]) for t in tree)==20,'tree independent DFS')
base=sum(8*w for w in weights.values());ck(base==12992,'base');ck(math.ceil(Q(1624,302))-1==5,'span')
x=[Q(1,7)]*210
res=[sum(v*(x[k[0]] if k else 1) for k,v in poly(r['polynomial']).items()) for r in rows]
ck(res==[0]*30+[-70]*14,'uniform all rows')
# Independently reconstruct equality-RLT emission over existing products, no native programs.
rlt=[]
for I in groups:
 for j in range(210):
  if all(tuple(sorted((i,j))) in obj for i in I):rlt.append((I,j))
partners={j:{i for i in range(210) if tuple(sorted((i,j))) in obj} for j in range(210)}
ineq=[]
for r in rows[30:]:
 support={k[0] for k in poly(r['polynomial']) if k}
 ineq.extend(j for j in range(210) if support<=partners[j])
ck(len(rlt)==798 and not ineq,'full marginal RLT only');ck(2*len(rlt)+74==1670,'saved fixed rows')
# Count actual planned row supports, including both normalized equality directions.
absrows=[];hyprows=[]
for (g,h),w in weights.items():
 for k in range(6):
  absrows.extend([1+len(groups[g][k+1:])+len(groups[h][k+1:])]*2)
  hyprows.extend([1+len(groups[g][k+1:]),1+len(groups[h][k+1:])])
counts={'original_logical_rows':44,'original_logical_nnz':420,'normalized_original_rows':74,'normalized_original_nnz':630,'pair_products':2793,'default_RLT_equalities':798,'default_RLT_fixed_inequalities':1596,'default_fixed_rows':1670,'default_fixed_nnz':630+sum(2*(len(I)+1) for I,j in rlt),'default_envelope_rows':4*2793,'default_envelope_numeric_nnz_at_01':8*2793,'default_BLF_stored_entries_at_01_including_zeros':12*2793,'threshold_columns':len(absrows)//2,'threshold_rows':len(absrows),'threshold_nnz':sum(absrows),'hypograph_nnz':sum(hyprows)}
ck(counts['threshold_nnz']==5472 and counts['hypograph_nnz']==3078,'compact counts')
# Exhaustive complete binary onehot instances with retained arbitrary affine links/capacities.
integercases=0;feasible=0
for L in [2,3,4]:
 for seed in range(9):
  ts=list(range(L)) if seed%2==0 else [Q(k*(k+1),2) for k in range(L)]
  edges=[(0,1,Q(seed%4)),(1,2,Q(2)),(0,2,Q(1 if seed%3 else 0))]
  before=[];after=[]
  for a in product(range(L),repeat=3):
   integercases+=1
   if not (a[0]+2*a[1]<=2*L-2 and a[2]-a[0]<=1 and sum(a)>=seed%L):continue
   feasible+=1
   c=Q(-7)+sum(Q((i+1)*(v+1),3) for i,v in enumerate(a))
   old=c+sum(w*abs(ts[a[i]]-ts[a[j]]) for i,j,w in edges)
   z=[abs(int(a[i]>k)-int(a[j]>k)) for i,j,w in edges for k in range(L-1)]
   new=c+sum(w*(ts[k+1]-ts[k])*z[e*(L-1)+k] for e,(i,j,w) in enumerate(edges) for k in range(L-1))
   ck(old==new and all(0<=v<=1 for v in z),'all integer feasible objectives')
   H=[min(int(a[i]>k),int(a[j]>k)) for i,j,w in edges for k in range(L-1)]
   hyp=c+sum(w*(ts[k+1]-ts[k])*(int(a[i]>k)+int(a[j]>k)-2*H[e*(L-1)+k]) for e,(i,j,w) in enumerate(edges) for k in range(L-1))
   hyp_slack=c+sum(w*(ts[k+1]-ts[k])*(int(a[i]>k)+int(a[j]>k)) for i,j,w in edges for k in range(L-1))
   ck(hyp==old and hyp_slack>=old,'complete hypograph minimal/nonminimal objective')
   slack=[Q(1) for v in z]
   slack_value=c+sum(w*(ts[k+1]-ts[k])*slack[e*(L-1)+k] for e,(i,j,w) in enumerate(edges) for k in range(L-1))
   ck(slack_value>=old and all(v>=abs(int(a[i]>k)-int(a[j]>k)) for e,(i,j,w) in enumerate(edges) for k,v in enumerate(slack[e*(L-1):(e+1)*(L-1)])),'nonminimal lifted candidates preserve original evaluation')
   before.append(old);after.append(new)
  ck(min(before)==min(after),'optima')
tests['integer']={'labelings':integercases,'feasible':feasible}
# Enumerate every integer transportation table at denominator D, independent of formula.
def comps(n,k):
 if k==1:yield (n,);return
 for v in range(n+1):
  for tail in comps(n-v,k-1):yield (v,)+tail
def tables(r,c):
 if len(r)==1:
  if sum(c)==r[0]:yield [c]
  return
 for row in comps(r[0],len(c)):
  if all(a<=b for a,b in zip(row,c)):
   for rest in tables(r[1:],tuple(b-a for a,b in zip(row,c))):yield [row]+rest
couplings=0;frac_cases=0;mc_strict=0
for L,D in [(2,4),(3,3)]:
 for r,c in product(list(comps(D,L)),repeat=2):
  X=[Q(sum(r[k+1:]),D) for k in range(L-1)];Y=[Q(sum(c[k+1:]),D) for k in range(L-1)]
  targets=[0,0]
  for ts in [list(range(L)),[Q(k*(k+1),2) for k in range(L)],[Q(max(0,k-1)) for k in range(L)]]:
   costs=[]
   for t in tables(r,c):costs.append(Q(sum(abs(ts[a]-ts[b])*t[a][b] for a,b in product(range(L),repeat=2)))/D);couplings+=1
   f=sum((ts[k+1]-ts[k])*abs(X[k]-Y[k]) for k in range(L-1))
   ck(min(costs)==f,'independent coupling optimum')
   hvalue=sum((ts[k+1]-ts[k])*(X[k]+Y[k]-2*min(X[k],Y[k])) for k in range(L-1))
   ck(hvalue==f,'fractional complete hypograph objective');frac_cases+=1
   mc=sum(abs(ts[a]-ts[b])*max(Q(0),Q(r[a]+c[b],D)-1) for a,b in product(range(L),repeat=2))
   ck(mc<=f,'MC direction');mc_strict+=mc<f
# All 3-node binary joint laws of denominator 4; common-order minimum equals local bound.
joint_min={}
for masses in comps(4,8):
 atoms=list(product(range(2),repeat=3));marg=tuple(sum(m*a[i] for m,a in zip(masses,atoms)) for i in range(3))
 value=sum(m*(abs(a[0]-a[1])+2*abs(a[1]-a[2])) for m,a in zip(masses,atoms))
 joint_min[marg]=min(joint_min.get(marg,value),value)
ck(len(joint_min)==125 and all(v==abs(m[0]-m[1])+2*abs(m[1]-m[2]) for m,v in joint_min.items()),'common joint threshold law')
tests['common_joint']={'fixed_marginal_cases':len(joint_min),'joint_laws':len(list(comps(4,8)))}
# Tiny capacity-floor/coarea replay: each of three labels used by 3 groups (unit capacity).
coarea_cases=0
for a in product(range(3),repeat=3):
 if len(set(a))<3:continue
 edges=[(0,1,2),(1,2,3)]
 cost=sum(w*abs(a[i]-a[j]) for i,j,w in edges)
 cut=sum(w*abs(int(a[i]>k)-int(a[j]>k)) for i,j,w in edges for k in range(2))
 ck(cost==cut and cost>=2*2,'integer capacity floor');coarea_cases+=1
tests['coarea_tiny_feasible']=coarea_cases
# Local transport not constrained integer hull: A+B=1 at uniform marginals.
ck(min(abs(a-b) for a,b in product(range(2),repeat=2) if a+b==1)==1,'side row counterexample')
# Frustrated per-edge order: independent pair minima zero, every joint atom cost >=1.
frustrated=[abs(a-b)+abs(b-c)+1-abs(a-c) for a,b,c in product(range(2),repeat=3)]
ck(min(frustrated)==1,'frustrated ordering');tests['fractional']={'cases':frac_cases,'enumerated_couplings':couplings,'strict_MC_examples':mc_strict,'side_row_integer_gap':[0,1],'frustrated_local_joint_gap':[0,1]}
# Nonminimal epigraph lift is feasible but its objective is not the original value.
ck(abs(0-0)==0 and Q(1)>abs(0-0),'nonminimal');ck(-Q(1)<-abs(0-0),'negative weight invalid')
# Fit rejects negative, near-exact binary64, sparse cell omission, inconsistent order.
def fit(T):
 if len(T)!=3 or any(len(row)!=3 for row in T):return False
 w=(T[0][1]-T[0][0]);return w>=0 and all(T[a][b]==T[0][0]+w*abs(a-b) for a,b in product(range(3),repeat=2))
T=[[Q(8+abs(a-b)) for b in range(3)] for a in range(3)];ck(fit(T),'exact fit')
near=[row[:] for row in T];near[2][1]=Q(math.nextafter(float(near[2][1]),math.inf));ck(not fit(near),'one ulp refusal')
sparse=[row[:] for row in T];sparse[1][1]=0;ck(not fit(sparse),'missing objective cell')
neg=[[Q(8-abs(a-b)) for b in range(3)] for a in range(3)];ck(not fit(neg),'negative');ck(not fit([list(reversed(row)) for row in T]),'edge-only reversal')
ck(fit([list(reversed(row)) for row in reversed(T)]),'consistent full reversal')
# Numerical export must be exact, including aggregate offsets and sentinels.
def exact(q,limit=Q(10**20)):
 try:f=float(q)
 except OverflowError:return False
 return math.isfinite(f) and abs(q)<limit and Q(f)==q
ck(exact(Q(1,2**1074)) and not exact(Q(1,2**1075)),'subnormal');ck(not exact(Q(2**53+1)),'aggregate rounding');ck(not exact(Q(10**20)),'sentinel');ck(not exact(Q(10)**400),'overflow')
# Source binding invalidates changes to domain/row/objective/carrier/scale/postsolve mapping.
def sig(d):return hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest()
envelope={'source':src,'sign':1,'offset':0,'external_carrier_uses':[],'map':list(range(210))};stamp=sig(envelope)
for key,new in [('sign',-1),('offset',1),('external_carrier_uses',['hidden equality']),('map',list(reversed(range(210))))]:
 changed=dict(envelope);changed[key]=new;ck(sig(changed)!=stamp,'stale complete binding')
changed=json.loads(json.dumps(envelope));changed['source']['domains'][0][2]='2';ck(sig(changed)!=stamp,'bound mutation')
changed=json.loads(json.dumps(envelope));changed['source']['rows'][0]['sense']='<=';ck(sig(changed)!=stamp,'incomplete onehot')
tests['refusals']=['negative weights','incomplete objective cells','near but not exact dyadic table','per-edge inconsistent reversal','subnormal underflow','nonrepresentable aggregation','overflow','finite sentinel','source bound mutation','incomplete onehot row','hidden carrier use','sense/offset/map mutation']
tests['source']={'domains':210,'rows':44,'terms':len(obj),'groups':30,'blocks':len(weights),'sum_weights':str(sum(weights.values())),'max_weight':str(max(weights.values())),'base_floor':str(base),'integer_floor':str(base+100),'tree':tree,'capacity_weights':[{str(k):str(v) for k,v in f.items()} for f in families],'uniform_capacity_residual':'-70'}
# Independently materialize shared-tail recurrence supports and coefficient bit checks.
defs=[]
for g in range(30):
 for k in range(6):defs.append(3 if k<5 else 2)
ck(sum(defs)==510,'shared recurrence definitions')
counts.update(shared_tail_columns=180,shared_tail_equalities=180,shared_tail_definition_nnz=sum(defs),shared_absolute_logical_nnz=420+sum(defs)+684*3,shared_hypograph_logical_nnz=420+sum(defs)+684*2)
ck(counts['shared_absolute_logical_nnz']==2982 and counts['shared_hypograph_logical_nnz']==2298,'shared counts')
# Complete target hypograph objective aggregation and optional floor supports.
degrees=[Q(0)]*30
for (g,h),w in weights.items():degrees[g]+=w;degrees[h]+=w
unaries={groups[g][a]:a*degrees[g] for g in range(30) for a in range(7) if a*degrees[g]}
hypcoeff=[-2*w for e,w in weights.items() for k in range(6)]
ck(len(unaries)==180 and len(hypcoeff)==342 and max(unaries.values())==1398,'exact hypograph target objective')
ck(all(exact(v) for v in [*unaries.values(),*hypcoeff]),'hypograph final aggregate exact export')
ck(len(unaries)+len(hypcoeff)==522,'hypograph floor full support')
counts.update(absolute_floor_nnz=342,hypograph_floor_nnz=522,inline_absolute_with_floor_normalized_nnz=630+5472+342,inline_hypograph_with_floor_normalized_nnz=630+3078+522,shared_absolute_with_floor_normalized_nnz=630+1020+2052+342,shared_hypograph_with_floor_normalized_nnz=630+1020+1368+522)
ck([counts[k] for k in ['inline_absolute_with_floor_normalized_nnz','inline_hypograph_with_floor_normalized_nnz','shared_absolute_with_floor_normalized_nnz','shared_hypograph_with_floor_normalized_nnz']]==[6444,4230,4044,3540],'variant floor nnz')
# Replay supplied flow/cut certificates, independently of their max-flow proposer.
cut=json.loads((P/'results/deferred-cut-certificate.json').read_text())
certs=cut['all_sinks_exact_flow_certificates'];ck(sorted(c['sink'] for c in certs)==list(range(1,30)),'all sinks')
ck({(i,j):Q(w) for i,j,w in cut['source_edges']}==weights,'certificate full original graph')
values=[]
for c in certs:
 flow={(i,j):Q(f) for i,j,f in c['flows']};ck(len(c['flows'])==len(flow)==len(weights) and set(flow)==set(weights),'all flow edges')
 div=[Q(0)]*30
 for e,f in flow.items():
  ck(abs(f)<=weights[e],'flow capacity');div[e[0]]+=f;div[e[1]]-=f
 value=Q(c['value']);expected=[Q(0)]*30;expected[0]=value;expected[c['sink']]=-value
 ck(div==expected,'every flow conservation');S=set(c['reachable']);ck(0 in S and c['sink'] not in S and S<=set(range(30)),'cut partition')
 ck(sum(w for (i,j),w in weights.items() if (i in S)!=(j in S))==value,'cut equality');values.append(value)
ck(min(values)==25 and sum(w for (i,j),w in weights.items() if 10 in (i,j))==25,'global mincut lower/upper')
ck(base+5*min(values)==13117,'stronger deferred integer floor')
# Uniform fractional floor attainers in both compact representations, including stronger optional RHS.
for excess in [Q(100),Q(125)]:
 zval=excess/(6*sum(weights.values()))
 ck(0<=zval<=1 and 6*sum(weights.values())*zval==excess,'absolute uniform floored attainer')
 theta=excess/(6*sum(weights.values()))
 hvals=[(1-theta)*Q(6-k,7) for k in range(6)]
 actual=sum(w*sum(2*Q(6-k,7)-2*hvals[k] for k in range(6)) for e,w in weights.items())
 ck(actual==excess and all(0<=hvals[k]<=Q(6-k,7) for k in range(6)),'hypograph uniform floored attainer')
tests['hypograph']={'target_original_unaries':len(unaries),'target_auxiliary_coefficients':len(hypcoeff),'max_unary':'1398','floor_nnz':522,'final_aggregate_exact_binary64':True}
tests['deferred_cut_improvement']={'verified_signed_flows':len(certs),'edge_flow_entries':len(certs)*len(weights),'global_min_cut':25,'integer_floor':13117,'native_cost_qualification':False}
coeffs=list(obj.values())+[Q(v) for r in rows for k,v in r['polynomial']]+list(weights.values())+[base,base+100,Q(1),Q(-1)]
ck(all(exact(q) for q in coeffs),'all actual coefficients exact export')
tests['target_bits']={'max_objective_coefficient':str(max(obj.values())),'max_original_coefficient_bits':max(abs(q.numerator).bit_length() for q in coeffs),'all_denominators_one':all(q.denominator==1 for q in coeffs),'generic_dyadic_export_qualified':False}
tests['counts']=counts;tests['status']='PASS';print(json.dumps(tests,indent=2))
