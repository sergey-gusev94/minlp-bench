"""Independent exact r3-b reconstructions; no author or solver imports."""
from fractions import Fraction as F
from itertools import combinations,product
import json

def determinant(a):
 if not a:return F(1)
 return sum((-1)**j*a[0][j]*determinant([r[:j]+r[j+1:] for r in a[1:]]) for j in range(len(a)))
def cramer(a,b):
 d=determinant(a)
 if not d:return None
 return [determinant([[b[r] if c==i else a[r][c] for c in range(len(a))] for r in range(len(a))])/d for i in range(len(a))]
def h(a,b,g,d,e):return a*a+b*b+g*g+d*d+e*e-2*(a*b+b*g+g*d+d*e)+2*(a*g+b*d+g*e)
def transform(m,Q,flags):
 c=list(map(F,flags));t=[1-2*x for x in c]
 return [c[i]+t[i]*m[i] for i in range(4)],[[c[i]*c[j]+c[i]*t[j]*m[j]+t[i]*c[j]*m[i]+t[i]*t[j]*Q[i][j] for j in range(4)] for i in range(4)]
def orthant(m,Q):
 H=[[Q[0][0],-Q[0][1],F(0),F(0)],[-Q[0][1],Q[1][1],Q[1][2],F(0)],[F(0),Q[1][2],Q[2][2],-Q[2][3]],[F(0),F(0),-Q[2][3],Q[3][3]]];b=[m[0],-m[1],-m[2],m[3]]
 candidates=[(F(1),(F(0),)*4)]
 for k in range(1,5):
  for S in combinations(range(4),k):
   z=cramer([[H[i][j] for j in S] for i in S],[-b[i] for i in S])
   if z is None or min(z)<0:continue
   r=[F(0)]*4
   for i,v in zip(S,z):r[i]=v
   val=1+2*sum(x*y for x,y in zip(b,r))+sum(r[i]*H[i][j]*r[j] for i in range(4) for j in range(4))
   candidates.append((val,tuple(r)))
 val,r=min(candidates)
 grad=[sum(H[i][j]*r[j] for j in range(4))+b[i] for i in range(4)]
 assert all(x>=0 for x in grad) and all(x*y==0 for x,y in zip(grad,r))
 return val,r
# All full polynomial evaluations for repeated physical roles on one exact law.
law=[(F(1,5),(F(0),F(1),F(1,3))),(F(2,5),(F(1,2),F(1,4),F(0))),(F(2,5),(F(1),F(0),F(3,4)))]
m3=[sum(w*z[i] for w,z in law) for i in range(3)];Q3=[[sum(w*z[i]*z[j] for w,z in law) for j in range(3)] for i in range(3)]
scalesets=[(F(1),F(2),F(1),F(3),F(4)),(F(0),F(3,2),F(2),F(1,7),F(2,3)),(F(1,3),F(0),F(0),F(1),F(0))]
repeated=0
for roles in product(range(3),repeat=4):
 if roles[1]==roles[2]:continue
 for bits in product(range(2),repeat=4):
  mm=[F(e)+(1-2*e)*m3[i] for i,e in zip(roles,bits)]
  PP=[[F(bits[a]*bits[b])+bits[a]*(1-2*bits[b])*m3[roles[b]]+(1-2*bits[a])*bits[b]*m3[roles[a]]+(1-2*bits[a])*(1-2*bits[b])*Q3[roles[a]][roles[b]] for b in range(4)] for a in range(4)]
  for a,b,g,d,e in scalesets:
   value=a*a*PP[0][0]+b*b*PP[1][1]+g*g+d*d*PP[2][2]+e*e*PP[3][3]-2*a*b*PP[0][1]+2*b*d*PP[1][2]-2*d*e*PP[2][3]+2*g*(a*mm[0]-b*mm[1]-d*mm[2]+e*mm[3])
   literal=lambda z,k:F(bits[k])+(1-2*bits[k])*z[roles[k]]
   direct=sum(w*h(a*literal(z,0),b*literal(z,1),g,d*literal(z,2),e*literal(z,3)) for w,z in law)
   assert value==direct and value>=0;repeated+=1
# Independent KKT check for clipped endpoint minimization.
kkt=0
for i,j in product(range(3),repeat=2):
 for bit,other in product(range(2),repeat=2):
  D=1-2*m3[i]+Q3[i][i] if bit else Q3[i][i]
  M=1-m3[i] if bit else m3[i]
  P=F(bit*other)+bit*(1-2*other)*m3[j]+(1-2*bit)*other*m3[i]+(1-2*bit)*(1-2*other)*Q3[i][j]
  for t in map(F,[0,1,2,7]):
   if D:
    alpha=max(F(0),t*P-M)/D;gradient=D*alpha+M-t*P
    assert gradient>=0 and gradient*alpha==0
    assert D*alpha*alpha+2*(M-t*P)*alpha==-max(F(0),t*P-M)**2/D
   else:assert M==P==0
   kkt+=1
# Strong fixture and genuine laws independently priced by Cramer support solves.
m=[F(21,200),F(69,250),F(69,250),F(21,200)]
Q=[[F(3,50),F(19,200),F(0),F(1,100)],[F(19,200),F(181,1000),F(0),F(0)],[F(0),F(0),F(181,1000),F(19,200)],[F(1,100),F(0),F(19,200),F(3,50)]]
m=[F(999,1000)*x+F(1,2000) for x in m];Q=[[F(999,1000)*x+F(1,4000) for x in row] for row in Q]
fixtures=[(m,Q)]
for atoms in [[(F(1),(F(0),)*4)],[(F(1),(F(1),)*4)],[(F(1,3),(F(0),F(1),F(0),F(1))),(F(2,3),(F(1),F(0),F(1),F(0)))],[(F(1,2),(F(1,3),F(2,3),F(1,4),F(0))),(F(1,2),(F(2,3),F(1,3),F(3,4),F(0)))]]:
 am=[sum(w*z[i] for w,z in atoms) for i in range(4)];aq=[[sum(w*z[i]*z[j] for w,z in atoms) for j in range(4)] for i in range(4)];fixtures.append((am,aq))
prices=0;strong=None
for k,(m,Q) in enumerate(fixtures):
 for flags in product(range(2),repeat=4):
  mm,PP=transform(m,Q,flags);v,r=orthant(mm,PP)
  for i,j in [(0,1),(1,2),(2,3)]:
   M=[[F(1),mm[i],mm[j]],[mm[i],PP[i][i],PP[i][j]],[mm[j],PP[i][j],PP[j][j]]]
   assert all(determinant([[M[a][b] for b in S] for a in S])>=0 for size in range(1,4) for S in combinations(range(3),size))
  if k:assert v>=0
  if not k and flags==(0,0,0,0):strong={'value':str(v),'r':list(map(str,r))}
  prices+=1
# Graph reserve plus positive final square coefficient, despite downward error.
for x,e in product(map(F,[0,1,2]),[F(0),F(1),F(10**12)]):
 assert (x*x+e)/4-x/3+F(1,6)==(x-F(2,3))**2/4+F(1,18)+e/4>=0
print(json.dumps({'status':'PASS','full_repeated_reflected_evaluations':repeated,'endpoint_KKT_cases':kkt,'independent_Cramer_compact_support_prices':prices,'strong_fixture_g1':strong,'epigraph_export':'PASS','limits':'finite exact reconstruction checks; no global PLQ implementation or solver performance'},indent=2))
