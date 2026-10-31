"""Small exact mathematical checks, not native code or a performance prototype.

The independent memoized tree oracle intentionally favors clarity and can do
sum(degree**2) work; development.md proves the prefix/suffix linear algorithm.
"""
from fractions import Fraction as F
from collections import deque
from functools import lru_cache
from itertools import product
import random,json


def fiber(s,t,ls,us,lt,ut):
    return (max(ls*t+lt*s-ls*lt,us*t+ut*s-us*ut),
            min(us*t+lt*s-us*lt,ls*t+ut*s-ls*ut))


def forest(edges):
    parent={}
    def root(v):
        parent.setdefault(v,v)
        while parent[v]!=v:v=parent[v]
        return v
    for a,b in edges:
        a,b=root(('p',a)),root(('t',b))
        if a==b:return False
        parent[a]=b
    return True


def circulation(arcs):
    """Signed lower/upper arcs, exact Edmonds--Karp, full primal or verified cut."""
    nodes=set(v for u,v,l,h in arcs)|set(u for u,v,l,h in arcs)
    if any(l>h for u,v,l,h in arcs):return None,{'empty_interval':True}
    s,t=object(),object();adj={v:[] for v in nodes|{s,t}};ends=[];caps=[];initial=[]
    def add(u,v,c):
        k=len(caps);adj[u].append(k);adj[v].append(k+1)
        ends.extend([(u,v),(v,u)]);caps.extend([c,F(0)]);initial.append(c);return k
    debt={v:F(0) for v in nodes};ids=[]
    for u,v,l,h in arcs:
        ids.append(add(u,v,h-l));debt[u]-=l;debt[v]+=l
    total=sum((d for d in debt.values() if d>0),F(0))
    for v,d in debt.items():
        if d>0:add(s,v,d)
        elif d<0:add(v,t,-d)
    sent=F(0)
    while True:
        prev={s:None};q=deque([s])
        while q and t not in prev:
            u=q.popleft()
            for e in adj[u]:
                v=ends[e][1]
                if caps[e]>0 and v not in prev:prev[v]=e;q.append(v)
        if t not in prev:break
        path=[];v=t
        while v!=s:e=prev[v];path.append(e);v=ends[e][0]
        aug=min(caps[e] for e in path)
        for e in path:caps[e]-=aug;caps[e^1]+=aug
        sent+=aug
    if sent!=total:
        S=nodes-set(prev)
        lower=sum((l for u,v,l,h in arcs if u in S and v not in S),F(0))
        upper=sum((h for u,v,l,h in arcs if u not in S and v in S),F(0))
        assert lower>upper
        return None,{'cut_deficit':str(lower-upper)}
    values=[l+caps[e^1] for (u,v,l,h),e in zip(arcs,ids)]
    balance={v:F(0) for v in nodes}
    for (u,v,l,h),val in zip(arcs,values):
        assert l<=val<=h;balance[u]-=val;balance[v]+=val
    assert not any(balance.values())
    return values,None


def repair(edges,I,M,R,forced=None):
    forced=forced or {};J=list(I)
    for i,g in forced.items():J[i]=(max(J[i][0],g),min(J[i][1],g))
    arcs=[('root',('p',p),m,m) for p,m in M.items()]
    arcs += [(('p',p),('t',t),*J[i]) for i,(p,t) in enumerate(edges)]
    arcs += [(('t',t),'root',*r) for t,r in R.items()]
    vals,err=circulation(arcs)
    if vals is None:return None
    return vals[len(M):len(M)+len(edges)]


def tree_data(edges,I,M,R):
    assert forest(edges),'unsupported physical multigraph'
    ranges={('p',p):(m,m) for p,m in M.items()}|{('t',t):r for t,r in R.items()}
    adj={r:[] for r in ranges}
    for i,(p,t) in enumerate(edges):adj[('p',p)].append(i);adj[('t',t)].append(i)
    def other(i,r):
        p,t=edges[i];return ('t',t) if r==('p',p) else ('p',p)
    @lru_cache(None)
    def C(i,r):
        lo,hi=I[i];a,b=D(other(i,r),i);return max(lo,a),min(hi,b)
    @lru_cache(None)
    def D(r,i):
        kids=[C(j,r) for j in adj[r] if j!=i]
        if any(lo>hi for lo,hi in kids):return F(1),F(0)
        lo,hi=ranges[r]
        return lo-sum((h for l,h in kids),F(0)),hi-sum((l for l,h in kids),F(0))
    base=all(lo<=hi for lo,hi in I)
    for r,inds in adj.items():
        vals=[C(i,r) for i in inds];lo,hi=ranges[r]
        base &= (all(l<=h for l,h in vals) and sum((l for l,h in vals),F(0))<=hi and sum((h for l,h in vals),F(0))>=lo)
    P=[]
    for i,(p,t) in enumerate(edges):
        data=[I[i],D(('p',p),i),D(('t',t),i)];P.append((max(l for l,h in data),min(h for l,h in data)))
    return base,C,P


