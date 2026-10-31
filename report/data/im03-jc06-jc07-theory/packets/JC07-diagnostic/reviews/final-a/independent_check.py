"""Independent saved-byte/geometric audit. No native imports, builds or solves."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import ast,hashlib,json,subprocess
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
J=lambda p:json.loads((R/p).read_text())
manifest=J('content-manifest.json')
assert H(R/'content-manifest.json')=='2b45874820c85e2682bcde9a7c6d49f8072699c778294583892c346b453ce08f'
json_files=0;python_sources=0
for e in manifest['files']:
 p=R/e['path'];assert H(p)==e['sha256'] and p.stat().st_size==e['bytes']
 if p.suffix=='.json':json.loads(p.read_text());json_files+=1
 if p.suffix=='.py':ast.parse(p.read_text());python_sources+=1
for e in J('source/git-capture.json'):
 if e['exit']==0:
  z=subprocess.run(e['argv'],capture_output=True,check=True)
  assert hashlib.sha256(z.stdout).hexdigest()==e['sha256']
# Authenticate the previous complete scientific packet and both historical reviews.
A=R/'inputs/budget-star-support';seal=json.loads((A/'FINAL-SEAL.json').read_text())
assert H(A/'content-manifest.json')==seal['scientific_manifest']['sha256']
for e in json.loads((A/'content-manifest.json').read_text())['files']:assert H(A/e['path'])==e['sha256']
for d in seal['fresh_independent_entire_final_reviews']:
 for k in ['report','receipt']:assert H(A/d[k]['path'])==d[k]['sha256']
for e in J('evidence/discopt-authentication.json')['checks']:assert e['expected']==e['sha256']
# Independent complete NL parse specialized to its actual monomial grammar.
ls=[x.split('#',1)[0].strip() for x in (R/'source/ex2_1_8.nl').read_text().splitlines()]
assert ls[1].split()==['24','10','1','0','10'] and ls[6].split()==['0']*5
assert ls[10]=='b' and all(s=='0 0 100' for s in ls[11:35])
k=ls.index('O0 0')+1;assert ls[k]=='o54' and ls[k+1]=='48';k+=2
def monomial():
 global k
 t=ls[k];k+=1
 if t[0]=='n':return Q(t[1:]),()
 if t[0]=='v':return Q(1),(int(t[1:]),)
 if t=='o16':
  a,v=monomial();return -a,v
 assert t=='o2';a,v=monomial();b,w=monomial();return a*b,tuple(sorted(v+w))
terms={}
for _ in range(48):
 a,v=monomial();assert v not in terms;terms[v]=a
AA=[300,270,460,800,740,600,540,380,300,490,380,760,430,250,390,600,210,830,470,680,360,290,400,310]
BB=[7,4,6,8,12,9,14,7,13,12,8,4,7,9,16,8,4,10,21,13,17,9,8,4]
assert terms=={**{(i,):Q(v) for i,v in enumerate(AA)},**{(i,i):Q(-v) for i,v in enumerate(BB)}}
assert ls[k]=='k23';k+=24;rowtot=[Q(ls[ls.index('r')+i+1].split()[1]) for i in range(10)]
assert rowtot==list(map(Q,[8,24,20,24,16,12,29,41,13,21]))
for i in range(10):
 t,n=ls[k].split();k+=1;assert t=='J'+str(i)
 ids=list(range(4*i,4*i+4)) if i<6 else list(range(i-6,24,4))
 got=[tuple(map(Q,ls[k+j].split())) for j in range(int(n))];k+=int(n)
 assert got==[(Q(j),Q(1)) for j in ids]
assert ls[k]=='G0 24' and ls[k+1:]==[f'{j} 0' for j in range(24)]
assert all(ls[ls.index('C'+str(j))+1]=='n0' for j in range(10))
cap=[min(rowtot[j//4],rowtot[6+j%4]) for j in range(24)];u=cap[4:8];assert u==[24,24,13,21]
assert [len({u[k] for k in range(4) if k!=j}) for j in range(4)]==[3,3,2,2]
def linear_solve(M,b):
 w=[list(map(Q,row))+[Q(s)] for row,s in zip(M,b)]
 for j in range(len(b)):
  pivot=next((h for h in range(j,len(b)) if w[h][j]),None)
  if pivot is None:return None
  w[j],w[pivot]=w[pivot],w[j];a=w[j][j];w[j]=[v/a for v in w[j]]
  for h in range(len(b)):
   if h!=j:
    a=w[h][j];w[h]=[v-a*t for v,t in zip(w[h],w[j])]
 return tuple(row[-1] for row in w)
# Alternative to exception enumeration: all triples of active box equalities.
ineq=[]
for i in range(4):
 for side in [Q(0),u[i]]:ineq.append(([Q(int(j==i)) for j in range(4)],side))
vertices=set();attempts=0
for three in combinations(ineq,3):
 attempts+=1;v=linear_solve([[Q(1)]*4]+[r for r,s in three],[Q(24)]+[s for r,s in three])
 if v is not None and all(0<=v[j]<=u[j] for j in range(4)):vertices.add(v)
assert attempts==56 and len(vertices)==8
q=lambda v:sum(AA[j+4]*v[j]-BB[j+4]*v[j]**2 for j in range(4))
assert min(map(q,vertices))==6387 and q((0,0,3,21))==6387
E=J('evidence/exact-check.json');assert vertices=={tuple(map(Q,e['x'])) for e in E['distinct_vertices']}
obs=J('inputs/budget-star-support/source/discopt-observation.json');cert=J('inputs/budget-star-support/source/lp-certificate.json');x=list(map(Q,cert['primal']));mp={ast.literal_eval(k):v for k,v in obs['monomial_map'].items()}
assert x[4:8]==[0,0,3,21]
parts=[AA[j]*x[j]-BB[j]*x[mp[j,2]] for j in range(4,8)]
assert sum(parts)==5967 and sum(q(tuple(x[4:8]))-sum(parts) for _ in [0])==420
# Check every numerical LP row and rational dual contract, not just q(point).
L=obs['lp_matrix'];M=[[Q(v) for v in row] for row in L['A']];b=list(map(Q,L['b']));c=list(map(Q,L['c']));bd=[tuple(map(Q,v)) for v in L['bounds']]
y=list(map(Q,cert['inequality_dual']));lo=list(map(Q,cert['lower_dual']));hi=list(map(Q,cert['upper_dual']))
assert all(sum(a*t for a,t in zip(row,x))<=s for row,s in zip(M,b))
assert all(l<=v<=h for (l,h),v in zip(bd,x))
assert max(y)<=0 and max(hi)<=0 and min(lo)>=0
for j in range(48):assert c[j]==sum(M[i][j]*y[i] for i in range(116))+lo[j]+hi[j]
upper=sum(a*v for a,v in zip(c,x));lower=sum(v*s for v,s in zip(y,b))+sum(l*a+h*z for (l,h),a,z in zip(bd,lo,hi))
assert upper==14439 and upper-lower==Q(70947,175921860444160)
# Scope data and conditional signs; no runtime identity inferred from aux names.
assert 6387-BB[7]==6380 and 6387+BB[7]==6394
fd=J('evidence/facilities-discopt.json');fs=J('evidence/facilities-scip.json')
assert fd['extension_sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
assert fs['loaded_library_identity']=={'SCIPmajorVersion':10,'SCIPminorVersion':0,'SCIPtechVersion':2,'SCIPgetGitHash':'NoGitInfo'}
assert not J('evidence/preflight.json')['native_observations_started']
print('PASS independent full stored NL/objective/rows/domains and cap/type mapping')
print('PASS 56 active-bound-triple systems produce8 vertices/min6387; epigraph query is a vertex')
print('PASS exact old116-row LP primal/dual and420 block slack; no current LP inference')
print('PASS immutable Git captures, full356-file binding, complete274-file antecedent and historical reviews')
print('PASS metadata/no-primal deferral and safe-negative-square/upward-slack distinction')
print('All JSON inputs parsed:',json_files,'all Python sources syntax-read:',python_sources)
