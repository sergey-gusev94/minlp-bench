"""New independent mathematical small-model checker; stdlib only, no project imports.
This is evidence for the design, not production code or a native implementation.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import isfinite, nextafter, inf
from pathlib import Path
import json

BITS = 126
LIMIT = (1 << BITS) - 1
class Refusal(Exception):
    pass

def fits(q):
    q=F(q)
    if abs(q.numerator)>LIMIT or q.denominator>LIMIT: raise Refusal('bits')
    return q

def op(a,b,kind):
    """Model a deliberately conservative checked-i128 implementation.
    No unchecked wide intermediate is allowed, even if reduction could fit.
    GCD optimization may improve admission later; it is not required for safety.
    """
    a,b=fits(a),fits(b)
    an,ad,bn,bd=a.numerator,a.denominator,b.numerator,b.denominator
    if kind in ('+','-'):
        vals=(an*bd,bn*ad,ad*bd)
        if any(abs(v)>LIMIT for v in vals):raise Refusal('intermediate')
        num=vals[0]+(vals[1] if kind=='+' else -vals[1]);den=vals[2]
    elif kind=='*':num,den=an*bn,ad*bd
    elif kind=='/':
        if bn==0:raise Refusal('zero denominator')
        num,den=an*bd,ad*bn
    else:raise AssertionError(kind)
    if abs(num)>LIMIT or abs(den)>LIMIT:raise Refusal('intermediate')
    return fits(F(num,den))

def export(q):
    q=fits(q)
    try:f=float(q)
    except OverflowError:raise Refusal('export overflow')
    if not isfinite(f) or F(f)!=q:raise Refusal('inexact export')
    return f

def leaf(x):
    if not isfinite(float(x)):raise Refusal('nonfinite leaf')
    return fits(F(float(x)))

def affine(node,memo=None,budget=None,active=None):
    """DAG semantics model with identity-keyed nodes; each edge is still charged.
    Node tuples carry explicit distinct identities through Python object identity.
    """
    if memo is None:memo={}
    if active is None:active=set()
    if budget is None:budget=[10000]
    budget[0]-=1
    if budget[0]<0:raise Refusal('visits')
    key=id(node)
    if key in active:raise Refusal('cycle')
    if key in memo:return memo[key]
    active.add(key)
    k=node[0]
    if k=='c':out=({},leaf(node[1]))
    elif k=='v':out=({node[1]:F(1)},F(0))
    elif k=='neg':
        a,c=affine(node[1],memo,budget,active);out=({x:-v for x,v in a.items()},-c)
    elif k in ('+','-','*','/'):
        a,c=affine(node[1],memo,budget,active);b,d=affine(node[2],memo,budget,active)
        if k in ('+','-'):
            z={x:op(a.get(x,0),b.get(x,0),k) for x in a.keys()|b.keys()};e=op(c,d,k)
        else:
            if k=='/' and b:raise Refusal('variable denominator')
            if k=='*' and a and b:raise Refusal('nonaffine')
            if k=='*' and b:a,b,c,d=b,a,d,c
            z={x:op(v,d,k) for x,v in a.items()};e=op(c,d,k)
        out=({x:v for x,v in z.items() if v!=0},e)
    else:raise Refusal('unsupported')
    active.remove(key);memo[key]=out;return out

def val(form,x):return form[1]+sum((v*x[k] for k,v in form[0].items()),F(0))

def enclose(q):
    """Exact oracle for a finite outward float boundary; refusal for huge values."""
    q=F(q)
    try:f=float(q)
    except OverflowError:raise Refusal('range')
    if not isfinite(f):raise Refusal('range')
    lo=f if F(f)<=q else nextafter(f,-inf)
    hi=f if F(f)>=q else nextafter(f,inf)
    assert F(lo)<=q<=F(hi)
    return lo,hi

def bounds(a,c,rhs,box,sense):
    """Exact per-variable rest, independent of total-minus-own rounding."""
    result={}
    for i,ai in a.items():
        restlo=resthi=F(c)
        for j,aj in a.items():
            if j==i:continue
            lo,hi=box[j];u,v=sorted((aj*lo,aj*hi));restlo+=u;resthi+=v
        lows=[];highs=[]
        if sense in ('<=','=='):
            q=(rhs-restlo)/ai
            (highs if ai>0 else lows).append(q)
        if sense in ('>=','=='):
            q=(rhs-resthi)/ai
            (lows if ai>0 else highs).append(q)
        result[i]=(max([box[i][0]]+lows),min([box[i][1]]+highs))
    return result

results=[]
def record(name,**v):results.append(dict(name=name,**v))
def refuse(name,fn):
    try:fn()
    except Refusal as e:record(name,refusal=str(e));return
    raise AssertionError(name+' should refuse')

M=2**53;x=('v','owner-A:column-0');y=('v','owner-A:column-1')
t=('*',('c',float(M)),x)
r=('-',('-',('+',t,x),t),x)
a=affine(r);assert a==({},F(0))
ordered_acc=0.
for contribution in (float(M),1.,-float(M),-1.):ordered_acc+=contribution
assert ordered_acc==-1.
record('shared cancellation',coefficients=repr(a),ordered_binary64_accumulation=ordered_acc,python_builtin_sum_result=sum([float(M),1.,-float(M),-1.]))
assert sum(map(F,[M,1,-M,-1]))==0
forms=[('+',r,x),('+',r,('*',('c',2.**-54),x)),('+',r,('c',2.**-54))]
for i,n in enumerate(forms):
 form=affine(n)
 assert form!=({},F(0))
 for z in (F(0),F(1,3),F(1)):assert val(form,{'owner-A:column-0':z})==[z,z/F(2**54),F(1,2**54)][i]
 record('nonzero control '+str(i),form=repr(form))
# All permutations of the canonical contribution list have the same exact result.
assert all(sum(map(F,p))==0 for p in permutations([M,1,-M,-1]))
record('ordered permutations',cases=24,exact_sum=0)
# Distinct owners/names never merge; repeated aliases of one authenticated column do.
assert affine(('-',x,('v','owner-B:column-0')))[0]=={'owner-A:column-0':1,'owner-B:column-0':-1}
assert affine(('-',x,('v','owner-A:column-0')))==({},0)
record('column identity',same_name_different_owner_retained=True,authenticated_alias_merged=True)
q=affine(('/',x,('c',3.)));assert q[0]['owner-A:column-0']==F(1,3)
refuse('one-third export',lambda:export(F(1,3)))
refuse('2^53+1 export',lambda:export(F(M+1)))
assert export(F(M))==float(M)
refuse('tiny dyadic outside fixed budget',lambda:leaf(2.**-200))
refuse('minsub leaf outside fixed budget',lambda:leaf(float.fromhex('0x0.0000000000001p-1022')))
refuse('maxfinite leaf outside fixed budget',lambda:leaf(float.fromhex('0x1.fffffffffffffp+1023')))
refuse('nonrepresentable exact product export',lambda:export(op(F(1+2**-27),F(1+2**-27),'*')))
refuse('bounded intermediate overflow',lambda:op(F(2**100),F(2**100),'*'))
refuse('nonfinite leaf',lambda:leaf(inf))
refuse('zero division retained',lambda:affine(('/',('c',0.),('c',0.))))
refuse('variable denominator',lambda:affine(('/',x,y)))
refuse('nonlinear product',lambda:affine(('*',x,y)))
refuse('undefined multiplied by zero',lambda:affine(('*',('c',0.),('/',('c',1.),('c',0.)))))
refuse('unknown op',lambda:affine(('exp',x)))
refuse('budget exhaustion',lambda:affine(r,budget=[1]))
assert leaf(-0.)==0 and export(F(0))==0.
record('signed zero',exact_real_zero=True,source_bits_must_remain_authenticated=True)
# Tiny-coefficient drop is an actual source-level unsafe inference, no native claim.
d=F(1,2**54);box={0:(F(0),F(1)),1:(-F(2**54),-F(2**54))}
assert F(1)+d*box[1][0]==0
assert bounds({0:F(1),1:d},0,0,box,'==')[0]==(F(1),F(1))
assert bounds({0:F(1)},0,0,box,'==')[0]==(F(0),F(0))
record('tiny drop counterexample',row='x+2^-54*y=0',feasible_x=1,dropped_forces_x=0)
# Current plain activity/rest loses a feasible point despite exactly represented coefficients.
lo=0.;hi=0.
for c,l,u in ((1.,0.,1.),(1.,float(M),float(M)),(-float(M),1.,1.)):
 u0,v0=sorted((c*l,c*u));lo+=u0;hi+=v0
restlo,resthi=lo-0.,hi-1.
xl,xu=-resthi,-restlo
assert xl>0 and xu==0
record('plain activity-rest counterexample',row='x+y-2^53*z=0',box='x=[0,1], y=[2^53,2^53], z=[1,1]',exact_feasible=[0,M,1],old_x_lower=xl,old_x_upper=xu)
# Separate inspected reduction consequences: do not qualify them by fixing coefficients.
assert F(1,2**21)**2<=F(1,2**42) and float(F(1,2**42))<1e-12
assert F(0)**2*F(1)**2==0
record('reduction source counterexamples',tiny_positive_rhs='x^2<=2^-42 admits x=2^-21, threshold fixes zero',product='x^2*y^2=0 admits (0,1); fixing both is invalid',native_execution=False)
# Exact bound projection remains enclosing across exhaustive small integer boxes and all senses.
cases=0
for aa,bb,cc,rhs in product((-2,-1,1,2),(-2,-1,1,2),(-1,0,1),(-2,0,2)):
 for sense in ('<=','>=','=='):
  out=bounds({0:F(aa),1:F(bb)},F(cc),F(rhs),{0:(F(-2),F(2)),1:(F(-2),F(2))},sense)
  for u,v in product(range(-2,3),repeat=2):
   lhs=aa*u+bb*v+cc;good={'<=':lhs<=rhs,'>=':lhs>=rhs,'==':lhs==rhs}[sense]
   if good:
    assert out[0][0]<=u<=out[0][1] and out[1][0]<=v<=out[1][1]
   cases+=1
record('exact projection finite model check',cases=cases)
for q in (F(1,3),F(-1,3),F(M+1),F(1,2**1100),F(-1,2**1100),F(0)):
 lo,hi=enclose(q);assert F(lo)<=q<=F(hi)
record('outward boundaries',cases=6,underflow_preserved=True)
# Domain consequences are not domain-independent identities.
assert val(affine(x),{'owner-A:column-0':F(0)})==0
assert val(affine(x),{'owner-A:column-0':F(1)})==1
record('temporary box authority',x_zero_on_fixed_box_only=True,restore_does_not_extend_proof=True)
# Cost rule: exact input/result bits do not excuse an overflowing intermediate.
refuse('admissible result but unsafe intermediate',lambda:op(F(LIMIT,2),F(LIMIT,2),'/'))
D=Path(__file__).resolve().parent
(D/'exact-results.json').write_text(json.dumps({'kind':'NEW stdlib theory evidence only','checks':results,'passed':True,'production_implemented':False,'native_executions':0},indent=2,sort_keys=True)+'\n')
print('PASS',len(results),'distinct checks;',cases,'finite projection point checks')
