"""Independent offline exact-rational certificate checker and bounded experiment.
This is a theorem fixture, not a feature or a native solver implementation.
"""
from fractions import Fraction as Q
from math import isqrt
from itertools import product, combinations
from pathlib import Path
import json, sys
BASE=Path(__file__).resolve().parents[1]

def sqrt_bounds(x,bits=64):
    x=Q(x)
    if x<0 or not 1<=bits<=256:raise ValueError('radical domain/precision')
    scale=1<<bits;k=isqrt((x.numerator*scale*scale)//x.denominator)
    lo=Q(k,scale);hi=lo if lo*lo==x else Q(k+1,scale)
    assert lo*lo<=x<=hi*hi
    return lo,hi

def fill(caps,d):
    caps=tuple(map(Q,caps));d=Q(d)
    if any(u<0 for u in caps) or d<0 or d>sum(caps):raise ValueError('capacity domain')
    z=[Q(0)]*len(caps)
    for i in sorted(range(len(caps)),key=lambda i:(-caps[i],i)):
        z[i]=min(caps[i],d);d-=z[i]
    assert d==0
    return tuple(z)

def cost_bounds(z,bits=64):
    vals=[sqrt_bounds(v,bits) for v in z]
    return sum(v[0] for v in vals),sum(v[1] for v in vals)

def value(caps,d,bits=64):return cost_bounds(fill(caps,d),bits)

def pair_feasible(lam,mu,d,B,s):
    lam,mu,d,B,s=map(Q,(lam,mu,d,B,s))
    if min(lam,mu)<=0 or d<=0:raise ValueError('pair parameter domain')
    if B<0 or not 0<=s<=d:return False
    A=lam-mu;C=B*B-mu*d
    return C-A*s>=0 and (lam+mu)**2*s*s-(2*C*A+4*lam*mu*d)*s+C*C>=0

def projection(caps,d,T,B,depth=4,bits=64):
    caps=tuple(map(Q,caps));d,B=Q(d),Q(B);T=tuple(T)
    if not caps or len(caps)>64 or any(v<0 for v in caps) or d<0 or d>sum(caps):raise ValueError('box/total domain')
    if not T or len(set(T))!=len(T) or any(type(i)!=int or not 0<=i<len(caps) for i in T) or len(T)==len(caps):raise ValueError('proper subset')
    if not 0<=depth<=6:raise ValueError('work cap')
    left=[caps[i] for i in T];right=[caps[i] for i in range(len(caps)) if i not in T]
    lo=max(Q(0),d-sum(right));hi=min(d,sum(left))
    def pref(u):
        p=[Q(0)]
        for v in sorted(u,reverse=True):p.append(p[-1]+v)
        return p
    breaks=sorted({lo,hi}|{v for v in pref(left) if lo<=v<=hi}|{d-v for v in pref(right) if lo<=d-v<=hi})
    def at(s):
        a=value(left,s,bits);b=value(right,d-s,bits)
        return a[0]+b[0],a[1]+b[1]
    if lo==hi:
        bounds=at(lo);return {'interval':[lo,hi],'cells':[[lo,hi,bounds[0],bounds[0],bounds[0]>B]],'outer_hull':None if bounds[0]>B else [lo,hi]}
    cells=[];kept=[]
    for a,b in zip(breaks,breaks[1:]):
        for j in range(1<<depth):
            l=a+(b-a)*Q(j,1<<depth);r=a+(b-a)*Q(j+1,1<<depth)
            L,R=at(l)[0],at(r)[0];excluded=min(L,R)>B
            cells.append([l,r,L,R,excluded])
            if not excluded:kept.append((l,r))
    return {'interval':[lo,hi],'cells':cells,'outer_hull':[min(l for l,r in kept),max(r for l,r in kept)] if kept else None}

def vertices(u,d):
    # Independent enumeration: all bound assignments to all but one coordinate.
    out=set();n=len(u)
    for j in range(n):
        others=[i for i in range(n) if i!=j]
        for t in product((0,1),repeat=n-1):
            z=[Q(0)]*n
            for i,k in zip(others,t):z[i]=u[i]*k
            z[j]=d-sum(z)
            if 0<=z[j]<=u[j]:out.add(tuple(z))
    return out

def main():
    count=0
    for n in range(1,5):
        for caps in product((Q(0),Q(1,2),Q(1)),repeat=n):
            for k in range(int(2*sum(caps))+1):
                d=Q(k,2);g=value(caps,d)
                vals=[cost_bounds(v) for v in vertices(caps,d)]
                assert vals and g[0]<=min(v[1] for v in vals) and g[1]>=min(v[0] for v in vals)
                count+=1
    # Guard is essential: unguarded quadratic accepts this infeasible point.
    assert not pair_feasible(1,1,1,Q(1,2),0)
    assert Q(1,2)**4>0
    guard_cases=0
    for lam,mu in product((Q(1),Q(2),Q(4)),repeat=2):
        for s in (Q(i,16) for i in range(17)):
            for B in (Q(i,8) for i in range(33)):
                v=cost_bounds((lam*s,mu*(1-s)),128)
                decision=pair_feasible(lam,mu,1,B,s)
                if v[1]<=B:assert decision
                elif v[0]>B:assert not decision
                else:assert v[0]<=B<=v[1] # unresolved independent enclosure retained
                guard_cases+=1
    holes=projection([1,1,1,1],2,[0,1],Q(9,4),4)
    assert holes['outer_hull']==[0,2]
    assert cost_bounds((Q(1,2),1,Q(1,2)))[0]>Q(9,4)
    assert cost_bounds((1,1))[1]<=Q(9,4)
    tight=projection([Q(1,4),1],1,[0],1,6)
    assert tight['outer_hull'][0]==0 and 0<tight['outer_hull'][1]<Q(1,4)
    infeas=projection([1,1],1,[0],Q(3,4),4)
    assert infeas['outer_hull'] is None
    zero=projection([0,1],1,[0],1)
    assert zero['outer_hull']==[0,0]
    projections=0
    for caps in ([Q(1,4),1],[1,1,1],[1,1,1,1],[Q(1,2),1,Q(3,2)]):
        d=Q(1);T=[0]
        for B in (Q(3,4),Q(1),Q(5,4),Q(2)):
            pr=projection(caps,d,T,B)
            for z in product((Q(i,8) for i in range(13)),repeat=len(caps)):
                if sum(z)!=d or any(x>u for x,u in zip(z,caps)):continue
                if cost_bounds(z)[1]<=B:
                    assert pr['outer_hull'] and pr['outer_hull'][0]<=z[0]<=pr['outer_hull'][1]
                projections+=1
    # Shift counterexample; largest-cap fill is strictly worse.
    bad=cost_bounds((2,4));good=cost_bounds((1,5));assert good[1]<bad[0]
    # Unsafe precision/domain/work requests refuse; no approximate infeasibility.
    refusals=0
    for fn,args in [(sqrt_bounds,(-1,)),(sqrt_bounds,(2,512)),(projection,([1,1],1,[0],1,7)),(projection,([1,1],1,[0,0],1))]:
        try:fn(*args)
        except ValueError:refusals+=1
        else:raise AssertionError('expected refusal')
    result={'status':'PASS','vertex_comparisons':count,'guard_comparisons':guard_cases,'grid_points_checked':projections,'refusals':refusals,'multiple_holes':holes,'tightened_coordinate':tight,'infeasible_pair':infeas,'singleton_projection':zero,'scope':'offline constructed continuous theorem checks only; no source coverage or speed evidence'}
    Path(sys.argv[1]).write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not isinstance(v,dict)},default=str))
if __name__=='__main__':main()
