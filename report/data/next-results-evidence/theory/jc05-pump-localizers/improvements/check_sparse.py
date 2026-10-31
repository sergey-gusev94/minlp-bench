"""Independent exact sparse-screen reconstruction; stdlib, no solver execution."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
A=F('34.92732674'); B=F('2.03724124'); D=F('68.61644904')
e=B/(2*A); R=D/A+e*e; delta=F(10)/A
atoms=[(F(1,3),F(7,10)),(F(1679,5000),F(7,10)),(F(3203,7500),F(317,400)),(F(7627,15000),F(7,10)),(F(4313,7500),F(19,20)),(F(8663,15000),F(19,20))]
def g(q,w): return A*w*w+B*q*w-D*q*q-10
m=[[F(1)]*6,[g(q,w) for q,w in atoms],[q*g(q,w) for q,w in atoms],[w*g(q,w) for q,w in atoms],[q for q,w in atoms],[w for q,w in atoms]]
b=[F(1),F(0),F(0),F(0),F(11,25),F(2019,2500)]
def solve(m,b):
 m=[list(r)+[v] for r,v in zip(m,b)]
 for k in range(len(m)):
  p=next(i for i in range(k,len(m)) if m[i][k]);m[k],m[p]=m[p],m[k]
  a=m[k][k];m[k]=[x/a for x in m[k]]
  for i in range(len(m)):
   if i!=k:
    a=m[i][k];m[i]=[x-a*y for x,y in zip(m[i],m[k])]
 return [r[-1] for r in m]
p=solve(m,b);assert min(p)>0
for row,v in zip(m,b):assert sum(x*y for x,y in zip(row,p))==v
def N(q,w):
 s=w+e*q
 return [[s,R*q,delta],[R*q,R*s,F(0)],[delta,F(0),delta*s]]
exps=[(0,0),(1,0),(0,1)]
L=[[sum(z*N(q,w)[i//3][j//3]*q**(exps[i%3][0]+exps[j%3][0])*w**(exps[i%3][1]+exps[j%3][1]) for z,(q,w) in zip(p,atoms)) for j in range(9)] for i in range(9)]
def det(m):
 m=[r[:] for r in m];d=F(1)
 for k in range(len(m)):
  poss=[i for i in range(k,len(m)) if m[i][k]]
  if not poss:return F(0)
  i=poss[0]
  if i!=k:m[k],m[i]=m[i],m[k];d=-d
  a=m[k][k];d*=a
  for i in range(k+1,len(m)):
   a=m[i][k]/m[k][k]
   for j in range(k+1,len(m)):m[i][j]-=a*m[k][j]
 return d
out={'atoms':[[str(x) for x in a] for a in atoms],'weights':[str(x) for x in p],'matrix':[[str(x) for x in r] for r in L]}
negative={}
for k in range(1,10):
 vals=[]
 for c in combinations(range(9),k):
  v=det([[L[i][j] for j in c] for i in c])
  if v<0:vals.append((c,v))
 negative[str(k)]={'negative_count':len(vals),'total':sum(1 for _ in combinations(range(9),k)),'first':None if not vals else [list(vals[0][0]),str(vals[0][1])]}
out['principal_minors']=negative
# N constant direction screen depends only on means; exact PSD via minors.
Lc=[[sum(z*N(q,w)[i][j] for z,(q,w) in zip(p,atoms)) for j in range(3)] for i in range(3)]
assert all(det([[Lc[i][j] for j in c] for i in c])>=0 for k in range(1,4) for c in combinations(range(3),k))
out['constant_N_psd']=True
# Every scalar box/interval localizer of degree <=3 is PSD directly from positive weighted pointwise slack times bb'.
# The global head scalar C-10 with constant or affine multipliers is zero by reconstruction.
V=[496,701,-1000,-391,-738,890,-241,195,192]
value=sum(F(V[i])*L[i][j]*F(V[j]) for i in range(9) for j in range(9));assert value<-F(9,10)
out['full_direction_value']=str(value)
# The selected 6-coordinate direction was proposed by a rounded numerical
# eigenvector, then fixed here. Every retained claim is verified exactly.
indices=[0,1,2,5,7,8]
short=[495,3769,-3949,683,-6556,5150]
Vs=[F(0)]*9
for i,v in zip(indices,short):Vs[i]=F(v)
sv=sum(Vs[i]*L[i][j]*Vs[j] for i in range(9) for j in range(9))
assert sv<0
# Compile the affine row f^T N f in the ten existing cubic monomials.
np=[[{(0,1):F(1),(1,0):e},{(1,0):R},{(0,0):delta}],
    [{(1,0):R},{(0,1):R,(1,0):R*e},{}],
    [{(0,0):delta},{},{(0,1):delta,(1,0):delta*e}]]
def compile_row(v):
 poly={}
 for i in range(9):
  for j in range(9):
   for (a,b),c in np[i//3][j//3].items():
    ex=(a+exps[i%3][0]+exps[j%3][0],b+exps[i%3][1]+exps[j%3][1])
    poly[ex]=poly.get(ex,F(0))+v[i]*v[j]*c
 return {k:v for k,v in poly.items() if v}
sp=compile_row(Vs);vp=compile_row(V)
assert sum(c*sum(z*q**a*w**b for z,(q,w) in zip(p,atoms)) for (a,b),c in sp.items())==sv
assert all(a+b<=3 for a,b in sp)
out['sparse_direction']={'indices':indices,'coefficients':short,'exact_value':str(sv),'row':{str(k):str(v) for k,v in sorted(sp.items())},'value_per_l1_nonconstant':str(sv/sum(abs(v) for k,v in sp.items() if k!=(0,0)))}
out['full_value_per_l1_nonconstant']=str(value/sum(abs(v) for k,v in vp.items() if k!=(0,0)))
assert [negative[str(k)]['negative_count'] for k in range(1,10)]==[0,0,0,0,0,5,26,0,0]
# Stronger mean/quadratic SOC tangent test: N along constant f already passed.
print(json.dumps({'status':'PASS','negative_principal_minor_counts':{k:v['negative_count'] for k,v in negative.items()},'constant_N_psd':True,'sparse_direction_value':float(sv),'sparse_l1_gap':float(sv/sum(abs(v) for k,v in sp.items() if k!=(0,0))),'full_l1_gap':float(value/sum(abs(v) for k,v in vp.items() if k!=(0,0)))},indent=2))
Path(__file__).with_name('sparse-results.json').write_text(json.dumps(out,indent=2)+'\n')
metrics={}
for key,poly,val in [('sparse6',sp,sv),('original9',vp,value)]:
 coeffs=[v for k,v in poly.items() if k!=(0,0)]
 l1=sum(map(abs,coeffs));l2sq=sum(v*v for v in coeffs);linf=max(map(abs,coeffs))
 metrics[key]={'row':{str(k):str(v) for k,v in sorted(poly.items())},
   'exact_value':str(val),'l1':str(l1),'l2_squared':str(l2sq),'linf':str(linf),
   'margin_per_l1':str(-val/l1),'margin_per_l2_float':-float(val)/math.sqrt(float(l2sq)),
   'margin_per_linf':str(-val/linf)}
 # Verify the diagnostic margin is strictly below 1e-6 in Euclidean norm,
 # without using the square root or a floating-point comparison.
 assert val*val<F(1,10**12)*l2sq
Path(__file__).with_name('efficacy-results.json').write_text(json.dumps(metrics,indent=2)+'\n')
