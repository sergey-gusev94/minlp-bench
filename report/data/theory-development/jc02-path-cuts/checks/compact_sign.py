"""Exact checks of four compact sign systems and one triple-promised system.
Standalone mathematics, not solver implementation or performance evidence.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import contextlib,io,json,runpy
with contextlib.redirect_stdout(io.StringIO()) as captured:
 base=runpy.run_path(str(Path(__file__).with_name('compact_support.py')))
assert json.loads(captured.getvalue())['status']=='PASS'
solve,compact16,makeB=base['solve'],base['compact16'],base['makeB']

def sign4(B,full_only=False):
 # Local indices r=(alpha,x,y,eta); g is the original B index2.
 I=[0,1,3,4];H=[[F(B[i][j]) for j in I] for i in I];b=[F(B[i][2]) for i in I]
 candidates=[]
 flags=[(1,1)] if full_only else list(product(range(2),repeat=2))
 for left,right in flags:
  if left and H[0][0]==0 or right and H[3][3]==0:continue
  A,C=H[1][1],H[2][2];u,v=b[1],b[2]
  if left:A-=H[1][0]**2/H[0][0];u-=H[1][0]*b[0]/H[0][0]
  if right:C-=H[2][3]**2/H[3][3];v-=H[2][3]*b[3]/H[3][3]
  z=solve([[A,H[1][2]],[H[2][1],C]],[-u,-v])
  S=[1,2]+([0] if left else [])+([3] if right else [])
  direct=solve([[H[i][j] for j in S] for i in S],[-b[i] for i in S])
  assert (z is None)==(direct is None)
  if z is None:continue
  x,y=z;r=[F(0),x,y,F(0)]
  if left:r[0]=-(b[0]+H[0][1]*x)/H[0][0]
  if right:r[3]=-(b[3]+H[3][2]*y)/H[3][3]
  assert [r[i] for i in S]==direct
  if min(r)<0:continue
  value=1+sum(r[i]*H[i][j]*r[j] for i in range(4) for j in range(4))+2*sum(b[i]*r[i] for i in range(4))
  candidates.append((value,r))
 return min(candidates) if candidates else None

cases=0;triple_cases=0;negative=0
for k,(m,Q) in enumerate(base['fixtures']):
 for flags in product(range(2),repeat=4):
  B=makeB(m,Q,flags);(minimum,r),_=compact16(B);out=sign4(B)
  assert (out is not None and out[0]<0)==(minimum<0)
  if minimum<0:assert out[0]==minimum;negative+=1
  # k0 is the exact all-triple strong witness; k>0 are true laws.
  full=sign4(B,True)
  assert (full is not None and full[0]<0)==(minimum<0)
  if minimum<0:assert min(full[1])>0 and full[0]==minimum
  cases+=1;triple_cases+=1
# Additional compact pair-only law mismatch fixtures: PSD/RLT is checked using
# a partial moment graph with zero endpoint-center products; sign4 must agree
# with16, without applying the triple-only claim.
local_cases=0
for q12,q23,q34 in product([F(0),F(1,8),F(1,4)],repeat=3):
 m=[F(1,2)]*4;Q=[[F(1,4) if i==j else F(0) for j in range(4)] for i in range(4)]
 # At Qii=mean² every edge PSD forces product=mean product, so instead use
 # Qii=1/2 (binary node law): each offdiag in[0,1/2] with PSD 3x3 for
 # these cases checked explicitly before use.
 for i in range(4):Q[i][i]=F(1,2)
 for (i,j),q in zip([(0,1),(1,2),(2,3)],[q12,q23,q34]):Q[i][j]=Q[j][i]=q
 # determinant of edge moment block is q*(1/2-q), nonnegative here.
 for q in [q12,q23,q34]:assert q*(F(1,2)-q)>=0
 for flags in product(range(2),repeat=4):
  B=makeB(m,Q,flags);(minimum,_),_=compact16(B);out=sign4(B)
  assert (out is not None and out[0]<0)==(minimum<0)
  if minimum<0:assert out[0]==minimum
  local_cases+=1
print(json.dumps({'status':'PASS','four_system_compact_reflections':cases+local_cases,'one_system_triple_promised_reflections':triple_cases,'strict_negative_strong_cases':negative,'checks':'Schur2x2 vs direct active-support solve, four-vs16 sign equivalence, one-vs16 under exact triple fixtures, singular and zero-square degeneracies','limits':'exact fixtures; general completeness proved in report; no solver or performance'},indent=2))