def flags(edges,I,M,R,g):
    base,C,P=tree_data(edges,I,M,R)
    flow=[base and l<=v<=h for (l,h),v in zip(P,g)]
    conc={p:base and all(C(i,('p',p))[0]<=g[i]<=C(i,('p',p))[1] for i,(q,t) in enumerate(edges) if p==q)
          and sum((g[i] for i,(q,t) in enumerate(edges) if p==q),F(0))==m for p,m in M.items()}
    return base,flow,conc,P


def main():
    results={};half=F(1,2)
    # A genuine parallel pair is cyclic even though its simple projection is a tree.
    assert not forest([(0,0),(0,0)]) and forest([(0,0)])
    # NS5: full native mass=1; 0/1 intakes=(1/4,3/4); demands=[0,1].
    edges=[(0,0),(0,1)];I=[fiber(half,half,F(0),F(1),F(0),F(1))]*2;M={0:F(3,4)};R={0:(F(0),F(1)),1:(F(0),F(1))};g=[F(1,4)]*2
    base,flows,conc,P=flags(edges,I,M,R,g)
    assert base and all(flows) and not conc[0] and P==[(F(1,4),half)]*2
    assert repair(edges,I,M,R,{0:g[0]}) is not None
    assert repair(edges,I,M,R,{1:g[1]}) is not None
    assert repair(edges,I,M,R,dict(enumerate(g))) is None
    # Every current row matters: an added row w1 <= 3/10 destroys the first repair.
    changed=[I[0],(I[1][0],F(3,10))]
    assert repair(edges,changed,M,R,{0:g[0]}) is None
    results['tree_noncomposition_and_extra_row']='PASS'
    # NS6: all eight flow singletons pass; exact marginals plus A balance fail.
    edges=[('A',j) for j in range(4)]+[('B',j) for j in range(2)]+[('C',j) for j in range(2,4)]
    p=[half]*4+[F(7,10)]*2+[F(3,10)]*2
    I=[fiber(v,F(1),F(0),F(1),F(0),F(2)) for v in p];M={'A':F(2),'B':F(7,5),'C':F(3,5)};R={j:(F(1),F(1)) for j in range(4)}
    assert not forest(edges) and repair(edges,I,M,R) is not None
    assert all(repair(edges,I,M,R,{i:v}) is not None for i,v in enumerate(p))
    marg=[(F(0),F(3,5))]*2+[(F(2,5),F(1))]*2
    assert all(l<=half<=h for l,h in marg) and 4*half==M['A']
    for i,(lo,hi) in enumerate(marg):
        assert repair(edges,I,M,R,{i:lo}) is not None and repair(edges,I,M,R,{i:hi}) is not None
    assert repair(edges,I,M,R,{i:half for i in range(4)}) is None
    results['cyclic_correlation']='PASS'
    # Signed masses, zero demand, empty pool and false isolated row.
    assert repair([(0,0)],[(F(-3),F(-1))],{0:F(-2)},{0:(F(-2),F(-2))})==[F(-2)]
    assert repair([],[],{0:F(0)},{0:(F(0),F(0))})==[]
    assert repair([],[],{0:F(1)},{}) is None
    assert flags([],[],{0:F(1)},{},[])[0] is False
    results['signed_and_empty_boundaries']='PASS'
    # Independent tree/circulation comparisons, including nonnative target proposals.
    rng=random.Random(4004);checks=0
    for trial in range(60):
        edges=[(0,0),(0,1),(1,1),(1,2)] if trial%2 else [(0,0),(0,1),(0,2)]
        vals=[F(rng.randrange(-3,4),3) for _ in edges]
        I=[(v-F(rng.randrange(3),3),v+F(rng.randrange(3),3)) for v in vals]
        M={p:sum((v for v,(q,t) in zip(vals,edges) if p==q),F(0)) for p in {p for p,t in edges}}
        R={t:(sum((v for v,(p,q) in zip(vals,edges) if t==q),F(0))-F(1,3),sum((v for v,(p,q) in zip(vals,edges) if t==q),F(0))+F(1,3)) for t in {t for p,t in edges}}
        g=[F(rng.randrange(-5,6),3) for _ in edges];base,ff,cf,P=flags(edges,I,M,R,g)
        assert base and repair(edges,I,M,R) is not None
        for i in range(len(edges)):
            assert ff[i]==(repair(edges,I,M,R,{i:g[i]}) is not None);checks+=1
        for p in M:
            assert cf[p]==(repair(edges,I,M,R,{i:g[i] for i,(q,t) in enumerate(edges) if q==p}) is not None);checks+=1
    results['tree_vs_circulation_comparisons']=checks
    # Outer projection membership is insufficient for a positive certificate.
    assert repair([(0,0)],[(F(0),F(1))],{0:half},{0:(F(0),F(1))},{0:F(3,4)}) is None
    # Singleton affine action at x=1/2 survives x>=1/5, yet the lower LP improves 0 -> 1/5.
    assert F(0)<F(1,5)<half<F(1)
    results['singleton_is_not_endpoint_screen']='PASS: exact interval [1/5,1], supplied x=1/2 is interior'
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()
