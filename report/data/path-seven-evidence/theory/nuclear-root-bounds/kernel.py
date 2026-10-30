"""Exact, call-local certificate checks. No solver modification or optimum claim."""
from fractions import Fraction as F
import math

def knapsack(d,V,c,maximum=True):
    assert len(d)==len(V)==len(c) and all(v>0 for v in V) and all(x>=0 for x in c)
    p=[F(0)]*len(d);rem=F(1)
    for j in sorted(range(len(d)),key=lambda j:d[j]/V[j],reverse=maximum):
        take=min(c[j],rem/V[j]);p[j]=take;rem-=V[j]*take
        if rem==0:break
    if rem:raise ValueError('empty normalization polytope')
    return sum(a*b for a,b in zip(d,p)),p

def cw(G,h,w):
    assert len(G)==len(h)==len(w) and all(x>0 for x in w) and all(x>=0 for x in h)
    assert all(len(r)==len(w) and all(x>=0 for x in r) for r in G)
    return max(sum(g*h[j]*w[j] for j,g in enumerate(row))/w[i] for i,row in enumerate(G))

def peak_check(G,h,y,V,c,beta):
    """One knapsack certifies any proposed beta; positive denominator checked separately."""
    assert all(x>0 for x in h) and len(G)==len(h)==len(y)==len(V)==len(c)
    assert beta>=0 and all(x>=0 for x in y) and all(len(r)==len(y) and all(x>=0 for x in r) for r in G)
    b=[y[i]/h[i] for i in range(len(y))]
    m,_=knapsack(b,V,c,False)
    if m<=0:return False,dict(reason='denominator may vanish',minimum=str(m))
    a=[sum(y[i]*G[i][j] for i in range(len(y))) for j in range(len(y))]
    residual,p=knapsack([a[j]-beta*b[j] for j in range(len(y))],V,c)
    return residual<=0,dict(minimum=str(m),residual=str(residual))

def ratio(G,h,y,V,c,budget=32):
    # Bounded proposal refinement. Every accepted answer rechecked by peak_check.
    b=[y[i]/h[i] for i in range(len(y))]
    m,_=knapsack(b,V,c,False)
    if m<=0:raise ValueError('denominator may vanish')
    a=[sum(y[i]*G[i][j] for i in range(len(y))) for j in range(len(y))]
    _,p=knapsack(a,V,c)
    beta=sum(a[j]*p[j] for j in range(len(y)))/sum(b[j]*p[j] for j in range(len(y)))
    for it in range(budget):
        ok,_=peak_check(G,h,y,V,c,beta)
        if ok:return beta,it+1
        _,p=knapsack([a[j]-beta*b[j] for j in range(len(y))],V,c)
        beta=sum(a[j]*p[j] for j in range(len(y)))/sum(b[j]*p[j] for j in range(len(y)))
    raise ValueError('proposal budget exhausted; no consequence')

def upper_float(q):
    z=float(q)
    if not math.isfinite(z):raise ValueError('nonfinite export')
    while F(z)<q:z=math.nextafter(z,math.inf)
    return z

def dual_floor(d,A,u,mu,V,c):
    """Lower bound on d'p for Ap<=0,V'p=1,0<=p<=c; no LP solver trusted."""
    assert len(A)==len(mu) and all(x>=0 for x in mu)
    r=[d[j]+sum(A[i][j]*mu[i] for i in range(len(A)))-u*V[j] for j in range(len(d))]
    return u+sum(min(F(0),r[j])*c[j] for j in range(len(d)))


def source_guards(rep,info):
    assert rep['burn_all'] and len(rep['alpha'])==1 and rep['alpha'][0]>0
    assert all(x>=0 for x in rep['phi_lb']+rep['k_lb']+rep['lam_lb']) and info['KF']>0
    if info['fam']=='F2':
        assert rep['T']>=2 and all(x>0 for x in rep['phi_lb']+rep['k_lb'])

def peak_repair(G,h,y,V,c,beta0):
    """Repair any nonnegative proposal using the same denominator and residual knapsacks."""
    assert beta0>=0 and all(x>0 for x in h) and all(x>=0 for x in y)
    assert len(G)==len(h)==len(y)==len(V)==len(c)
    assert all(len(r)==len(y) and all(x>=0 for x in r) for r in G)
    b=[y[i]/h[i] for i in range(len(y))]
    m,_=knapsack(b,V,c,False)
    if m<=0:raise ValueError('denominator may vanish')
    a=[sum(y[i]*G[i][j] for i in range(len(y))) for j in range(len(y))]
    residual,_=knapsack([a[j]-beta0*b[j] for j in range(len(y))],V,c)
    return beta0+max(F(0),residual)/m

def reload_preflight(V,C,O,S,info):
    """Narrow diagnostic admission guard for ignored constants and reload multiplicities."""
    assert O['const']==0 and all(row.get('const',F(0))==0 for row in C)
    family=info['fam']
    if family=='F1':return
    isbin=lambda j:V[j]['type']=='B' and V[j]['lb']==0 and V[j]['ub']==1
    kt={S['kvar'][i,S['T']-1] for i in range(S['N'])}
    K=info['KF']
    z_binaries={}
    if family=='F3':
        for cc in C:
            if cc['lb']=='-INF' and cc['ub']==0 and not cc['quad'] and len(cc['lin'])==2:
                for z,v in cc['lin'].items():
                    if v==1 and not isbin(z):
                        for j,w in cc['lin'].items():
                            if j!=z and isbin(j) and w==-K:z_binaries.setdefault(z,set()).add(j)
    for i in range(S['N']):
        k=S['kvar'][i,0]
        rows=[row for row in C if row['lin'].get(k)==1]
        assert len(rows)==1
        row=rows[0];assert row['lb']==row['ub']==0
        fresh=[j for j,v in row['lin'].items() if j!=k and isbin(j)]
        assert len(fresh)==1 and row['lin'][fresh[0]]==-K
        bins=fresh.copy()
        if family=='F2':
            assert set(row['lin'])=={k,fresh[0]}
            for (a,b),v in row['quad'].items():
                assert v==-1 and ((isbin(a) and b in kt) or (isbin(b) and a in kt))
                bins.append(a if isbin(a) else b)
        else:
            assert family=='F3' and not row['quad']
            zs=[j for j in row['lin'] if j not in (k,fresh[0])]
            for z in zs:
                assert row['lin'][z]==-1
                candidates=z_binaries.get(z,set())
                assert len(candidates)==1
                bins.append(next(iter(candidates)))
        assert len(set(bins))==len(bins),'one binary used by several reload terms'
        assert any(cc['lb']==cc['ub']==1 and not cc['quad'] and cc['lin']=={b:F(1) for b in bins} for cc in C)

def normalization_cap(G,h,V,c):
    """Automatic y_i=V_i*h_i makes B'p=V'p=1: one knapsack, no proposal search."""
    assert len(G)==len(h)==len(V)==len(c) and all(x>0 for x in h)
    assert all(len(row)==len(h) and all(x>=0 for x in row) for row in G)
    a=[sum(V[i]*h[i]*G[i][j] for i in range(len(h))) for j in range(len(h))]
    return knapsack(a,V,c)[0]
