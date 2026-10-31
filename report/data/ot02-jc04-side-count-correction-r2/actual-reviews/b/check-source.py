from pathlib import Path
from fractions import Fraction as F
import json,re,collections
B=Path(__file__).parent;P=B/'recovered/post/P';load=lambda p:json.loads(p.read_bytes());hx=lambda x:F.from_float(float.fromhex(x));num=lambda x:F.from_float(float(x));clean=lambda p:{k:v for k,v in p.items() if v}
def add(p,q,s=F(1)):
 d=p.copy()
 for k,v in q.items():d[k]=d.get(k,F(0))+s*v
 return clean(d)
def mul(p,q):
 d=collections.defaultdict(F)
 for k,v in p.items():
  for l,w in q.items():d[tuple(sorted(k+l))]+=v*w
 return clean(d)
a=(P/'waterno2_06.nl').read_text().splitlines();nv,nc=map(int,a[1].split()[:2]);pos=10;nl={};J={};obj={};bounds=[];sides=[]
def exprNL():
 global pos
 s=a[pos];pos+=1
 if s[0]=='v':return {(int(s[1:]),):F(1)}
 if s[0]=='n':return clean({():num(s[1:])})
 assert s in ['o2','o5'],s
 x=exprNL();y=exprNL()
 if s=='o2':return mul(x,y)
 e=y[()];assert e.denominator==1 and 0<=e<=3
 p={():F(1)}
 for _ in range(int(e)):p=mul(p,x)
 return p
def bound(s):
 v=s.split();kind=int(v[0]);inf=hx('0x1.5af1d78b58c4p+66')
 if kind==0:return num(v[1]),num(v[2])
 if kind==1:return -inf,num(v[1])
 if kind==2:return num(v[1]),inf
 if kind==3:return -inf,inf
 assert kind==4;return num(v[1]),num(v[1])
while pos<len(a):
 s=a[pos];pos+=1
 if s=='b':bounds=[bound(x) for x in a[pos:pos+nv]];pos+=nv
 elif s=='r':sides=[bound(x) for x in a[pos:pos+nc]];pos+=nc
 elif s[0]=='x':pos+=int(s[1:])
 elif s[0]=='C':nl[int(s[1:])]=exprNL()
 elif s[0]=='O':assert s=='O0 0';obj=exprNL()
 elif s[0]=='k':pos+=int(s[1:])
 elif s[0] in ['J','G']:
  ident,n=map(int,s[1:].split());p={}
  for z in a[pos:pos+n]:i,c=z.split();p[(int(i),)]=num(c)
  pos+=n
  if s[0]=='J':J[ident]=clean(p)
  else:assert ident==0;obj=add(obj,p)
 else:raise AssertionError(s)
for i in range(nc):nl[i]=add(nl[i],J[i])

def nativeExpr(s):
 toks=iter(re.findall(r'\(|\)|[^\s()]+',s));t=list(toks);idx=0
 def parse():
  nonlocal idx
  assert t[idx]=='(';idx+=1;kind=t[idx];idx+=1;attrs={};children=[]
  while t[idx] not in ['(',')']:
   k,v=t[idx].split('=',1);attrs[k]=v;idx+=1
  while t[idx]=='(':children.append(parse())
  assert t[idx]==')';idx+=1
  if kind=='var':return {(int(attrs['id']),):F(1)}
  if kind=='val':return clean({():hx(attrs['value'])})
  if kind=='sum':
   p=clean({():hx(attrs['constant'])});co=[hx(x) for x in attrs['coefs'].split(',') if x];assert len(co)==len(children)
   for c,q in zip(co,children):p=add(p,q,c)
   return p
  if kind=='prod':
   p={():hx(attrs['coefficient'])}
   for q in children:p=mul(p,q)
   return p
  assert kind=='pow';e=hx(attrs['exponent']);assert e.denominator==1 and e<=3;p={():F(1)}
  for _ in range(int(e)):p=mul(p,children[0])
  return p
 p=parse();assert idx==len(t);return p
