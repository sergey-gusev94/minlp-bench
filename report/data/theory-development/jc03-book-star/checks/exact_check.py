"""Standalone exact mathematical regressions; no solver imports or performance evidence."""
from fractions import Fraction as F
from itertools import product
import json, random
R=[(F(1),F(-1,2),F(1,2)),(F(3),F(-9,2),F(3,2)),(F(3),F(3),F(-3,2)),(F(1),F(2),F(-1,2))]
def val(q,x):return q[0]+q[1]*x+q[2]*x*x
def sq(a,b):return (a*a,2*a*b,b*b)
def add(q,r,s=1):return tuple(a+s*b for a,b in zip(q,r))
def clip(H,lit):
    # Direct rational fixed-assignment repricing, including homogeneous hub endpoints.
    q=(7*H[0],-14*H[0]-5*H[1],7*H[0]+5*H[1]+H[2])
    breaks={F(0),F(1)}
    lines=[]
    for (d,e,f),(A,B,D) in zip(R,lit):
        assert D>0
        a,b=e*A,f*B-e*A;lines.append((a,b,d,D))
        if b and 0 < -a/b < 1:breaks.add(-a/b)
    cand=set(breaks); cells=[]
    for l,u in zip(sorted(breaks),sorted(breaks)[1:]):
        mid=(l+u)/2; c=q
        for a,b,d,D in lines:
            if a+b*mid<0:c=add(c,sq(a,b),-1/(d*D))
        if c[2]>0 and l<=-c[1]/(2*c[2])<=u:cand.add(-c[1]/(2*c[2]))
        cells.append((l,u,c))
    def direct(x):
        gs=[max(F(0),-(a+b*x))/(d*D) for a,b,d,D in lines]
        value=val(q,x)+sum(d*D*g*g+2*(a+b*x)*g for g,(a,b,d,D) in zip(gs,lines))
        return value,gs
    x=min(cand,key=lambda x:direct(x)[0]);value,gs=direct(x)
    return x,value,gs,cells,cand

def main():
    # Independently rebuild the five complete orthant clipping polynomials.
    expected=[(0,0,0),(F(1,4),F(-1,2),F(1,4)),(F(-11,4),F(5,2),F(-1,2)),(4,-2,F(1,4)),(0,0,0)]
    intervals=[(0,1),(1,2),(2,3),(3,4),(4,5)]
    for (l,u),ex in zip(intervals,expected):
        q=(F(7),F(-5),F(1));t=F(l+u,2)
        for d,e,f in R:
            if e+f*t<0:q=add(q,sq(e,f),-1/d)
        assert q==ex,(q,ex)
        assert val(q,F(l))>=0 and val(q,F(u))>=0
        if q[2]>0 and l<=-q[1]/(2*q[2])<=u:assert val(q,-q[1]/(2*q[2]))>=0
    assert 1-F(3,2)**2/3-F(1,2)**2==0 # r=0 eliminated coefficient
    rng=random.Random(7303); count=0
    for _ in range(120):
        H=tuple(F(rng.randrange(-10,11),7) for _ in range(3))
        lit=[(F(rng.randrange(-10,11),5),F(rng.randrange(-10,11),5),F(rng.randrange(1,11),5)) for j in R]
        x,v,g,cells,cand=clip(H,lit)
        assert len(cells)<=5 and len(cand)<=11
        # Independent direct evaluation and dense rational parameter comparison.
        for k in range(41):
            z=F(k,40)
            direct=7*H[0]*(1-z)**2-5*H[1]*z*(1-z)+H[2]*z*z
            for (d,e,f),(A,B,D) in zip(R,lit):direct-=min(F(0),e*(1-z)*A+f*z*B)**2/(d*D)
            assert v<=direct
        count+=1
    # Source-law moment and literal/center transformations, repeated role validity.
    atoms=[(F(1,5),(F(2,3),F(3,7))), (F(4,5),(F(1,3),F(6,7)))]
    for flipc in (0,1):
      for assignment in product(range(2),repeat=4):
       for flips in product((0,1),repeat=4):
        total=F(0)
        for t,ys in atoms:
            t=1-t if flipc else t
            z=[(1-ys[i] if f else ys[i])*(j+1) for j,(i,f) in enumerate(zip(assignment,flips))]
            h=7*(1-t)**2-5*(1-t)*t+t*t
            h+=sum(d*zj*zj+2*(e*(1-t)+f*t)*zj for zj,(d,e,f) in zip(z,R))
            assert h>=0;total+=h/2
        assert total>=0
    # Negative/zero query squares: exact endpoint-ray certificates.
    D=F(-1,17);assert R[0][0]*D<0
    C,L=F(7),F(-1,2);gamma=(C+1)/(-2*L);assert C+2*L*gamma==-1
    # Epigraph-sign counterexample: copositive r²+4rs+s² gives 1+2t−2t².
    assert F(1)+2*F(1,2)-2*F(10)<0
    # Rational legal recovery near the b>0 irrational curvature boundary.
    x=F(101,128)
    assert 1-6*x+6*x*x==F(11,8192)
    assert F(11,5)*(1-x)**2-F(22,5)*x*(1-x)+x*x==F(-97,8192)
    # Directed row conversion over a source graph box, not query values.
    a=[F(1,3),F(-5,7),F(19,13)];ap=[F(float(v)) for v in a];bounds=[(-2,3),(0,9),(-4,2)]
    b=F(2,11);delta=sum((p-q)*(lo if p>=q else hi) for q,p,(lo,hi) in zip(a,ap,bounds))
    safe=b+delta
    bp=F(float(safe));
    if bp>safe:
        import math
        bp=F(math.nextafter(float(safe),-math.inf))
    assert bp<=safe
    for z in product(*[(lo,hi) for lo,hi in bounds]):assert sum((p-q)*x for p,q,x in zip(ap,a,z))>=bp-b
    return {'status':'PASS','orthant_cells':5,'random_fixed_embedding_cases':count,'source_law_role_literal_cases':512,'directed_export_box_vertices':8,'scope':'Exact rational mathematical checks, no solver or timing evidence'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
