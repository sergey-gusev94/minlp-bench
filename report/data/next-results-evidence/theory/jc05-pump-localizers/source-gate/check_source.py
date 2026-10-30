"""Exact standalone source semantic census; does not import or execute solvers."""
from pathlib import Path
from fractions import Fraction as F
import ast, re, json, hashlib
R=Path(__file__).resolve().parent
manifest=json.loads((R/'source-manifest.json').read_text())
for entry in manifest['files']:
 data=(R/entry['path']).read_bytes()
 assert len(data)==entry['bytes'] and hashlib.sha256(data).hexdigest()==entry['sha256'],entry['path']
G=R/'inputs/notes/research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms'
N=R/'inputs/official/waterno2_06.nl'
def add(a,b,scale=F(1)):
 out=a.copy()
 for m,c in b.items():out[m]=out.get(m,F(0))+scale*c
 return {m:c for m,c in out.items() if c}
def mul(a,b):
 out={}
 for m,c in a.items():
  for n,d in b.items():
   k=tuple(sorted(m+n));out[k]=out.get(k,F(0))+c*d
 return {m:c for m,c in out.items() if c}
def power(a,n):
 out={():F(1)}
 for _ in range(n):out=mul(out,a)
 return out
def gpoly(s):
 s=' '.join(s.split())
 tree=ast.parse(s.strip(),mode='eval')
 def walk(x):
  if isinstance(x,ast.Constant):return {():F(ast.get_source_segment(s.strip(),x))}
  if isinstance(x,ast.Name):return {(x.id,):F(1)}
  if isinstance(x,ast.UnaryOp):return {m:(-c if isinstance(x.op,ast.USub) else c) for m,c in walk(x.operand).items()}
  if isinstance(x,ast.BinOp):
   a,b=walk(x.left),walk(x.right)
   if isinstance(x.op,ast.Add):return add(a,b)
   if isinstance(x.op,ast.Sub):return add(a,b,F(-1))
   if isinstance(x.op,ast.Mult):return mul(a,b)
   if isinstance(x.op,ast.Div):return {m:c/b[()] for m,c in a.items()}
  if isinstance(x,ast.Call):return power(walk(x.args[0]),2 if x.func.id.lower()=='sqr' else int(walk(x.args[1])[()]))
  raise ValueError(ast.dump(x))
 return walk(tree.body)
raw=G.read_text(); equations=[]
for e,lhs,sense,rhs in re.findall(r'e(\d+)\.\.(.*?)=(E|G|L)=([^;]+);',raw,re.S):
 p=add(gpoly(lhs),gpoly(rhs),F(-1));equations.append((int(e),sense,p))
assert len(equations)==1235
nonlinear=[e for e in equations if any(len(m)>1 for m in e[2])]
nlv={v for _,_,p in nonlinear for m,c in p.items() if len(m)>1 for v in m}
num=lambda v:int(v[1:])
# AMPL orders nonlinear continuous, nonlinear integer, then linear continuous.
var_order=sorted([v for v in nlv if v[0]=='x'],key=num)+sorted([v for v in nlv if v[0]=='b'],key=num)+[f'x{i}' for i in range(56,998) if f'x{i}' not in nlv]
assert len(var_order)==996
mapping={v:i for i,v in enumerate(var_order)}
lines=N.read_text().splitlines();i=10; polys={};bounds=[];rowbounds=[];linear={}
def expr():
 global i
 line=lines[i];i+=1
 if line[0]=='n':return {():F(line[1:])} if F(line[1:]) else {}
 if line[0]=='v':return {(var_order[int(line[1:])],):F(1)}
 if line=='o2':return mul(expr(),expr())
 if line=='o5':
  base=expr();exp=expr();return power(base,int(exp[()]))
 raise ValueError((i,line))
while i<len(lines):
 line=lines[i];i+=1
 if line=='b': bounds=lines[i:i+996];i+=996
 elif line[0]=='x':i+=int(line[1:])
 elif line=='r':rowbounds=lines[i:i+1234];i+=1234
 elif line[0]=='C':polys[int(line[1:])]=expr()
 elif line[0]=='O':objective=expr()
 elif line[0]=='J':
  row,n=map(int,line[1:].split());p={}
  for entry in lines[i:i+n]:
   v,c=entry.split();p[(var_order[int(v)],)]=F(c)
  i+=n;linear[row]=p
 elif line[0]=='G':
  objlin={}
  for entry in lines[i:i+int(line.split()[1])]:
   v,c=entry.split();objlin[(var_order[int(v)],)]=F(c)
  objective=add(objective,objlin);i+=int(line.split()[1])
 elif line[0]=='k':i+=int(line[1:])
 else:raise ValueError((i,line))
