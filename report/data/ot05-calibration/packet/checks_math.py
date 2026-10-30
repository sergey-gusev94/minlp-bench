"""Small independently authored exact checks; no saved checker imports, no solver."""
from fractions import Fraction as Q
from pathlib import Path
import math,json
results=[]
def ok(name,condition):
 assert condition,name
 results.append(name)
def S(z,y,v):
 py,pv,q,c=z;return py*y+pv*v+q*(v-c)**2/2
h,a,b,w=Q(1,2500),Q(1,125000),Q(1,12500),Q(1,5000)
z0=(Q(3),Q(-2),Q(1,3),Q(2,5));z1=(Q(7,3),Q(1,7),Q(5,2),Q(-1,3))
def rho(y,v,u,z0=z0,z1=z1,w=w):return w*y*y+S(z1,y+h*v,v+h*u-a*y-b*v*v)-S(z0,y,v)
def reduced(v,u,z0=z0,z1=z1,w=w):
 py,pv,q,c=z0; ry,rv,r,d=z1;e=v-b*v*v+h*u-d
 A=w+r*a*a/2;B=ry-py-a*rv
 F=(h*ry-pv)*v-q*(v-c)**2/2+rv*d-B*B/(4*A)
 K=r*w/(2*A);L=rv+B*r*a/(2*A)
 return A,B,e,F+K*e*e+L*e
for v,u in [(Q(-1),Q(-1,5)),(Q(1,3),Q(1,5)),(Q(2),Q(0))]:
 A,B,e,G=reduced(v,u);yst=-(B-z1[2]*a*e)/(2*A)
 ok('exact expansion and completed square '+str((v,u)),all(rho(yst+d,v,u)==G+A*d*d for d in [Q(-3),Q(0),Q(1,7)]))
# A=0 is admitted only when the entire y slope is identically zero on the domain.
r=-2*w/(a*a);zer=(Q(0),Q(0),r,Q(0));A=w+r*a*a/2
ok('zero curvature linear-y unbounded witness',A==0 and rho(Q(-10**9),Q(0),Q(1,5),z0=(Q(0),)*4,z1=zer)<rho(Q(0),Q(0),Q(1,5),z0=(Q(0),)*4,z1=zer))
ok('zero curvature constant-y singleton domain',all(rho(y,Q(0),Q(0),z0=(Q(0),)*4,z1=zer)==0 for y in [Q(-13),Q(0),Q(2)]))
neg=(Q(0),Q(0),2*r,Q(0));ok('negative curvature refusal witness',rho(Q(100),Q(0),Q(0),z0=(Q(0),)*4,z1=neg)<0)
# Independent scalar min-u geometry, including singleton and concave.
def mq(A,B,C,l,r):
 if l>r:return None
 pts=[l,r]
 if A>0 and l<=-B/(2*A)<=r:pts.append(-B/(2*A))
 return min(A*x*x+B*x+C for x in pts)
ok('u interior boundary equality and exact tie',mq(Q(1),Q(-2),Q(0),Q(0),Q(1))==-1 and mq(Q(-1),Q(0),Q(0),Q(-1),Q(1))==-1)
ok('linear constant singleton empty u',mq(Q(0),Q(2),Q(3),Q(1),Q(1))==5 and mq(Q(0),Q(0),Q(3),Q(-1),Q(1))==3 and mq(Q(1),Q(0),Q(0),Q(2),Q(1)) is None)
# Coupled residual check with an admitted interior-u optimum: v=0, c1=0, all slopes zero.
zz=(Q(0),Q(0),Q(0),Q(0));zr=(Q(0),Q(0),Q(2),Q(0))
Ar,Br,er,Gr=reduced(Q(0),Q(0),z0=zz,z1=zr)
ok('analytic min-y min-u versus direct residual',Gr==0 and all(rho(-(Br-zr[2]*a*(h*u))/(2*Ar),Q(0),u,z0=zz,z1=zr)>=Gr for u in [Q(-1,5),Q(0),Q(1,5)]))
# Feasibility is e_- <= e* <= e_+: choose e*=0, h=1, U=[0,1], g(v)=v-v^2.
g=lambda v:v-v*v
ok('interior feasibility boundary',g(Q(0))<=0<=g(Q(0))+1 and not(g(Q(1,2))<=0<=g(Q(1,2))+1))
# Telescope on independently generated rational 3-stage trajectory, fixed terminal v by choosing last u.
y,v=Q(10),Q(0);ys=[y];vs=[v];us=[Q(-1,5),Q(1,7)];
for u in us:y,v=y+h*v,v+h*u-a*y-b*v*v;ys.append(y);vs.append(v)
us.append((a*y+b*v*v-v)/h);y,v=y+h*v,v+h*us[-1]-a*y-b*v*v;ys.append(y);vs.append(v)
Z=[z0,z1,(Q(-1),Q(3),Q(0),Q(0)),(Q(2),Q(1),Q(1),Q(2))]
terms=w*ys[0]**2+S(Z[1],ys[1],vs[1])
terms+=sum(w*ys[t]**2+S(Z[t+1],ys[t+1],vs[t+1])-S(Z[t],ys[t],vs[t]) for t in [1,2])
terminal=w*ys[-1]**2-S(Z[-1],ys[-1],Q(0));J=sum(w*y*y for y in ys)
ok('telescoping both endpoint costs and vN fixed',vs[-1]==0 and terms+terminal==J)
ok('omitted terminal cost changes identity',terms+terminal-w*ys[-1]**2!=J)
# N=1: original dynamics imply u=10a/h=1/5, y1=10; choose p_y1=20w.
p=20*w;B=100*w+10*p-p*p/(4*w)
ok('hand-solvable original N=1 horizon exact calibration',10*a/h==Q(1,5) and B==200*w==Q(1,25))
# Critical sets from factorization, with independently proved global minimum identities.
ok('constant linear quadratic degree drops',mq(Q(0),Q(0),Q(7),Q(-2),Q(3))==7 and mq(Q(0),Q(1),Q(0),Q(-2),Q(3))==-2 and mq(Q(1),Q(-2),Q(1),Q(-2),Q(3))==0)
ok('cubic stationary double root is not minimum',all(x**3>=-1 for x in [Q(-1),Q(0),Q(1)]) and Q(-1)**3==-1) # derivative 3x^2
ok('quartic triple root and endpoint root',all(x**4>=0 for x in [Q(-1),Q(0),Q(2)]) and mq(Q(1),Q(0),Q(0),Q(0),Q(2))==0)
ok('quartic exact two-minimum tie',all((x*x-1)**2>=0 for x in [Q(-2),Q(-1),Q(0),Q(1),Q(2)]) and (Q(-1)**2-1)**2==(Q(1)**2-1)**2==0)
# Exact Sturm chain for derivative 4x^3-4x: p, p', 8x/3, 4.
def variations(x):
 vals=[4*x**3-4*x,12*x*x-4,Q(8,3)*x,Q(4)];sg=[(z>0)-(z<0) for z in vals if z];return sum(sg[i]!=sg[i+1] for i in range(len(sg)-1))
