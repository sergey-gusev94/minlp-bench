"""Independent pure source/evidence review; never loads a native package or solves a model."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import ast,hashlib,json,subprocess,re
R=Path(__file__).resolve().parents[2];A=R/'inputs/budget-star-support'
def js(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Independently decode the original prefix AST, then recover coefficients by
# evaluations of a proved degree<=2 tree, rather than import the packet parser.
s=[x.split('#')[0].strip() for x in (R/'source/ex2_1_8.nl').read_text().splitlines()]
assert s[1].split()==['24','10','1','0','10'] and s[6].split()==['0','0','0','0','0']
assert s[10]=='b' and s[11:35]==['0 0 100']*24
k=s.index('r');totals=[]
for ln in s[k+1:k+11]:
 code,num=ln.split();assert code=='4';totals.append(Q(num))
assert totals==[8,24,20,24,16,12,29,41,13,21]
k=s.index('O0 0')+1
# Reject unrecognized operators instead of treating them as zero.
def parse():
 global k
 ln=s[k];k+=1
 if ln[0]=='n':return ('c',Q(ln[1:]))
 if ln[0]=='v':return ('v',int(ln[1:]))
 if ln=='o16':return ('neg',parse())
 if ln=='o2':return ('mul',parse(),parse())
 assert ln=='o54',ln
 n=int(s[k]);k+=1;return ('sum',tuple(parse() for _ in range(n)))
tree=parse()
def deg(t):
 if t[0]=='c':return 0
 if t[0]=='v':return 1
 if t[0]=='neg':return deg(t[1])
 if t[0]=='mul':return deg(t[1])+deg(t[2])
 return max(map(deg,t[1]))
def ev(t,x):
 if t[0]=='c':return t[1]
 if t[0]=='v':return x[t[1]]
 if t[0]=='neg':return -ev(t[1],x)
 if t[0]=='mul':return ev(t[1],x)*ev(t[2],x)
 return sum(ev(u,x) for u in t[1])
assert deg(tree)==2
zero=[Q(0)]*24;assert ev(tree,zero)==0
linear=[];square=[]
for j in range(24):
 x=zero.copy();x[j]=1;plus=ev(tree,x);x[j]=-1;minus=ev(tree,x)
 linear.append((plus-minus)/2);square.append((plus+minus)/2)
for i,j in combinations(range(24),2):
 x=zero.copy();x[i]=x[j]=1;assert ev(tree,x)==linear[i]+square[i]+linear[j]+square[j]
assert linear==list(map(Q,[300,270,460,800,740,600,540,380,300,490,380,760,430,250,390,600,210,830,470,680,360,290,400,310]))
assert square==list(map(Q,[-7,-4,-6,-8,-12,-9,-14,-7,-13,-12,-8,-4,-7,-9,-16,-8,-4,-10,-21,-13,-17,-9,-8,-4]))
for j in range(10):
 c=s.index('C'+str(j));assert s[c+1]=='n0'
 jx=next(i for i,v in enumerate(s) if v.startswith('J'+str(j)+' '));n=int(s[jx].split()[1]);entries={int(u.split()[0]):Q(u.split()[1]) for u in s[jx+1:jx+1+n]}
 ids=list(range(4*j,4*j+4)) if j<6 else list(range(j-6,24,4));assert entries==dict.fromkeys(ids,Q(1))
g=s.index('G0 24');assert s[g+1:]==[str(i)+' 0' for i in range(24)]
print('PASS independent degree-certified evaluations: complete stored24-variable objective, all10 source equalities, domains, sense and zero offset.')
# Eliminate x3 and enumerate all 56 triples of active halfspaces in 3D.
caps=[Q(24),Q(24),Q(13),Q(21)]
h=[]
for j in range(3):
 row=[Q(0)]*3;row[j]=1;h.append((row,caps[j]));h.append(([-x for x in row],Q(0)))
h.extend([([Q(1)]*3,Q(24)),([-Q(1)]*3,-Q(3))])
def solve(a,b):
 m=[list(row)+[v] for row,v in zip(a,b)];n=len(b)
 for j in range(n):
  p=next((p for p in range(j,n) if m[p][j]),None)
  if p is None:return None
  m[j],m[p]=m[p],m[j];div=m[j][j];m[j]=[v/div for v in m[j]]
  for p in range(n):
   if p!=j:
    mul=m[p][j];m[p]=[v-mul*w for v,w in zip(m[p],m[j])]
 return tuple(row[-1] for row in m)
vs=set()
for ix in combinations(range(8),3):
 x=solve([h[i][0] for i in ix],[h[i][1] for i in ix])
 if x is not None and all(sum(a*b for a,b in zip(row,x))<=rhs for row,rhs in h):vs.add(x+(24-sum(x),))
def value(x):return sum(linear[i+4]*v+square[i+4]*v*v for i,v in enumerate(x))
assert len(vs)==8 and min(map(value,vs))==6387
assert {i:len({caps[j] for j in range(4) if i!=j}) for i in range(4)}=={0:3,1:3,2:2,3:2}
res=js(R/'evidence/exact-check.json');assert vs=={tuple(map(Q,v['x'])) for v in res['distinct_vertices']}
assert res['early_row_hull_value']=='6387' and res['early_query_original']==['0','0','3','21']
print('PASS independent56 active-face systems:8 distinct vertices, min6387, normalized leaf type counts3,3,2,2; epigraph envelope at the extreme early x equals6387.')
ob=js(A/'source/discopt-observation.json');cert=js(A/'source/lp-certificate.json');mp={ast.literal_eval(key):v for key,v in ob['monomial_map'].items()};x=list(map(Q,cert['primal']))
assert [x[j] for j in range(4,8)]==[0,0,3,21]
assert [x[mp[j,2]]-x[j]*x[j] for j in range(4,8)]==[0,0,30,0]
assert sum(linear[j]*x[j]+square[j]*x[mp[j,2]] for j in range(4,8))==5967
assert 6387+square[7]==6380
print('PASS square discrepancy30 on z6 contributes -420; upward slack invalidates sign, authenticated downward square relation is sufficient.')
lp=ob['lp_matrix'];a=[[Q(v) for v in row] for row in lp['A']];b=list(map(Q,lp['b']));c=list(map(Q,lp['c']));bounds=[[Q(v) for v in pair] for pair in lp['bounds']];y=list(map(Q,cert['inequality_dual']));zl=list(map(Q,cert['lower_dual']));zu=list(map(Q,cert['upper_dual']))
assert len(a)==116 and len(c)==48
assert all(sum(u*v for u,v in zip(row,x))<=rhs for row,rhs in zip(a,b))
assert all(l<=v<=u for (l,u),v in zip(bounds,x))
assert all(v<=0 for v in y+zu) and all(v>=0 for v in zl)
assert all(sum(row[j]*y[i] for i,row in enumerate(a))+zl[j]+zu[j]==c[j] for j in range(48))
upper=sum(u*v for u,v in zip(c,x));lower=sum(u*v for u,v in zip(b,y))+sum(l*v+u*w for (l,u),v,w in zip(bounds,zl,zu))
assert upper==14439 and upper-lower==Q(70947,175921860444160)
print('PASS all actual saved116 LP rows,48 columns, primal/dual signs/stationarity, early objective bracket; no current native certificate inferred.')
# Authenticate successful copied Git reads independently against the exact objects.
records=js(R/'source/git-capture.json');failure=[]
for rec in records:
 if rec['exit']:
  failure.append(rec['source_path']);continue
 out=subprocess.run(rec['argv'],capture_output=True,check=True).stdout
 assert hashlib.sha256(out).hexdigest()==rec['sha256']==sha(R/rec['path'])
assert failure==['python/discopt/result.py']
for fn in ['discopt-authentication.json']:
 d=js(R/'evidence'/fn);assert d['python_files']==377 and d['build_inputs']==139
 assert all(e['expected']==e['sha256'] for e in d['checks'])
old=js(A/'source/discopt-rust-authentication.json');new=js(R/'evidence/discopt-authentication.json');assert old['installed_extension_sha256']==js(R/'evidence/facilities-discopt.json')['extension_sha256']
sc=js(R/'evidence/scip-authentication.json');assert sc['sha256']==js(A/'source/scip-command.json')['binary_sha256']
fs=js(R/'evidence/facilities-scip.json');assert fs['loaded_library_identity']=={'SCIPmajorVersion':10,'SCIPminorVersion':0,'SCIPtechVersion':2,'SCIPgetGitHash':'NoGitInfo'}
assert not sc['immutable_snapshot_shared_libraries']
print('PASS immutable Git blobs, bounded authentication chains, wrong-binding refusal and preserved failed source lookup.')
# Inspect actual source data flow; no callback installed.
bind=(R/'source/discopt/crates/discopt-python/src/spatial_bindings.rs').read_text();part=bind[bind.index('let mut observe ='):bind.index('let observer:')]
assert 'assemble_node_lp(spec_ref, o.lo, o.hi)' in part and 'r.x' not in part and 'inherited_cuts' not in part and 'end_basic_vars' not in part
core=(R/'source/discopt/crates/discopt-core/src/bnb/spatial_tree.rs').read_text();assert core.index('let (cuts, rounds_done, added) = separation_loop(')<core.index('obs(&NodeObservation')<core.index('// Apply OBBT-tightened bounds')
scnl=(R/'source/scip/src/scip/cons_nonlinear.c').read_text();assert 'ownerdata->nlocksneg > 0 && auxvarvalue > SCIPexprGetEvalValue(expr)' in scnl and 'ownerdata->nlockspos > 0 && SCIPexprGetEvalValue(expr) > auxvarvalue' in scnl
assert 'SCIPvarMarkRelaxationOnly(ownerdata->auxvar)' in scnl
cli=(R/'source/scip/src/scip/dialog_default.c').read_text();assert 'SCIPprintBestSol(scip, NULL, printzeros)' in cli and 'SCIPprintBestTransSol(scip, NULL, FALSE)' in cli
print('PASS actual source supports missing LP primal/cut-matrix consistency, callback routing limits, one-sided lock signs and best-incumbent CLI role. Acquisition failure gives no redundancy conclusion.')
# Read and hash full antecedent evidence without rerunning its captures/checkers.
seal=js(A/'FINAL-SEAL.json');assert sha(A/'content-manifest.json')==seal['scientific_manifest']['sha256']
manifest=js(A/'content-manifest.json')
for e in manifest['files']:assert sha(A/e['path'])==e['sha256']
for rev in seal['fresh_independent_entire_final_reviews']:
 for key in ['report','receipt']:assert sha(A/rev[key]['path'])==rev[key]['sha256']
# Parse complete structured source/candidate/observation records as saved evidence.
models=js(A/'source/default-read-models.json');census=js(A/'source/census.json');candidates=js(A/'source/candidates.json');summary=js(A/'source/summary.json')
assert len(census)==1609 and sum(e['selected'] for e in census)==164 and len(candidates)==88 and summary['parsed']==155 and len(summary['failures'])==9
for e in census:
 if e['selected']:assert sha(A/'source/selected-nl'/ (e['name']+'.nl'))==e['sha256']
assert 'first SCIP CLI entered advanced menu and read no model despite exit zero' in seal['preserved_failures']
print('PASS complete antecedent scientific hashes, entire earlier review hashes, selected164 source hashes and saved bounded counts/refusals; no renewed global scan or native observation.')
