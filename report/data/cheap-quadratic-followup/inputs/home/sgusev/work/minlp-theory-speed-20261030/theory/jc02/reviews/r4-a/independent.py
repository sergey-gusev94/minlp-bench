from fractions import Fraction as F
from itertools import product,combinations
import json

def determinant(A):
 if not A:return F(1)
 return sum((-1)**j*A[0][j]*determinant([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)))
def psd(A):
 return all(determinant([[A[i][j] for j in S] for i in S])>=0 for k in range(1,len(A)+1) for S in combinations(range(len(A)),k))
def fan(a,b,g,d,e):
 return a*a+b*b+g*g+d*d+e*e-2*(a*b+b*g+g*d+d*e)+2*(a*g+b*d+g*e)
# Sparse projected triple law, including reflected repeated role indices.
atoms=[(F(2,7),(F(0),F(2,3),F(1))), (F(3,7),(F(1,2),F(1,3),F(1,4))), (F(2,7),(F(1),F(0),F(3,4)))]
m=[sum(p*z[i] for p,z in atoms) for i in range(3)]
D=[sum(p*z[i]**2 for p,z in atoms) for i in range(3)]
count=0
for edges in [{(0,1),(1,2)},{(0,1),(0,2),(1,2)}]:
 def adjacent(a,b):return a==b or tuple(sorted((a,b))) in edges
 P={e:sum(p*z[e[0]]*z[e[1]] for p,z in atoms) for e in edges}
 for roles in product(range(3),repeat=4):
  if roles[1]==roles[2] or not all(adjacent(roles[k],roles[k+1]) for k in range(3)):continue
  vertices=set(roles)
  # Image of legal length3 walk stays connected after duplicate removal.
  reached={next(iter(vertices))}
  while True:
   expanded=reached|{v for u in reached for v in vertices if adjacent(u,v)}
   if expanded==reached:break
   reached=expanded
  assert reached==vertices
  for bits in product(range(2),repeat=4):
   M=[F(e)+(1-2*e)*m[i] for i,e in zip(roles,bits)]
   Q=[D[i]-2*e*m[i]+e for i,e in zip(roles,bits)]
   R=[]
   for k in range(3):
    i,j=roles[k:k+2];e,f=bits[k:k+2]
    moment=D[i] if i==j else P[tuple(sorted((i,j)))]
    R.append(e*f+e*(1-2*f)*m[j]+f*(1-2*e)*m[i]+(1-2*e)*(1-2*f)*moment)
   for a,x,g,y,h in [(F(1),F(2),F(1),F(3),F(1,2)),(F(0),F(1),F(1),F(2),F(3))]:
    scales=[a,x,y,h]
    functional=g*g+sum(s*s*q for s,q in zip(scales,Q))-2*a*x*R[0]+2*x*y*R[1]-2*y*h*R[2]+2*g*(a*M[0]-x*M[1]-y*M[2]+h*M[3])
    expected=sum(p*fan(a*(e0+(1-2*e0)*z[i0]),x*(e1+(1-2*e1)*z[i1]),g,y*(e2+(1-2*e2)*z[i2]),h*(e3+(1-2*e3)*z[i3])) for p,z in atoms for (i0,i1,i2,i3),(e0,e1,e2,e3) in [(roles,bits)])
    assert functional==expected and expected>=0
    count+=1
# Pair-only boundary counterexample supplied by parent; independently verify all
# compact pair promises and exact objective. This excludes unsafe1-system use.
m=[F(0),F(2,5),F(2,5),F(1,10)];D=[F(0),F(1,5),F(1,5),F(3,50)];P=[F(0),F(3,25),F(21,250)]
for i in range(4):assert psd([[F(1),m[i]],[m[i],D[i]]]) and D[i]<=m[i]
for i,q in enumerate(P):
 j=i+1;assert psd([[F(1),m[i],m[j]],[m[i],D[i],q],[m[j],q,D[j]]])
 assert min(q,m[i]-q,m[j]-q,1-m[i]-m[j]+q)>=0
# Cramer's rule for the alpha-inactive,eta-active Schur matrix.
A=D[1];C=D[2]-P[2]**2/D[3];B=-m[1];E=-m[2]+P[2]*m[3]/D[3];p=P[1]
det=A*C-p*p;assert det>0
x=(-B*C+p*E)/det;y=(-A*E+p*B)/det;eta=(P[2]*y-m[3])/D[3]
assert (x,y,eta)==(F(11,13),F(25,13),F(40,39))
value=1+x*x*D[1]+y*y*D[2]+eta*eta*D[3]+2*p*x*y-2*P[2]*y*eta-2*m[1]*x-2*m[2]*y+2*m[3]*eta
assert value==-F(1,195)
# Directed graph reserve followed by final physical recession sign.
for z,e in product([F(0),F(1,5),F(2,3),F(1)],[F(0),F(1),F(10**6)]):
 assert (z*z+e)/4-z/3+F(1,6)==(z-F(2,3))**2/4+F(1,18)+e/4>=0
print(json.dumps({'status':'PASS','reflected_repeated_role_projected_law_evaluations':count,'pair_only_compact_counterexample_value':str(value),'pair_only_schur_scales':[str(x),str(y),str(eta)],'export_graph_plus_slack':True,'limits':'Finite independent exact examples, not PLQ stack or solver performance.'},indent=2))
