"""Research pricing of supplied copositive books with repeated leaf roles.

Uses Fraction and exact quadratic radicals for separate complementary and
constant hubs. This diagnostic's output authority is the four proved b<0
menu forms in cached.py. Positive-b books are refused. Copositivity is an
input assumption, not certified by Book's sign assertions. No solver integration.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cmp_to_key
from time import monotonic

class Limit(Exception): pass

class Budget:
 def __init__(self, seconds=10, checkpoints=2000000, bits=16384):
  self.deadline=monotonic()+seconds;self.cap=checkpoints;self.bits=bits;self.count=0;self.max_bits=0
 def check(self,*values):
  self.count+=1
  if self.count>self.cap:raise Limit("checkpoint cap")
  if monotonic()>self.deadline:raise Limit("wall cap")
  for v in values:
   if isinstance(v,(F,int)):
    v=F(v);n=max(v.numerator.bit_length(),v.denominator.bit_length());self.max_bits=max(self.max_bits,n)
    if n>self.bits:raise Limit("intermediate bit cap")

BUDGET=None
def checkpoint(*values):
 if BUDGET is not None:BUDGET.check(*values)


def sgn(x):
 checkpoint(x)
 return (x>0)-(x<0)

def sign_one(a,b,d):
 if not b or not d:return sgn(a)
 if not a:return sgn(b)
 sa,sb=sgn(a),sgn(b)
 if sa==sb:return sa
 return sa*sgn(a*a-b*b*d)

def sign_two(a,b,d,c,e):
 if not c or not e:return sign_one(a,b,d)
 x=sign_one(a,b,d);y=sgn(c)
 if not x:return y
 if x==y:return x
 return x*sign_one(a*a+b*b*d-c*c*e,2*a*b,d)

@dataclass(frozen=True)
class Quad:
 a:F
 b:F=F(0)
 d:F=F(0)
 def __post_init__(self):
  object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b));object.__setattr__(self,'d',F(self.d))
  checkpoint(self.a,self.b,self.d)
  assert self.d>=0
  if not self.b or not self.d:object.__setattr__(self,'b',F(0));object.__setattr__(self,'d',F(0))
 def cmp(self,other):
  other=asquad(other)
  if self.d==other.d:return sign_one(self.a-other.a,self.b-other.b,self.d)
  return sign_two(self.a-other.a,self.b,self.d,-other.b,other.d)
 def __lt__(self,o):return self.cmp(o)<0
 def __le__(self,o):return self.cmp(o)<=0
 def __gt__(self,o):return self.cmp(o)>0
 def __ge__(self,o):return self.cmp(o)>=0
 def __neg__(self):return Quad(-self.a,-self.b,self.d)
 def __add__(self,o):
  o=asquad(o)
  if not self.b:return Quad(self.a+o.a,o.b,o.d)
  if not o.b:return Quad(self.a+o.a,self.b,self.d)
  assert self.d==o.d
  return Quad(self.a+o.a,self.b+o.b,self.d)
 __radd__=__add__
 def __sub__(self,o):return self+-asquad(o)
 def __rsub__(self,o):return asquad(o)+-self
 def __mul__(self,o):
  o=asquad(o)
  if not self.b:return Quad(self.a*o.a,self.a*o.b,o.d)
  if not o.b:return Quad(self.a*o.a,self.b*o.a,self.d)
  assert self.d==o.d
  return Quad(self.a*o.a+self.b*o.b*self.d,self.a*o.b+self.b*o.a,self.d)
 __rmul__=__mul__
 def __truediv__(self,o):
  assert not isinstance(o,Quad)
  return Quad(self.a/F(o),self.b/F(o),self.d)
 def sign(self):return sign_one(self.a,self.b,self.d)
 def rational(self):
  assert self.b==0,'not a rational representation'
  return self.a
 def record(self):return [str(self.a),str(self.b),str(self.d)]

def asquad(x):return x if isinstance(x,Quad) else Quad(F(x))

def peval(poly,x):
 a,b,c=poly;x=asquad(x)
 return (a*x+b)*x+c

def roots(poly):
 a,b,c=poly
 if not a:return [] if not b else [Quad(-c/b)]
 disc=b*b-4*a*c
 if disc<0:return []
 result=[Quad(-b/(2*a),-F(1)/(2*a),disc),Quad(-b/(2*a),F(1)/(2*a),disc)]
 return sorted(result,key=cmp_to_key(lambda x,y:x.cmp(y)))

@dataclass(frozen=True)
class Literal:
 index:int
 complement:bool
 A:F
 V:F
 Q:F

@dataclass(frozen=True)
class Line:
 slope:F
 intercept:F
 Q:F
 literal:object=None
 def identity(self):
  return (-1,False) if self.literal is None else (self.literal.index,self.literal.complement)

def normalized_cmp(x,q,y,r):
 # Compare x/sqrt(q) and y/sqrt(r), without root extraction.
 if sgn(x)!=sgn(y):return sgn(x)-sgn(y)
 if not x:return 0
 return sgn(x)*sgn(x*x*r-y*y*q)

def crossing(x,y):
 # (x.slope*t+x.intercept)/sqrt(x.Q) = the corresponding y line.
 d=x.Q*y.Q
 u=-x.intercept*y.Q;v=y.intercept
 w=x.slope*y.Q;z=-y.slope
 norm=w*w-z*z*d
 if not norm:
  assert z
  root=abs(w/z);den=w+z*root;assert den
  return Quad((u+v*root)/den)
 return Quad((u*w-v*z*d)/norm,(v*w-u*z)/norm,d)

def envelope(lines):
 lines=[Line(F(0),F(0),F(1))]+list(lines)
 def compare(x,y):
  s=normalized_cmp(x.slope,x.Q,y.slope,y.Q)
  if s:return s
  s=normalized_cmp(y.intercept,y.Q,x.intercept,x.Q)
  if s:return s
  return (x.identity()>y.identity())-(x.identity()<y.identity())
 ordered=sorted(lines,key=cmp_to_key(compare));unique=[]
 for line in ordered:
  if unique and normalized_cmp(unique[-1].slope,unique[-1].Q,line.slope,line.Q)==0:continue
  unique.append(line)
 hull=[];starts=[]
 for line in unique:
  checkpoint(line.slope,line.intercept,line.Q)
  while hull:
   x=crossing(hull[-1],line)
   if len(hull)==1 or starts[-1]<x:break
   hull.pop();starts.pop()
  start=None if not hull else crossing(hull[-1],line)
  hull.append(line);starts.append(start)
 active=0
 while active+1<len(hull) and starts[active+1]<=0:active+=1
 result=[(Quad(0),hull[active])]
 for j in range(active+1,len(hull)):
  if starts[j]<1:result.append((starts[j],hull[j]))
 return result

@dataclass(frozen=True)
class Book:
 a:F
 b:F
 c:F
 roles:tuple # (d,e,f), d>0; off-diagonal monomial coefficient is 2e or 2f
 def __post_init__(self):
  for name in ('a','b','c'):object.__setattr__(self,name,F(getattr(self,name)))
  object.__setattr__(self,'roles',tuple(tuple(F(x) for x in role) for role in self.roles))
  assert self.a>=0 and self.c>=0 and all(d>0 for d,e,f in self.roles)

@dataclass(frozen=True)
class Query:
 p:F
 u:F
 leaves:tuple # (mean,square,center product)
 constant:bool=False
 def __post_init__(self):
  object.__setattr__(self,'p',F(self.p));object.__setattr__(self,'u',F(self.u))
  object.__setattr__(self,'leaves',tuple(tuple(F(x) for x in leaf) for leaf in self.leaves))
 def center_flip(self):return Query(1-self.p,1-2*self.p+self.u,tuple((m,Q,m-V) for m,Q,V in self.leaves),self.constant)
 def literals(self,complements):
  out=[]
  for i,(m,Q,V) in enumerate(self.leaves):
   out.append(Literal(i,False,m if self.constant else m-V,V,Q))
   if complements:out.append(Literal(i,True,1-m if self.constant else 1-self.p-m+V,self.p-V,1-2*m+Q))
  return out

def hub_poly(book,query):
 rr=F(1) if query.constant else 1-2*query.p+query.u;rs=query.p if query.constant else query.p-query.u;ss=query.u
 return (book.a*rr-2*book.b*rs+book.c*ss,-2*book.a*rr+2*book.b*rs,book.a*rr)

def curvature(book):return (book.a+2*book.b+book.c,-2*book.a-2*book.b,book.a)

def objective_poly(book,query,selected):
 out=list(hub_poly(book,query))
 for (d,e,f),line in zip(book.roles,selected):
  if line.literal is None:continue
  a,b=line.slope,line.intercept;den=d*line.Q
  out[0]-=a*a/den;out[1]-=2*a*b/den;out[2]-=b*b/den
 checkpoint(*out)
 return tuple(out)

def cell_allowed(poly,left):
 value=peval(poly,left).sign()
 if value:return value>0
 derivative=peval((F(0),2*poly[0],poly[1]),left).sign()
 if derivative:return derivative>0
 return poly[0]>=0

def negative_on_cell(poly,left,right):
 candidates=[left,right]
 if poly[0]>0:
  vertex=Quad(-poly[1]/(2*poly[0]))
  if left<=vertex and vertex<=right:candidates.append(vertex)
 for x in candidates:
  if peval(poly,x).sign()<0:return x
 return None

def scaled_evaluation(book,query,alpha,beta,assignments,gammas):
 rr=F(1) if query.constant else 1-2*query.p+query.u;rs=query.p if query.constant else query.p-query.u;ss=query.u
 value=book.a*rr*alpha*alpha+2*book.b*rs*alpha*beta+book.c*ss*beta*beta
 for (d,e,f),lit,g in zip(book.roles,assignments,gammas):
  if lit is not None:value+=d*lit.Q*g*g+2*g*(e*alpha*lit.A+f*beta*lit.V)
 return value

def fixed_recover(book,query,assignments):
 # Existing fixed-book separator; at most m+1 rational clipping cells.
 knots={F(0),F(1)}
 for (d,e,f),lit in zip(book.roles,assignments):
  if lit is None:continue
  A=f*lit.V-e*lit.A;B=e*lit.A
  if A and 0<-B/A<1:knots.add(-B/A)
 ordered=sorted(knots)
 for lo,hi in zip(ordered,ordered[1:]):
  mid=(lo+hi)/2;selected=[]
  for (d,e,f),lit in zip(book.roles,assignments):
   if lit is not None and e*(1-mid)*lit.A+f*mid*lit.V<0:
    selected.append(Line(e*lit.A-f*lit.V,-e*lit.A,lit.Q,lit))
   else:selected.append(Line(F(0),F(0),F(1)))
  poly=objective_poly(book,query,selected);x=negative_on_cell(poly,Quad(lo),Quad(hi))
  if x is not None:
   theta=x.rational();alpha=F(1)-theta;beta=theta
   gammas=[]
   for (d,e,f),lit in zip(book.roles,assignments):
    gammas.append(F(0) if lit is None else max(F(0),-(e*alpha*lit.A+f*beta*lit.V)/(d*lit.Q)))
   assert scaled_evaluation(book,query,alpha,beta,assignments,gammas)<0
   return alpha,beta,tuple(gammas)
 raise AssertionError('fixed embedding lost its certified negative scale')

@dataclass(frozen=True)
class Cut:
 alpha:object
 beta:object
 assignments:tuple
 gammas:tuple
 center_complement:bool
 constant:bool=False
 def row(self,book):
  coeff={'constant':book.a*self.alpha*self.alpha,'p':-2*book.a*self.alpha*self.alpha+2*book.b*self.alpha*self.beta,'u':book.a*self.alpha*self.alpha-2*book.b*self.alpha*self.beta+book.c*self.beta*self.beta}
  if self.constant:coeff={'constant':book.a*self.alpha*self.alpha,'p':2*book.b*self.alpha*self.beta,'u':book.c*self.beta*self.beta}
  for (d,e,f),lit,g in zip(book.roles,self.assignments,self.gammas):
   if lit is None:continue
   m,Q,V=f'm{lit.index}',f'Q{lit.index}',f'V{lit.index}'
   for key in (m,Q,V):coeff.setdefault(key,0)
   if not lit.complement:
    coeff[m]+=2*e*self.alpha*g;coeff[Q]+=d*g*g;coeff[V]+=2*g*(f*self.beta-(0 if self.constant else e*self.alpha))
   else:
    coeff['constant']+=d*g*g+2*e*self.alpha*g;coeff['p']+=2*g*(f*self.beta-(0 if self.constant else e*self.alpha))
    coeff[m]+=-2*d*g*g-2*e*self.alpha*g;coeff[Q]+=d*g*g;coeff[V]+=2*g*((0 if self.constant else e*self.alpha)-f*self.beta)
  if self.center_complement:
   c,p,u=coeff['constant'],coeff['p'],coeff['u'];coeff['constant']=c+p+u;coeff['p']=-p-2*u
   for i in {lit.index for lit in self.assignments if lit is not None}:
    vk,mk=f'V{i}',f'm{i}';coeff[mk]+=coeff[vk];coeff[vk]=-coeff[vk]
  return coeff

def separate(book,query,leaf_complements=False,center_complements=False,epigraph=True,rational_output=True):
 assert len(query.leaves)>0 and len(book.roles)==4
 if book.b>0:raise ValueError("research diagnostic refuses b>0 books; no generic copositivity authority")
 if len(query.leaves)>128:raise Limit("input leaf cap")
 for v in (query.p,query.u,*(v for leaf in query.leaves for v in leaf)):
  if max(v.numerator.bit_length(),v.denominator.bit_length())>4096:raise Limit("input bit cap")
 for flipped in range(2 if center_complements else 1):
  target=query.center_flip() if flipped else query;lits=target.literals(leaf_complements);m=len(book.roles)
  # Negative literal squares give valid one-role cuts immediately.
  for lit in lits:
   checkpoint(lit.A,lit.V,lit.Q)
   if lit.Q<0:
    assignments=(lit,)+(None,)*(m-1);gammas=(F(1),)+(F(0),)*(m-1)
    return Cut(F(0),F(0),assignments,gammas,bool(flipped),query.constant)
  # A zero square and a negative endpoint coupling give an unbounded leaf direction.
  for j,(d,e,f) in enumerate(book.roles):
   for lit in lits:
    if lit.Q:continue
    for alpha,beta,L in [(F(1),F(0),e*lit.A),(F(0),F(1),f*lit.V)]:
     if L>=0:continue
     hub=scaled_evaluation(book,target,alpha,beta,(None,)*m,(F(0),)*m)
     assignments=[None]*m;gammas=[F(0)]*m
     if hub>=0:assignments[j]=lit;gammas[j]=(hub+1)/(-2*L)
     return Cut(alpha,beta,tuple(assignments),tuple(gammas),bool(flipped),query.constant)
  positive=[lit for lit in lits if lit.Q>0]
  diagrams=[]
  for d,e,f in book.roles:
   diagrams.append(envelope(Line(e*lit.A-f*lit.V,-e*lit.A,lit.Q,lit) for lit in positive))
  events=[(Quad(0),-1,None),(Quad(1),-1,None)]
  for j,diagram in enumerate(diagrams):events.extend((x,j,line) for x,line in diagram)
  legal=curvature(book) if epigraph and not query.constant else (F(0),F(0),F(1))
  if epigraph and not query.constant:events.extend((x,-1,None) for x in roots(legal) if 0<x and x<1)
  events.sort(key=cmp_to_key(lambda x,y:x[0].cmp(y[0])))
  groups=[]
  for event in events:
   if not groups or groups[-1][0].cmp(event[0]):groups.append((event[0],[event]))
   else:groups[-1][1].append(event)
  active=[diagram[0][1] for diagram in diagrams]
  for k,(left,group) in enumerate(groups):
   checkpoint()
   for _,j,line in group:
    if j>=0:active[j]=line
   poly=objective_poly(book,target,active);winner=None
   if peval(legal,left).sign()>=0 and peval(poly,left).sign()<0:winner=left
   if winner is None and k+1<len(groups) and cell_allowed(legal,left):winner=negative_on_cell(poly,left,groups[k+1][0])
   if winner is None:continue
   assignments=tuple(line.literal for line in active)
   if rational_output and (not epigraph or book.b<=0):
    alpha,beta,gammas=fixed_recover(book,target,assignments)
   else:
    alpha=1-winner;beta=winner;gammas=[]
    for (d,e,f),lit in zip(book.roles,assignments):
     L=Quad(0) if lit is None else e*alpha*lit.A+f*beta*lit.V
     gammas.append(Quad(0) if lit is None or L.sign()>=0 else -L/(d*lit.Q))
    gammas=tuple(gammas)
    assert asquad(scaled_evaluation(book,target,alpha,beta,assignments,gammas)).sign()<0
   return Cut(alpha,beta,assignments,gammas,bool(flipped),query.constant)
 return None
