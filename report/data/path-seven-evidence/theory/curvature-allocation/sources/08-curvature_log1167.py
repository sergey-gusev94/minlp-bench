"""R15 common sqrt-budget solver: logarithmic count search, one radical.

Research-only; common rational-square bounds, continuous variables, fixed total.
Compact output supports large counts without allocating a point vector.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from reciprocal_concave1113 import exact_sqrt
from concave_resource1073 import rational,precision,sqrt_interval,Interval
from concave_extensions1076 import sqrt_pair_feasible

@dataclass(frozen=True)
class Minimum:
    status:str
    value:Interval|None
    witness:tuple|None
    patterns:int
    count_checks:int
    descriptor:tuple|None


def minimum(n,L,U,d,B,exponent=-1,bits=96,expand=True):
    n,L,U,d,B,q=map(rational,(n,L,U,d,B,exponent));bits=precision(bits)
    if n.denominator!=1 or not 1<=n<=10**12 or not 0<L<=U or q.denominator!=1 or q in (0,1) or abs(q)>16:raise ValueError('Unsupported common sqrt class')
    if not isinstance(expand,bool) or (expand and n>100000):raise ValueError('Use compact expand=False for a large count')
    n,q=int(n),int(q);l,u=exact_sqrt(L),exact_sqrt(U);inc=q>=2;checks=0
    def no():return Minimum('infeasible',None,None,0,checks,None)
    def result(r,s,k,a,b,lo,hi):
        desc=(r,s,k,a,b);z=None
        if expand:z=tuple([L]*r+[U]*s+([a]*(k-1)+[b] if k else []))
        return Minimum('bounded_minimum',Interval(lo,hi),z,1,checks,desc)
    if B<0 or not n*L<=d<=n*U:return no()
    if n*d<=B*B:
        a=d/n;v=n*a**q;return result(0,0,n,a,a,v,v)
    if L==U:return no()
    s=int((d-n*L)//(U-L));rem=d-s*U-(n-s)*L
    if rem==0:
        r=n-s;E=B-s*u-r*l
        if E<0:return no()
        if E==0:
            v=r*L**q+s*U**q;return result(r,s,0,None,None,v,v)
    else:
        r=n-s-1;b=L+rem;E=B-s*u-r*l
        if E<0 or E*E<b:return no()
        if E*E==b:
            v=r*L**q+s*U**q+b**q;return result(r,s,1,b,b,v,v)
    F,rootF=(L,l) if inc else (U,u)
    cap=int((n*U-d)//(U-L)) if inc else int((d-n*L)//(U-L))
    def above(c):
        nonlocal checks
        checks+=1;k=n-c;D=d-c*F;E=B-c*rootF
        return E<=0 or k*D>=E*E
    low,high=0,cap
    while low<high:
        mid=(low+high+1)//2
        if above(mid):low=mid
        else:high=mid-1
    r,s=(low,0) if inc else (0,low);k=n-r-s;m=k-1;D=d-r*L-s*U;E=B-r*l-s*u
    assert m>=1 and E>=0
    fixed=r*L**q+s*U**q
    if E*E==k*D:
        a=D/k;v=fixed+k*a**q;return result(r,s,k,a,a,v,v)
    if inc:amin=max(L,D/k);amax=min(U,(D-L)/m)
    else:amin=max(L,(D-U)/m);amax=min(U,D/k)
    rad=m*(k*D-E*E);assert rad>0
    root=sqrt_interval(rad,bits);den=m*k
    if inc:tlo=(m*E+root.lower)/den;thi=(m*E+root.upper)/den
    else:tlo=(m*E-root.upper)/den;thi=(m*E-root.lower)/den
    alo=max(amin,max(Q(0),tlo)**2);ahi=min(amax,thi*thi);assert alo<=ahi
    def cost(a):return fixed+m*a**q+(D-m*a)**q
    if inc:gl,gu,a=cost(alo),cost(ahi),ahi
    else:gl,gu,a=cost(ahi),cost(alo),alo
    assert gl<=gu and sqrt_pair_feasible(m,1,D,E,m*a)
    return result(r,s,k,a,D-m*a,gl,gu)
