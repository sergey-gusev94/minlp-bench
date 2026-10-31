"""Pure exact checks. Writes only a requested output path; never invokes a solver."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
import ast,hashlib,json,sys
R=Path(__file__).resolve().parent
A=R/'inputs/budget-star-support'
def load(p):return json.loads((R/p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def poly_add(a,b):
 d=a.copy()
 for k,v in b.items():d[k]=d.get(k,F(0))+v
 return {k:v for k,v in d.items() if v}
def poly_mul(a,b):
 d={}
 for k,v in a.items():
  for l,w in b.items():
   m=tuple(sorted(k+l));d[m]=d.get(m,F(0))+v*w
 return {k:v for k,v in d.items() if v}
lines=[s.split('#')[0].strip() for s in (R/'source/ex2_1_8.nl').read_text().splitlines()]
assert lines[1].split()==['24','10','1','0','10']
assert lines[6].split()==['0','0','0','0','0']
i=10
assert lines[i]=='b';bounds=[tuple(map(F,lines[j].split()[1:])) for j in range(i+1,i+25)];assert all(lines[j].split()[0]=='0' for j in range(i+1,i+25));i+=25
assert bounds==[(F(0),F(100))]*24
assert lines[i]=='x9';warmstart=lines[i+1:i+10];i+=10
assert lines[i]=='r';totals=[]
for j in range(i+1,i+11):
 code,v=lines[j].split();assert code=='4';totals.append(F(v))
i+=11
assert totals==list(map(F,[8,24,20,24,16,12,29,41,13,21]))
def expr():
 global i
 t=lines[i];i+=1
 if t.startswith('n'):return {():F(t[1:])}
 if t.startswith('v'):return {(int(t[1:]),):F(1)}
 if t=='o16':return {k:-v for k,v in expr().items()}
 if t=='o2':return poly_mul(expr(),expr())
 if t=='o54':
  n=int(lines[i]);i+=1;d={}
  for _ in range(n):d=poly_add(d,expr())
  return d
 raise AssertionError(t)
for j in range(10):
 assert lines[i]=='C'+str(j);i+=1;assert expr()=={():F(0)}
assert lines[i]=='O0 0';i+=1;q=expr();assert len(q)==48
assert lines[i]=='k23';i+=24
rows=[]
for j in range(10):
 tag,n=lines[i].split();assert tag=='J'+str(j);i+=1;n=int(n);row={}
 for _ in range(n):
  k,v=lines[i].split();i+=1;row[int(k)]=F(v)
 ids=list(range(4*j,4*j+4)) if j<6 else list(range(j-6,24,4));assert row==dict.fromkeys(ids,F(1));rows.append(row)
assert lines[i]=='G0 24';i+=1
for j in range(24):
 k,v=lines[i].split();i+=1;assert int(k)==j and F(v)==0
assert i==len(lines)
src=load('source/ex2_1_8-model.json');assert q=={tuple(k):F(v) for k,v in src['objective_min']};assert src['original_sense']=='minimize'
for j,row in enumerate(src['rows']):assert row['sense']=='==' and {tuple(k):F(v) for k,v in row['polynomial']}=={():-totals[j],**{(k,):v for k,v in rows[j].items()}}
assert all(v['bounds']==['0','100'] and v['type']=='continuous' for v in src['variables'])
caps=[min(totals[j//4],totals[6+j%4]) for j in range(24)];ids=list(rows[1]);assert ids==[4,5,6,7] and [caps[j] for j in ids]==list(map(F,[24,24,13,21]))
assert [q[j,] for j in ids]==list(map(F,[740,600,540,380])) and [q[j,j] for j in ids]==list(map(F,[-12,-9,-14,-7]))
def value(v):return sum(q[j,]*x+q[j,j]*x*x for j,x in zip(ids,v))
vertices=set();patterns=0;feasible_patterns=0
for ex in range(4):
 rest=[j for j in range(4) if j!=ex]
 for bits in product((0,1),repeat=3):
  patterns+=1;v=[F(0)]*4
  for j,b in zip(rest,bits):v[j]=b*caps[ids[j]]
  v[ex]=totals[1]-sum(v)
  if 0<=v[ex]<=caps[ids[ex]]:vertices.add(tuple(v));feasible_patterns+=1
vertices=sorted(vertices);vals=[value(v) for v in vertices];assert patterns==32 and len(vertices)==8 and min(vals)==6387
att=vertices[vals.index(min(vals))];assert att==(0,0,3,21)
ob=load('inputs/budget-star-support/source/discopt-observation.json');cert=load('inputs/budget-star-support/source/lp-certificate.json');mp={ast.literal_eval(k):v for k,v in ob['monomial_map'].items()};xp=list(map(F,cert['primal']));early_x=[xp[j] for j in ids];early=sum(q[j,]*xp[j]+q[j,j]*xp[mp[j,2]] for j in ids);assert early==5967
# Independent exact verification of the saved early numerical LP certificate.
lp=ob['lp_matrix'];M=[[F(v) for v in row] for row in lp['A']];rhs=list(map(F,lp['b']));c=list(map(F,lp['c']));bnd=[[F(v) for v in pair] for pair in lp['bounds']]
y=list(map(F,cert['inequality_dual']));zl=list(map(F,cert['lower_dual']));zu=list(map(F,cert['upper_dual']))
assert len(M)==116 and len(xp)==len(c)==48 and F(lp['offset'])==0
assert all(sum(a*x for a,x in zip(row,xp))<=v for row,v in zip(M,rhs))
assert all(l<=x<=u for (l,u),x in zip(bnd,xp))
assert all(v<=0 for v in y+zu) and all(v>=0 for v in zl)
assert all(sum(M[i][j]*y[i] for i in range(116))+zl[j]+zu[j]==c[j] for j in range(48))
assert c==[q.get((j,),F(0)) if j<24 else next(q[k[0],k[0]] for k,col in mp.items() if col==j) for j in range(48)]
upper=sum(a*x for a,x in zip(c,xp));lower=sum(a*v for a,v in zip(y,rhs))+sum(l*a+u*b for (l,u),a,b in zip(bnd,zl,zu))
assert upper==14439 and upper-lower==F(70947,175921860444160)

# Exact envelope value at the HISTORICAL early original query only. Enumerate all
# 8 choose 4=70 bases, checking degeneracies; basic solutions may contain zeros.
def solve(M,b):
 a=[list(row)+[v] for row,v in zip(M,b)];n=len(b)
 for k in range(n):
  p=next((p for p in range(k,n) if a[p][k]),None)
  if p is None:return None
  a[p],a[k]=a[k],a[p];s=a[k][k];a[k]=[v/s for v in a[k]]
  for p in range(n):
   if p!=k:
    s=a[p][k];a[p]=[v-s*w for v,w in zip(a[p],a[k])]
 return [row[-1] for row in a]
best=None;checked=0;feasible=0
for ix in combinations(range(8),4):
 checked+=1;M=[[F(1)]*4]+[[vertices[k][j] for k in ix] for j in range(3)];lam=solve(M,[F(1)]+early_x[:3])
 if lam is None or min(lam)<0:continue
 assert [sum(l*vertices[k][j] for l,k in zip(lam,ix)) for j in range(4)]==early_x
 feasible+=1;v=sum(l*vals[k] for l,k in zip(lam,ix))
 if best is None or v<best[0]:best=(v,ix,lam)
assert best is not None and best[0]>=6387
# Auxiliary-sign counterexample and sufficient safe one-sided sign, on source row.
graph=F(6387);bad=graph+q[7,7] # increase square slack by 1 at a graph minimum
assert bad<6387
safe=graph-q[7,7] # decrease square auxiliary by 1: cost can only increase
assert safe>=6387
# Every originally copied sealed byte and every successful immutable source read.
inv=load('inputs/antecedent-inventory.json')
for e in inv['files']:assert sha(R/e['path'])==e['sha256']
for e in load('source/git-capture.json'):
 if e['exit']==0:assert sha(R/e['path'])==e['sha256']
pre=load('evidence/preflight.json');assert pre['release_sha256']=='60ee486c9f2a48947b98e9c7fb991466fe2316f90ca490460cd6cc344572c50e'
assert pre['report_gate_sha256']=='150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f'
assert not pre['native_observations_started']
fd=load('evidence/facilities-discopt.json');fs=load('evidence/facilities-scip.json');assert fd['extension_sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224';assert fs['loaded_library_identity']['SCIPgetGitHash']=='NoGitInfo'
bind=(R/'source/discopt/crates/discopt-python/src/spatial_bindings.rs').read_text();observer=bind[bind.index('let mut observe ='):bind.index('let observer:')];keys=__import__('re').findall(r'd.set_item\(\s*"([^"]+)"',observer);assert 'x' not in keys and 'end_col_status' in keys and 'end_basic_vars' not in keys
out={'status':'PASS','full_original_domains':24,'full_original_rows':10,'full_objective_terms':48,'sense':'minimize','offset':'0','ids':ids,'a':[str(q[j,]) for j in ids],'b':[str(-q[j,j]) for j in ids],'caps':[str(caps[j]) for j in ids],'patterns':patterns,'feasible_patterns_including_duplicates':feasible_patterns,'distinct_vertices':[{'x':list(map(str,v)),'q':str(value(v))} for v in vertices],'support':'6387','attainer':list(map(str,att)),'early_query_original':list(map(str,early_x)),'early_lifted_value':str(early),'early_graph_support_slack':str(early-6387),'row_hull_basis_systems':checked,'row_hull_feasible_bases':feasible,'early_row_hull_value':str(best[0]),'early_row_hull_lambda':{'indices':best[1],'lambda':list(map(str,best[2]))},'upward_square_slack_counterexample':str(bad),'downward_square_slack_example':str(safe),'discopt_observer_exported_keys':keys,'antecedent_files_verified':len(inv['files']),'native_current_query_acquired':False,'post_default_violation':None,'ready_for_code':False}
s=json.dumps(out,indent=2)+'\n'
if len(sys.argv)>1:Path(sys.argv[1]).write_text(s)
else:print(s,end='')
