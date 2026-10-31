"""Independent exact proof fixtures for entire JC02 review; no author-code imports."""
import json
from itertools import combinations,product
import sympy as S
R=S.Rational
a,b,g,d,e,U,A,D,t=S.symbols('a b g d e U A D t',real=True)
h=a*a+b*b+g*g+d*d+e*e-2*(a*b+b*g+g*d+d*e)+2*(a*g+b*d+g*e)
assert S.expand(h-((b-g+d-e)**2+a*a+2*a*g+2*(e-a)*b))==0
assert S.expand(h-((a-b+g-d)**2+e*e+2*e*g+2*(a-e)*d))==0
assert S.expand(h.subs(g,0)-((a-b)**2+(d-e)**2+2*b*d))==0
N=1+8*U+10*U*U;P=1+2*D*U+A*U*U
assert S.expand(S.diff(P,U)*N-P*S.diff(N,U)-2*((4*A-10*D)*U*U+(A-10)*U+(D-4)))==0
# Reconstruct the strict witness directly, then solve all stationary systems
# by independent exact adjugate/determinant algebra rather than author elimination.
m=S.Matrix([R(21,200),R(69,250),R(69,250),R(21,200)])
Q=S.Matrix([[R(3,50),R(19,200),0,R(1,100)],[R(19,200),R(181,1000),0,0],[0,0,R(181,1000),R(19,200)],[R(1,100),0,R(19,200),R(3,50)]])
m=R(999,1000)*m+S.ones(4,1)/2000
Q=R(999,1000)*Q+S.ones(4,4)/4000
B=S.Matrix([[Q[0,0],-Q[0,1],m[0],0,0],[-Q[0,1],Q[1,1],-m[1],Q[1,2],0],[m[0],-m[1],1,-m[2],m[3]],[0,Q[1,2],-m[2],Q[2,2],-Q[2,3]],[0,0,m[3],-Q[2,3],Q[3,3]]])
candidates=[]
for k in range(1,6):
 for support in combinations(range(5),k):
  T=B.extract(support,support).row_join(-S.ones(k,1)).col_join(S.ones(1,k).row_join(S.zeros(1,1)))
  det=T.det()
  if not det:continue
  rhs=S.zeros(k+1,1);rhs[k]=1
  z=T.adjugate()*rhs/det
  if min(z[:k])<0:continue
  v=S.zeros(5,1)
  for i,x in zip(support,z[:k]):v[i]=x
  assert sum(v)==1 and (v.T*B*v)[0]==z[k]
  candidates.append(((v.T*B*v)[0],v))
value,v=min(candidates,key=lambda x:x[0])
assert value==-R(27321378206323,33804903214100000)
# Normalize g=1 and independently eliminate endpoints at fixed middle scales.
s=v/v[2];x,y=s[1],s[3]
alpha=max(0,(x*Q[0,1]-m[0])/Q[0,0]);eta=max(0,(y*Q[2,3]-m[3])/Q[3,3])
f_b=Q[1,1]*x*x-2*m[1]*x-max(0,x*Q[0,1]-m[0])**2/Q[0,0]
f_d=Q[2,2]*y*y-2*m[2]*y-max(0,y*Q[2,3]-m[3])**2/Q[3,3]
p=S.Matrix([alpha,x,1,y,eta])
assert 1+f_b+f_d+2*Q[1,2]*x*y==(p.T*B*p)[0]<=(s.T*B*s)[0]<0
# Negative coefficient error can coexist with a sound final epigraph row.
z,slack=S.symbols('z slack',nonnegative=True)
assert S.expand((z*z+slack)/4-z/3+R(1,6)-((z-R(2,3))**2/4+R(1,18)+slack/4))==0
# Every legal literal-pair moment transform, including conflicting literals,
# is an affine Gram congruence. This matrix identity is symbolic in m,Q.
mi,mj,qi,qj,qij=S.symbols('mi mj qi qj qij')
M=S.Matrix([[1,mi,mj],[mi,qi,qij],[mj,qij,qj]])
for c,f in product(range(2),repeat=2):
 T=S.Matrix([[1,0,0],[c,1-2*c,0],[f,0,1-2*f]])
 MM=T*M*T.T
 assert S.expand(MM[1,2]-(c*f+c*(1-2*f)*mj+(1-2*c)*f*mi+(1-2*c)*(1-2*f)*qij))==0
result={'status':'PASS','symbolic_identities':'fan, g0, normalized derivative, literal congruence, graph+slack export','independent_fixed_support_minimum':str(value),'endpoint_recovery':'exact negative g1 witness reconstructed from stationary vector','scope':'mathematical fixtures, not a global PLQ implementation, solver implementation or speed evidence'}
# Optional compact-only g=1 repricing alternative:16 unbordered supports.
roles=[0,1,3,4];H=B.extract(roles,roles);bvec=B.extract(roles,[2])
g1_candidates=[(S.Integer(1),S.zeros(4,1))]
for k in range(1,5):
 for support in combinations(range(4),k):
  HS=H.extract(support,support);det=HS.det()
  if not det:continue
  rS=-HS.adjugate()*bvec.extract(support,[0])/det
  if min(rS)<0:continue
  r=S.zeros(4,1)
  for i,x in zip(support,rS):r[i]=x
  val=1+(r.T*H*r)[0]+2*(bvec.T*r)[0]
  g1_candidates.append((val,r))
g1val,g1r=min(g1_candidates,key=lambda x:x[0])
assert g1val<0
result['optional_compact_g1_16_support_value']=str(g1val)
result['optional_g1_scope']='sign pricing with compact assumptions, not simplex optimum or arbitrary queries'
print(json.dumps(result,indent=2))
