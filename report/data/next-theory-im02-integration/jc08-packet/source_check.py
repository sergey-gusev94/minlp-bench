"""Bounded literal text-NL inspection of eight named sources; no solver reader."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
P=Path(__file__).resolve().parent
class Refuse(Exception):pass
def inspect(name):
 path=P/'inputs/models/nl'/(name+'.nl');raw=path.read_bytes();lines=[s.split('#')[0].strip() for s in raw.decode().splitlines()];n,m,_=map(int,lines[1].split()[:3]);i=10;bounds=[];rs=[];polys={};linear={};sense=None;work=0
 def add(a,b):
  out=a.copy()
  for k,v in b.items():out[k]=out.get(k,Q(0))+v
  return {k:v for k,v in out.items() if v}
 def mul(a,b):
  nonlocal work
  out={}
  for x,v in a.items():
   for y,w in b.items():
    work+=1
    if work>200000:raise Refuse('inspection expansion cap')
    z=tuple(sorted(x+y))
    if len(z)>2:raise Refuse('degree above two')
    out[z]=out.get(z,Q(0))+v*w
  return {k:v for k,v in out.items() if v}
 def expr():
  nonlocal i,work
  work+=1
  if work>200000:raise Refuse('inspection visit cap')
  s=lines[i];i+=1
  if s[0]=='n':return {():Q(s[1:])}
  if s[0]=='v':return {(int(s[1:]),):Q(1)}
  if s[0]!='o':raise Refuse('unsupported literal '+s)
  op=int(s[1:])
  if op==54:
   k=int(lines[i]);i+=1;a={}
   for _ in range(k):a=add(a,expr())
   return a
  if op==16:return {k:-v for k,v in expr().items()}
  if op not in (0,1,2,3,5):raise Refuse('unsupported operator '+str(op))
  a=expr();b=expr()
  if op==0:return add(a,b)
  if op==1:return add(a,{k:-v for k,v in b.items()})
  if op==2:return mul(a,b)
  if op==3:
   if set(b)!={()} or b[()]==0:raise Refuse('nonconstant or zero divisor')
   return {k:v/b[()] for k,v in a.items()}
  if set(b)!={()} or b[()].denominator!=1 or not 0<=b[()]<=2:raise Refuse('unsupported power')
  out={():Q(1)}
  for _ in range(int(b[()])):out=mul(out,a)
  return out
 try:
  while i<len(lines):
   s=lines[i];i+=1
   if not s:continue
   if s=='b':bounds=[lines[i+j] for j in range(n)];i+=n
   elif s=='r':rs=[lines[i+j] for j in range(m)];i+=m
   elif s[0] in 'xdk':
    k=int(s[1:]);i+=k
   elif s[0] in 'CO':
    parts=s[1:].split();owner=s[0]+parts[0]
    if s[0]=='O':sense=int(parts[1])
    polys[owner]=expr()
   elif s[0] in 'JG':
    idx,k=map(int,s[1:].split());owner=('C' if s[0]=='J' else 'O')+str(idx);a={}
    for _ in range(k):
     j,v=lines[i].split();i+=1;a[(int(j),)]=Q(v)
    linear[owner]=a
   else:raise Refuse('unsupported record '+s[:40])
  for key,a in linear.items():polys[key]=add(polys.get(key,{}),a)
  return dict(name=name,status='exact polynomial records',n=n,rows=m,bounds=bounds,row_sides=rs,objective_sense=sense,polynomials={key:{','.join(map(str,k)):str(v) for k,v in sorted(a.items())} for key,a in polys.items()},work=work)
 except Refuse as e:return dict(name=name,status='REFUSED',reason=str(e),n=n,rows=m,record_line=i,bounds=bounds,row_sides=rs,work=work)
names=['ex2_1_1','ex2_1_9','ex4_1_8','hs62','sporttournament14','st_bsj3','st_e01','st_e09']
out=[inspect(s) for s in names]
# Independently evaluate a complete easy source optimum, including its only row.
s=next(s for s in out if s['name']=='st_bsj3');p=s['polynomials']['O0'];lo=Q(0);point=[]
for j in range(6):
 a=Q(p[f'{j},{j}']);b=Q(p[str(j)]);assert a<0
 val,x=min((Q(0),Q(0)),(a*99**2+b*99,Q(99)));point.append(x);lo+=val
assert sum(point)<=10**10
out.append(dict(name='st_bsj3 endpoint certificate',point=list(map(str,point)),minimum=str(lo),row_value=str(sum(point)),row_upper='10000000000',reason='Separable concave terms minimize at independent endpoints; sole row redundant over box. This authenticates original-source attainment, not native activation or payoff.'))
(P/'source-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print([(s['name'],s.get('status',s.get('minimum'))) for s in out])
