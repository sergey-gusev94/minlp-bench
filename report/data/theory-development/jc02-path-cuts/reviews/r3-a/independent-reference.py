"""Independent exact two-middle-variable cell reference; no solver code.
Compares g1 minima, never simplex-normalized optima. Authored by reviewer.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import contextlib,io,json,runpy
P=Path(__file__).resolve().parents[2]
with contextlib.redirect_stdout(io.StringIO()):
 author=runpy.run_path(str(P/'checks/compact_support.py'))

def half(m,D,me,De,P):
 if D==0:
  assert m==P==0
  return [(F(0),F(0),(F(0),)*3)]
 base=(D,-2*m,F(0))
 if De==0 or P==0:
  if De==0:assert me==P==0
  t=m/D
  return [(F(0),t,base)]
 knot=me/P;A=D-P*P/De;B=-2*m+2*P*me/De;C=-me*me/De
 assert A>=0
 if A==0:assert B==0
 def value(t,abc):return abc[0]*t*t+abc[1]*t+abc[2]
 candidates=[(F(0),F(0)),(value(knot,base),knot)]
 t=m/D
 if t<=knot:candidates.append((value(t,base),t))
 if A>0:
  t=-B/(2*A)
  if t>=knot:candidates.append((value(t,(A,B,C)),t))
 _,T=min(candidates)
 if T<=knot:return [(F(0),T,base)]
 return [(F(0),knot,base),(knot,T,(A,B,C))]

def reference(m,Q):
 left=half(m[1],Q[1][1],m[0],Q[0][0],Q[0][1])
 right=half(m[2],Q[2][2],m[3],Q[3][3],Q[2][3]);c=2*Q[1][2]
 allvalues=[]
 for (l,u,(A,B,C)),(v,w,(D,E,G)) in product(left,right):
  ev=lambda x,y:1+C+G+A*x*x+B*x+D*y*y+E*y+c*x*y
  points=list(product([l,u],[v,w]))
  for x in [l,u]:
   if D>0:
    y=-(E+c*x)/(2*D)
    if v<=y<=w:points.append((x,y))
  for y in [v,w]:
   if A>0:
    x=-(B+c*y)/(2*A)
    if l<=x<=u:points.append((x,y))
  det=4*A*D-c*c
  if det:
   x=(-2*D*B+c*E)/det;y=(-2*A*E+c*B)/det
   if l<=x<=u and v<=y<=w:points.append((x,y))
  allvalues.extend(ev(x,y) for x,y in points)
 return min(allvalues)

def reflected(m,Q,flags):
 s=[1-2*x for x in flags]
 mm=[F(a)+b*c for a,b,c in zip(flags,s,m)]
 QQ=[[F(flags[i]*flags[j])+flags[i]*s[j]*m[j]+flags[j]*s[i]*m[i]+s[i]*s[j]*Q[i][j] for j in range(4)] for i in range(4)]
 return mm,QQ

m=list(map(F,['21/200','69/250','69/250','21/200']))
Q=[list(map(F,row)) for row in [['3/50','19/200','0','1/100'],['19/200','181/1000','0','0'],['0','0','181/1000','19/200'],['1/100','0','19/200','3/50']]]
fixtures=[([F(999,1000)*x+F(1,2000) for x in m],[[F(999,1000)*x+F(1,4000) for x in row] for row in Q])]
for law in [[(F(1),(F(0),)*4)],[(F(1),(F(1),)*4)],[(F(2,5),(F(0),F(1,2),F(1),F(0))),(F(3,5),(F(1),F(1,3),F(0),F(3,4)))]]:
 fixtures.append(([sum(w*z[i] for w,z in law) for i in range(4)],[[sum(w*z[i]*z[j] for w,z in law) for j in range(4)] for i in range(4)]))
cases=0
for m,Q in fixtures:
 for flags in product(range(2),repeat=4):
  mm,QQ=reflected(m,Q,flags)
  expected=reference(mm,QQ)
  (actual,_),_=author['compact16'](author['makeB'](m,Q,flags))
  assert actual==expected,(flags,actual,expected)
  cases+=1
# Full repeated/reflected row is a nonnegative polynomial on a triple law.
law=[(F(1,3),(F(0),F(1,2),F(1))),(F(2,3),(F(1),F(1,3),F(0)))]
fan=lambda a,b,g,d,e:a*a+b*b+g*g+d*d+e*e-2*(a*b+b*g+g*d+d*e)+2*(a*g+b*d+g*e)
repeats=0
for roles in product(range(3),repeat=4):
 if roles[1]==roles[2]:continue
 for flags in product(range(2),repeat=4):
  for scales in [(F(1),F(2),F(3),F(4),F(5)),(F(1,3),F(0),F(1),F(7,5),F(2))]:
   total=F(0)
   for w,z in law:
    literals=[F(e)+(1-2*e)*z[i] for i,e in zip(roles,flags)]
    a,b,d,e=[s*x for s,x in zip([scales[0],scales[1],scales[3],scales[4]],literals)]
    total+=w*fan(a,b,scales[2],d,e)
   assert total>=0
   repeats+=1
print(json.dumps({'status':'PASS','independent_2d_cell_g1_minimum_comparisons':cases,'full_reflected_repeated_triple_law_checks':repeats,'limits':'finite exact reference examples; proofs establish quantified results; no solver or timing'},indent=2))
