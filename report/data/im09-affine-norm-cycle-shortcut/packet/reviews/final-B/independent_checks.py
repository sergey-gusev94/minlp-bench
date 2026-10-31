"""New reviewer B bounded stdlib evidence; no project/archive imports."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,comb
import hashlib,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'sandbox/checks'))
from exact_check import admit,value,uniform,export_point,sqrtcmp,Refusal
OUT=Path(__file__).parent

def enc(x):x=F(x);return [x.numerator,x.denominator]
def bounds(s,D):
    k=isqrt(s.numerator*D*D//s.denominator);lo=F(k,D)
    return lo,lo if lo*lo==s else F(k+1,D)
def independent_sign(x,u,v):
    # Guard exact equality using sqrt(u)+x>=0; otherwise separate intervals.
    t=v-u-x*x
    if (x>=0 or u>=x*x) and t*t==4*x*x*u and (t==0 if x*u==0 else (t>0)==(x>0)):
        return 0
    for bits in range(1,150):
        a,b=bounds(u,1<<bits);c,d=bounds(v,1<<bits)
        if x+a-d>0:return 1
        if x+b-c<0:return -1
    raise RuntimeError('independent isolation failed')

def original(n,signs,sense,rev):
    edges=[[i,(i+1)%n,signs[i]] for i in range(n)]
    # Reverse both global edge order and selected edge orientations.
    if rev:edges=[[j,i,s] for i,j,s in reversed(edges)]
    permutation=list(reversed(range(n)))
    edges=[[permutation[i],permutation[j],s] for i,j,s in edges]
    en=[[[],enc(F(3,7))]];obj=[]
    for t,(i,j,s) in enumerate(edges):
        delta=[([i],F(1)),([j],F(-1))] if not s else [([i],F(1)),([j],F(1)),([],F(-1))]
        gradient=[([],F(1)),([i],F(-1)),([j],F(-1))] if not s else [([i],F(1)),([j],F(-1))]
        scale=F(1+(t%3));y=n+t
        for a,c in delta:
            for b,d in delta:
                en.append([a+b,enc(F(5,4)*c*d)])
                obj.append([a+b,enc(-c*d)])
            en.append([a+[y],enc(c*scale)])
        en.append([[y,y],enc(scale*scale)])
        for a,c in gradient:obj.append([a+[y],enc(c*scale)])
    if sense=='max':
        for _,c in obj:c[0]=-c[0]
    return dict(n=n,m=n,binary_bounds=[[0,1] for _ in range(n)],continuous_bounds=[[None,None] for _ in range(n)],edges=edges,rows=[dict(lhs=en,sense='<=',rhs=enc(10+F(3,7)))],objective=obj,sense=sense,offset=enc(F(3,7)),parameters={k:enc(v) for k,v in dict(g=1,a=0,b=-1,alpha=n,sigma=-1).items()})

def direct(terms,point):
    total=F(0)
    for ids,c in terms:
        term=F(*c)
        for i in ids:term*=point[i]
        total+=term
    return total

count=0;models=[];orig_assignments=0
for n in (3,4,5,6):
    for signs in product((0,1),repeat=n):
        # All sign configurations, both senses selected by their bit pattern.
        sense='max' if sum(signs)%2 else 'min'
        mod=original(n,signs,sense,sum(signs)%2);f=admit(mod,F(10));models.append(mod)
        r=sum(signs)%2
        if not uniform(f):raise RuntimeError('boundary uniform certificate')
        branch_counts={}
        for bits in product((0,1),repeat=n):
            k=sum((bits[i]^bits[j])!=s for i,j,s in mod['edges']);branch_counts[k]=branch_counts.get(k,0)+1
            ys=[-F(bits[i]-bits[j] if not s else bits[i]+bits[j]-1,2*(1+t%3)) for t,(i,j,s) in enumerate(mod['edges'])]
            point=list(bits)+ys
            if direct(mod['rows'][0]['lhs'],point)!=F(3,7)+k:raise RuntimeError('original Schur energy')
            if direct(mod['objective'],point)!=(-k if sense=='min' else k):raise RuntimeError('original center objective')
            orig_assignments+=1
        if any(branch_counts[k]!=2*comb(n,k) for k in branch_counts):raise RuntimeError('branch multiplicity')
        for beta in (F(r),F(21,8),F(4),F(10)):
            if beta<r:continue
            result=value(f,beta+F(3,7))
            if result['count']!=r or result['s']!=(beta-r)*(n-r):raise RuntimeError('original query')
            count+=1
# Independently compare radical signs with own brackets, retaining equality and sign boundaries.
radical=0
for x in [F(i,4) for i in range(-12,13)]:
 for u in [F(i,3) for i in range(13)]:
  for v in [F(i,3) for i in range(13)]:
   if sqrtcmp(x,u,v)!=independent_sign(x,u,v):raise RuntimeError(('radical sign',x,u,v))
   radical+=1
# Reduced bounded theorem: compare exact critical test against all sampled budgets,
# including its analytic minimizing critical point. This supports, not replaces, proof.
uniform_cases=0
for n in (3,4,5,6):
 for r in (0,1):
  ks=list(range(r,n+1,2));j=r+2
  for sigma in (F(-2),F(-1),F(0),F(1),F(2)):
   for alpha in map(F,range(-2,13)):
    if any(alpha+sigma*k<0 for k in ks):continue
    for b in (F(-2),F(-9,8),F(-1),F(0),F(2)):
     for B in (F(2),F(3),F(4),F(8)):
      if B<j:continue
      star=min(B,-alpha/sigma) if sigma<0 else B
      U=lambda beta,k:(beta-k)*(alpha+sigma*k)
      cert=independent_sign(2*b,U(star,r),U(star,j))>=0
      for beta in {star,B,F(j)}|{F(z,4) for z in range(4*j,4*int(B)+1)}:
       if not F(j)<=beta<=B:continue
       actual=all(independent_sign(b*(k-r),U(beta,r),U(beta,k))>=0 for k in ks if k<=beta)
       if cert and not actual:raise RuntimeError('uniform false acceptance')
      if cert!=(independent_sign(2*b,U(star,r),U(star,j))>=0):raise RuntimeError('critical status')
      uniform_cases+=1
(OUT/'additional-originals.json').write_text(json.dumps(models,indent=2)+'\n')
print(json.dumps(dict(status='PASS',complete_sources=len(models),complete_binary_assignments=orig_assignments,query_checks=count,independent_radical_signs=radical,reduced_uniform_cases=uniform_cases,limits='Tiny synthetic exact math only; reduced uniform grid supplements continuum proof; no source/native qualification'),indent=2))
