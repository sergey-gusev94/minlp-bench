#!/usr/bin/env python3
"""Exact finite boundaries for PB1--PB5; no solver or nonstandard dependency."""
from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product
import random


def fiber(q, y, qb=(F(0), F(1)), yb=(F(0), F(1))):
    a, b = qb
    c, d = yb
    return (max(a*y+c*q-a*c, b*y+d*q-b*d),
            min(b*y+c*q-b*c, a*y+d*q-a*d))


def canonical(q, y, w):
    yhat = [sum((row[j] for row in w), F(0)) for j in range(len(y))]
    total = sum(yhat, F(0))
    margins = [sum(row, F(0)) for row in w]
    r = [a / total for a in margins] if total else list(q)
    return r, [[a*b for b in yhat] for a in r]


def check_general_without_columns():
    rng=random.Random(1237)
    count=0
    for ni in range(1,6):
        for nj in range(1,6):
            for _ in range(20):
                raw=[rng.randrange(1,11) for i in range(ni)]
                q=[F(x,sum(raw)) for x in raw]
                bounds=[];y=[]
                for j in range(nj):
                    c=F(rng.randrange(0,4),10)
                    d=F(rng.randrange(6,11),10)
                    bounds.append((c,d))
                    y.append((c+d)/2)
                w=[]
                for qi in q:
                    row=[]
                    for j,yj in enumerate(y):
                        lo,hi=fiber(qi,yj,yb=bounds[j])
                        lam=F(rng.randrange(0,11),10)
                        row.append((1-lam)*lo+lam*hi)
                    w.append(row)
                assert in_fibers(q,y,w,ybounds=bounds)
                yh=[sum((row[j] for row in w),F(0)) for j in range(nj)]
                assert all(a<=x<=b for x,(a,b) in zip(yh,bounds))
                r,t=canonical(q,y,w)
                assert sum(r)==1 and all(0<=x<=1 for x in r)
                assert in_fibers(r,yh,t,ybounds=bounds)
                assert [sum(row) for row in t]==[sum(row) for row in w]
                count+=1
    # Narrowed q boxes are not automatically safe without column consistency.
    q=[F(1,5),F(2,5),F(2,5)]
    qb=[(F(3,20),F(1,4)),(F(1,5),F(3,5)),(F(1,5),F(3,5))]
    y=[F(1,5)];w=[[F(3,100)],[F(3,25)],[F(3,25)]]
    assert in_fibers(q,y,w,qbounds=qb)
    r,t=canonical(q,y,w)
    assert r[0]==F(1,9) < qb[0][0]
    # Main producer moves both q and y and retains mass/cost margins.
    q=[F(1,2)]*2;y=[F(1,2)]*2
    w=[[F(1,10)]*2,[F(1,5)]*2]
    assert in_fibers(q,y,w)
    r,t=canonical(q,y,w)
    assert r==[F(1,3),F(2,3)]
    assert t==w
    yh=[F(3,10)]*2
    assert in_fibers(r,yh,t)
    # A direct-y objective changes; additive W prices do not cancel it.
    assert sum(yh)-sum(y)==F(-2,5)
    return count+2


def in_fibers(q, y, w, qbounds=None, ybounds=None):
    qbounds = qbounds or [(F(0), F(1))] * len(q)
    ybounds = ybounds or [(F(0), F(1))] * len(y)
    return all(fiber(q[i], y[j], qbounds[i], ybounds[j])[0] <= w[i][j] <=
               fiber(q[i], y[j], qbounds[i], ybounds[j])[1]
               for i in range(len(q)) for j in range(len(y)))


def check_random_mixtures():
    rng = random.Random(261026)
    count = 0
    for ni in range(1, 6):
        for nj in range(1, 6):
            for trial in range(20):
                states = []
                for s in range(3):
                    raw = [rng.randrange(0, 10) for _ in range(ni)]
                    if not sum(raw):
                        raw[0] = 1
                    qs = [F(a, sum(raw)) for a in raw]
                    ys = [F(rng.randrange(0, 11), 10) for _ in range(nj)]
                    states.append((qs, ys))
                q = [sum((qs[i] for qs, ys in states), F(0))/3 for i in range(ni)]
                y = [sum((ys[j] for qs, ys in states), F(0))/3 for j in range(nj)]
                w = [[sum((qs[i]*ys[j] for qs, ys in states), F(0))/3
                      for j in range(nj)] for i in range(ni)]
                qb = [(min(qs[i] for qs, ys in states), max(qs[i] for qs, ys in states))
                      for i in range(ni)]
                yb = [(min(ys[j] for qs, ys in states), max(ys[j] for qs, ys in states))
                      for j in range(nj)]
                assert in_fibers(q, y, w, qb, yb)
                assert all(sum((w[i][j] for i in range(ni)), F(0)) == y[j] for j in range(nj))
                r, target = canonical(q, y, w)
                assert sum(r, F(0)) == 1
                assert all(a <= x <= b for x, (a, b) in zip(r, qb))
                assert in_fibers(r, y, target, qb, yb)
                assert [sum(row, F(0)) for row in target] == [sum(row, F(0)) for row in w]
                assert all(sum((target[i][j] for i in range(ni)), F(0)) == y[j] for j in range(nj))
                alpha = [F(rng.randrange(-10, 11), 7) for _ in range(ni)]
                beta = [F(rng.randrange(-10, 11), 9) for _ in range(nj)]
                old = sum(((alpha[i]+beta[j])*w[i][j] for i in range(ni) for j in range(nj)), F(0))
                new = sum(((alpha[i]+beta[j])*target[i][j] for i in range(ni) for j in range(nj)), F(0))
                assert old == new
                count += 1
    return count


