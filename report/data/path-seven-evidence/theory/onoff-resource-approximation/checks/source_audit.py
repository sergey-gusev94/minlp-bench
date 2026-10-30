"""Complete exact parser for the five captured small text NL fixtures only.
Unsupported records/operators fail; not a general NL reader/admission tool.
"""
from pathlib import Path
from fractions import Fraction as F
import json,re
P=Path(__file__).resolve().parents[1]
def add(a,b):
 r=a.copy()
 for k,v in b.items():r[k]=r.get(k,F(0))+v
 return {k:v for k,v in r.items() if v}
def mul(a,b):
 r={}
 for k,v in a.items():
  for l,w in b.items():
   key=tuple(sorted(k+l));assert len(key)<=2
   r[key]=r.get(key,F(0))+v*w
 return {k:v for k,v in r.items() if v}
def parse(name):
 lines=[x.split('#')[0].strip() for x in (P/'inputs/corpus'/f'{name}.nl').read_text().splitlines()];i=10
 nv,nc,no,*_=map(int,lines[1].split());assert no==1
 def expr():
  nonlocal i
  s=lines[i];i+=1
  if s.startswith('n'):return {():F(s[1:])} if F(s[1:]) else {}
  if s.startswith('v'):return {(int(s[1:]),):F(1)}
  assert s.startswith('o'),s
  op=int(s[1:])
  if op==54:
   n=int(lines[i]);i+=1;r={}
   for _ in range(n):r=add(r,expr())
   return r
  if op==16:return {k:-v for k,v in expr().items()}
  a=expr();b=expr()
  if op==0:return add(a,b)
  if op==1:return add(a,{k:-v for k,v in b.items()})
  if op==2:return mul(a,b)
  assert op==5 and b=={():F(2)},(op,b)
  return mul(a,a)
 bounds=[];ranges=[];cons={};obj={};sense=None
 while i<len(lines):
  s=lines[i];i+=1
  if not s:continue
  if s in ['b','r']:
   count=nv if s=='b' else nc;a=[]
   for _ in range(count):a.append(lines[i].split());i+=1
   if s=='b':bounds=a
   else:ranges=a
  elif s.startswith('x'):
   n=int(s[1:]);i+=n
  elif s.startswith('k'):
   n=int(s[1:]);i+=n
  elif s.startswith('C'):cons[int(s[1:])]=expr()
  elif s.startswith('O'):
   _,ss=s.split();sense=int(ss);obj=expr()
  elif s.startswith(('J','G')):
   idx,n=map(int,s[1:].split());p={}
   for _ in range(n):
    v,c=lines[i].split();i+=1;p[(int(v),)]=F(c)
   if s[0]=='J':cons[idx]=add(cons[idx],p)
   else:assert idx==0;obj=add(obj,p)
  else:raise ValueError(s)
 assert len(cons)==nc and len(bounds)==nv and len(ranges)==nc
 def terms(poly):return [{'variables':list(k),'coefficient':str(v)} for k,v in sorted(poly.items())]
 return dict(name=name,header=lines[:10],variable_bounds=bounds,row_sides=ranges,rows=[terms(cons[j]) for j in range(nc)],objective_sense=sense,objective=terms(obj))
models=[parse(n) for n in ['alan','gbd','meanvarx','fac3','st_e27']]
import sys
if '--write' in sys.argv:(P/'results/original-models.json').write_text(json.dumps(models,indent=2)+'\n')
else:assert json.loads((P/'results/original-models.json').read_text())==models
# Exact complete-original witness for gbd, plus row+domain lower.
m=models[1];x=[F(1,5),F(1),F(1),F(0)]
def ev(ts):
 out=F(0)
 for t in ts:
  v=F(t['coefficient'])
  for j in t['variables']:v*=x[j]
  out+=v
 return out
assert m['variable_bounds']==[['0','.2','1'],['0','0','1'],['0','0','1'],['0','0','1']]
assert all(F(s[1])<=v<=F(s[2]) for s,v in zip(m['variable_bounds'],x))
assert all(v.denominator==1 for v in x[1:])
vals=[ev(t) for t in m['rows']]
for (kind,*s),v in zip(m['row_sides'],vals):
 if kind=='1':assert v<=F(s[0])
 elif kind=='2':assert v>=F(s[0])
 else:raise ValueError(kind)
assert ev(m['objective'])==F(11,5)
# x0>=1/5 -> 5x0²>=1/5, and y1+y2+y3>=2.
assert m['objective']==[{'variables':[0,0],'coefficient':'5'},{'variables':[1],'coefficient':'1'},{'variables':[2],'coefficient':'1'},{'variables':[3],'coefficient':'1'}]
print(json.dumps({'parsed_models':len(models),'rows':sum(len(m['rows']) for m in models),'variables':sum(len(m['variable_bounds']) for m in models),'gbd_original_witness':list(map(str,x)),'gbd_row_values':list(map(str,vals)),'gbd_decimal_model_exact_optimum':'11/5','gbd_binary64_box_lower':str(F.from_float(.2)),'gbd_binary64_interpreted_optimum':str(5*F.from_float(.2)**2+2),'limits':'Static exact source audit; no native solve or speed measurement.'}))
