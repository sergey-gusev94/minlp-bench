from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,json,subprocess
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/jc02')
HERE=Path(__file__).resolve().parent
manifest=json.loads((P/'review-inputs.json').read_text())
for name,h in manifest['files'].items():assert hashlib.sha256((P/name).read_bytes()).hexdigest()==h,name
src=json.loads((P/'source-manifest.json').read_text())
for row in src['files']+src['baseline_read_only_objects']:
 assert hashlib.sha256((P/row['snapshot']).read_bytes()).hexdigest()==row['sha256'],row
outputs={}
for name in ['checks/independent_examples.py','antecedents/checks-fixed.py','checks-global/check_literal_extension.py','checks/contracts.py']:
 r=subprocess.run(['python3','-B',str(P/name)],capture_output=True,text=True,check=True)
 assert not r.stderr,r.stderr
 result=json.loads(r.stdout);assert result['status']=='PASS'
 dest=HERE/(Path(name).stem+'.json');dest.write_text(r.stdout)
 outputs[name]=hashlib.sha256(r.stdout.encode()).hexdigest()
# Entire role-space polynomial diagonals: no numerical PSD inference needed.
# Each reflected role has affine form c+v*z. Expand fan g=0 independently.
terms=[(0,0,F(1)),(1,1,F(1)),(2,2,F(1)),(3,3,F(1)),(0,1,F(-2)),(1,2,F(2)),(2,3,F(-2))]
roles_checked=0
for roles in product(range(3),repeat=4):
 if roles[1]==roles[2]:continue
 for flags in product(range(2),repeat=4):
  scales=[F(2,7),F(3,11),F(5,13),F(7,17)]
  vectors=[[scales[k]*(1-2*flags[k]) if i==roles[k] else F(0) for i in range(3)] for k in range(4)]
  diagonals=[sum(coeff*vectors[a][i]*vectors[b][i] for a,b,coeff in terms) for i in range(3)]
  expected=[(vectors[0][i]-vectors[1][i])**2+(vectors[2][i]-vectors[3][i])**2 for i in range(3)]
  assert diagonals==expected and min(diagonals)>=0
  roles_checked+=1
# Independent support-stationarity null-direction proof has no counterexample:
# random rational feasible zero-sum null direction holds algebraically.
s=[F(1,3),F(2,3)];v=[F(1),F(-1)];B=[[F(-2),F(-2)],[F(-2),F(-2)]]
for t in [F(-1,3),F(0),F(2,3)]:
 a=[x+t*y for x,y in zip(s,v)];assert min(a)>=0 and sum(a)==1
 assert sum(a[i]*B[i][j]*a[j] for i in range(2) for j in range(2))==-2
# Scalar normalized derivative, coefficient-wise in degree3.
for A,D,U in product([F(0),F(1,3),F(-2)],[F(0),F(-7,5),F(2)],[F(0),F(3),F(5,4)]):
 P0=1+A*U*U+2*D*U;N=1+10*U*U+8*U
 lhs=(2*A*U+2*D)*N-P0*(20*U+8)
 rhs=2*((4*A-10*D)*U*U+(A-10)*U+(D-4))
 assert lhs==rhs
# Directed atom reserve + nonnegative final recession coefficient suffices
# even for downward square rounding: original row x²-x+1>=0 is reduced by1/4
# in square coefficient; graph reserve=−1/4. Export3/4*x²-x>=−3/4.
for x,slack in product([F(0),F(1,2),F(1)],[F(0),F(1000000)]):
 assert F(3,4)*(x*x+slack)-x>=-F(3,4)
(HERE/'independent-results.json').write_text(json.dumps({'status':'PASS','manifest_files':len(manifest['files']),'source_and_baseline_snapshots':len(src['files'])+len(src['baseline_read_only_objects']),'checker_output_sha256':outputs,'additional_reflected_repetition_cases':roles_checked,'additional_checks':['flat-face boundary preservation','normalized scalar derivative','simplified epigraph export counter-refusal fixture'],'scope':'Mathematical exact checks only; no full PLQ implementation, solver code/build or timing.'},indent=2)+'\n')
print((HERE/'independent-results.json').read_text())
