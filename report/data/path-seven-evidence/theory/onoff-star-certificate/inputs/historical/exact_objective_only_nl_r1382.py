"""Strict objective-only polynomial NL reader with a continuous nonlinear prefix
and a linear binary suffix. No nonlinear constraints/common expressions.
"""
from exact_text_nl_r511 import Reader,require,Unsupported
from fractions import Fraction as F

def parse(path,max_expression_nodes=1200000):
 R=Reader(path,max_expression_nodes);header=[R.line()for _ in range(10)];require(header[0].startswith('g'),'ASCII NL required');h=[None]+[list(map(int,s.split()))for s in header[1:]]
 require([len(h[i])for i in range(1,10)]==[5,2,2,3,4,5,2,2,5],'unsupported extended header layout');n,m,nobj,nranges,neq=h[1][:5];require(0<n<=5000 and 0<m<=5000 and nobj==1 and nranges==0,'dimensions/objective/range scope')
 require(0<h[6][0]<n and not any(h[6][1:]),'Linear binary suffix scope');require(h[2]==[0,1]and h[4]==[0,n-h[6][0],0],'Objective-only continuous nonlinear prefix scope');require(h[2][1]in(0,1)and not any(h[9]),'Objective/common expression scope');require(all(0<=v<=n for v in h[4])and h[4][2]<=min(h[4][:2])and h[4][0]+h[4][1]-h[4][2]<=n,'Nonlinear variable header scope');require(not any(h[3])and h[5][0]==0 and h[5][1]==0,'network/functions unsupported')
 lb=[float('-inf')]*n;ub=[float('inf')]*n;kind=['continuous']*n;nb,ni,nbi,nci,noi=h[6][:5];nlvc=h[4][0];require(nbi==noi==0 and 0<=nci<=nlvc<=n and 0<=nb+ni<=n-nlvc,'integer header scope')
 for i in range(n-nb-ni,n-ni):kind[i]='binary'
 for i in range(n-ni,n):kind[i]='integer'
 for i in range(nlvc-nci,nlvc):kind[i]='integer'
 bodies=[{}for _ in range(m)];objective={};bounds=None;seen=set();Cseen=set();Jseen=set();Oseen=False;Gseen=False;jac_counts=[0]*n;gradient_count=0;column_counts=None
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
   entry_seen=set()
   for _ in range(count):
    parts=R.line().split();require(len(parts)==2,'linear entry');v=int(parts[0]);require(0<=v<n and v not in entry_seen,'linear variable index/duplicate');entry_seen.add(v);R.add(target,{(v,):R.number(parts[1])})
    if tag=='J':jac_counts[v]+=1
    else:gradient_count+=1
  elif tag=='k':
   require(len(rest)==1 and int(rest[0])==n-1 and 'k'not in seen,'column count segment');seen.add('k');counts=[int(R.line())for _ in range(n-1)];column_counts=counts;require(all(a<=b for a,b in zip(counts,counts[1:])),'column counts order')
  elif tag in('x','d'):
   require(len(rest)==1,'initial point header');count=int(rest[0]);require(0<=count<=(n if tag=='x'else m),'initial point count')
   for _ in range(count):
    parts=R.line().split();require(len(parts)==2,'initial point entry');idx=int(parts[0]);require(0<=idx<(n if tag=='x'else m),'initial point index');R.number(parts[1])
  else:raise Unsupported('unsupported NL segment '+tag)
 require('b'in seen and bounds is not None and Oseen,'missing model segments');require(sum(a==b for a,b in bounds)==neq,'equality count mismatch');require(sum(len(p)for p in bodies)+len(objective)<=200000,'total term budget');roots=[]
 require(sum(jac_counts)==h[7][0]and gradient_count==h[7][1],'Jacobian/gradient counts disagree with header')
 if column_counts is not None:
  cumulative=[];at=0
  for count in jac_counts[:-1]:at+=count;cumulative.append(at)
  require(column_counts==cumulative,'Column counts disagree with Jacobian entries')
 require(0<=h[2][0]<=m,'Nonlinear constraint count')
 for i,p in enumerate(bodies):
  require(not any(len(k)>1 for k in p)or i<h[2][0],'Nonlinear constraints must precede linear constraints')
  a,b=bounds[i]
  if a==b:sense,rhs='==',a
  elif a==float('-inf')and b!=float('inf'):sense,rhs='<=',b
  elif b==float('inf')and a!=float('-inf'):sense,rhs='>=',a
  else:raise Unsupported('free/ranged row unsupported')
  roots.append({'row':i,'sense':sense,'rhs':str(rhs),'terms':[(list(k),str(c))for k,c in p.items()]})
 require(not any(len(k)>1 for k in objective)or h[2][1]==1,'Nonlinear objective header mismatch');nonlinear_support={i for mon in objective if len(mon)>1 for i in mon};require(nonlinear_support==set(range(n-nb)),'Objective nonlinear support/order scope')
 roots.append({'row':-1,'sense':'minimize','rhs':None,'terms':[(list(k),str(c))for k,c in objective.items()]})
 for i in range(n):
  if kind[i]=='binary':lb[i]=max(lb[i],F(0));ub[i]=min(ub[i],F(1))
 require(all(a<=b for a,b in zip(lb,ub)),'inconsistent variable bounds');domains={i:(kind[i],lb[i],ub[i])for i in range(n)}
 return roots,domains,{'variables':n,'constraints':m,'expression_nodes':R.nodes,'polynomial_work':R.work,'input_sha256':R.input_sha256,'literal_arithmetic':'exact rational decimal tokens','unsupported_features':'decline'}