def check_examples():
    q = [F(1,5), F(4,5)]
    y = [F(9,10), F(1,10)]
    w = [[F(1,5),F(1,10)],[F(7,10),F(0)]]
    assert in_fibers(q,y,w)
    r,t = canonical(q,y,w)
    assert r == [F(3,10),F(7,10)]
    assert t == [[F(27,100),F(3,100)],[F(63,100),F(7,100)]]
    assert not in_fibers(q,y,t)
    assert in_fibers(r,y,t)
    assert sum(y) == 1 and sum(t[0]) >= F(3,10) and t[0][0] >= F(1,5)
    def cost(matrix):
        return sum(((F(2) if i==0 else F(1))+([F(3),F(5)][j]))*matrix[i][j]
                   for i in range(2) for j in range(2))
    assert cost(w) == cost(t) == F(9,2)
    # Nonadditive cost need not be preserved, even though both margins are.
    assert w[0][0] != t[0][0]
    # Zero-throughput and fixed-q boundaries.
    rz,tz=canonical([F(1,3),F(2,3)],[F(0),F(0)],[[F(0),F(0)],[F(0),F(0)]])
    assert rz == [F(1,3),F(2,3)] and all(x==0 for row in tz for x in row)
    assert in_fibers([F(1,3)], [F(2,5)], [[F(2,15)]], [(F(1,3),F(1,3))])
    # PB-X2, all four combinations checked against the actual quality row.
    old = [[F(2,5),F(7,20)],[F(1,10),F(3,20)]]
    r,new=canonical([F(1,2)]*2,[F(1,2)]*2,old)
    assert r == [F(3,4),F(1,4)] and in_fibers(r,[F(1,2)]*2,new)
    outcomes=[]
    for a,b in product([False,True],repeat=2):
        mats=[new if a else old,new if b else old]
        high_a=sum(mat[0][0] for mat in mats)
        high=sum(sum(mat[0]) for mat in mats)
        mass=sum(sum(sum(row) for row in mat) for mat in mats)
        assert mass==2 and high==F(3,2)
        assert mass+high==F(7,2)
        outcomes.append(high_a>=F(31,40))
    assert outcomes == [True,True,True,False]
    # Explicit stronger original point from PB-X2.
    qp=[F(1),F(0)]; qq=[F(1,2),F(1,2)]
    yp=[F(11,20),F(9,20)]; yq=[F(9,20),F(11,20)]
    wp=[[a*b for b in yp] for a in qp];wq=[[a*b for b in yq] for a in qq]
    assert wp[0][0]+wq[0][0] == F(31,40)
    assert sum(wp[0])+sum(wq[0]) == F(3,2)
    assert [yp[j]+yq[j] for j in range(2)] == [F(1),F(1)]
    return 9


def check_subset_extrema():
    count=0
    for n in range(6):
        for values in product([F(-1),F(0),F(1)],repeat=n):
            sums=[sum((values[i] for i in range(n) if mask>>i&1),F(0)) for mask in range(1<<n)]
            assert min(sums)==sum((min(F(0),x) for x in values),F(0))
            assert max(sums)==sum((max(F(0),x) for x in values),F(0))
            for lo,hi in [(F(-1),F(1)),(F(0),F(0)),(F(-5),F(5))]:
                assert all(lo<=s<=hi for s in sums)==(min(sums)>=lo and max(sums)<=hi)
            count+=1
    return count


def check_sparse_patches():
    rng=random.Random(37)
    checks=0
    for pools in range(1,8):
        n=4*pools
        base=[F(rng.randrange(-5,6),7) for _ in range(n)]
        patches={l:{4*l+i:F(rng.randrange(-5,6),11) for i in range(4)} for l in range(pools)}
        rows=[]
        for r in range(10):
            # Raw duplicate and explicit zero entries are intentional.
            entries=[(rng.randrange(n),F(rng.randrange(-2,3),3)) for _ in range(3*pools)]
            rows.append(entries)
        for row in rows:
            old=sum((c*base[v] for v,c in row),F(0))
            deltas={l:F(0) for l in range(pools)}
            for v,c in row:deltas[v//4]+=c*patches[v//4][v]
            for mask in range(1<<pools):
                point=list(base)
                for l in range(pools):
                    if mask>>l&1:
                        for v,d in patches[l].items():point[v]+=d
                direct=sum((c*point[v] for v,c in row),F(0))
                cached=old+sum((deltas[l] for l in range(pools) if mask>>l&1),F(0))
                assert direct==cached
                checks+=1
    return checks


def main():
    print("PB1 full-input cases without column consistency:",check_general_without_columns())
    print("PB1/PB2 exact convex-mixture cases:",check_random_mixtures())
    print("PB-X and zero/fixed/nonadditive boundaries:",check_examples())
    print("PB4 exhaustive subset-extrema cases:",check_subset_extrema())
    print("PB3/PB4 direct-vs-sparse row evaluations:",check_sparse_patches())
    print("PASS; finite checks supplement proofs and are not independent review")


if __name__=="__main__":main()
