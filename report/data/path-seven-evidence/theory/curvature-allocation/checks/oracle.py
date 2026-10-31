"""Pure mathematical fixture, never imported by either solver.

Exact int/Fraction data; compact rational feasible witness and value interval.
No model admission, native export, arbitrary rows, or production implementation.
"""
from fractions import Fraction as Q
from math import isqrt


def exact(v):
    if isinstance(v, bool) or not isinstance(v, (int, Q)):
        raise TypeError('exact int/Fraction required')
    return Q(v)


def square_root(v):
    a,b=isqrt(v.numerator),isqrt(v.denominator)
    if a*a!=v.numerator or b*b!=v.denominator:
        raise ValueError('rational-square bound required')
    return Q(a,b)


def root_interval(v,bits):
    scale=1<<bits
    z=isqrt((v.numerator<<(2*bits))//v.denominator)
    lo=Q(z,scale)
    return lo,lo if lo*lo==v else Q(z+1,scale)


def pair_feasible(m,a,b,E):
    """m sqrt(a)+sqrt(b)<=E, with all squaring signs checked."""
    if min(a,b,E)<0:return False
    T=E*E-m*m*a-b
    return T>=0 and T*T>=4*m*m*a*b


def selected_count(n,F,v,d,B,cap):
    A=n*d-B*B
    C=d+n*F-2*B*v
    assert A>0 and C>0
    return min(cap,int(A//C))


def minimum(n,L,U,d,B,q=-1,bits=80):
    n,L,U,d,B,q=map(exact,(n,L,U,d,B,q))
    if n.denominator!=1 or not 1<=n<=10**12 or not 0<L<=U:
        raise ValueError('count 1..10^12, common positive box required')
    if q.denominator!=1 or q in (0,1) or abs(q)>16:
        raise ValueError('signed supported integer power required')
    if isinstance(bits,bool) or not isinstance(bits,int) or not 0<=bits<=4096:
        raise ValueError('bits 0..4096 required')
    n,q=int(n),int(q);l,u=square_root(L),square_root(U)
    def infeasible():return dict(status='infeasible')
    def result(r,s,m,a,b,low,high,case,count=None):
        # r copies L, s copies U, m copies a, one b (omit b if None).
        assert r+s+m+(b is not None)==n
        assert r*L+s*U+m*a+(b if b is not None else 0)==d
        assert L<=a<=U and (b is None or L<=b<=U)
        E=B-r*l-s*u
        if b is None:
            assert E>=0 and m*m*a<=E*E
        else:assert pair_feasible(m,a,b,E)
        assert low<=high
        return dict(status='bounded_minimum',lower=low,upper=high,
                    descriptor=(r,s,m,a,b),case=case,count=count)
    if B<0 or not n*L<=d<=n*U:return infeasible()
    if n*d<=B*B:
        a=d/n;v=n*a**q
        return result(0,0,n,a,None,v,v,'balanced')
    if L==U:return infeasible()
    s=int((d-n*L)//(U-L));rem=d-n*L-s*(U-L)
    r=n-s-(rem>0);v=L+rem if rem else None
    E=B-r*l-s*u
    if E<0 or (v is not None and E*E<v):return infeasible()
    if (v is None and E==0) or (v is not None and E*E==v):
        cost=r*L**q+s*U**q+(v**q if v is not None else 0)
        return result(r,s,0,L,v,cost,cost,'vertex')
    inc=q>=2;F,rootF=(L,l) if inc else (U,u)
    cap=int((n*U-d)//(U-L)) if inc else int((d-n*L)//(U-L))
    c=selected_count(n,F,rootF,d,B,cap)
    r,s=(c,0) if inc else (0,c)
    k=n-c;m=k-1;D=d-c*F;E=B-c*rootF
    assert m>=1 and E>0
    fixed=c*F**q
    if E*E==k*D:
        a=D/k;value=fixed+k*a**q
        return result(r,s,k,a,None,value,value,'threshold_tie',c)
    rad=m*(k*D-E*E);assert rad>0
    rl,rh=root_interval(rad,bits);den=m*k
    if inc:
        al=max(L,D/k);ah=min(U,(D-L)/m)
        tl=(m*E+rl)/den;th=(m*E+rh)/den
    else:
        al=max(L,(D-U)/m);ah=min(U,D/k)
        tl=(m*E-rh)/den;th=(m*E-rl)/den
    al=max(al,max(Q(0),tl)**2);ah=min(ah,max(Q(0),th)**2)
    assert al<=ah
    def cost(a):return fixed+m*a**q+(D-m*a)**q
    if inc:low,high,a=cost(al),cost(ah),ah
    else:low,high,a=cost(ah),cost(al),al
    return result(r,s,m,a,D-m*a,low,high,'active',c)
