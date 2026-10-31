from fractions import Fraction as F
from pathlib import Path
import json,itertools
B=Path(__file__).parent;n=0
# Corroborate the universal centered identity including signed/collapsed/outside-center cases.
for a,b in [(F(-2),F(3)),(F(0),F(4,5)),(F(1),F(1))]:
 for s in map(F,[-10,-1,0,1,10]):
  for x in [a,(a+b)/2,b]:
   A=x**3-(a+2*s)*x*x+(s*s+2*a*s)*x-a*s*s;D=-x**3+(b+2*s)*x*x-(s*s+2*b*s)*x+b*s*s
   assert A==(x-a)*(x-s)**2>=0 and D==(b-x)*(x-s)**2>=0;n+=1
# Price inequality for arbitrary signed beta, nonnegative bounded p and exact normalization.
for beta in map(F,[-3,0,1,2,10]):
 V=[F(1),F(2)];A=[F(3,2),F(7,2)];c=[F(1),F(1)]
 for k in range(9):
  p=[F(k,8),F(8-k,16)];assert sum(x*y for x,y in zip(V,p))==1
  assert sum(x*y for x,y in zip(A,p))<=beta+sum(c[i]*max(0,A[i]-beta*V[i]) for i in range(2));n+=1
# Ray norm polynomial covariance and division on export.
for A,Bb,C,D,E in [(F(1),F(0),F(4),F(0),F(3)),(F(4),F(2),F(1),F(1),F(2))]:
 for k in [-64,-3,0,7,64]:
  z=F(2)**k;t=F(3,7);q=[A*z*z,Bb*z,C,D*z,E];assert q[0]*t*t+q[1]*t+q[2]==A*(z*t)**2+Bb*(z*t)+C;assert q[3]*t+q[4]==D*z*t+E
  alpha=F(11,3);aprime=alpha/z;assert (1/aprime)/z==1/alpha;n+=1
# Signed support is not an absolute reserve: a strictly negative support can be valid.
err=F(-1,8);L,U=F(1),F(2);E=max(err*L,err*U);assert E<0 and all(err*x<=E for x in [L,U]);n+=1
# Zero-pivot negative direction and polarization syntax counterexample.
for k,l in [(F(1),F(2)),(F(-2),F(0))]:
 s=(l+1)/(2*k);assert -2*k*s+l==-1;n+=1
for x,y in itertools.product(map(F,[-2,0,3]),repeat=2):assert ((x+y)**2-(x-y)**2)/4==x*y;n+=1
(B/'exact-fixtures-results.json').write_text(json.dumps({'passed':n,'scope':'Exact corroboration only; universal claims assessed analytically in review.md. No saved programs or native execution.'},indent=2)+'\n');print('PASS',n)
