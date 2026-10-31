"""Mathematical16-support compact fixed-path proof checker, no solver integration.
Compares sign to generic simplex pricing, never equates the two normalizations.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,runpy
helper=runpy.run_path(str(Path(__file__).resolve().parents[1]/'antecedents/checks-fixed.py'))
solve,oracle=helper['solve'],helper['oracle']

def compact16(B):
 I=[0,1,3,4];H=[[F(B[i][j]) for j in I] for i in I];b=[F(B[i][2]) for i in I]
 candidates=[(F(1),[F(0)]*4)];singular=0
 for mask in range(1,16):
  S=[i for i in range(4) if mask>>i&1]
  v=solve([[H[i][j] for j in S] for i in S],[-b[i] for i in S])
  if v is None:singular+=1;continue
  if min(v)<0:continue
  r=[F(0)]*4
  for i,x in zip(S,v):r[i]=x
  value=1+sum(r[i]*H[i][j]*r[j] for i in range(4) for j in range(4))+2*sum(b[i]*r[i] for i in range(4))
  for i in S:assert sum(H[i][j]*r[j] for j in S)==-b[i]
  candidates.append((value,r))
 return min(candidates),singular

def makeB(m,Q,flags):
 t=[1-2*e for e in flags]
 mm=[e+s*x for e,s,x in zip(flags,t,m)]
 P=[[flags[i]*flags[j]+flags[i]*t[j]*m[j]+flags[j]*t[i]*m[i]+t[i]*t[j]*Q[i][j] for j in range(4)] for i in range(4)]
 return [[P[0][0],-P[0][1],mm[0],0,0],[-P[0][1],P[1][1],-mm[1],P[1][2],0],[mm[0],-mm[1],1,-mm[2],mm[3]],[0,P[1][2],-mm[2],P[2][2],-P[2][3]],[0,0,mm[3],-P[2][3],P[3][3]]]

m=[F(21,200),F(69,250),F(69,250),F(21,200)]
Q=[[F(3,50),F(19,200),F(0),F(1,100)],[F(19,200),F(181,1000),F(0),F(0)],[F(0),F(0),F(181,1000),F(19,200)],[F(1,100),F(0),F(19,200),F(3,50)]]
m=[F(999,1000)*x+F(1,2000) for x in m];Q=[[F(999,1000)*x+F(1,4000) for x in row] for row in Q]
fixtures=[(m,Q)]
# True compact laws include zero squares, perfectly dependent and flat cases.
for atoms in [[(F(1),(F(0),)*4)],[(F(1),(F(1),)*4)],[(F(1,3),(F(0),F(1),F(0),F(1))),(F(2,3),(F(1),F(0),F(1),F(0)))],[(F(1,2),(F(1,3),F(2,3),F(1,4),F(0))),(F(1,2),(F(2,3),F(1,3),F(3,4),F(0)))]]:
 am=[sum(w*z[i] for w,z in atoms) for i in range(4)]
 aQ=[[sum(w*z[i]*z[j] for w,z in atoms) for j in range(4)] for i in range(4)];fixtures.append((am,aQ))
cases=0;singular_total=0;strong=None
for k,(m,Q) in enumerate(fixtures):
 for flags in product(range(2),repeat=4):
  B=makeB(m,Q,flags);(v,r),singular=compact16(B);(simplex,s),_=oracle(B)
  assert (v<0)==(simplex<0)
  for gridr in product([F(0),F(1,2),F(3)],repeat=4):
   full=[gridr[0],gridr[1],F(1),gridr[2],gridr[3]]
   gridv=sum(full[i]*B[i][j]*full[j] for i in range(5) for j in range(5));assert v<=gridv
  if simplex<0:
   assert s[2]>0
   assert v<=simplex/s[2]**2
  if k>0:assert v>=0
  if k==0 and flags==(0,0,0,0):strong={'minimum':str(v),'scales':[str(x) for x in [r[0],r[1],F(1),r[2],r[3]]]}
  cases+=1;singular_total+=singular
print(json.dumps({'status':'PASS','compact_fixed_reflection_cases':cases,'singular_supports_skipped':singular_total,'g1_minimum_on_strong_fixture':strong,'scope':'16-support compact-only sign pricing vs31 generic; grid lower checks; singular/zero-square/flat true laws; all16 reflections','limits':'exact mathematical fixtures; no solver implementation or performance'},indent=2))
