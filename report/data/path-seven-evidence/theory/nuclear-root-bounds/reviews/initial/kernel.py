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
