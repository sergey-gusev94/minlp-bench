from fractions import Fraction as F
from itertools import product
import random,time
import discopt.modeling as dm
from discopt.solvers.finite_fibers import prove
rng=random.Random(902711)
checked=0
for trial in range(80):
 m=dm.Model();x=m.integer('x',lb=1,ub=4);y=m.integer('y',lb=1,ub=4)
 a,c=rng.randrange(1,8),rng.randrange(1,8);b,d,e=[rng.randrange(-7,8) for _ in range(3)]
 f=a*x*x+b*x*y+c*y*y+d/x+e/y
 (m.maximize if trial%2 else m.minimize)(f)
 m.subject_to(x*y<=8);m.subject_to(x-y<=2);m.subject_to(x*x+y*y>=5)
 r=prove(m,deadline=time.perf_counter()+5)
 assert r is not None,('decline',trial)
 def exact(x,y):return a*x*x+b*x*y+c*y*y+F(d,x)+F(e,y)
 opts=[(exact(i,j),(F(i),F(j))) for i,j in product(range(1,5),repeat=2) if i*j<=8 and i-j<=2 and i*i+j*j>=5]
 optimum=(max if trial%2 else min)(v for v,p in opts)
 assert r[0]*r[1]==optimum,(trial,r,optimum)
 assert r[2] in [p for v,p in opts if v==optimum]
 checked+=1
for trial in range(40):
 m=dm.Model();x=m.integer('x',lb=1,ub=4);y=m.integer('y',lb=1,ub=4);z=m.continuous('z',lb=0,ub=20);w=m.continuous('w',lb=-20,ub=20)
 d,e=rng.randrange(2,6),rng.randrange(2,6);a,b=rng.randrange(-4,5),rng.randrange(-4,5)
 m.subject_to(d*z==x*x+y+1);m.subject_to(e*w==z*y+a);m.subject_to(w>=0)
 f=(z-1)**2+w*w+b*x
 (m.maximize if trial%2 else m.minimize)(f)
 r=prove(m,deadline=time.perf_counter()+5)
 assert r is not None,('triang decline',trial)
 opts=[]
 for i,j in product(range(1,5),repeat=2):
  zz=F(i*i+j+1,d);ww=(zz*j+a)/e
  if 0<=zz<=20 and 0<=ww<=20:opts.append(((zz-1)**2+ww*ww+b*i,(F(i),F(j),zz,ww)))
 optimum=(max if trial%2 else min)(v for v,p in opts)
 assert r[0]*r[1]==optimum,(trial,r,optimum)
 assert r[2] in [p for v,p in opts if v==optimum]
 checked+=1
print('Independent exact exhaustive Laurent/triangular cases passed:',checked)
