"""Fresh stdlib exact mathematical fixtures. No solver or archived code imports."""
from fractions import Fraction as F
import math,json,pathlib
O=pathlib.Path(__file__).parent
checks=[]
def record(name,ok,detail):
 checks.append({'name':name,'pass':bool(ok),'detail':str(detail)});assert ok,name

def down(q):
 n=float(q)
 return math.nextafter(n,-math.inf) if F(n)>q else n

def up(q):
 n=float(q)
 return math.nextafter(n,math.inf) if F(n)<q else n

xm=F(6004799503160661,2**54);xp=F(6004799503160662,2**54)
record('3x equality dyadic neighbors',3*xm-1==-F(1,2**54) and 3*xp-1==F(1,2**53),(3*xm-1,3*xp-1))
record('3x point value nearest is not exact',F(float(3*xm))!=3*xm and float(3*xm)==1,3*xm)
record('non-dyadic 1/3 impossible',F(1,3).denominator & (F(1,3).denominator-1)!=0,'denominator 3')
for q in [F(0),F(1,3),-F(1,3),3*xm,-3*xm,F(1)+F(1,2**53),F(1)+F(3,2**53),F(2**126-1),F(1,2**125)]:
 lo,hi=F(down(q)),F(up(q))
 record('directed enclosure '+str(q),lo<=q<=hi,(lo,q,hi))
 record('enclosure adjacency '+str(q),lo==hi or math.nextafter(float(lo),math.inf)==float(hi),(lo,hi))
q=3*xm;L=F(down(q));U=F(up(q));eps=F(1e-6)
record('fixed dyadic MILP exact witness',3*xm+0==q and xm==F(float(xm)),q)
record('fixed dyadic MILP gap closes',L<=q<=U and U-L==F(1,2**53) and U-L<=eps,(L,q,U))
record('max sign enclosure',-U<=-q<=-L,(-U,-q,-L))
record('clipped lower valid, can lose closure',min(L,F(-1))<=L and U-min(L,F(-1))>eps,'min(L,-1)')
record('zero tolerance cannot close outward interval',U-L>0,U-L)
q=F(3,2**54);d=F(1);s=q+d
record('nearest offset addition is not downward',F(float(q)+float(d))>s,(s,F(float(q)+float(d))))
record('single addition next-down repair',F(math.nextafter(float(q)+float(d),-math.inf))<=s,s)
# Exact DB with no rows: min c*x+d over integer subset of finite box.
for c in [F(-3),F(0),F(2)]:
 for d in [F(-2),F(0),F(5,2)]:
  l,u=F(-1),F(2);g=d+(c*l if c>=0 else c*u)
  vals=[d+c*x for x in [-1,0,1,2]]
  record('box dual relaxation '+str((c,d)),g==min(vals),(g,vals))
# equality x+y=1, box [0,1]^2, c=(2,3); arbitrary y and grid witnesses.
for y in [F(-5),F(0),F(2),F(3),F(9)]:
 r=[F(2)-y,F(3)-y];g=y+sum(min(F(0),v) for v in r)
 vals=[2*x+3*(1-x) for x in [F(0),F(1,4),F(1,2),F(3,4),F(1)]]
 record('arbitrary equality dual '+str(y),g<=min(vals),(g,min(vals)))
record('integer relaxation inclusion',F(1,2)<=min(F(1),F(2)),'LP min x with x>=1/2, x integer in [0,2]')
record('fixed integer LP not global',F(2)>F(1),'fix x=2 is not lower bound on min x, x integer in [1,2]')
record('open-side positive rc lower unsafe',F(1)*F(-10**10)<F(-1),'positive rc and -infinity lower gives -infinity')
record('open-side negative rc upper unsafe',F(-1)*F(10**10)<F(-1),'negative rc and +infinity upper gives -infinity')
z=F(0);star=F(1,2**20);v=F(1,2**50)
record('ill-conditioned numerical policy floor',v<F(1e-12),v)
record('ill-conditioned objective separation',2**40*z==0 and 2**40*star==2**20,(0,2**20))
record('ill-conditioned valid dual',F(2**70)*F(1,2**50)==2**20,2**20)
record('outward evaluation cannot repair infeasibility',up(F(0))==0 and F(0)<2**20,'outward objective 0 remains below optimum')
a=F(1,3);lo,hi=F(down(a)),F(up(a))
record('directed lower gives concrete contraction',0<lo<=a<=1,(lo,a))
record('directed equality stays nonsingleton',lo<a<hi,(lo,a,hi))
record('round-up lower unsafe',hi>a,hi)
record('snapping must precede rows',F(1000000)*F(1)-F(1000000)*F(0.999999)==F(1000000)*(1-F(0.999999)),'big-M residual changes under snap')
# endpoint relative policy at exact/adjacent thresholds, not production helper tests.
U=F(1);floor=F(1e-10)
for delta in [F(1,2**53),F(1,2**20),F(0)]:
 L=U-delta;H=max(abs(U),abs(L),floor)
 record('exact relative equality boundary '+str(delta),delta<=delta/H*H,(delta,H))
 if delta:
  smaller=F(math.nextafter(float(delta),0))
  record('adjacent threshold refuses '+str(delta),delta>smaller,(delta,smaller))
(O/'math-checks.json').write_text(json.dumps({'scope':'fresh exact specification fixtures; not solver/native execution','checks':checks,'count':len(checks),'all_pass':all(c['pass'] for c in checks)},indent=2)+'\n')
print(len(checks),'exact fixture assertions passed')
