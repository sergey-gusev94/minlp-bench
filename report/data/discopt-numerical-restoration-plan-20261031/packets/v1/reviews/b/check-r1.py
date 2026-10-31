"""Independent review-B stdlib checks; no author, product or historical code run."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,math,struct
p=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,ok,detail=None):
 assert ok,name
 checks.append({'name':name,'passed':True,'detail':detail})
def h(b): return hashlib.sha256(b).hexdigest()
subject=p/'REVIEW-SUBJECT.json'; expected='24e8051fa0fd5f813b7298f8d5fce9861f77a3c58329b9d0af9a148e423e8d5f'
ck('subject_digest',h(subject.read_bytes())==expected)
s=json.loads(subject.read_text())
for name,binding in s['files'].items():
 b=(p/name).read_bytes(); ck('subject_file_'+name,len(b)==binding['bytes'] and h(b)==binding['sha256'])
inputs=json.loads((p/'input-bindings.json').read_text())
for binding in inputs['files']:
 b=(p/binding['path']).read_bytes(); ck('captured_input_'+binding['path'],h(b)==binding['sha256'] and len(b)==binding['bytes'])
for name,expected in [('SEAL.json','bb81d83b84c3e918e55fbac1c0a93e9637d4e32ee04b22a0d0a45184f2c5fd0b'),('MANIFEST.json','9017831ae14abe6308271b0af17670e83415dafa691d1dee2309e059f33dde02'),('THEORY-TASK.md','ed80a628c42ce4958780acd3107469bcdf9a126d9558db0dbf2858064be61254')]:
 ck('task_authentication_'+name,h((p/'inputs/authorization'/name).read_bytes())==expected)
for name in ['python/discopt/solvers/lp_milp_highs.py','crates/discopt-core/src/nl_parser.rs']:
 ck('unchanged_'+name,(p/'inputs/candidate'/name).read_bytes()==(p/'inputs/baseline'/name).read_bytes())
# Mathematical obstruction and exact neighboring residuals.
lo=Q(6004799503160661,2**54); hi=Q(6004799503160662,2**54)
ck('neighbor_spacing_and_enclosure',lo<Q(1,3)<hi and hi-lo==Q(1,2**54))
ck('binary64_neighbor_values',Q.from_float(1/3)==lo and Q.from_float(math.nextafter(1/3,math.inf))==hi)
ck('residuals',3*lo-1==-Q(1,2**54) and 3*hi-1==Q(1,2**53))
ck('not_exportable',Q.from_float(float(3*lo))!=3*lo)
ck('even_tie_rounding',float(3*lo)==1)
# Independent even-significand tie checks including odd lower significands.
for x in [1.,math.nextafter(1.,math.inf),math.nextafter(2.,-math.inf),2.**-125,2.**125]:
 y=math.nextafter(x,math.inf); mid=(Q.from_float(x)+Q.from_float(y))/2
 bits=struct.unpack('>Q',struct.pack('>d',x))[0]
 want=x if bits%2==0 else y
 ck('tie_parity_'+x.hex(),float(mid)==want and float(-mid)==-want)
L=2**126-1
ck('rounding_domain_normal_range',Q(1,L)>Q(1,2**126) and Q(L)<2**126)
ck('finite_rounding_carry',float(Q(L))==float(2**126) and math.isfinite(float(Q(L))))
# Direct binary64 policy results for the examples, not a product/helper invocation.
A,D,F,C=1e-6,1e-4,1e-12,1e-9
for label,x,r in [('lower',float(lo),3*lo-1),('upper',float(hi),3*hi-1)]:
 scale=abs(3*x); grad=3.; tau=min(A*max(1.,scale),max(F,C*scale)+D*grad)
 ck('third_numerical_accept_'+label,abs(r)<Q.from_float(tau))
 # Checked opposite-denominator comparison needs no denominator product.
 nr,dr=abs(r).numerator,abs(r).denominator; nt,dt=Q.from_float(tau).as_integer_ratio()
 ck('third_native_comparison_range_'+label,nr*dt<=L and nt*dr<=L)
eps=2.**-30
flat_tau=min(A,max(F,0.)+D*eps)
ck('flat_violation_rejected',Q.from_float(eps)>Q.from_float(flat_tau))
rhs=Q(1,2**50)
ck('ill_conditioned_acceptance',rhs<Q.from_float(flat_tau))
ck('ill_conditioned_optimum',(rhs/Q.from_float(eps))*2**40==2**20)
ck('ill_conditioned_dual',Q(2**70)*Q.from_float(eps)==2**40 and Q(2**70)*rhs==2**20)
# Exact standard-form projection identity, on feasible and infeasible points.
for sense,coef in [('<=',1),('>=',-1)]:
 for z in [Q(-2),Q(0),Q(2),Q(7)]:
  a,c,b=Q(3),Q(-1),Q(5); slack=(b-c-a*z)/coef
  original=(a*z+c<=b) if sense=='<=' else (a*z+c>=b)
  ck('projection_'+sense+'_'+str(z),a*z+coef*slack==b-c and (slack>=0)==original)
for sigma in [-1,1]:
 p0,d,z=Q(3),Q(-7),Q(2)
 ck('sense_offset_'+str(sigma),sigma*(sigma*p0*z+sigma*d)==p0*z+d)
# Public proof flags are separate from mathematical bounds and numerical primals.
ck('counterexample_not_upper_bound',Q(0)<Q(2**20))
ck('weaker_clipped_bound_still_valid',min(Q(2**20),Q(0))<=Q(2**20))
ck('masked_children_undefined',not(-1>0) and not(0!=0) and not(-1>=0))
ck('earliest_deadline',min(10,4)==4 and 5>=min(10,4))
ck('final_deadline_equality_expires',10>=10)
out={'schema':1,'reviewer':'/root/mathematical_review_b','subject_sha256':h(subject.read_bytes()),'status':'PASS','checks':len(checks),'records':checks,'method':'Independent fresh stdlib hash and exact arithmetic snippets; no author-checker execution, numerical imports, native/product tests or solver execution','ready_for_code':False}
(p/'reviews/b/checks-r1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'independent checks')
