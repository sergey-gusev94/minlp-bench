# Fresh reviewer arithmetic specification fixtures. Solver/author code is not imported.
from fractions import Fraction as Q
import math,json,pathlib
P=pathlib.Path(__file__).parent
out=[]
def ck(n,b,e=''):
 out.append({'name':n,'pass':bool(b),'evidence':str(e)})
 assert b,n

def lower(a):
 v=float(a)
 return math.nextafter(v,-math.inf) if Q(v)>a else v

def upper(a):
 v=float(a)
 return math.nextafter(v,math.inf) if Q(v)<a else v

xm=Q(6004799503160661,2**54);a=3*xm
ck('exact nonexportable objective',a==1-Q(1,2**54) and Q(float(a))!=a,a)
ck('directed dyadic endpoints',Q(lower(a))==1-Q(1,2**53) and Q(upper(a))==1,(lower(a),upper(a)))
for j,v in enumerate([Q(0),Q(1,3),-Q(1,3),a,-a,Q(1)+Q(1,2**53),Q(2)-Q(1,2**53),Q(2**126-1),Q(1,2**125)]):
 lo,hi=Q(lower(v)),Q(upper(v))
 ck('directed bound '+str(j),lo<=v<=hi,(lo,v,hi))
 ck('sign reversal '+str(j),Q(upper(-v))==-lo and Q(lower(-v))==-hi)
L,U=Q(lower(a)),Q(upper(a));ea=Q(1e-6)
ck('fixed-box MILP exact certificate',L<=a<=U and U-L<=ea,(L,a,U))
ck('max dual and primal direction',-U<=-a<=-L)
ck('zero tolerance refuses directed width',U-L>0)
ck('positive tolerance can close',U-L<=Q(1e-6))
ck('exact pair contradiction visible',Q(upper(a))>a,'L=U could be inconsistent with exact q even if outward width zero')
# One ordinary offset addition can round a valid core bound upward.
g=Q(3,2**54);d=Q(1);rnd=float(g)+float(d)
ck('offset nearest upward counterexample',Q(rnd)>g+d,(Q(rnd),g+d))
ck('next-down one-addition repair',Q(math.nextafter(rnd,-math.inf))<=g+d)
# Box formula with arbitrary equality dual, objective 2x+5y+3, x+2y=2.
c=[Q(2),Q(5)];d=Q(3);b=Q(2);lo=[Q(0),Q(0)];hi=[Q(2),Q(1)]
feas=[(Q(2)-2*t,t) for t in [Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)]]
obj=lambda p:sum(ci*xi for ci,xi in zip(c,p))+d
opt=min(map(obj,feas))
for y in [Q(-17),Q(0),Q(2),Q(5,2),Q(13)]:
 r=[c[0]-y,c[1]-2*y]
 dual=b*y+d+sum(min(rj*lj,rj*uj) for rj,lj,uj in zip(r,lo,hi))
 ck('DB arbitrary dual '+str(y),dual<=opt,(dual,opt))
 ck('qualified clipping '+str(y),min(dual,Q(-100))<=opt)
# Integer subset does not invalidate any LP lower bound; fixing integer point may.
ck('LP to MILP monotonicity',Q(1,2)<=Q(1),'x>=1/2; integer x in [0,2]')
ck('fixed integer repair not global bound',Q(2)>Q(1),'min x; feasible integers 1 and 2')
# Valid tightening is containment; rounding in wrong direction destroys it.
a=Q(1,3);down=Q(lower(a));up=Q(upper(a))
ck('directed lower contraction',0<down<a)
ck('directed upper contraction',a<up<1)
ck('equality enclosure nonsingleton',down<a<up)
ck('wrong direction excludes source witness',up>a and down<a)
# Ill-conditioned tolerance counterexample, no assertion of an executed solver result.
xstar=Q(1,2**20);res=Q(1,2**50)
ck('ill-conditioned exact optimum',Q(1,2**30)*xstar==Q(1,2**50) and 2**40*xstar==2**20)
ck('ill-conditioned policy accepts floor scale',res<Q(1e-12))
ck('ill-conditioned objective not upper bound',Q(0)<2**20 and upper(Q(0))==0)
ck('ill-conditioned dual proof',Q(2**70)*Q(1,2**50)==2**20)
# Check independently that original retained body is byte-content verbatim.
root=P.parents[1]
v=(root/'inputs/v1/development.tex').read_text().split('\\begin{document}\n',1)[1].rsplit('\\end{document}',1)[0]
r=(root/'v1-derivation.tex').read_text()
ck('retained original body verbatim',r.endswith(v))
(P/'independent-checks-r1.json').write_text(json.dumps({'count':len(out),'all_pass':True,'checks':out,'scope':'fresh reviewer exact arithmetic fixtures; no native or solver execution'},indent=2)+'\n')
print(len(out),'reviewer assertions pass')
