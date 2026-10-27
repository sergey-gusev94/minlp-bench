"""Independent exhaustive checks of the compact assignment-price theorem.

Build residual arcs directly from an exhaustively selected optimum, rather
than from the production shortest-path implementation.
"""
from fractions import Fraction as Q
from itertools import product
import json, random
from pathlib import Path

rng=random.Random(2471)

def value(rows,b,a):
 k=[a.count(g)for g in range(len(b))]
 return sum((row[g]for row,g in zip(rows,a)),Q(0))+sum((bg*n*(n-1)/2 for bg,n in zip(b,k)),Q(0))

def verify(rows,b,a,p):
 N=len(rows);counts=[a.count(g)for g in range(len(b))]
 assert all(g in row for row,g in zip(rows,a))
 for row,g in zip(rows,a):
  assert row[g]+p[g]==min(c+p[h]for h,c in row.items())
 for g,k in enumerate(counts):
  if k:assert b[g]*(k-1)<=p[g]
  if k<N:assert p[g]<=b[g]*k
 alpha=sum((min(c+p[g]for g,c in row.items())for row in rows),Q(0))
 beta=sum((min(bg*k*(k-1)/2-pg*k for k in range(N+1))for bg,pg in zip(b,p)),Q(0))
 assert alpha+beta==value(rows,b,a)
 return alpha+beta

checks=0;missing=0;zero=0;negative=0
for N in range(1,7):
 for G in range(1,5):
  for rep in range(10):
   b=[Q(rng.randrange(4),2)for _ in range(G)]
   rows=[]
   for i in range(N):
    allowed=[g for g in range(G)if rng.random()<.7]
    if not allowed:allowed=[rng.randrange(G)]
    rows.append({g:Q(rng.randrange(-12,13),2**rng.randrange(3))for g in allowed})
   alternatives=product(*(tuple(row)for row in rows))
   a=min(alternatives,key=lambda x:(value(rows,b,list(x)),x));a=list(a)
   best=value(rows,b,a)
   s=N+G;t=s+1;V=t+1;arcs=[]
   for i,row in enumerate(rows):
    arcs.append((i,s,Q(0)))
    for g,c in row.items():arcs.append((N+g,i,-c)if a[i]==g else(i,N+g,c))
   counts=[a.count(g)for g in range(G)]
   for g,bg in enumerate(b):
    for j in range(N):arcs.append((t,N+g,-bg*j)if j<counts[g]else(N+g,t,bg*j))
   pi=[Q(0)]*V
   for round in range(V):
    changed=False
    for u,v,c in arcs:
     if pi[v]>pi[u]+c:pi[v]=pi[u]+c;changed=True
    if not changed:break
   else:raise AssertionError('negative residual cycle at exhaustive optimum')
   assert all(c+pi[u]-pi[v]>=0 for u,v,c in arcs)
   p=[pi[t]-pi[N+g]for g in range(G)]
   assert verify(rows,b,a,p)==best
   checks+=1;missing+=any(len(row)<G for row in rows);zero+=any(v==0 for v in b);negative+=any(c<0 for row in rows for c in row.values())
# Explicit price-sign/tie/boundary controls.
assert verify([{0:Q(-3)}],[Q(4)],[0],[Q(0)])==-3
assert verify([{0:Q(0),1:Q(0)},{0:Q(0),1:Q(0)}],[Q(0),Q(0)],[0,1],[Q(0),Q(0)])==0
checks+=2
result=dict(exhaustive_model_checks=checks,missing_choice_models=missing,zero_curvature_models=zero,negative_unary_models=negative,status='passed',scope='compact rational price theorem; independently constructed optimum residual graph, not production implementation')
Path(__file__).with_name('math-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
