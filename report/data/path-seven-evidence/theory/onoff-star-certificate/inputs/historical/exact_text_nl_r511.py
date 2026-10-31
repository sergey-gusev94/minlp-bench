"""Narrow exact-decimal ASCII NL polynomial reader, independent of native parser.
Unsupported records/operators/side constraints are rejected, never ignored.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
class Unsupported(Exception):pass

def require(ok,why):
 if not ok:raise Unsupported(why)

class Reader:
 def __init__(self,path,max_expression_nodes=1200000):
  require(0<max_expression_nodes<=2000000,'expression budget scope');self.max_expression_nodes=max_expression_nodes
  require(Path(path).stat().st_size<=32*1024*1024,'file size budget')
  with Path(path).open('rb')as f:raw=f.read(32*1024*1024+1)
  require(len(raw)<=32*1024*1024,'file size budget')
  try:data=raw.decode('ascii')
  except UnicodeDecodeError:raise Unsupported('ASCII NL required')
  self.input_sha256=hashlib.sha256(raw).hexdigest();self.lines=[s.split('#',1)[0].strip()for s in data.splitlines()];self.at=0;self.work=0;self.constants={};self.nodes=0
 def line(self):
  while self.at<len(self.lines):
   s=self.lines[self.at];self.at+=1
   if s:return s
  raise Unsupported('unexpected EOF')
 def number(self,s):
  if s not in self.constants:
   require(len(s)<=100,'numeric literal budget')
   try:v=F(s)
   except (ValueError,ZeroDivisionError):raise Unsupported('nonrational numeric literal')
   require(max(v.numerator.bit_length(),v.denominator.bit_length())<=2048,'coefficient bit budget');self.constants[s]=v
  return self.constants[s]
 def add(self,a,b,sign=1):
  for k,c in b.items():
   self.work+=1;require(self.work<=3000000,'coefficient work budget');v=a.get(k,F(0))+sign*c
   require(max(v.numerator.bit_length(),v.denominator.bit_length())<=2048,'coefficient bit budget')
   if v:a[k]=v
   elif k in a:del a[k]
  require(len(a)<=20000,'polynomial term budget');return a
 def mul(self,a,b):
  require(len(a)*len(b)<=50000,'multiplication budget');z={}
  for k,c in a.items():
   for j,d in b.items():
    self.work+=1;require(self.work<=3000000 and len(k)+len(j)<=4,'degree/work budget');key=tuple(sorted(k+j));value=d if c==1 else c if d==1 else c*d;value=z.get(key,F(0))+value
    require(max(value.numerator.bit_length(),value.denominator.bit_length())<=2048,'coefficient bit budget')
    if value:z[key]=value
    elif key in z:del z[key]
  require(len(z)<=20000,'polynomial term budget');return z
 def expression(self,nvars):
  stack=[]
  while True:
   s=self.line();self.nodes+=1;require(self.nodes<=self.max_expression_nodes,'expression node budget')
   if s.startswith('n'):
    c=self.number(s[1:]);p={():c}if c else{}
   elif s.startswith('v'):
    v=int(s[1:]);require(0<=v<nvars,'defined/out-of-range variable');p={(v,):F(1)}
   elif s.startswith('o'):
    op=int(s[1:]);require(op in(0,1,2,3,5,16,54),'unsupported expression opcode '+str(op));count=int(self.line())if op==54 else 1 if op==16 else 2
    require((3 if op==54 else 0)<=count<=20000,'operator arity budget / noncanonical sum arity')
    if count:stack.append([op,count,{},[]]);continue
    p={}
   else:raise Unsupported('unexpected expression token '+s[:30])
   while stack:
    frame=stack[-1];op=frame[0]
    if op==54:self.add(frame[2],p)
    else:frame[3].append(p)
    frame[1]-=1
    if frame[1]:break
    stack.pop();args=frame[3]
    if op==54:p=frame[2]
    elif op==16:p={k:-c for k,c in args[0].items()}
    elif op==0:p=self.add(args[0],args[1])
    elif op==1:p=self.add(args[0],args[1],-1)
    elif op==2:p=self.mul(args[0],args[1])
    elif op==3:
     require(set(args[1])=={()}and args[1][()]!=0,'nonconstant/zero division');p={k:c/args[1][()]for k,c in args[0].items()};require(all(max(c.numerator.bit_length(),c.denominator.bit_length())<=2048 for c in p.values()),'coefficient bit budget')
    else:
     require(set(args[1])<={()},'nonconstant power');e=args[1].get((),F(0));require(e.denominator==1 and 0<=e<=4,'unsupported power');p={():F(1)}
     for _ in range(int(e)):p=self.mul(p,args[0])
   else:return p

def parse(path,max_expression_nodes=1200000):
 R=Reader(path,max_expression_nodes);header=[R.line()for _ in range(10)];require(header[0].startswith('g'),'ASCII NL required');h=[None]+[list(map(int,s.split()))for s in header[1:]]
 require([len(h[i])for i in range(1,10)]==[5,2,2,3,4,5,2,2,5],'unsupported extended header layout');n,m,nobj,nranges,neq=h[1][:5];require(0<n<=5000 and 0<m<=5000 and nobj==1 and nranges==0,'dimensions/objective/range scope')
 require(h[2][1]==0 and h[4][1]==0 and h[4][2]==0 and not any(h[9]),'nonlinear objective/common expressions unsupported');require(not any(h[3])and h[5][0]==0 and h[5][1]==0,'network/functions unsupported')
 lb=[float('-inf')]*n;ub=[float('inf')]*n;kind=['continuous']*n;nb,ni,nbi,nci,noi=h[6][:5];nlvc=h[4][0];require(nbi==noi==0 and 0<=nci<=nlvc<=n and 0<=nb+ni<=n-nlvc,'integer header scope')
 for i in range(n-nb-ni,n-ni):kind[i]='binary'
 for i in range(n-ni,n):kind[i]='integer'
 for i in range(nlvc-nci,nlvc):kind[i]='integer'
 bodies=[{}for _ in range(m)];objective={};bounds=None;seen=set();Cseen=set();Jseen=set();Oseen=False;Gseen=False
 def pairbounds(s):
  a=s.split();code=int(a[0]);nums=[R.number(x)for x in a[1:]]
  if code==0:require(len(nums)==2,'bound arity');return nums[0],nums[1]
  if code==1:require(len(nums)==1,'bound arity');return float('-inf'),nums[0]
  if code==2:require(len(nums)==1,'bound arity');return nums[0],float('inf')
  if code==3:require(not nums,'bound arity');return float('-inf'),float('inf')
  if code==4:require(len(nums)==1,'bound arity');return nums[0],nums[0]
  raise Unsupported('complementarity/unknown bound type')
 while R.at<len(R.lines):
  while R.at<len(R.lines)and not R.lines[R.at]:R.at+=1
  if R.at==len(R.lines):break
  s=R.line();tag=s[0];rest=s[1:].split()
  if tag in('b','r'):
   require(tag not in seen and not rest,'duplicate/bad bound segment');seen.add(tag)
   vals=[pairbounds(R.line())for _ in range(n if tag=='b'else m)]
   if tag=='b':lb,ub=map(list,zip(*vals))
   else:bounds=vals
  elif tag=='C':
   require(len(rest)==1,'constraint header');i=int(rest[0]);require(0<=i<m and i not in Cseen,'constraint index/duplicate');Cseen.add(i);R.add(bodies[i],R.expression(n))
  elif tag=='O':
   require(rest==['0','0']and not Oseen,'only one minimizing objective');Oseen=True;R.add(objective,R.expression(n))
  elif tag in('J','G'):
   require(len(rest)==2,'linear segment header');i,count=map(int,rest);require(1<=count<=n,'linear count / empty J or G segment');target=objective if tag=='G'else bodies[i]if 0<=i<m else None;require(target is not None,'linear row index')
   if tag=='G':require(i==0 and not Gseen,'gradient index/duplicate');Gseen=True
   else:require(i not in Jseen,'duplicate Jacobian segment');Jseen.add(i)
   for _ in range(count):
    parts=R.line().split();require(len(parts)==2,'linear entry');v=int(parts[0]);require(0<=v<n,'linear variable index');R.add(target,{(v,):R.number(parts[1])})
  elif tag=='k':
   require(len(rest)==1 and int(rest[0])==n-1 and 'k'not in seen,'column count segment');seen.add('k');counts=[int(R.line())for _ in range(n-1)];require(all(a<=b for a,b in zip(counts,counts[1:])),'column counts order')
  elif tag in('x','d'):
   require(len(rest)==1,'initial point header');count=int(rest[0]);require(0<=count<=(n if tag=='x'else m),'initial point count')
   for _ in range(count):
    parts=R.line().split();require(len(parts)==2,'initial point entry');idx=int(parts[0]);require(0<=idx<(n if tag=='x'else m),'initial point index');R.number(parts[1])
  else:raise Unsupported('unsupported NL segment '+tag)
 require('b'in seen and bounds is not None and Oseen,'missing model segments');require(sum(a==b for a,b in bounds)==neq,'equality count mismatch');require(sum(len(p)for p in bodies)+len(objective)<=200000,'total term budget');roots=[]
 for i,p in enumerate(bodies):
  a,b=bounds[i]
  if a==b:sense,rhs='==',a
  elif a==float('-inf')and b!=float('inf'):sense,rhs='<=',b
  elif b==float('inf')and a!=float('-inf'):sense,rhs='>=',a
  else:raise Unsupported('free/ranged row unsupported')
  roots.append({'row':i,'sense':sense,'rhs':str(rhs),'terms':[(list(k),str(c))for k,c in p.items()]})
 roots.append({'row':-1,'sense':'minimize','rhs':None,'terms':[(list(k),str(c))for k,c in objective.items()]})
 for i in range(n):
  if kind[i]=='binary':lb[i]=max(lb[i],F(0));ub[i]=min(ub[i],F(1))
 require(all(a<=b for a,b in zip(lb,ub)),'inconsistent variable bounds');domains={i:(kind[i],lb[i],ub[i])for i in range(n)}
 return roots,domains,{'variables':n,'constraints':m,'expression_nodes':R.nodes,'polynomial_work':R.work,'input_sha256':R.input_sha256,'literal_arithmetic':'exact rational decimal tokens','unsupported_features':'decline'}
