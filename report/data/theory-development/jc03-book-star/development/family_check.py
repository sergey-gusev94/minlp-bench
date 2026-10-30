#!/usr/bin/env python3
"""Exact mathematical checks for interlacing four-threshold book forms.
No solver integration, optimizer, approximate roots, or timing evidence.
"""
from fractions import Fraction as F
import json

def family(a,b,c,d,W=F(1)):
    a,b,c,d,W=map(F,(a,b,c,d,W))
    if not (0<a<b<c<d and W>0):
        raise ValueError('require 0<a<b<c<d and W>0')
    den=b+d-a-c
    mu=(b*d-a*c)/den
    w1=W*(c-mu)/(c-a); w2=W*(mu-a)/(c-a)
    v1=W*(d-mu)/(d-b); v2=W*(mu-b)/(d-b)
    hub=(w1*a*a+w2*c*c, -2*W*mu, W)
    roles=((w1,-w1*a,w1),(w2,-w2*c,w2),
           (v1,v1*b,-v1),(v2,v2*d,-v2))
    return hub,roles,(mu,w1,w2,v1,v2)

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def square(threshold,weight):
    return (weight*threshold*threshold,-2*weight*threshold,weight)

def evalpoly(p,t): return p[0]+t*(p[1]+t*p[2])

def check(a,b,c,d,W):
    a,b,c,d,W=map(F,(a,b,c,d,W))
    hub,roles,(mu,w1,w2,v1,v2)=family(a,b,c,d,W)
    assert b<mu<c and min(w1,w2,v1,v2)>0
    assert w1+w2==v1+v2==W
    left=add(square(a,w1),square(c,w2))
    right=add(square(b,v1),square(d,v2))
    assert left==right==hub
    assert hub[0]*hub[2]-hub[1]**2/4>0
    assert v1>w1
    intervals=((F(0),a),(a,b),(b,c),(c,d),(d,d+1))
    expected=((F(0),)*3,square(a,w1),add(square(a,w1),neg(square(b,v1))),square(d,v2),(F(0),)*3)
    for k,(lo,hi) in enumerate(intervals):
        t=(lo+hi)/2
        actual=hub
        for dd,e,f in roles:
            if e+f*t<0:
                actual=add(actual,neg((e*e/dd,2*e*f/dd,f*f/dd)))
        assert actual==expected[k]
        assert evalpoly(actual,lo)>=0 and evalpoly(actual,hi)>=0
    assert expected[2][2]<0
    # Symbolic opposite-hub identities: completing the left or right pair
    # subtracts exactly the hub polynomial, leaving the other two original
    # leaf quadratics. Their linear coefficients have the claimed signs.
    assert left==right
    for r,s in ((F(1),F(-2)),(F(-3),F(1)),(F(0),F(2)),(F(2),F(0))):
        vals=[]
        for dd,e,f in roles: vals.append(max(F(0),-(e*r+f*s)/dd))
        value=hub[0]*r*r+hub[1]*r*s+hub[2]*s*s
        value+=sum(dd*z*z+2*(e*r+f*s)*z for (dd,e,f),z in zip(roles,vals))
        assert value>=0
    return 1

def main():
    count=0
    # All integer strict tuples up to seven, plus nonuniform rational examples.
    for a in range(1,5):
        for b in range(a+1,6):
            for c in range(b+1,7):
                for d in range(c+1,8):
                    for W in (F(1),F(3,7)):
                        count+=check(a,b,c,d,W)
    for vals in ((F(1,7),F(2,5),F(5,4),F(9,2),F(7,3)),
                 (F(1),F(1001,1000),F(3),F(3001,1000),F(1))):
        count+=check(*vals)
    hub,roles,weights=family(1,2,3,4)
    assert hub==(7,-5,1)
    scaled=tuple((4*dd,2*e,2*f) for dd,e,f in roles)
    assert scaled==((F(1),F(-1,2),F(1,2)),(F(3),F(-9,2),F(3,2)),
                    (F(3),F(3),F(-3,2)),(F(1),F(2),F(-1,2)))
    refusals=0
    for vals in ((0,1,2,3,1),(1,1,2,3,1),(1,2,2,3,1),(1,2,3,3,1),
                 (1,2,3,4,0),(1,2,3,4,-1),(-1,1,2,3,1)):
        try: family(*vals)
        except ValueError: refusals+=1
        else: raise AssertionError('out-of-domain family accepted')
    cross=lambda a,b,c,d:F((c-a)*(d-b),(b-a)*(d-c))
    assert cross(1,2,3,4)==4 and cross(1,2,4,5)==9
    print(json.dumps({'status':'PASS','strict_family_fixtures':count,
                      'domain_refusals':refusals,'seed_mapping':'W=1; new raw roles=2*old raw roles',
                      'cross_ratio_seed':'4','cross_ratio_alternative':'9',
                      'limits':'finite exact identities and domain regressions; quantified proof is derivation.md; no speed evidence'},indent=2))
if __name__=='__main__': main()
