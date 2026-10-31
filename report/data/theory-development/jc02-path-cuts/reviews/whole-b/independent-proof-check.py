"""Independent reviewer checks of scalar ranking and graph+slack export.
Finite rational checks supplement the proofs in whole-report.md.
"""
from fractions import Fraction as F
from itertools import product
import json
# Polynomial coefficients in ascending degree, exact derivative numerator.
for A,D in product([F(-2),F(0),F(51199,500000)],[F(-170829,500000),F(0),F(3)]):
 p=[F(1),2*D,A];n=[F(1),F(8),F(10)]
 def mul(a,b):
  c=[F(0)]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):c[i+j]+=x*y
  return c
 x,y=mul([2*D,2*A],n),mul(p,[F(8),F(20)])
 assert [a-b for a,b in zip(x,y)]==[2*(D-4),2*(A-10),2*(4*A-10*D),0]
# Exported square coefficients may round DOWN and still preserve entire epigraph.
# For q3, subtract eps*sum(graph squares), pay4eps in constant, then add
# (9-eps)*sum(slacks). This is nonnegative by q3>=0, squares<=1, slacks>=0.
eps=F(1,10)
for z in product([F(0),F(1,3),F(1,2),F(1)],repeat=4):
 a,b,d,e=z
 q=1+9*sum(t*t for t in z)-18*a*b+18*b*d-18*d*e+6*(a-b-d+e)
 assert q>=0
 for slack in [F(0),F(1),F(1000000)]:
  exported=q-eps*sum(t*t for t in z)+4*eps+(9-eps)*slack
  assert exported>=0
print(json.dumps({'status':'PASS','scalar_normalized_derivative':'2[(4A-10D)U²+(A-10)U+(D-4)]','downward_square_export':'graph reserve + final nonnegative recession slope valid for unbounded slack'}))
