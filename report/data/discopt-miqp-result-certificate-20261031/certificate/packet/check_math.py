"""Fresh exact-data theorem fixtures, not a solver or native implementation.
No original-model search, numerical optimization, solver import or archived code.
"""
from pathlib import Path
from fractions import Fraction as F
import json, math, hashlib
ROOT=Path(__file__).resolve().parent
checks=[]
def check(name, ok, **data):
    if not ok: raise AssertionError(name)
    checks.append(dict(name=name, passed=True, **data))
def rat(x):
    if type(x) not in (int,F): raise ValueError('fixture_scalar')
    return F(x)
def floor(x):return x.numerator//x.denominator
def ceil(x):return -((-x.numerator)//x.denominator)
class Declined(Exception):pass
def coord(q,r,lo=None,hi=None,integer=False,binary=False):
    q,r=rat(q),rat(r);lo=None if lo is None else rat(lo);hi=None if hi is None else rat(hi)
    if binary:
        integer=True;lo=F(0) if lo is None else max(F(0),lo);hi=F(1) if hi is None else min(F(1),hi)
    if lo is not None and hi is not None and lo>hi:raise Declined('empty_domain')
    if integer:
        lo=None if lo is None else F(ceil(lo));hi=None if hi is None else F(floor(hi))
        if lo is not None and hi is not None and lo>hi:raise Declined('empty_lattice')
    phi=lambda t:q*t*t+r*t
    if lo is not None and hi is not None and lo==hi:return phi(lo)
    if q>0:
        if integer:
            if lo is not None and q*(2*lo+1)+r>=0:return phi(lo)
            if hi is not None and q*(2*hi-1)+r<=0:return phi(hi)
        else:
            if lo is not None and 2*q*lo+r>=0:return phi(lo)
            if hi is not None and 2*q*hi+r<=0:return phi(hi)
        alpha=-r/(2*q)
        if integer:
            def clip(k):
                k=F(k)
                if lo is not None:k=max(k,lo)
                if hi is not None:k=min(k,hi)
                return k
            return min(phi(clip(floor(alpha))),phi(clip(ceil(alpha))))
        return phi(alpha)
    if q<0:
        if lo is None or hi is None:raise Declined('no_finite_price_bound')
        return min(phi(lo),phi(hi))
    if r==0:return F(0)
    end=lo if r>0 else hi
    if end is None:raise Declined('no_finite_price_bound')
    return phi(end)
def bound(q,c,d,A,b,E,e,boxes,ints,lam,mu):
    n=len(q)
    if not(len(c)==len(boxes)==len(ints)==n and len(A)==len(b)==len(lam) and len(E)==len(e)==len(mu)):raise Declined('shape')
    if any(len(row)!=n for row in A+E):raise Declined('shape')
    if any(rat(v)<0 for v in lam):raise Declined('price_sign')
    r=list(map(rat,c));constant=rat(d)
    for matrix,rhs,prices in [(A,b,lam),(E,e,mu)]:
        for row,beta,p in zip(matrix,rhs,prices):
            p=rat(p);constant-=p*rat(beta)
            for j,a in enumerate(row):r[j]+=p*rat(a)
    terms=[coord(q[j],r[j],*boxes[j],integer=ints[j]) for j in range(n)]
    return constant+sum(terms,F(0)),r,terms
def expect_decline(name,fn):
    try:fn()
    except (Declined,ValueError):check(name,True)
    else:check(name,False)
def directed(v,upper):
    v=rat(v);f=float(v)
    if not math.isfinite(f):raise Declined('export')
    fv=F.from_float(f)
    if (upper and fv<v) or (not upper and fv>v):f=math.nextafter(f,math.inf if upper else -math.inf)
    if not math.isfinite(f):raise Declined('export')
    return f
# The three coefficient signs, absent sides, fixed/fractional/integer boundaries.
fixtures=[
 ('convex_interior',2,-12,0,5,False,-18),
 ('convex_lower',1,2,0,5,False,0),
 ('convex_upper',1,-12,0,5,False,-35),
 ('convex_free',2,-12,None,None,False,-18),
 ('integer_half',1,-1,0,2,True,0),
 ('integer_negative_vertex',1,3,-5,5,True,-2),
 ('integer_fractional_box',1,-4,F(1,4),F(15,4),True,-4),
 ('integer_linear_lower',0,2,F(1,4),F(15,4),True,2),
 ('integer_linear_upper',0,-2,F(1,4),F(15,4),True,-6),
 ('continuous_linear_lower',0,2,F(1,4),F(15,4),False,F(1,2)),
 ('continuous_linear_upper',0,-2,F(1,4),F(15,4),False,F(-15,2)),
 ('zero_free',0,0,None,None,False,0),
 ('integer_zero_free',0,0,None,None,True,0),
 ('concave_finite',-1,0,-2,3,False,-9),
 ('concave_fractional_integer',-1,0,F(-3,2),F(5,2),True,-4),
 ('concave_fractional_cont',-1,0,F(-3,2),F(5,2),False,F(-25,4)),
 ('concave_singleton',-2,3,2,2,False,-2),
]
for name,q,r,lo,hi,integer,expected in fixtures:check(name,coord(q,r,lo,hi,integer)==expected)
check('binary_intersection',coord(1,-1,F(1,4),F(7,4),binary=True)==0)
expect_decline('empty_real_domain',lambda:coord(1,0,2,1))
expect_decline('empty_integer_lattice',lambda:coord(1,0,F(1,4),F(3,4),integer=True))
expect_decline('empty_binary_domain',lambda:coord(1,0,2,3,binary=True))
expect_decline('linear_bad_open_lower',lambda:coord(0,1,None,2))
expect_decline('linear_bad_open_upper',lambda:coord(0,-1,0,None))
expect_decline('concave_open_side',lambda:coord(-1,0,0,None))
expect_decline('nan_fixture_refused',lambda:coord(float('nan'),0,0,1))
expect_decline('bool_fixture_refused',lambda:coord(True,0,0,1))
# Strict finite sides: theorem-only extension, no native source grammar.
def strict_coord(q,r,lo,hi,integer=False,lower_open=False,upper_open=False):
    lo,hi=rat(lo),rat(hi)
    if lo>hi or (lo==hi and (lower_open or upper_open)):
        raise Declined('empty_strict_domain')
    if integer:
        lo=F(floor(lo)+1) if lower_open else F(ceil(lo))
        hi=F(ceil(hi)-1) if upper_open else F(floor(hi))
    return coord(q,r,lo,hi,integer=integer)
check('strict_continuous_infimum_unattained',strict_coord(1,0,0,1,lower_open=True)==0)
check('strict_integer_hull_lower',strict_coord(0,1,0,3,integer=True,lower_open=True)==1)
check('strict_integer_hull_upper',strict_coord(0,-1,0,3,integer=True,upper_open=True)==-2)
check('strict_fractional_integer_hull',strict_coord(1,-4,F(1,4),F(15,4),integer=True,lower_open=True,upper_open=True)==-4)
expect_decline('strict_empty_singleton',lambda:strict_coord(1,0,1,1,lower_open=True))
expect_decline('strict_empty_integer_lattice',lambda:strict_coord(1,0,0,1,integer=True,lower_open=True,upper_open=True))
# Structural checks on already authenticated fixtures; no native decoder run.
source=[]
for name in ['st_miqp3','st_miqp2','st_miqp1','ex2_1_1']:
    data=json.loads((ROOT/'inputs/fixtures'/f'{name}.json').read_text());raw=ROOT/'inputs/fixtures'/f'{name}.nl'
    check(name+'_source_hash',hashlib.sha256(raw.read_bytes()).hexdigest()==data['source_binding']['sha256'])
    n=data['n'];q=[F(0)]*n;c=[F(0)]*n;d=F(0)
    for term in data['objective']['polynomial']:
        js=term['columns'];v=F(term['q'])
        if not js:d+=v
        elif len(js)==1:c[js[0]]+=v
        elif len(js)==2 and js[0]==js[1]:q[js[0]]+=v
        else:raise AssertionError('not_diagonal')
    check(name+'_rows_affine',all(len(t['columns'])<=1 for row in data['rows'] for t in row['polynomial']))
    boxes=[(None if v['lower'] is None else F(v['lower']),None if v['upper'] is None else F(v['upper'])) for v in data['variables']]
    ints=[v['type'] in ('integer','binary') for v in data['variables']]
    A=[];b=[];E=[];e=[]
    for row in data['rows']:
        a=[F(0)]*n;constant=F(0)
        for t in row['polynomial']:
            if t['columns']:a[t['columns'][0]]+=F(t['q'])
            else:constant+=F(t['q'])
        lo=row['bounds']['lower'];hi=row['bounds']['upper']
        if lo is not None and lo==hi:E.append(a);e.append(F(lo)-constant)
        else:
            if lo is not None:A.append([-v for v in a]);b.append(constant-F(lo))
            if hi is not None:A.append(a);b.append(F(hi)-constant)
    src=dict(name=name,q=q,c=c,d=d,A=A,b=b,E=E,e=e,boxes=boxes,ints=ints)
    source.append(src)
S={s['name']:s for s in source}
def B(s,lam,mu=(),integer=None):return bound(s['q'],s['c'],s['d'],s['A'],s['b'],s['E'],s['e'],s['boxes'],s['ints'] if integer is None else integer,list(map(F,lam)),list(map(F,mu)))[0]
s=S['st_miqp3'];check('st_miqp3_exact_bound',B(s,[3])==-6);check('st_miqp3_same_continuous_floor',B(s,[3],integer=[False]*2)==-6)
z=[F(1),F(4)];check('st_miqp3_witness_domains',all(lo<=x<=hi and x.denominator==1 for x,(lo,hi) in zip(z,s['boxes'])));check('st_miqp3_witness_row',sum(a*x for a,x in zip(s['A'][0],z))<=s['b'][0]);check('st_miqp3_witness_value',s['d']+sum(q*x*x+c*x for q,c,x in zip(s['q'],s['c'],z))==-6)
check('st_miqp3_zero_original_box',B(s,[0])==-3*10**15);check('st_miqp3_Q_scaling',[2*q for q in s['q']]==[12,0])
projected=dict(s,boxes=[(F(0),F(3)),(F(0),F(12))]);check('st_miqp3_zero_projected_box',B(projected,[0])==-36)
check('dual_floor_not_primal_value',B(projected,[0])!=F(-6))
s=S['st_miqp2'];check('st_miqp2_zero_integer',B(s,[0]*3)==-12);check('st_miqp2_zero_continuous',B(s,[0]*3,integer=[False]*4)==F(-209,16))
means=[F(1),F(4),F(1,10),F(1,5)];check('st_miqp2_mixture_rows',all(sum(a*x for a,x in zip(row,means))==beta for row,beta in zip(s['A'],s['b'])))
mean_value=F(1)-8+4*F(1,10)+5*F(1,5);check('st_miqp2_coordinate_ceiling',mean_value==F(-28,5))
block0=min(F(0),F(4)+coord(4,-9,0,10,integer=True));block1=min(F(0),F(5)+coord(2,-16,0,20,integer=True));check('st_miqp2_grouped_block_values',(block0,block1)==(-1,-27));check('st_miqp2_grouped_global_floor',30+block0+block1==2)
z=[F(1),F(4),F(1),F(1)];check('st_miqp2_grouped_witness_rows',all(sum(a*x for a,x in zip(row,z))<=beta for row,beta in zip(s['A'],s['b'])));check('st_miqp2_grouped_witness_value',sum(q*x*x+c*x for q,c,x in zip(s['q'],s['c'],z))==2)
check('st_miqp1_zero_price_weak',B(S['st_miqp1'],[0])==0);check('ex2_zero_price_image_equal',B(S['ex2_1_1'],[0])==F(-49,2))
# Price sign, equality freedom, source-domain and normalization counterexamples.
expect_decline('negative_price_refused',lambda:bound([0],[0],0,[[1]],[2],[],[],[(0,1)],[False],[-1],[]))
check('negative_price_would_be_unsound',min(F(2),F(1))>0)
expect_decline('wrong_price_width_refused',lambda:bound([1],[0],0,[[1]],[1],[],[],[(0,1)],[True],[],[]))
check('free_equality_multiplier',bound([1],[0],0,[],[],[[1]],[1],[(0,2)],[False],[],[-2])[0]==1)
check('integer_strength_fixture',coord(1,-1,0,2,integer=True)+F(1,4)==F(1,4) and coord(1,-1,0,2)+F(1,4)==0)
check('max_normalization_convex',coord(1,-2,0,2,integer=True)-5==-6)
check('max_normalization_concave',coord(-1,0,0,2,integer=True)==-4)
# Exact inequality corroboration on fixed rational grids, not original-model search.
comparisons=0
for q in [-2,0,1,3]:
 for r in [-5,-1,0,2,7]:
  for lo,hi in [(F(-5,4),F(13,4)),(F(0),F(2)),(F(3,4),F(9,4))]:
   mc=coord(q,r,lo,hi);mi=coord(q,r,lo,hi,integer=True);check(f'integer_subset_{q}_{r}_{lo}_{hi}',mi>=mc)
   for k in range(9):
    t=lo+(hi-lo)*F(k,8);check(f'continuous_inequality_{q}_{r}_{lo}_{hi}_{k}',q*t*t+r*t>=mc);comparisons+=1
   for t in [ceil(lo),floor(hi)]:check(f'integer_endpoint_inequality_{q}_{r}_{lo}_{hi}_{t}',q*t*t+r*t>=mi);comparisons+=1
# Outward values and native-bounded-arithmetic illustrative refusals.
for i,v in enumerate([F(1,3),F(-1,3),F(1)-F(1,2**54),F(0),F(1,2**125)]):
    down=directed(v,False);up=directed(v,True);check('outward_'+str(i),F.from_float(down)<=v<=F.from_float(up))
# Normalized witness and public min/max delivery are separate operations.
def delivered_pair(sigma,L,v):
    if sigma not in (-1,1) or L>v:raise Declined('witness_bound_or_sense')
    B=directed(L,False);U=directed(v,True)
    return sigma*U,sigma*B,B,U
# Original max -x^2+2x+5 over Integer[0,2]; normalized min x^2-2x-5.
max_floor=bound([1],[-2],-5,[],[],[],[],[(0,2)],[True],[],[])[0]
normalized_witness=F(1)**2-2*F(1)-5
check('max_witness_normalized_once',max_floor==normalized_witness==-6)
check('max_exact_public_pair',delivered_pair(-1,max_floor,normalized_witness)[:2]==(6,6))
# Independent reviewer counterexample: original max -x, normalized min x,
# redundant x<=1, lambda1. Incorrect second sign falsely closes at public1.
reviewer_floor=bound([0],[1],0,[[1]],[1],[],[],[(0,1)],[False],[1],[])[0]
check('reviewer_sign_counterexample_floor',reviewer_floor==-1)
check('reviewer_double_sign_would_close_false',delivered_pair(-1,reviewer_floor,F(-1))[:2]==(1,1))
check('reviewer_normalized_once_stays_open',delivered_pair(-1,reviewer_floor,F(1))[:2]==(-1,1))
check('min_exact_public_pair',delivered_pair(1,-6,F(-6))[:2]==(-6,-6))
expect_decline('inverted_exact_pair_refused',lambda:delivered_pair(1,1,F(0)))
nonrepresentable=F(1)-F(1,2**54)
obj,bd,Bd,Up=delivered_pair(1,nonrepresentable,nonrepresentable)
check('exact_optimum_can_have_nonzero_delivered_gap',F.from_float(Up)-F.from_float(Bd)==F(1,2**53))
check('zero_gap_does_not_reconstruct_endpoint',not(F.from_float(Up)-F.from_float(Bd)<=0))
check('positive_absolute_gap_can_close',F.from_float(Up)-F.from_float(Bd)<=F(1,2**53))
LIM=2**126-1
check('unreduced_intermediate_refusal_example',2**64<=LIM and 2**64*2**64>LIM)
check('boundary_before_huge_vertex',coord(F(1,2**125),F(2**20),0,1)==0 and abs(-F(2**20)/(2*F(1,2**125)))>LIM)
report={'status':'PASS','named_assertions':len(checks),'inequality_grid_comparisons':comparisons,'checks':checks,'source_fixture_count':4,'source_models_optimized':0,'solver_native_calls':0,'archived_programs_executed':0,'scope':'Exact closed-form and certificate fixtures only; no production/native qualification','ready_for_code':False}
(ROOT/'math-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
