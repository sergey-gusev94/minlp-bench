"""R5 RESEARCH prototype, square-root budget and rational-square common bounds.

Uses the newly derived extremal-pattern theorem; independent global validation
is still required before solver use. Explicit fixed total, not an inequality.
"""
from fractions import Fraction as Q
from dataclasses import dataclass
from math import isqrt
from concave_resource1073 import rational,precision,sqrt_interval,Interval
from concave_extensions1076 import sqrt_pair_feasible

@dataclass(frozen=True)
class JointMinimum:
    status:str
    value:Interval|None
    witness:tuple[Q,...]|None
    patterns:int


def exact_sqrt(q):
    q=rational(q)
    if q<0:raise ValueError('Nonnegative square required')
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    if a*a!=q.numerator or b*b!=q.denominator:raise ValueError('Common bounds must be exact rational squares')
    return Q(a,b)


def minimum(n,L,U,d,B,bits=96):
    n=rational(n);L,U,d,B=map(rational,(L,U,d,B));bits=precision(bits)
    if n.denominator!=1 or not 1<=n<=256 or not 0<L<=U:raise ValueError('Integer count1..256 and positive ordered common bounds required')
    n=int(n);sL,sU=exact_sqrt(L),exact_sqrt(U)
    if not n*L<=d<=n*U:return JointMinimum('infeasible',None,None,0)
    low=None;high=None;witness=None;patterns=0
    def keep(r,s,k,alo,ahi):
        nonlocal low,high,witness,patterns
        D=d-r*L-s*U;fixed=Q(r)/L+Q(s)/U
        if k==0:gl=gu=fixed;z=tuple([L]*r+[U]*s)
        elif k==1:gl=gu=fixed+1/D;z=tuple([L]*r+[U]*s+[D])
        else:
            m=k-1;gl=fixed+Q(m)/ahi+1/(D-m*ahi);gu=fixed+Q(m)/alo+1/(D-m*alo);z=tuple([L]*r+[U]*s+[alo]*m+[D-m*alo])
        assert gl<=gu and len(z)==n and sum(z)==d
        low=gl if low is None else min(low,gl)
        if high is None or gu<high:high=gu;witness=z
        patterns+=1
    for r in range(n+1):
        for s in range(n-r+1):
            k=n-r-s;D=d-r*L-s*U;E=B-r*sL-s*sU
            if k==0:
                if D==0 and E>=0:keep(r,s,k,None,None)
                continue
            if not k*L<=D<=k*U or E<0:continue
            if k==1:
                if D<=E*E:keep(r,s,k,None,None)
                continue
            m=k-1;amin=max(L,(D-U)/m);amax=min(U,D/k)
            if amin>amax or not sqrt_pair_feasible(m,1,D,E,m*amin):continue
            if sqrt_pair_feasible(m,1,D,E,m*amax):keep(r,s,k,amax,amax);continue
            rad=m*(k*D-E*E);assert rad>=0
            root=sqrt_interval(rad,bits);den=m*k;tlo=(m*E-root.upper)/den;thi=(m*E-root.lower)/den;assert thi>0
            alo=max(amin,max(Q(0),tlo)**2);ahi=min(amax,thi*thi);assert alo<=ahi
            assert sqrt_pair_feasible(m,1,D,E,m*alo)
            keep(r,s,k,alo,ahi)
    if low is None:return JointMinimum('infeasible',None,None,0)
    return JointMinimum('bounded_minimum',Interval(low,high),witness,patterns)