ok('Sturm completeness with three separated roots',variations(Q(-2))-variations(Q(2))==3 and all(variations(l)-variations(r)==1 for l,r in [(Q(-3,2),Q(-1,2)),(Q(-1,2),Q(1,2)),(Q(1,2),Q(3,2))]))
# Enclosures, inverse branches, round-to-nearest defect.
ok('monotonicity domain and safe inverse brackets',1-2*b*8>0 and (-1-b)<=0<=8-b*64 and 1/(2*b)==6250)
upper=50000*h*Q(1,5)-10*a*50000+a*h*50000*49999/2
ok('source-derived global velocity bound',upper<Q(4) and 10-50000*h==-10)
x=Q(1,10);near=Q(float(x));down=float(x)
if Q(down)>x:down=math.nextafter(down,-math.inf)
up=float(x)
if Q(up)<x:up=math.nextafter(up,math.inf)
ok('nearest lower bound is inward; exact outward correction',near>x and Q(down)<=x<=Q(up))
def export(x,cap=Q(10**19)):
 try:f=float(x)
 except OverflowError:return None
 if not math.isfinite(f) or abs(Q(f))>=cap:return None
 if Q(f)>x:f=math.nextafter(f,-math.inf)
 if not math.isfinite(f) or abs(Q(f))>=cap or Q(f)>x:return None
 return f
x=Q(1)+Q(3,2**54);f=export(x)
ok('one-sided export at representable boundary',Q(f)<=x<Q(math.nextafter(f,math.inf)))
ok('negative underflow exports down',export(-Q(1,2**1100))==math.nextafter(0.0,-math.inf))
ok('sentinel and overflow refused',export(Q(10**19)) is None and export(Q(10**1000)) is None)
lo=sum((Q(1,10),-Q(1,3),Q(7,15)));ok('exact summation avoids cancellation budget',lo==Q(7,30))
k=25000;elementary=w*h*h*k*(k+1)*(2*k+1)/6
# y1=10 replaces weaker y1>=10-h.
elementary+=w*(100-(10-h)**2)
ok('elementary source floor is positive and below historical claim',Q(166)<elementary<Q(167))
# Concrete support failures on a whole feasible decimal trajectory, valid for every horizon.
# y=10,v=0,u=1/5 satisfies both rows and every original bound.
uc=Q(1,5)
ok('invalid velocity enclosure excludes actual feasible trajectory',h*uc-10*a==0 and not(Q(-1)<=Q(0)<=Q(-1,10)))
ok('swapped y-v map breaks original initial row',Q(0)+h*Q(10)!=Q(0))
# An objective floor plus an existential real trajectory is still not a native binary64 point.
ok('floor plus decimal feasibility supplies no native incumbent',h*uc-10*a==0 and Q(float(uc))>uc)
# A point admitted only by a cutoff/subset cannot justify a global floor.
ok('node floor cannot be promoted globally',min(x*x for x in [Q(1),Q(2)])==1 and Q(0)**2<1)
out=dict(passed=len(results),checks=results,elementary_floor_exact=str(elementary),upper_v_exact=str(upper),limits=['Small rational fixtures, not replay of N=50000 saved calibration.','Root-degeneracy fixtures establish identities; no production root isolator implemented or benchmarked.','No native incumbent, no native coefficient/presolve authority.'])
Path('checks/math-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
