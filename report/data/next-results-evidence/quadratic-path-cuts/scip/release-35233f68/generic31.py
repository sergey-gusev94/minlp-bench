"""Exact diagnostic implementation of released JC02.3; not solver code.

Exhaustive support enumeration is complete on a fixed finite rational 5x5 B.
No bit/work caps or numerical row export are implemented for production use.
"""
from fractions import Fraction as F
from itertools import combinations

def solve(a,b):
    n=len(b); a=[[F(x) for x in row]+[F(rhs)] for row,rhs in zip(a,b)]
    for col in range(n):
        pivot=next((r for r in range(col,n) if a[r][col]),None)
        if pivot is None:return None
        a[col],a[pivot]=a[pivot],a[col]
        v=a[col][col];a[col]=[x/v for x in a[col]]
        for r in range(n):
            if r!=col:
                v=a[r][col]
                a[r]=[x-v*y for x,y in zip(a[r],a[col])]
    return [row[-1] for row in a]

def price(B):
    assert len(B)==5 and all(len(row)==5 for row in B)
    assert all(B[i][j]==B[j][i] for i in range(5) for j in range(5))
    best=None;singular=0
    for n in range(1,6):
        for ids in combinations(range(5),n):
            a=[[B[i][j] for j in ids]+[-1] for i in ids]+[[1]*n+[0]]
            r=solve(a,[0]*n+[1])
            if r is None:singular+=1;continue
            if min(r[:-1])<0:continue
            s=[F(0)]*5
            for i,v in zip(ids,r):s[i]=v
            v=sum(s[i]*B[i][j]*s[j] for i in range(5) for j in range(5))
            assert sum(s)==1 and v==r[-1]
            if best is None or v<best[0]:best=(v,s)
    assert best is not None
    return best,singular

def matrix(m,q,e):
    B=[[F(0)]*5 for _ in range(5)]
    for i,v in enumerate([q[0],q[1],1,q[2],q[3]]):B[i][i]=F(v)
    for i,j,v in [(0,1,-e[0]),(1,3,e[1]),(3,4,-e[2]),(0,2,m[0]),(1,2,-m[1]),(2,3,-m[2]),(2,4,m[3])]:B[i][j]=B[j][i]=F(v)
    return B
