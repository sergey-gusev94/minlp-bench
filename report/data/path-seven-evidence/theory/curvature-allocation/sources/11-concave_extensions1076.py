"""C6/C7/C9/C10 prototypes. No automatic recognition or solver integration.

Exact rational inputs, square-root costs only. C9 is a CONTINUOUS simplex
problem, not an arbitrary mixed-integer optimizer. See theory1072.md.
"""
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from concave_resource1073 import rational, precision, sqrt_interval, Interval, ZERO, CapResult


class IdenticalSqrtCaps:
    def __init__(self, caps, scale_squared=1):
        self.caps=tuple(map(rational,caps));self.scale_squared=rational(scale_squared)
        if not self.caps or any(u<0 for u in self.caps) or self.scale_squared<=0:
            raise ValueError('Nonempty nonnegative caps and positive scale required')
        self.order=tuple(sorted(range(len(self.caps)),key=lambda i:(-self.caps[i],i)))
        p=[Q(0)]
        for i in self.order:p.append(p[-1]+self.caps[i])
        self.resources=tuple(p);self._costs={}

    def _prefix(self,bits):
        bits=precision(bits)
        if bits not in self._costs:
            p=[ZERO]
            for i in self.order:p.append(p[-1]+sqrt_interval(self.scale_squared*self.caps[i],bits))
            self._costs[bits]=tuple(p)
        return self._costs[bits]

    def minimum(self,d,budget,bits=96):
        d,budget=rational(d),rational(budget);bits=precision(bits)
        if d<0:raise ValueError('Nonnegative demand required')
        if d>self.resources[-1]:return CapResult('infeasible',None,None,'linear_resource_capacity')
        k=bisect_right(self.resources,d)-1;r=d-self.resources[k]
        value=self._prefix(bits)[k]+sqrt_interval(self.scale_squared*r,bits)
        z=[Q(0)]*len(self.caps)
        for i in self.order[:k]:z[i]=self.caps[i]
        if r:z[self.order[k]]=r
        status='infeasible' if value.lower>budget else 'feasible_for_pair' if value.upper<=budget else 'unknown'
        return CapResult(status,value,tuple(z),'identical_cost_heterogeneous_caps')


def normalized_resource_lower(a,resource_weights,upper,demand):
    """Exact fractional-knapsack lower bound on sum a_i^2*x_i (C7).

    None means the positive resource row is itself infeasible in the box.
    """
    a=tuple(map(rational,a));r=tuple(map(rational,resource_weights));u=tuple(map(rational,upper));d=rational(demand)
    if not a or len(a)!=len(r) or len(a)!=len(u) or any(v<=0 for v in a+r) or any(v<0 for v in u) or d<0:
        raise ValueError('Matching positive coefficients, nonnegative bounds/demand required')
    if sum(ri*ui for ri,ui in zip(r,u))<d:return None
    remaining=d;value=Q(0)
    for i in sorted(range(len(a)),key=lambda i:(a[i]*a[i]/r[i],i)):
        w=min(remaining,r[i]*u[i]);value+=a[i]*a[i]*w/r[i];remaining-=w
        if not remaining:break
    assert remaining==0
    return value


def normalized_cost_certificate(a,resource_weights,upper,demand,budget,bits=96):
    a=tuple(map(rational,a));upper=tuple(map(rational,upper));budget=rational(budget)
    d=normalized_resource_lower(a,resource_weights,upper,demand)
    if d is None:return CapResult('infeasible',None,None,'linear_resource_capacity')
    result=IdenticalSqrtCaps([ai*ai*ui for ai,ui in zip(a,upper)]).minimum(d,budget,bits)
    # Its minimizing allocation belongs to a RELAXATION, not necessarily to
    # the original resource row. Never publish it as a full feasibility witness.
    status='infeasible' if result.status=='infeasible' else 'not_excluded'
    return CapResult(status,result.minimum,None,'cost_normalized_resource_relaxation')


@dataclass(frozen=True)
class ProjectionDomain:
    outer: tuple[tuple[Q,Q],...]
    inner: tuple[tuple[Q,Q],...]
    roots: tuple[Interval,Interval] | None
    reason: str