# Certify every original bound, plus declared integrality, independently of rows.
pos=set(re.findall(r'[xb]\d+',re.search(r'Positive Variables(.*?);',raw,re.S).group(1)))
binvars=set(re.findall(r'b\d+',re.search(r'Binary Variables(.*?);',raw,re.S).group(1)))
assert binvars=={v for v in nlv if v[0]=='b'}
assert [int(x) for x in lines[6].split('#')[0].split()]==[0,0,0,54,0]
gbounds={v:([F(0),F(1)] if v in binvars else [F(0) if v in pos else None,None]) for v in var_order}
for v,kind,value in re.findall(r'([xb]\d+)\.(lo|up|fx)\s*=\s*([^;]+);',raw):
 if v in gbounds:
  if kind=='fx':gbounds[v]=[F(value),F(value)]
  else:gbounds[v][0 if kind=='lo' else 1]=F(value)
for col,line in enumerate(bounds):
 kind,*values=line.split();values=list(map(F,values))
 nb={'0':values,'1':[None,values[0]] if values else None,'2':[values[0],None] if values else None,'3':[None,None],'4':[values[0],values[0]] if values else None}[kind]
 assert nb==gbounds[var_order[col]],(col,var_order[col],nb,gbounds[var_order[col]])
objrow=equations[0][2];objc=objrow[('objvar',)]
gobjective={m:-c/objc for m,c in objrow.items() if m!=('objvar',)}
assert objective==gobjective
ordered=nonlinear+[e for e in equations if e not in nonlinear and e[0]!=1]
errors=[];rowmap={}
for row,(e,sense,p) in enumerate(ordered):
 q=add(polys[row],linear.get(row,{}));kind,*vals=rowbounds[row].split()
 expected_kind={'E':'4','G':'2','L':'1'}[sense]
 assert kind==expected_kind,(e,row,sense,rowbounds[row])
 q=add(q,{():-F(vals[0])})
 if q!=p:errors.append((e,row,p,q))
 rowmap[str(e)]=row
if errors:
 print('First mismatch',errors[0]);raise AssertionError(len(errors))
cert=json.loads((R/'inputs/notes/research-20261026-joint-convexification/directions/pump-head-band-cuts/certificate.json').read_text())
blocks=[]
for block in cert['source_mappings']:
 block=block.copy();cols={k:mapping[v] for k,v in block.items() if isinstance(v,str) and v in mapping}
 block['nl_columns_zero_based']=cols
 block['discopt_generated_names']={k:f'x{v}' for k,v in cols.items()}
 block['scip_without_col_names']={k:('i' if k=='gate' else 'x')+str(v) for k,v in cols.items()}
 defs={}
 for role in ['w2','w3','qw','q2','q3','qw2','q2w']:
  target=block[role];found=[]
  for e,sense,p in equations:
   if sense=='E' and len(p)==2 and (target,) in p and p[(target,)]==-1 and any(len(m)>1 for m in p):found.append(dict(gms=f'e{e}',nl_row=rowmap[str(e)]))
  assert len(found)==1,(target,found);defs[role]=found[0]
 block['defining_rows']=defs;block['literal_bounds']={k:[str(t) if t is not None else None for t in gbounds[v]] for k,v in block.items() if isinstance(v,str) and v in gbounds};blocks.append(block)
result=dict(status='PASS',gms_sha256=hashlib.sha256(G.read_bytes()).hexdigest(),nl_sha256=hashlib.sha256(N.read_bytes()).hexdigest(),all_rows_exactly_matched=1234,all_column_bounds_exactly_matched=996,binary_declarations_matched=54,objective_exactly_matched=True,nonlinear_rows=len(nonlinear),nl_columns=996,nl_continuous_nonlinear=sum(v[0]=='x' for v in nlv),nl_integer_nonlinear=sum(v[0]=='b' for v in nlv),variable_map_zero_based=mapping,all_literal_bounds={v:[str(t) if t is not None else None for t in b] for v,b in gbounds.items()},gms_equation_to_nl_row_zero_based=rowmap,blocks=blocks)
(R/'full-source-map.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','all_rows_exactly_matched','nonlinear_rows','nl_columns','nl_continuous_nonlinear','nl_integer_nonlinear','nl_sha256']}))
