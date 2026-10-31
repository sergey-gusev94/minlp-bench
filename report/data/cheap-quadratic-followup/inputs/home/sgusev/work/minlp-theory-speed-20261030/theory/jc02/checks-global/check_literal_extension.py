#!/usr/bin/env python3
"""Exact, standalone regression checks for newly derived literal extensions.
Not a solver implementation, benchmark, or proof of the quantified theorem.
"""
from fractions import Fraction as F
from itertools import combinations, product
import json

checks = 0

def check(p):
    global checks
    assert p
    checks += 1

def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * a[0][j] * det([row[:j]+row[j+1:] for row in a[1:]]) for j in range(len(a)))

def psd(a):
    return all(det([[a[i][j] for j in I] for i in I]) >= 0 for k in range(1,len(a)+1) for I in combinations(range(len(a)),k))

# A rational compact moment law including nonbinary atoms; inspect its
# affine-reflected pairs and opposite literals of the same physical variable.
atoms = [(F(1,7),(F(0),F(0),F(1),F(1,2))),
         (F(2,7),(F(1),F(0),F(1,3),F(1,4))),
         (F(3,7),(F(1,2),F(0),F(2,3),F(3,4))),
         (F(1,7),(F(1,4),F(0),F(0),F(1)))]
m = [sum(w*z[i] for w,z in atoms) for i in range(4)]
Q = [[sum(w*z[i]*z[j] for w,z in atoms) for j in range(4)] for i in range(4)]

def literal(i,e):
    c,s = F(e),F(1-2*e)
    return c+s*m[i], c*c+2*c*s*m[i]+s*s*Q[i][i]

def pair(i,e,j,f):
    c,s,d,t = F(e),F(1-2*e),F(f),F(1-2*f)
    return c*d+c*t*m[j]+s*d*m[i]+s*t*Q[i][j]

for i,e,j,f in product(range(4),range(2),range(4),range(2)):
    M,D = literal(i,e)
    N,E = literal(j,f)
    P = pair(i,e,j,f)
    check(P == sum(w*((1-z[i]) if e else z[i])*((1-z[j]) if f else z[j]) for w,z in atoms))
    check(psd([[F(1),M,N],[M,D,P],[N,P,E]]))
    check(0<=D<=M<=1 and 0<=E<=N<=1)
    check(min(P,M-P,N-P,1-M-N+P)>=0)
    if D == 0:
        check(M == 0 and P == 0)

# For all physical-role repetition patterns with distinct physical centers,
# all role reflections and chosen nonnegative rational scales, independently
# expand g=0 into a physical polynomial and compare its diagonal coefficients
# with the sum-of-squares diagonal formula. This checks conflicting literals.
def mul_linear(c,u,d,v):
    const = c*d
    lin = [c*v[k]+d*u[k] for k in range(3)]
    quad = {(k,l):u[k]*v[l]+(u[l]*v[k] if k != l else F(0)) for k in range(3) for l in range(k,3)}
    return const,lin,quad

Hterms = [(0,0,1),(1,1,1),(2,2,1),(3,3,1),(0,1,-2),(2,3,-2),(1,2,2)]
for roles in product(range(3),repeat=4):
    if roles[1] == roles[2]:
        continue
    for flags in product(range(2),repeat=4):
        for scales in [(F(0),F(1),F(2),F(3)),(F(1),F(2),F(1,3),F(5,7)),(F(1),)*4]:
            forms=[]
            for i,e,a in zip(roles,flags,scales):
                vec=[F(0)]*3
                vec[i]=a*(1-2*e)
                forms.append((a*e,vec))
            diag=[F(0)]*3
            for a,b,k in Hterms:
                _,_,quad=mul_linear(*forms[a],*forms[b])
                diag=[diag[i]+k*quad[i,i] for i in range(3)]
            expected=[(forms[0][1][i]-forms[1][1][i])**2+(forms[2][1][i]-forms[3][1][i])**2 for i in range(3)]
            check(diag == expected)
            check(min(diag)>=0)

# Every four physical labels are distinguished by <=3 selected positions.
for n in range(4,18):
    L=(n-1).bit_length()
    position_sets=[S for k in range(1,min(3,L)+1) for S in combinations(range(L),k)]
    for path in combinations(range(n),4):
        check(any(len({tuple((i>>s)&1 for s in S) for i in path})==4 for S in position_sets))

print(json.dumps({"status":"PASS", "exact_assertions":checks, "scope":"literal affine formulas, compact pair invariance including same-physical opposite literals and zero squares; repeated-role reflected g0 nonnegative diagonal identity; finite distinguishing-color coverage", "limits":"not global PLQ implementation, quantified complexity proof, exact-triple membership certification, or performance evidence"},sort_keys=True,indent=2))
