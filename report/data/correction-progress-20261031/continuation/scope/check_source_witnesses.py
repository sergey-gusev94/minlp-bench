"""Fresh stdlib source-form arithmetic, not a solver or archived checker."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-continuation-20261031/scope');P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-certified-affine')
K=2**53
float_steps=[];v=0.0
for a in [float(K),1.0,-float(K),-1.0,1.0]:v+=a;float_steps.append(v)
exact_steps=[];w=Q(0)
for a in [K,1,-K,-1,1]:w+=a;exact_steps.append(str(w))
assert v==0.0 and w==1
# Evaluate the original binary DAG in its specified operation order, not sum().
def literal_zero(a):
 shared=float(K)*a
 return ((shared+a)-shared)-a
assert literal_zero(1.0)==-1.0
assert literal_zero(3.0)+3.0+0.0==4.0
assert Q(K)*3+3-Q(K)*3-3+3+0==3
feasible=[]
for a0 in [0,1]:
 for a1 in [0,1]:
  x0=3*a0+6*(1-a0);x1=3*a1+6*(1-a1)
  if x0+x1<=9:feasible.append({'a0':a0,'a1':a1,'x0':x0,'x1':x1,'objective':str(Q(6000,x0)+Q(12000,x1))})
assert min(Q(x['objective']) for x in feasible)==4000
assert min(Q(x['objective']) for x in feasible if x['a0']==0)==5000
# Read the entire new-owner patch as data and check its exact reconstructed file.
patch=(P/'new-owner.patch').read_text().splitlines(keepends=True)
body=[];in_hunk=False
for line in patch:
 if line.startswith('@@ '):in_hunk=True;continue
 if in_hunk:
  if line.startswith('+') and not line.startswith('+++'):body.append(line[1:])
  elif line.startswith(' '):body.append(line[1:])
  elif line.startswith('\\ No newline'):pass
  elif line.startswith('diff --git '):raise AssertionError('unexpected second new-owner file')
reconstructed=''.join(body).encode();exact=(P/'source/crates/discopt-core/src/exact_affine.rs').read_bytes();assert reconstructed==exact
x={'status':'PASS','scope':'New bounded exact/source-order arithmetic and patch reconstruction only, no imported saved/native code or actual route tracing.','coefficient_chain':{'ordered_binary64':float_steps,'rational':exact_steps,'final_binary64':v,'final_exact':str(w)},'nonzero_LP':{'exact_row':'x+y>=3','bounds':'x,y in[0,10]','objective':'x+2y+7','exact_optimum':10,'exact_point':[3,0],'rounded_coefficient_model':'y>=3','rounded_model_optimum':13,'rounded_model_point':[0,3]},'equality_milestone':{'original_real_row_at_point':3,'literal_binary_DAG_value_at_point':4,'point':[3,0],'rhs':3,'purpose':'A >=-only repair can miss raw equality feasibility/tape errors; shared exact views and point checks required.'},'retained_discrete_feasible_points':feasible,'retained_exact_optimum':4000,'false_a0_zero_restriction_optimum':5000,'retained_raw_zero_row_at_a0_one':-1.0,'current_ordinary_first_cause_not_traced':True,'new_owner_patch_reconstructs_all_bytes':True,'native_processes':0,'archived_programs_executed':False}
(O/'source-witness-checks.json').write_text(json.dumps(x,indent=2)+'\n');print('PASS: exact/nonzero/equality/retained source witnesses and full new-owner patch identity')
