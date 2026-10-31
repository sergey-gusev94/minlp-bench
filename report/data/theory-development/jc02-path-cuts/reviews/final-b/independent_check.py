"""Fresh reviewer exact checks of full reflected repeated-role evaluation.
Does not import author code or implement the global PLQ algorithm.
"""
from fractions import Fraction as F
from itertools import product
import json
m=list(map(F,['21/200','69/250','69/250','21/200']))
Q=[[F(v) for v in row] for row in [['3/50','19/200','0','1/100'],['19/200','181/1000','0','0'],['0','0','181/1000','19/200'],['1/100','0','19/200','3/50']]]
# An exact law for physical variables 1,2,4; no four-variable law is assumed.
indices=(0,1,3)
law=[(F(w),tuple(map(F,z))) for w,z in [('361/2275',['91/152','1','0']),('4/125',['5/16','0','1']),('14247122/23102625',['0','2031/10676','0']),('5329/28000',['0','0','28/73']),('131297/56868000',['0','0','0'])]]
assert sum(w for w,z in law)==1
mm=[m[i] for i in indices];QQ=[[Q[i][j] for j in indices] for i in indices]
def mean(i,e):return e+(1-2*e)*mm[i]
def pair(i,e,j,f):return e*f+e*(1-2*f)*mm[j]+f*(1-2*e)*mm[i]+(1-2*e)*(1-2*f)*QQ[i][j]
def h(a,b,g,d,e):return a*a+b*b+g*g+d*d+e*e-2*(a*b+b*g+g*d+d*e)+2*(a*g+b*d+g*e)
def evaluate(roles,bits,s):
 a,b,g,d,e=s
 return (a*a*pair(roles[0],bits[0],roles[0],bits[0])+b*b*pair(roles[1],bits[1],roles[1],bits[1])+g*g+d*d*pair(roles[2],bits[2],roles[2],bits[2])+e*e*pair(roles[3],bits[3],roles[3],bits[3])-2*a*b*pair(roles[0],bits[0],roles[1],bits[1])+2*b*d*pair(roles[1],bits[1],roles[2],bits[2])-2*d*e*pair(roles[2],bits[2],roles[3],bits[3])+2*g*(a*mean(roles[0],bits[0])-b*mean(roles[1],bits[1])-d*mean(roles[2],bits[2])+e*mean(roles[3],bits[3])))
count=0
for roles in product(range(3),repeat=4):
 if roles[1]==roles[2]:continue
 for bits in product(range(2),repeat=4):
  for s in [(F(1),F(2),F(1),F(3),F(4)),(F(0),F(1,3),F(7,5),F(2),F(1)),(F(2),F(2),F(0),F(2),F(2))]:
   expectation=F(0)
   for w,z in law:
    ell=[bits[k]+(1-2*bits[k])*z[roles[k]] for k in range(4)]
    v=h(s[0]*ell[0],s[1]*ell[1],s[2],s[3]*ell[2],s[4]*ell[3]);assert v>=0
    expectation+=w*v
   assert evaluate(roles,bits,s)==expectation>=0
   count+=1
# Endpoint elimination formula checked against exact univariate KKT conditions
# on all literal pairs, including same-variable opposite literals.
endpoint_count=0
for i,e,j,f in product(range(3),range(2),range(3),range(2)):
 D=pair(i,e,i,e);M=mean(i,e);P=pair(i,e,j,f)
 for t in [F(0),F(1),F(7,3),F(10)]:
  if D==0:
   assert M==P==0;continue
  alpha=max(F(0),(t*P-M)/D)
  v=D*alpha*alpha+2*(M-t*P)*alpha
  assert v==-max(F(0),t*P-M)**2/D
  assert alpha>=0 and (2*D*alpha+2*(M-t*P)>=0)
  assert alpha*(2*D*alpha+2*(M-t*P))==0
  endpoint_count+=1
# Export graph+slack validity can hold despite negative coefficient error.
for z in [F(0),F(1,8),F(2,3),F(1)]:
 for slack in [F(0),F(1),F(10**12)]:
  value=(z*z+slack)/4-z/3+F(1,6)
  assert value==(z-F(2,3))**2/4+F(1,18)+slack/4>=0
print(json.dumps({'status':'PASS','full_reflected_repeated_role_checks':count,'endpoint_KKT_checks':endpoint_count,'export_graph_plus_slack':'PASS','limits':'finite exact guards; general reflected theorem/PLQ complexity established by proof review, not this code'},indent=2))
