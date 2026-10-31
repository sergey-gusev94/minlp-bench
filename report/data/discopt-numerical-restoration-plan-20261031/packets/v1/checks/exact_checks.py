"""Fresh bounded stdlib specifications. No product/solver imports or execution."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math
import time

ROOT = Path(__file__).resolve().parents[1]
records = []
started = time.perf_counter()

def check(name, condition, detail=None):
    if not condition:
        raise AssertionError(name)
    records.append(dict(name=name, passed=True, detail=detail))

def q(x):
    return Q.from_float(x) if isinstance(x, float) else Q(x)

A, D, F, C, U = map(q, (1e-6, 1e-4, 1e-12, 1e-9, 2.0**-52))

def exact_policy(a, x, rhs, lo, hi, integers=(), direction=1):
    """Rational lift of documented formula for fixtures, not binary64 helper emulation.

    These fixtures have margins far from rounding boundaries; production allowances
    are finite binary64 helper outputs. Explicit boundary checks below use a supplied
    dyadic allowance and exact comparisons, not this rational lift.
    """
    aa, xx = list(map(q,a)), list(map(q,x))
    scale = max([abs(v*w) for v,w in zip(aa,xx)] or [Q(0)])
    plain = max(map(abs,aa),default=Q(0))
    contrib=Q(0)
    for j,(v,w) in enumerate(zip(aa,xx)):
        if not v: continue
        step = -direction * (1 if v>0 else -1)
        bound = hi[j] if step>0 else lo[j]
        room = max(Q(0),q(bound)-w if step>0 else w-q(bound))
        room += min(16*U*(abs(q(bound))+abs(w)),16*U*D)
        if j in integers:
            nearest = q(min(max(round(w),math.ceil(lo[j])),math.floor(hi[j])))
            gap=nearest-w
            noise=min(16*U*(abs(nearest)+abs(w)),16*U*D)
            room=abs(gap)+noise if step*gap>0 or gap==0 else Q(0)
        contrib += abs(v)*min(Q(1),room/D)
    grad=min(plain,contrib)
    tau=min(A*max(Q(1),abs(q(rhs)),scale),max(F,C*scale)+D*grad)
    return tau

# Exact dyadic representation and residuals.
xm=q(float(1/3)); xp=q(math.nextafter(float(xm),math.inf))
check('neighbor_lower',xm==Q(6004799503160661,2**54))
check('neighbor_upper',xp==Q(6004799503160662,2**54))
check('neighbor_residual_lower',3*xm-1==-Q(1,2**54))
check('neighbor_residual_upper',3*xp-1==Q(1,2**53))
check('real_witness',3*Q(1,3)==1)
for e in range(126):
    check(f'no_dyadic_denominator_power_{e}',pow(2,e,3)!=0)
value=3*xm
check('exact_value_not_binary64',q(float(value))!=value)
check('correct_rounding_tie_to_even',float(value)==1.0)
check('tie_neighbors',value==(q(math.nextafter(1.,-math.inf))+1)/2)
# Adjacent rational rounding ties, both signs and significand carry.
for f in [1.0,1.5,2.0,2.0**-125,2.0**125]:
    n=math.nextafter(f,math.inf); midpoint=(q(f)+q(n))/2
    r=float(midpoint)
    check(f'rounding_midpoint_{f.hex()}',r in (f,n) and q(float(-midpoint))==-q(r))
check('cancellation_retains_one',(Q(2**53)+1)-2**53==1)
check('ordered_collector_erases_one',(float(2**53)+1)-float(2**53)==0)
check('nonzero_tiny_term',(1+Q(1,2**54))-1==Q(1,2**54))
check('tiny_term_not_authority_to_drop',0!=Q(1,2**54))

for name,x in [('lower',xm),('upper',xp)]:
    tau=exact_policy([3],[x],1,[0],[1],direction=-1 if 3*x-1<0 else 1)
    check('numerical_third_'+name,abs(3*x-1)<tau/2)
    check('strict_third_rejected_'+name,3*x!=1)
# Nearly flat but truly violated affine row: eps*x=eps at x=0.
eps=Q(1,2**30)
tau=exact_policy([eps],[0],eps,[0],[2],direction=-1)
check('nearly_flat_row_rejected',eps>2*tau,dict(violation=str(eps),allowance_lift=str(tau)))
# False upper bound even in admitted matrix range.
rhs=Q(1,2**50); optimum=Q(2**20); dual=Q(2**70)
tau=exact_policy([eps],[0],rhs,[0],[1],direction=-1)
check('ill_conditioned_point_accepted',rhs<tau/2)
check('ill_conditioned_actual_optimum',Q(2**40)*(rhs/eps)==optimum)
check('ill_conditioned_coefficient_admitted',eps>q(1e-12))
check('independent_dual_stationarity',eps*dual==2**40)
check('independent_dual_bound',rhs*dual==optimum and optimum>0)
# Exact residual comparison around the same delivered finite binary64 allowance.
t=q(1e-6)
check('allowance_boundary_accept_equal',t<=t)
check('allowance_boundary_accept_below',t-Q(1,2**80)<=t)
check('allowance_boundary_reject_above',not t+Q(1,2**80)<=t)
for bad in [math.inf,-math.inf,math.nan,-1.0]:
    check('invalid_allowance_'+repr(bad),not(math.isfinite(bad) and bad>=0))
# Post-snap point rather than fractional proxy; raw point passes exact big-M row.
z=q(1e-6); rawx=Q(10); M=Q(10**7)
check('raw_big_m_satisfies',rawx-M*z<=q(1e-6))
check('raw_integrality_distance',abs(z-round(z))<q(1e-5))
snapped_z=Q(round(z)); tau=exact_policy([1,-M],[rawx,snapped_z],0,[0,0],[10,1],integers=(1,))
check('post_snap_big_m_rejected',rawx-M*snapped_z>2*tau)
check('binary_membership_after_snap',round(q(2.0+1e-6)) not in (0,1))
check('snapped_original_bound_rejected',not Q(0)<=Q(1)<=q(0.9))
# Child-domain specifications, including finite masking parents.
fixtures=[('zero_log_negative',-1,'log'),('zero_div_zero',0,'denominator'),('cancel_sqrt_negative',-1,'sqrt')]
for name,arg,kind in fixtures:
    valid=arg>0 if kind=='log' else arg!=0 if kind=='denominator' else arg>=0
    check('undefined_masked_'+name,not valid)
check('exact_positive_domain_before_rounding',Q(1,2**54)>0)
# Standard form equivalence on a mixed row fixture and both logical layouts.
point=[Q(1),Q(2)]; types=['binary','integer']; objective=[Q(2),Q(-3)]; offset=Q(7)
rows=[dict(sense='<=',a=[Q(2),Q(1)],c=Q(3),b=Q(8)),
      dict(sense='==',a=[Q(1),Q(1)],c=Q(4),b=Q(7)),
      dict(sense='>=',a=[Q(-1),Q(2)],c=Q(-2),b=Q(0))]
order=[i for i,r in enumerate(rows) if r['sense']=='==']+[i for i,r in enumerate(rows) if r['sense']!='==']
check('row_permutation',order==[1,0,2] and sorted(order)==list(range(3)))
for eq_logicals in [False,True]:
    slacks=[]
    for i in order:
        r=rows[i]; ax=sum(a*x for a,x in zip(r['a'],point)); b=r['b']-r['c']
        if r['sense']=='==':
            check('equality_mapping_'+str(eq_logicals),ax==b)
            if eq_logicals: slacks.append(Q(0))
        else:
            coef=Q(1 if r['sense']=='<=' else -1); s=(b-ax)/coef
            check('slack_mapping_'+str(eq_logicals)+'_'+str(i),s>=0 and ax+coef*s==b)
            slacks.append(s)
    check('logical_count_'+str(eq_logicals),len(slacks)==(3 if eq_logicals else 2))
    check('integer_map_structural_only_'+str(eq_logicals),[j for j,t in enumerate(types) if t!='continuous']==[0,1])
for sign in [1,-1]:
    original=offset+sum(a*x for a,x in zip(objective,point))
    internal=sign*offset+sum(sign*a*x for a,x in zip(objective,point))
    check('objective_offset_sense_'+str(sign),internal==sign*original and sign*internal==original)
    lower=Q(-5)
    check('dual_bound_sense_'+str(sign),(lower<=internal if sign==1 else -lower>=original))
# Fixed representation boundary: model checks, not execution of historical Rust.
LIMIT=2**126-1
check('native_unreduced_intermediate_limit',2**125*4>LIMIT)
check('point_conversion_exponent_limit',126>125)
check('normal_nonzero_rational_range',Q(1,LIMIT)>Q(1,2**126))
# Explicit lifecycle model: staged output/copies never escape a failed commit.
def commit(source,captured,now,deadlines,latched,staged):
    if source!=captured or latched or now>=min(deadlines):
        return dict(x=None,objective=None,bound=None,cache=None,copies=[])
    return staged
staged=dict(x=[0],objective=0,bound=-1,cache='staged',copies=['staged-copy'])
empty=dict(x=None,objective=None,bound=None,cache=None,copies=[])
for label,source,now,ds,latched in [
 ('mutation','changed',1,[10],False),('foreign-copy','other',1,[10],False),
 ('earliest-expiry','same',5,[4,10],False),('final-expiry','same',10,[10],False),
 ('sticky-failure','same',1,[10],True)]:
    check('lifecycle_'+label,commit(source,'same',now,ds,latched,staged)==empty)
check('lifecycle_valid_commit',commit('same','same',1,[10,5],False,staged)==staged)
check('genuine_infinities_distinct',math.isinf(math.inf) and math.isfinite(9.999e19) and math.isfinite(1e21))
# Bind all acquired local inputs, without importing/executing any.
bindings=json.loads((ROOT/'input-bindings.json').read_text())
for entry in bindings['files']:
    b=(ROOT/entry['path']).read_bytes()
    check('input_'+entry['path'],len(b)==entry['bytes'] and hashlib.sha256(b).hexdigest()==entry['sha256'])
for f in ['python/discopt/solvers/lp_milp_highs.py','crates/discopt-core/src/nl_parser.rs']:
    check('unchanged_'+f,(ROOT/'inputs/candidate'/f).read_bytes()==(ROOT/'inputs/baseline'/f).read_bytes())
result=dict(schema=1,status='PASS',checks=len(records),records=records,
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    method='Fresh bounded stdlib arithmetic/data/hash specification only; rational policy lift, not production helper emulation; lifecycle fixtures, not native validation',
    solver_imports=0,native_executions=0,archived_checker_executions=0,
    elapsed_seconds=time.perf_counter()-started)
(ROOT/'checks/results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','checks','elapsed_seconds']}))