def sqrt_pair_feasible(left,right,d,budget,t):
    """Exact C10 predicate at rational t, with the crucial sign guard."""
    left,right,d,budget,t=map(rational,(left,right,d,budget,t))
    if left<=0 or right<=0 or d<=0:raise ValueError('Positive coefficients/demand required')
    if budget<0 or t<0 or t>d:return False
    A=left-right;C=budget*budget-right*d
    return C-A*t>=0 and (left+right)**2*t*t-(2*C*A+4*left*right*d)*t+C*C>=0


def sqrt_projected_domain(left,right,d,budget,bits=96):
    left,right,d,budget=map(rational,(left,right,d,budget));bits=precision(bits)
    if left<=0 or right<=0 or d<=0:raise ValueError('Positive coefficients/demand required')
    if budget<0 or budget*budget<d*min(left,right):return ProjectionDomain((),(),None,'infeasible_pair')
    L=left+right;B2=budget*budget
    if B2>=d*L:return ProjectionDomain(((Q(0),d),),((Q(0),d),),None,'whole_interval')
    radical=sqrt_interval(left*right*(d*L-B2),bits)
    base=(left-right)*B2+right*d*L;den=L*L;factor=2*budget
    minus=Interval((base-factor*radical.upper)/den,(base-factor*radical.lower)/den)
    plus=Interval((base+factor*radical.lower)/den,(base+factor*radical.upper)/den)
    clamp=lambda t:max(Q(0),min(d,t));outer=[];inner=[]
    if right*d<=B2:
        outer.append((Q(0),clamp(minus.upper)));inner.append((Q(0),clamp(minus.lower)))
    if left*d<=B2:
        outer.append((clamp(plus.lower),d));inner.append((clamp(plus.upper),d))
    if len(outer)==2 and outer[0][1]>=outer[1][0]:outer=[(Q(0),d)]
    # Inner pieces do not need merging; each of their endpoints is feasible.
    return ProjectionDomain(tuple(outer),tuple(inner),(minus,plus),'quadratic_domain_with_sign_guard')


@dataclass(frozen=True)
class SimplexLinearResult:
    status: str
    allocation: tuple[Q,...] | None
    lower: Q | None
    upper: Q | None
    bits: int


def solve_simplex_sqrt_linear(lambdas,objective,d,budget,tolerance=Q(1,10**9),bits=96,max_bits=768):
    """Certified epsilon-global solution for the CONTINUOUS C9 class.

    Minimize sum objective_i*z_i, sum z_i=d,z>=0,
    sum sqrt(lambdas_i*z_i)<=budget. No other boxes/rows/integrality.
    Return exact rational feasible points and an exact objective interval.
    """
    lam=tuple(map(rational,lambdas));obj=tuple(map(rational,objective));d,budget,tolerance=map(rational,(d,budget,tolerance));bits=precision(bits);max_bits=precision(max_bits)
    if not lam or len(lam)!=len(obj) or any(v<=0 for v in lam) or d<=0 or tolerance<=0 or max_bits<bits:
        raise ValueError('Invalid continuous simplex problem or accuracy scope')
    if budget<0 or budget*budget<d*min(lam):return SimplexLinearResult('infeasible',None,None,None,bits)
    if len(lam)==1:return SimplexLinearResult('epsilon_optimal',(d,),obj[0]*d,obj[0]*d,bits)
    while True:
        lower=None;upper=None;best=None
        for i,j in combinations(range(len(lam)),2):
            domain=sqrt_projected_domain(lam[i],lam[j],d,budget,bits);slope=obj[i]-obj[j]
            for a,b in domain.outer:
                t=a if slope>=0 else b;v=obj[j]*d+slope*t;lower=v if lower is None else min(lower,v)
            for a,b in domain.inner:
                t=a if slope>=0 else b
                assert sqrt_pair_feasible(lam[i],lam[j],d,budget,t)
                v=obj[j]*d+slope*t
                if upper is None or v<upper:
                    upper=v;z=[Q(0)]*len(lam);z[i]=t;z[j]=d-t;best=tuple(z)
        assert lower is not None and upper is not None and upper>=lower
        if upper-lower<=tolerance:return SimplexLinearResult('epsilon_optimal',best,lower,upper,bits)
        if bits==max_bits:return SimplexLinearResult('bounded_accuracy_not_reached',best,lower,upper,bits)
        bits=min(max_bits,max(1,2*bits))