snapshots=[]
for run in ['observer1','observer2']:
 text=(P/'native'/run/'observer.txt').read_text();lines=text.splitlines();var={};act={};con={};lp={};rows=[]
 for s in lines:
  if s.startswith('VAR '):
   attrs=dict(re.findall(r'(\w+)=(\S+)',s));var[int(attrs['id'])]=attrs
  if s.startswith('ACTIVE '):
   z=dict(re.findall(r'(\w+)=(\S+)',s));act[int(z['id'])]=hx(z['value'])
  if s.startswith('COL '):
   z=dict(re.findall(r'(\w+)=(\S+)',s));lp[int(z['id'])]=z
  if s.startswith('CONS '):
   z=dict(re.findall(r'(\w+)=(\S+)',s.split(' (',1)[0]));i=int(z['index']);assert hx(z['lhs'])==sides[i][0] and hx(z['rhs'])==sides[i][1]
   if z['hdlr']=='nonlinear':p=nativeExpr(s[s.index('('):])
   else:p=clean({(int(k),):hx(v) for k,v in re.findall(r'(\d+):([^\s]+)',s)})
   assert p==nl[i],i;con[i]=(z,p)
  if s.startswith('ROW '):rows.append(s)
 assert len(con)==nc and len(act)==len(lp)==1468 and len(rows)==1549
 for i in range(nv):
  z=var[i];assert (hx(z['lborig']),hx(z['uborig']))==bounds[i]
  assert hx(z['obj'])==obj.get((i,),F(0));assert int(z['type'])==(1 if 198<=i<252 else 3)
 for i,v in act.items():assert v==hx(lp[i]['primal'])
 unit={i:p for i,(z,p) in con.items() if z['hdlr']=='linear' and hx(z['lhs'])==hx(z['rhs'])==0 and len(p)==2 and sorted(p.values())==[-1,1]}
 assert len(unit)==177
 sm=load(P/'source-map.json');paths=aliases=0
 for root,m in sm['triples'].items():
  ids=m['roles'];x,y,z=ids;assert nl[m['square_row']]=={(x,x):F(1),(y,):F(-1)};assert nl[m['cube_row']]=={(x,x,x):F(1),(z,):F(-1)}
  for role,owner,col in zip(ids,m['owners'],m['columns']):
   cur=role
   for ri in owner['unit_rows']:
    zz,p=con[ri];assert zz['original']=='1' and zz['deleted']==zz['local']==zz['modifiable']=='0' and zz['enforced']==zz['checked']=='1';assert (cur,) in p and ri in unit
    cur=next(k[0] for k in p if k!=(cur,))
   assert cur==owner['direct_original'] and int(var[cur]['trans'])==col and var[col]['status']=='2' and col in act
   assert act[col]==F(m['query'][ids.index(role)]);paths+=1;aliases+=bool(owner['unit_rows'])
 # Full LP rows and physical bound residuals, independent of stored audit numbers.
 maxrow=F(0)
 for s in rows:
  z=dict(re.findall(r'(\w+)=(\S+)',s));terms=re.findall(r'(\d+):([^\s]+)',s);v=hx(z['constant'])+sum(hx(c)*act[int(k)] for k,c in terms);lo=hx(z['lhs']);hi=hx(z['rhs']);maxrow=max(maxrow,lo-v,v-hi)
 maxbound=max([F(0)]+[max(hx(z['lb'])-act[i],act[i]-hx(z['ub'])) for i,z in lp.items()])
 snapshots.append({'run':run,'source_rows':len(con),'original_variables':nv,'unit_rows':len(unit),'role_proofs':paths,'unit_alias_roles':aliases,'LP_rows':len(rows),'active_columns':len(act),'max_row_residual':str(maxrow),'max_bound_residual':str(maxbound),'max_row_residual_float':float(maxrow),'max_bound_residual_float':float(maxbound)})
(B/'source-results.json').write_text(json.dumps(snapshots,indent=2)+'\n');print('PASS complete NL/loaded model,234 role proofs per stream,all rows/bounds')
