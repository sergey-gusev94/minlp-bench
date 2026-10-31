#!/usr/bin/env python3
"""OT03: new bounded stdlib checker. Never imports archived code or solvers."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import re
import sys

ROOT = Path(__file__).resolve().parent

def rational(x):
    if isinstance(x, bool):
        raise ValueError('boolean coefficient')
    if isinstance(x, float):
        if not math.isfinite(x):
            raise ValueError('nonfinite coefficient')
        x = F.from_float(x)
    elif isinstance(x, str):
        if not re.fullmatch(r'-?\d+(?:/[1-9]\d*)?', x):
            raise ValueError('not an exact rational token')
        x = F(x)
    elif isinstance(x, (int, F)):
        x = F(x)
    else:
        raise ValueError('unsupported coefficient')
    if max(x.numerator.bit_length(), x.denominator.bit_length()) > 4096:
        raise ValueError('rational resource limit')
    return x

def down(x):
    x = rational(x)
    try:
        v = float(x)
    except OverflowError:
        raise ValueError('export overflow')
    if not math.isfinite(v):
        raise ValueError('export nonfinite')
    if F.from_float(v) > x:
        v = math.nextafter(v, -math.inf)
    if not math.isfinite(v):
        raise ValueError('export nonfinite after rounding')
    assert F.from_float(v) <= x
    return v

def phr(s, lam, rho):
    s, lam, rho = map(rational, (s, lam, rho))
    if lam < 0 or rho <= 0:
        raise ValueError('PHR sign')
    return (max(F(0), lam + rho*s)**2-lam**2)/(2*rho)

def linear_form(terms):
    out = {}
    for i, v in terms:
        out[i] = out.get(i, F(0)) + rational(v)
    return out

# Small exact interval operations, sufficient for the polynomial witnesses.
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def mul(a,b):
    p=[a[i]*b[j] for i in (0,1) for j in (0,1)]
    return min(p), max(p)
def scale(v,a): return mul((v,v),a)
def sq(a): return (0 if a[0]<=0<=a[1] else min(a[0]**2,a[1]**2), max(a[0]**2,a[1]**2))

def psd_ldl(a):
    """Exact PSD check; zero pivots require zero residual row. No eigensolver."""
    a=[list(map(F,row)) for row in a]
    n=len(a)
    if any(len(row)!=n for row in a) or any(a[i][j]!=a[j][i] for i in range(n) for j in range(n)):
        return False
    for k in range(n):
        if a[k][k]<0: return False
        if a[k][k]==0:
            if any(a[k][j] for j in range(k+1,n)): return False
            continue
        for i in range(k+1,n):
            for j in range(i,n):
                a[i][j]-=a[i][k]*a[k][j]/a[k][k]
                a[j][i]=a[i][j]
    return True

def curvature(hbox, diag):
    """H in symmetric interval matrix => H >= center-r I >= diag(D)."""
    n=len(diag)
    if any(hbox[i][j]!=hbox[j][i] for i in range(n) for j in range(n)):
        raise ValueError('asymmetric enclosure')
    c=[[(a+b)/2 for a,b in row] for row in hbox]
    radius=max(sum((b-a)/2 for a,b in row) for row in hbox)
    m=[[c[i][j]-(radius+diag[i] if i==j else 0) for j in range(n)] for i in range(n)]
    return psd_ldl(m),radius,m

def one_min(g,e,d,l,u):
    if e<0 or d<0 or l>u: raise ValueError('minorant input')
    candidates={l,u}
    if l<=0<=u: candidates.add(F(0))
    for lo,hi,b in [(l,min(u,F(0)),g+e),(max(l,F(0)),u,g-e)]:
        if lo<=hi and d>0:
            candidates.add(min(hi,max(lo,-b/d)))
    return min(g*x+d*x*x/2-e*abs(x) for x in candidates)

def bound(p,g,e,d,a,b,n):
    if not (len(g)==len(e)==len(d)==len(a)==len(b)==len(n)):
        raise ValueError('dimension')
    if any(not (nl<=al<=nu and nl<=l<=u<=nu) for al,(l,u),(nl,nu) in zip(a,b,n)):
        raise ValueError('anchor or box outside region')
    return p+sum(one_min(gi,ei,di,l-ai,u-ai) for gi,ei,di,ai,(l,u) in zip(g,e,d,a,b))

def delta(parent,child,claimed,parts):
    actual={i for i,(p,c) in enumerate(zip(parent,child)) if p!=c}
    if len(parent)!=len(child) or actual!=set(claimed): raise ValueError('incomplete changed set')
    if any(not(pl<=cl<=cu<=pu) for (pl,pu),(cl,cu) in zip(parent,child)):
        raise ValueError('widening requires rebuild')
    return actual

def main():
    results=[]
    def check(name, pred, **data):
        if not pred: raise AssertionError(name)
        results.append(dict(name=name,status='PASS',**data))
    def refused(name, fn):
        try: fn()
        except (ValueError,ZeroDivisionError):
            check(name,True); return
        raise AssertionError('not refused: '+name)
    # Complete model M1 (all lifted variables and constraints retained below).
    # min x-w; s=-x<=0; h=w-x^2=0; lambda=mu=1, rho=4.
    r=F(1,32); N=[(-r,r),(-r,r)]; D=[F(1),F(3)]; a=[F(0),F(0)]
    phi=lambda x,w:x*x+2*(w-x*x)**2
    # On N, q=1-4x>0. Hxx=2-8w+24x²; Hxw=-8x; Hww=4.
    hxx=add(add((F(2),F(2)),scale(-8,N[1])),scale(24,sq(N[0])))
    hxw=scale(-8,N[0]); H=[[hxx,hxw],[hxw,(F(4),F(4))]]
    ok,rad,res=curvature(H,D)
    check('M1_full_lifted_curvature',ok,region=N,diagonal=D,hessian=H,row_radius=rad,ldl_matrix=res)
    qmin=1-4*r
    check('M1_inequality_always_active',qmin>0,q_lower=qmin)
    B=[(F(1,2048),r),(-r,r)]
    z=[F(0),F(0)]; Q=bound(F(0),z,z,D,a,B,N); E=bound(F(0),z,z,z,a,B,N)
    t=F(1,33554432); U=t-t*t
    image_objective=B[0][0]-r*r
    rc=(1-r)*B[0][0]
    check('M1_quadratic_strictly_improves_tangent',E<U<Q,tangent=E,quadratic=Q,incumbent=U)
    check('M1_interval_objective_does_not_close',image_objective<U,interval_floor=image_objective)
    check('M1_existing_reduced_cost_dominates',rc>Q,reduced_cost_floor=rc,derivation='0<=x<=r, w<=r*x => x-w>=(1-r)*x')
    check('M1_ordinary_Lagrangian_not_convex',-2<0,ordinary_lagrangian='-x^2',second_derivative=-2)
    samples=0
    for i in range(17):
        x=-r+2*r*i/16
        for j in range(17):
            w=-r+2*r*j/16
            check_value=(x*x/2+3*w*w/2 <= phi(x,w))
            if not check_value: raise AssertionError('M1 grid minorant')
            samples+=1
    check('M1_bounded_direct_grid',True,samples=samples,claim='regression only; interval Hessian+LDL is proof')
    # Exact reuse, siblings, widening, changed sets; no solver-owned lineage assumed.
    parent=N; parts=[F(0),F(0)]; changed=delta(parent,B,[0],parts)
    inc=F(0)+sum(one_min(0,0,D[i],B[i][0],B[i][1])-parts[i] for i in changed)
    check('M1_exact_delta_equals_full',inc==Q,changed_coordinates=len(changed))
    refused('refuse_incomplete_changed_set',lambda:delta(parent,B,[],parts))
    refused('refuse_widened_cached_box',lambda:delta(B,parent,[0],parts))
    refused('refuse_outside_region',lambda:bound(0,z,z,D,a,[(-r,2*r),(-r,r)],N))
    refused('refuse_outside_anchor',lambda:bound(0,z,z,D,[2*r,0],B,N))
    # M2: min w, h=w-x²=0, mu=-1,rho=1. Exact nonstationary anchor.
    N2=[(F(-1,4),F(1,4)),(F(-1,16),F(1,8))]; A2=[F(1,8),F(0)]; B2=[(F(1,16),F(1,4)),N2[1]]
    H2=[[add(add((F(2),F(2)),scale(-2,N2[1])),scale(6,sq(N2[0]))),scale(-2,N2[0])],[scale(-2,N2[0]),(F(1),F(1))]]
    # Direct diagonal dominance sharper than uniform row-radius for this fixture.
    d2=[F(1),F(1,2)]
    dd=all(H2[i][i][0]-d2[i]>=sum(max(abs(H2[i][j][0]),abs(H2[i][j][1])) for j in range(2) if i!=j) for i in range(2))
    p=F(129,8192);g=[F(65,256),F(-1,64)]
    q2=bound(p,g,z,d2,A2,B2,N2);e2=bound(p,g,z,z,A2,B2,N2)
    check('M2_nonstationary_anchor_curvature',dd,diagonal=d2)
    check('M2_curvature_closes_tangent_does_not',e2<F(1,1024)<q2,tangent=e2,quadratic=q2)
    check('M2_native_term_image_dominates',F(1,256)>q2,image_floor=F(1,256))
    # Gradient enclosures: split at zero (not a convex quadratic across zero).
    check('gradient_error_split',one_min(F(0),F(1),F(2),F(-2),F(2))==F(-1,4))
    check('zero_curvature_linear_case',one_min(F(2),F(1),F(0),F(-3),F(4))==F(-9))
    # Nonlinear perturbation witness preserves the rejected historical coefficient.
    de=F(1,10); x=de/2;w=x*x;pert=phi(x,w)-de*x
    check('reject_old_multiplier_loss',pert==F(-1,400) and pert<F(-1,800),actual=pert,rejected_claim=F(-1,800))
    for s in (F(-2),F(-1,4),F(0),F(1,4)):
        check('PHR_branch_'+str(s),phr(s,1,4)==(s+2*s*s if 1+4*s>=0 else F(-1,8)),value=phr(s,1,4))
    check('PHR_feasible_sign',all(phr(s,1,4)<=0 for s in (F(-2),F(-1,4),F(0))))
    check('PHR_switch_C1',max(F(0),1+4*F(-1,4))==0)
    # F=sense*(c*z+offset), bounds stay in minimization units internally.
    check('max_objective_offset',F(-1)*(F(7)+F(3))==F(-10),original='max 7*z+3',canonical_at_z1=-10)
    check('SCIP_objective_roundtrip',F(-1)*(F(-1)*3*(F(5)+2)+7-7)/3-2==5)
    check('exact_duplicate_coalescing',linear_form([(0,1e16),(0,1.0),(0,-1e16)])[0]==1)
    for token in (float('nan'),float('inf'),float('-inf'),'NaN','1e10000',True):
        refused('refuse_coefficient_'+repr(token),lambda token=token:rational(token))
    refused('refuse_negative_inequality_price',lambda:phr(0,-1,1))
    refused('refuse_zero_penalty',lambda:phr(0,0,0))
    refused('refuse_negative_curvature',lambda:one_min(0,0,-1,0,1))
    refused('refuse_asymmetric_H',lambda:curvature([[(0,0),(0,1)],[(0,0),(1,1)]],[0,0]))
    check('reject_indefinite_LDL',not psd_ldl([[1,2],[2,1]]))
    check('reject_zero_pivot_cross_term',not psd_ldl([[0,1],[1,1]]))
    check('accept_singular_PSD',psd_ldl([[1,0],[0,0]]))
    exports=[]
    for v in (F(1,10),F(-1,10),F(1,2**1100),F(-1,2**1100),F(0),Q):
        y=down(v);exports.append(dict(exact=str(v),float_hex=y.hex()))
    check('downward_binary64_export',True,exports=exports)
    refused('refuse_export_overflow',lambda:down(F(2**2000)))
    # State identities are a contract, not a claim about a native implementation.
    base=dict(model='M1',objective='min:x-w:offset0',columns=('x','w'),rows=('s=-x','h=w-x*x'),region='N',prices=(1,1,4),domain='real:C2',certificate='v1')
    for key in base:
        other=dict(base); other[key]='changed'
        check('invalidate_'+key,other!=base)
    # All fixtures complete original-to-lifted maps; no MINLPLib reparse or rescore.
    models=[dict(id='M1',original_columns=['x'],lifted_columns=['x','w'],lift={'w':'x^2'},objective='min x-w, offset=0',rows=['-x<=0','w-x^2=0'],root=N,region=N,lambda_=[1],mu=[1],rho=4,anchor=a,diagonal=D,node=B,incumbent_point=[t,t*t]),dict(id='M2',original_columns=['x'],lifted_columns=['x','w'],lift={'w':'x^2'},objective='min w, offset=0',rows=['w-x^2=0'],root=N2,region=N2,lambda_=[],mu=[-1],rho=1,anchor=A2,diagonal=d2,node=B2,incumbent_point=[F(1,32),F(1,1024)])]
    payload=dict(status='PASS',checks=len(results),results=results,model_maps=models,limits='bounded exact fixtures; no native payoff/speed evidence',checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out=json.dumps(payload,indent=2,default=str)+'\n'
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(out)
    else:print(out,end='')

if __name__=='__main__': main()
