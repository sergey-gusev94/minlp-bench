"""Trusted rational fixture algorithms, not a native or hardened public API.
All successful proposals are replayed by the copied independent certifier.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'inputs'))
from onoff_star import certify, propose, Refused, lower_bound

def block_arg(block,tilt=0):
    h,c,f,U=map(F,block[:4]);b=c+tilt
    x=max(F(0),min(U,-b/(2*h))) if h else (U if b<0 else F(0))
    on=f+x*(h*x+b)
    return (on,(x,1)) if on<0 else (F(0),(F(0),0))

def zero_or_saturated(p):
    # No production budget/API promise: finite <=3 public calls on fixtures.
    lower_bound(p,0) # validate before using the tuple
    feeds,sink,d,offset,rows=p
    point=tuple(block_arg(b)[1]for b in feeds+(sink,))
    try:return certify(p,0,point)
    except Refused:pass
    t=F(d)+sum((F(b[4])*F(b[3])for b in feeds),F(0))
    if t==0 and F(sink[2])<=0:
        low=max([F(0),-F(sink[1])]+[
            z for h,c,f,U,a in feeds for z in
            ((2*F(h)*U+c)/a,(F(h)*U*U+F(c)*U+f)/(F(a)*U))])
        try:return certify(p,low,tuple((F(b[3]),1)for b in feeds)+((F(0),1),))
        except Refused:return None
    return propose(p)

def point_interval(p,point):
    """Complete rational multiplier interval for a specified ALL-ACTIVE point.
    For h>0 and every x>0 use derivative/bound and active-vs-off inequalities.
    x=0 additionally needs f<=0. Return None if no such multiplier exists.
    This is a fixture theorem implementation; p is first validated by kernel.
    """
    lower_bound(p,0)
    feeds,sink,d,offset,rows=p;lo=F(0);hi=None
    if len(point)!=len(feeds)+1:return None
    for j,(block,(x,y))in enumerate(zip(feeds+(sink,),point)):
        if y!=1:return None
        h,c,f,U=map(F,block[:4]);x=F(x);r=-F(block[4])if j<len(feeds)else F(1)
        if not 0<=x<=U:return None
        # inequalities A*lambda<=B, imposed by derivative and cost vs off.
        inequalities=[]
        if x==0:
            if f>0:return None
            inequalities.append((-r,c)) # c+r*lambda>=0
        elif x==U:
            inequalities.extend([(r,-2*h*U-c),(r*x,-h*x*x-c*x-f)])
        else:
            inequalities.extend([(r,-2*h*x-c),(-r,2*h*x+c),
                                 (r*x,-h*x*x-c*x-f)])
        for a,b in inequalities:
            if a>0:hi=b/a if hi is None else min(hi,b/a)
            elif a<0:lo=max(lo,b/a)
            elif b<0:return None
    residual=F(point[-1][0])-sum((F(b[4])*F(x)for b,(x,y)in zip(feeds,point)),F(0))-d
    if residual>0:return None
    if residual<0:hi=F(0)if hi is None else min(hi,F(0))
    return None if hi is not None and lo>hi else (lo,hi)
