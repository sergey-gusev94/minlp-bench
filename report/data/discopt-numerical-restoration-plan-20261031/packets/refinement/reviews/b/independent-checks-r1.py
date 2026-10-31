"""Reviewer B's independent stdlib exact fixtures, not a native/runtime test."""
from fractions import Fraction as R
from itertools import product
import math,json,pathlib
out=pathlib.Path(__file__).parent
rows=[]
def ck(name,value,evidence):
    rows.append({'name':name,'pass':bool(value),'evidence':str(evidence)})
    assert value,name
xm=R(6004799503160661,2**54)
t=3*xm
ck('dyadic objective nonrepresentability',t.denominator==2**54 and R(float(t))!=t,t)
ck('nearest objective at tie',float(t)==1.0,(t,float(t)))
lower=R(math.nextafter(1.0,-math.inf));upper=R(1)
ck('nonrepresentable objective enclosure',lower<t<upper,(lower,t,upper))
ck('fixed box MILP and LP optimum agree',all(3*xm+y>=t for y in [R(0),R(1,2),R(1)]),(t,))
ck('default absolute certificate closes',upper-lower<=R(1e-6),(upper-lower,R(1e-6)))
ck('sign reverse max witness/dual',-upper<-t<-lower,(-upper,-t,-lower))
ck('exact zero tolerance remains open',upper-lower>0,upper-lower)
ck('nearest display not generic exact upper',R(float(R(1)+R(1,2**54)))<R(1)+R(1,2**54),'1+2^-54 rounds toward better min value')
# Offset transport with positive and negative exact dyadic operands.
for a,b in [(R(1),R(3,2**54)),(-R(1),-R(1,2**54)),(R(2**50),R(3,16)),(-R(2**50),R(1,16))]:
    rn=float(a)+float(b);exact=a+b;step=R(math.nextafter(rn,-math.inf))
    ck('one addition downward repair '+str((a,b)),step<=exact,(step,exact,R(rn)))
ck('offset nearest can increase lower bound',R(float(R(1))+float(R(3,2**54)))>R(1)+R(3,2**54),'ordinary offset addition is not an enclosure rule')
# Independent weak-duality finite-box test: equality x+y=1, x,y in [0,1].
# Integrality restricts to endpoints but does not affect validity of arbitrary dual y.
for dual in [R(-17),R(-1,3),R(0),R(2),R(8,3),R(10)]:
    rc=[R(2)-dual,R(3)-dual]
    g=dual+sum(min(R(0),r) for r in rc)
    for x in [R(0),R(1,4),R(1,2),R(3,4),R(1)]:
        q=2*x+3*(1-x)
        ck('arbitrary multiplier weak duality '+str((dual,x)),g<=q,(g,q))
    ck('LP bound applies to integers '+str(dual),g<=min(R(2),R(3)),g)
# Independently test box infimum endpoint selection and negative objective offsets.
for rc,lo,hi,offset in product([R(-5),R(0),R(7,3)],[R(-2)],[R(3)],[R(-9),R(0),R(4)]):
    bound=offset+(rc*lo if rc>=0 else rc*hi)
    ck('box endpoint rule '+str((rc,offset)),all(bound<=offset+rc*x for x in [lo,R(0),R(1),hi]),bound)
# Loss of validity when replacing global box by incumbent neighborhood/fixed integer LP.
ck('invalid working-box global claim',R(2)>min([R(0),R(1),R(2)]),'min x over integer [0,2], restricting box to {2} is not global')
ck('clipping valid lower is safe',min(R(2),R(-1))<=R(2),'min of an already qualified lower bound only weakens it')
ck('clipping can erase closure',upper-min(lower,R(-1))>R(1e-6),'original outward small interval versus clipped -1 bound')
# NP counterexample uses exact decimal-stored floor lifted from binary64.
violation=R(1,2**50);floor=R(1e-12);xstar=R(1,2**20)
ck('NP floor accepts counterexample',violation<floor,(violation,floor))
ck('exact point and objective',R(1,2**30)*xstar==R(1,2**50) and 2**40*xstar==2**20,(xstar,2**40*xstar))
ck('dual lower exceeds tolerance point value',R(2**70)*R(1,2**50)==2**20 and 0<2**20,'valid exact dual versus infeasible z=0')
# Endpoint containment, including negative rational boundaries.
for q in [R(1,3),R(-1,3),R(7,10),R(-7,10),R(1),R(0),R(2**126-1),R(1,2**125)]:
    rn=float(q);lo=rn if R(rn)<=q else math.nextafter(rn,-math.inf);hi=rn if R(rn)>=q else math.nextafter(rn,math.inf)
    ck('directed endpoint contains exact value '+str(q),R(lo)<=q<=R(hi),(R(lo),q,R(hi)))
    ck('directed endpoint finite '+str(q),math.isfinite(lo) and math.isfinite(hi),(lo,hi))
third=R(1,3);lo=R(float(third));hi=R(math.nextafter(float(third),math.inf))
ck('directed nonexportable lower improves zero',0<lo<third,(lo,third))
ck('nonexportable equality is not singleton',lo<third<hi,(lo,third,hi))
# Rigorous threshold test does not rely on rounded gap arithmetic.
U=R(1);L=R(1)-R(1,2**20);delta=U-L;H=max(abs(U),abs(L),R(1e-10))
ck('absolute criterion boundary',delta==R(1,2**20),delta)
ck('absolute adjacent refusal',delta>R(math.nextafter(float(delta),0.0)),delta)
ck('relative criterion boundary',delta==delta/H*H,(delta,H))
ck('inversion hidden by outward width still rejected',t<R(1) and R(1)<=upper,'L=1 > exact t despite L<=U')
# Adverse open sides: construct unbounded negative values explicitly.
ck('positive reduced cost cannot ride open lower side',R(2)*R(-10**12)<-10**10,'l=-infinity and r>0')
ck('negative reduced cost cannot ride open upper side',R(-2)*R(10**12)<-10**10,'u=+infinity and r<0')
(out/'independent-checks-r1.json').write_text(json.dumps({'scope':'exact mathematical fixtures only; no production or archived code execution','checks':rows,'count':len(rows),'all_pass':all(v['pass'] for v in rows)},indent=2)+'\n')
print(len(rows),'reviewer exact fixture assertions passed')
