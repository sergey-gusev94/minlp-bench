"""Distinct tests: exact count reference, full-pattern bisection, boundaries,
orientation, rational witness, rejection and independent n=3 subdivision."""
from fractions import Fraction as Q
from math import isqrt
import random,json,itertools,heapq
from pathlib import Path
from oracle import minimum
OUT=Path(__file__).resolve().parents[1]


def sqrt_bounds(x,bits=120):
    den=1<<bits;t=isqrt(x.numerator*den*den//x.denominator)
    lo=Q(t,den);return lo,lo if lo*lo==x else Q(t+1,den)


def feasible(m,a,b,E):
    # Independent algebra: E^2 >= (m sqrt(a)+sqrt(b))^2.
    if E<0 or a<0 or b<0:return False
    excess=E*E-m*m*a-b
    return excess>=0 and 4*m*m*a*b<=excess**2


def enumeration(n,L,U,d,B,q,steps=45):
    """All lower/upper count pairs, no singular-face or count reduction."""
    if not n*L<=d<=n*U:return None
    l=sqrt_bounds(L)[0];u=sqrt_bounds(U)[0];lows=[];ups=[]
    for r in range(n+1):
        for s in range(n-r+1):
            k=n-r-s;D=d-r*L-s*U;E=B-r*l-s*u;fix=r*L**q+s*U**q
            if k==0:
                if D==0 and E>=0:lows.append(fix);ups.append(fix)
                continue
            if E<0 or not k*L<=D<=k*U:continue
            if k==1:
                if D<=E*E:lows.append(fix+D**q);ups.append(fix+D**q)
                continue
            m=k-1
            al,ah=(max(L,D/k),min(U,(D-L)/m)) if q>1 else (max(L,(D-U)/m),min(U,D/k))
            if al>ah:continue
            def ok(a):return feasible(m,a,D-m*a,E)
            def cost(a):return fix+m*a**q+(D-m*a)**q
            if q>1:
                if not ok(ah):continue
                if ok(al):ah=al
                for _ in range(steps):
                    mid=(al+ah)/2
                    if ok(mid):ah=mid
                    else:al=mid
                lows.append(cost(al));ups.append(cost(ah))
            else:
                if not ok(al):continue
                if ok(ah):al=ah
                for _ in range(steps):
                    mid=(al+ah)/2
                    if ok(mid):al=mid
                    else:ah=mid
                lows.append(cost(ah));ups.append(cost(al))
    return (min(lows),min(ups)) if lows else None


def check_witness(res,n,L,U,d,B,q):
    if res['status']=='infeasible':return
    r,s,m,a,b=res['descriptor'];assert r+s+m+(b is not None)==n
    assert r*L+s*U+m*a+(b or 0)==d
    assert L<=a<=U and (b is None or L<=b<=U)
    E=B-r*sqrt_bounds(L)[0]-s*sqrt_bounds(U)[0]
    assert feasible(m,a,b or Q(0),E)
    assert res['upper']==r*L**q+s*U**q+m*a**q+(b**q if b is not None else 0)


def run():
    rng=random.Random(1167);counts={'random_full_enumeration':0,'threshold_cases':0,'large_count':0,'refusals':0};active=0
    for j in range(220):
        n=rng.randrange(1,10);L=rng.choice([Q(1,16),Q(1,4),Q(1)]);U=rng.choice([Q(1),Q(4),Q(9)]);U=max(L,U)
        d=n*L+(n*U-n*L)*Q(rng.randrange(21),20);B=Q(rng.randrange(5*n+1),2);q=rng.choice([-3,-1,2,4])
        a=minimum(n,L,U,d,B,q,bits=100);b=enumeration(n,L,U,d,B,q)
        assert (a['status']=='infeasible')==(b is None),(j,a,b)
        if b:
            assert a['lower']<=b[1] and b[0]<=a['upper'],(j,a,b)
            check_witness(a,n,L,U,d,B,q)
        if a.get('case') in ['active','threshold_tie']:
            active+=1;c=a['count'];F=L if q>1 else U;v=sqrt_bounds(F)[0];cap=int((n*U-d)//(U-L)) if q>1 else int((d-n*L)//(U-L))
            # Direct search using original unsimplified threshold; independent of A/C.
            def above(t):return B-t*v<=0 or (n-t)*(d-t*F)>=(B-t*v)**2
            lo,hi=0,cap
            while lo<hi:
                mid=(lo+hi+1)//2
                if above(mid):lo=mid
                else:hi=mid-1
            assert c==lo
        counts['random_full_enumeration']+=1
    # Deliberately active budgets chosen from certified interior budget ranges.
    counts['targeted_active_enumeration']=0
    for n in range(3,9):
        L,U=Q(1,4),Q(4);d=Q(n)
        sv=int((d-n*L)//(U-L));rem=d-n*L-sv*(U-L)
        bv=sv*2+(n-sv-(rem>0))*Q(1,2)+(sqrt_bounds(L+rem)[1] if rem else 0)
        bal=sqrt_bounds(n*d)[0]
        for frac in [Q(1,5),Q(1,2),Q(4,5)]:
            B=bv+frac*(bal-bv)
            for q in [-3,-1,2,4]:
                a=minimum(n,L,U,d,B,q,100);b=enumeration(n,L,U,d,B,q)
                assert b and a['lower']<=b[1] and b[0]<=a['upper']
                check_witness(a,n,L,U,d,B,q)
                assert a['case']=='active'
                c=a['count'];F=L if q>1 else U;v=sqrt_bounds(F)[0]
                cap=int((n*U-d)//(U-L)) if q>1 else int((d-n*L)//(U-L))
                raw=[j for j in range(cap+1) if B-j*v<=0 or (n-j)*(d-j*F)>=(B-j*v)**2]
                assert c==max(raw)
                coarse=minimum(n,L,U,d,B,q,0);check_witness(coarse,n,L,U,d,B,q)
                assert coarse['lower']<=a['upper'] and a['lower']<=coarse['upper']
                counts['targeted_active_enumeration']+=1
    # Exact count ties, vertex endpoints, fixed/singleton boxes.
    for n in range(2,15):
        for c in range(n-1):
            # Free level 4, fixed endpoint 9 or 1; exact rational threshold.
            for F,q in [(Q(9),-1),(Q(1),2)]:
                d=c*F+(n-c)*4;B=c*sqrt_bounds(F)[0]+(n-c)*2
                a=minimum(n,1,9,d,B,q);check_witness(a,n,Q(1),Q(9),d,B,q)
                assert a['lower']==a['upper'];counts['threshold_cases']+=1
    for n in [1,2,7]:
        for q in [-16,-1,2,16]:
            for d,B in [(Q(n),Q(n)),(Q(4*n),Q(2*n)),(Q(2*n),Q(0))]:
                a=minimum(n,1,4,d,B,q);check_witness(a,n,Q(1),Q(4),d,B,q)
            a=minimum(n,1,1,n,n,q);assert a['upper']==n
    for q in [-3,-1,2,4]:
        a=minimum(10**12,Q(1,4),4,10**12,Q(9*10**12,10),q,80)
        check_witness(a,10**12,Q(1,4),Q(4),Q(10**12),Q(9*10**12,10),q);counts['large_count']+=1
    for args in [(2,1,4,4,3,1),(True,1,4,4,3,-1),(2,0,4,4,3,-1),(2,2,4,4,3,-1),(2,1,4,4,3,0.5)]:
        try:minimum(*args)
        except (ValueError,TypeError):counts['refusals']+=1
        else:raise AssertionError(args)
    # Both orientations on the same active resource produce different minima.
    dec=minimum(4,Q(1,4),4,4,Q(7,2),-1)
    inc=minimum(4,Q(1,4),4,4,Q(7,2),2)
    assert dec['descriptor']!=inc['descriptor']
    counts['active_random_cases']=active
    return counts


if __name__=='__main__':
    r=run();print(json.dumps(r,indent=2));(OUT/'evidence/oracle-checks.json').write_text(json.dumps(r,indent=2)+'\n')
