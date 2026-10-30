"""C8 research prototype: shifted lower bounds and joint vertex enclosures.

Surrogate differences are NOT individually certified increment bounds. Their
baseline terms cancel in each whole-vertex estimate; that is the certificate.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from concave_resource1073 import rational,precision,sqrt_interval,Interval


@dataclass(frozen=True)
class ShiftedCapResult:
    status: str
    minimum: Interval | None
    original_point: tuple[Q,...] | None
    reason: str


class ShiftedSqrtBudget:
    def __init__(self,a,c,lower,d,budget):
        self.a=tuple(map(rational,a));self.c=tuple(map(rational,c));self.lower=tuple(map(rational,lower));self.d=rational(d);self.budget=rational(budget);self.n=len(self.a)
        if not self.n or len(self.c)!=self.n or len(self.lower)!=self.n or any(v<=0 for v in self.a+self.c) or any(v<0 for v in self.lower) or self.d<=0:
            raise ValueError('Matching positive coefficients/demand and nonnegative lower bounds required')
        self.delta=self.d-sum(c*l for c,l in zip(self.c,self.lower));self._base={}

    def _eval(self,i,increment,bits):
        return sqrt_interval(self.a[i]**2*(self.lower[i]+increment/self.c[i]),bits)

    def _baseline(self,bits):
        bits=precision(bits)
        if bits not in self._base:self._base[bits]=tuple(self._eval(i,Q(0),bits) for i in range(self.n))
        return self._base[bits]

    @staticmethod
    def _finite_minimum(full,residual,q):
        """Return surrogate minimum and one minimizing index set, O(n log n)."""
        n=len(full);order=sorted(range(n),key=lambda i:(full[i],i));rank=[0]*n;prefix=[Q(0)]
        for k,i in enumerate(order):rank[i]=k;prefix.append(prefix[-1]+full[i])
        if residual is None:return prefix[q],tuple(order[:q]),None
        assert q<n
        values=[(prefix[q+1]-full[j] if rank[j]<q else prefix[q])+residual[j] for j in range(n)]
        j=min(range(n),key=lambda j:(values[j],j));selected=tuple(i for i in order if i!=j)[:q]
        return values[j],selected,j

    def common_cap(self,cap,bits=96):
        cap=rational(cap);bits=precision(bits)
        if cap<0:raise ValueError('Cap must be nonnegative')
        base=self._baseline(bits);baseL=sum(v.lower for v in base);baseU=sum(v.upper for v in base)
        if self.delta<=0:
            value=Interval(baseL,baseU);point=self.lower
        elif self.n*cap<self.delta:
            return ShiftedCapResult('infeasible',None,None,'linear_residual_capacity')
        else:
            # A redundant cap can be reduced to delta without changing the
            # minimum at residual total delta, keeping one uniform formula.
            M=min(cap,self.delta);q=int(self.delta//M);r=self.delta-q*M
            full=tuple(self._eval(i,M,bits) for i in range(self.n));rest=tuple(self._eval(i,r,bits) for i in range(self.n)) if r else None
            fL=[v.lower-b.lower for v,b in zip(full,base)];fU=[v.upper-b.upper for v,b in zip(full,base)]
            rL=[v.lower-b.lower for v,b in zip(rest,base)] if rest else None;rU=[v.upper-b.upper for v,b in zip(rest,base)] if rest else None
            low,_,_=self._finite_minimum(fL,rL,q);high,J,j=self._finite_minimum(fU,rU,q)
            value=Interval(baseL+low,baseU+high);z=[Q(0)]*self.n
            for i in J:z[i]=M
            if j is not None:z[j]=r
            point=tuple(l+v/c for l,v,c in zip(self.lower,z,self.c))
        status='infeasible' if value.lower>self.budget else 'feasible_for_pair' if value.upper<=self.budget else 'unknown'
        return ShiftedCapResult(status,value,point,'joint_shifted_vertex_enclosure')

    def subset_value(self,subset,increment,bits=96):
        t=tuple(subset);s=rational(increment);bits=precision(bits)
        if self.delta<=0:raise ValueError('A positive residual demand is required')
        if any(isinstance(i,bool) or not isinstance(i,int) for i in t):raise TypeError('Integer subset indices required')
        if not t or len(t)>=self.n or len(set(t))!=len(t) or min(t)<0 or max(t)>=self.n or not 0<=s<=self.delta:raise ValueError('Invalid proper subset or residual allocation')
        other=tuple(i for i in range(self.n) if i not in t);base=self._baseline(bits)
        left={i:self._eval(i,s,bits) for i in t};right={i:self._eval(i,self.delta-s,bits) for i in other}
        lo=sum(v.lower for v in base)+min(left[i].lower-base[i].lower for i in t)+min(right[i].lower-base[i].lower for i in other)
        hi=sum(v.upper for v in base)+min(left[i].upper-base[i].upper for i in t)+min(right[i].upper-base[i].upper for i in other)
        return Interval(lo,hi)

    def subset_gap(self,subset,alpha,beta,bits=96):
        alpha,beta=rational(alpha),rational(beta)
        if not 0<=alpha<beta<=1:raise ValueError('Invalid ordered shares')
        t=tuple(subset);left=self.subset_value(t,alpha*self.delta,bits);right=self.subset_value(t,beta*self.delta,bits)
        if left.lower<=self.budget or right.lower<=self.budget:return None
        rows=[]
        for share,sign in [(alpha,1),(beta,-1)]:
            coef=tuple(sign*((1-share) if i in t else -share)*c for i,c in enumerate(self.c));rhs=sum(v*l for v,l in zip(coef,self.lower));rows.append((coef,rhs))
        return tuple(rows)  # DISJUNCTION, never a conjunction.

    def dominance(self,upper=None,bits=96):
        bits=precision(bits)
        u=None if upper is None else tuple(map(rational,upper))
        if u is not None and (len(u)!=self.n or any(ui<li for ui,li in zip(u,self.lower))):raise ValueError('Invalid original upper bounds')
        base=self._baseline(bits);baseL=sum(v.lower for v in base)
        if self.delta<=0:
            return dict(infeasible=baseL>self.budget,unique_dominant=False,anchors=None,rows=None,reason='resource_met_at_lower_bounds')
        if u is not None and sum(ci*(ui-li) for ci,ui,li in zip(self.c,u,self.lower))<self.delta:
            return dict(infeasible=True,unique_dominant=False,anchors=(),rows=None,reason='linear_residual_capacity')
        pureL=tuple(baseL+self._eval(i,self.delta,bits).lower-base[i].lower for i in range(self.n))
        if all(v>self.budget for v in pureL):return dict(infeasible=True,unique_dominant=False,anchors=(),rows=None,reason='pure_vertex_minimum')
        if self.n>1 and self.common_cap(self.delta/2,bits).minimum.lower<=self.budget:
            return dict(infeasible=False,unique_dominant=False,anchors=None,rows=None,reason='threshold_not_certified')
        anchors=tuple(i for i,v in enumerate(pureL) if v<=self.budget and (u is None or 2*self.c[i]*(u[i]-self.lower[i])>self.delta))
        rows=[]
        for i in anchors:
            coef=tuple((-cj if j==i else cj) for j,cj in enumerate(self.c));rhs=sum(v*l for v,l in zip(coef,self.lower));rows.append((coef,rhs))
        return dict(infeasible=not anchors,unique_dominant=True,anchors=anchors,rows=tuple(rows),reason='shifted_half_resource_threshold')
