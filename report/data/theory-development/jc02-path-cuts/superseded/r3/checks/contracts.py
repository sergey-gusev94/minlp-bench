"""Exact boundary examples for export, compactification and promise limits.
No solver code or fast PLQ implementation.
"""
from fractions import Fraction as F
from itertools import product,combinations
import json

def det(M):
 if not M:return F(1)
 return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
M=[[F(1)]+[F(1,2)]*3]+[[F(1,2)]+[F(1,2) if i==j else F(1,8) for j in range(3)] for i in range(3)]
assert all(det([[M[i][j] for j in S] for i in S])>=0 for k in range(1,5) for S in combinations(range(4),k))
assert 1-3*F(1,2)+3*F(1,8)==-F(1,8)
for z in product(range(2),repeat=3):assert 1-sum(z)+sum(z[i]*z[j] for i,j in combinations(range(3),2))==int(len(set(z))==1)
# Directed reserve is the exact minimum affine error on every box corner.
a=[F(1,3),F(-2,7),F(5,11)]; ah=[F(11,32),F(-9,32),F(15,32)]
L=[F(-2),F(1),F(0)];U=[F(5),F(3),F(9)];d=[x-y for x,y in zip(ah,a)]
reserve=sum(min(x*l,x*u) for x,l,u in zip(d,L,U))
assert reserve==min(sum(x*w for x,w in zip(d,z)) for z in product(*zip(L,U)))
# Downward error on an unbounded epigraph has no finite graph-range reserve.
assert F(-1,100)*(10**6)<F(-1,100)*1
# Exact affine normalization/reflection at all corners plus nonbinary atoms.
for w1,w2 in product([F(-2),F(1,3),F(5)],[F(1),F(7,3),F(4)]):
 z1,z2=(w1+2)/7,(w2-1)/3
 assert z1*z1==(w1*w1+4*w1+4)/49
 assert z1*z2==(w1*w2-w1+2*w2-2)/21
# Perfectly dependent edge: nonzero flat tail must have zero linear term.
m1,m2=F(1,3),F(1,6);D1,D2,P=F(1,5),F(1,20),F(1,10)
assert D1-P*P/D2==0 and -2*m1+2*P*m2/D2==0
# Constant query branch g(t) has its global minimum at finite clipping start.
g=lambda t:D1*t*t-2*m1*t-max(F(0),t*P-m2)**2/D2
assert g(F(5,3))==g(F(50)) and g(F(5,3))>=-1
# Stronger export certificate: downward positive-square rounding is allowed.
# Original (s-x)/3 >= -1/12, s=x*x+e. Round square 1/3 to1/4;
# graph reserve=-1/12 gives RHS=-1/6. Final coefficient1/4>=0.
for x,e in product([F(0),F(1,3),F(2,3),F(1)],[F(0),F(1),F(10**9)]):
 lhs=(x*x+e)/4-x/3+F(1,6)
 assert lhs==(x-F(2,3))**2/4+F(1,18)+e/4>=0
# Normalized scalar derivative numerator, checked as polynomial coefficients.
def conv(a,b):
 r=[F(0)]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for j,v in enumerate(b):r[i+j]+=u*v
 return r
for A,D in product([F(0),F(1),F(-2),F(7,3)],repeat=2):
 v=[F(1),2*D,A];N=[F(1),F(8),F(10)]
 left=conv([2*D,2*A],N);right=conv(v,[F(8),F(20)])
 assert [a-b for a,b in zip(left,right)]==[2*(D-4),2*(A-10),2*(4*A-10*D),F(0)]
print(json.dumps({'status':'PASS','scope':['PSD not exact-triple counterexample','directed reserve exact corners','unbounded signed-error limit','finite affine normalization','singular flat-tail compactification','downward positive-square export using graph+slack','uniform normalized derivative coefficient identity'],'limits':'exact fixtures; quantified proofs in report; no global PLQ implementation or solver performance'}))
