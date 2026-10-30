"""Independent exact JC09 checks; stdlib only, no frozen constructor/solver execution."""
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import math
import random
import sys

ROOT = Path(__file__).resolve().parent

def cost(n, B, H, d, roles):
    K = H+2*d
    A = [[16*B*H]*(n+1) for _ in range(2)]
    for i, a, b in zip(roles, [128,24,15], [16,15,15]):
        A[0][i] += a*B*H
        A[1][i] += a*B*H-H*(a*K+b*d)
    A[1][-1] += 16*K*K+47*K*d+31*d*d
    return A, B*H*(32*K+47*d)

def residual(A, rhs, X):
    return sum((a*x for row, xx in zip(A,X) for a,x in zip(row,xx)), Q(0))-rhs

def price(B,H,d,X):
    n = len(X[0])-1
    K = H+2*d
    base = 16*B*H*sum(map(sum,X))+(16*K*K+47*K*d+31*d*d)*X[1][-1]-B*H*(32*K+47*d)
    top = [[],[],[]]
    for i in range(n):
        for r,(a,b) in enumerate(zip([128,24,15],[16,15,15])):
            top[r].append((a*B*H*(X[0][i]+X[1][i])-H*(a*K+b*d)*X[1][i],i))
            top[r] = sorted(top[r])[:3]
    return min((base+sum(v for v,i in t),tuple(i for v,i in t))
               for t in product(*top) if len({i for v,i in t})==3)

def atom(B,H,d,z):
    f = [d*x for x in z]+[H]
    F = sum(f)
    return [[v*(1-B/F) for v in f],[B*v/F for v in f]]

def polynomial(s,y1,y4,y5):
    return s*s+Q(31,16)-Q(47,16)*s+(-1+8*s)*y1+(-Q(15,16)+Q(3,2)*s)*y4+(-Q(15,16)+Q(15,16)*s)*y5

def witness(n,B,H,d):
    pairs = [(0,3),(0,4),(3,4),(1,2),(1,4),(2,4)]
    weights = list(map(Q,['1/6','1/12','1/3','1/12','1/6','1/6']))
    betas = list(map(Q,['-1/10','1/5','3/10','6/5','9/10','9/10']))
    K = H+2*d
    D = K+d/2
    factors = []
    for pair,w,b in zip(pairs,weights,betas):
        v = [Q(1),K+d*b,d*b]+[d*int(i in pair) for i in range(5)]+[Q(0)]*(n-6)
        factors.append((w/D,v))
    factors.append((1/(160*D),[Q(0),d,d]+[Q(0)]*(n-1)))
    M = [[sum(w*v[i]*v[j] for w,v in factors) for j in range(n+2)] for i in range(n+2)]
    m,T = M[0][0],M[1][1]
    w,q = M[0][2:],M[1][2:]
    X = [[q[i]-B*w[i] for i in range(n)]+[H-B*H*m], [B*v for v in w]+[B*H*m]]
    return M,X

def scalar_rows(M,K,C,d):
    m,T=M[0][0],M[1][1]
    w,q=M[0][2:],M[1][2:]
    vals=[m-1/C,1/K-m,K+C-T-K*C*m]
    interval=[]; pair=[]
    for i in range(len(w)):
        interval.extend([q[i]-K*w[i],C*w[i]-q[i],d-q[i]-K*(d*m-w[i]),C*(d*m-w[i])-(d-q[i])])
        for j in range(i,len(w)):
            Z=M[2+i][2+j]
            pair.extend([Z,d*w[i]-Z,d*w[j]-Z,d*d*m-d*w[i]-d*w[j]+Z])
    return vals,interval,pair

def export(A,b,box):
    """Lower row A*x >= b; exact error allowance then downward binary64 RHS."""
    rounded=[float(a) for a in A]
    if not all(math.isfinite(v) for v in rounded):
        raise ValueError('nonfinite coefficient')
    E=Q(0)
    for a,v,(l,u) in zip(A,rounded,box):
        e=a-Q(v)
        if e and (l is None or u is None):
            raise ValueError('unbounded error support')
        if e:
            E += max(e*l,e*u)
    target=b-E
    rhs=float(target)
    if not math.isfinite(rhs):
        raise ValueError('nonfinite rhs')
    if Q(rhs)>target:
        rhs=math.nextafter(rhs,-math.inf)
    assert Q(rhs)<=target
    return rounded,rhs,E

def main():
    checks={}
    # Exact LP minimization on the three nonzero coefficients, with rational tie points.
    grid=sorted({Q(i,800) for i in range(801)}|{Q(1,113),Q(1,104),Q(1,8),Q(1,12),Q(1,4)})
    for s in grid:
        cap=2+s; y=[Q(0)]*3
        cs=[-1+8*s,-Q(15,16)+Q(3,2)*s,-Q(15,16)+Q(15,16)*s]
        for i in sorted(range(3), key=lambda i: (cs[i],i)):
            if cs[i]<0:
                y[i]=min(Q(1),cap); cap-=y[i]
        assert polynomial(s,*y)>=0
        if s<=Q(1,104):
            assert polynomial(s,*y)==Q(5,2)*s*s+Q(81,16)*s
        elif s<=Q(1,8):
            assert polynomial(s,*y)==9*(s-Q(1,12))**2
    checks['exact_resource_LP_probes']=len(grid)
    cases=[(6,Q(1),Q(1),Q(1)),(8,Q(13,7),Q(2,7),Q(5,3)),
           (7,Q(5),Q(1),Q(2)),(9,Q(1,10000),Q(3,100),Q(1,700))]
    for n,B,H,d in cases:
        K=H+2*d; C=K+d; D=K+d/2
        assert 0<B<=K
        M,X=witness(n,B,H,d)
        allrows=scalar_rows(M,K,C,d)
        assert all(v>=0 for row in allrows for v in row)
        kernel=[-H,Q(1)]+[-Q(1)]*n
        assert all(sum(a*b for a,b in zip(row,kernel))==0 for row in M)
        assert all(x>=0 for row in X for x in row)
        assert sum(X[1])==B and K<=sum(map(sum,X))<=C
        assert all(0<=X[0][i]+X[1][i]<=d for i in range(n))
        assert X[0][-1]+X[1][-1]==H
        A,b=cost(n,B,H,d,(1,4,5))
        assert residual(A,b,X)==-B*H*d*d/(10*D)
        scale=[Q(1),Q(1)]+[1/d]*n
        MY=[[M[i][j]*scale[i]*scale[j] for j in range(n+2)] for i in range(n+2)]
        normrows=scalar_rows(MY,K,C,Q(1))
        assert all(p==d*y for p,y in zip(allrows[1],normrows[1]))
        assert all(p==d*d*y for p,y in zip(allrows[2],normrows[2]))
        for s,z in [(Q(0),{1:Q(1),5:Q(1)}),(Q(1,12),{1:Q(1,12),4:Q(1),5:Q(1)})]:
            zs=[z.get(i,Q(0)) for i in range(n)]
            assert sum(zs)==2+s and all(0<=v<=1 for v in zs)
            assert residual(A,b,atom(B,H,d,zs))==0
        # Expansion tested away from zeros on genuinely continuous physical points.
        zs=[Q(5,2*n)]*n
        F=H+d*sum(zs)
        s=(F-K)/d
        assert residual(A,b,atom(B,H,d,zs))==16*B*H*d*d/F*polynomial(s,zs[1],zs[4],zs[5])
    checks['physical_witness_scaling_attainer_cases']=len(cases)
    rng=random.Random(9030)
    count=0
    for n,B,H,d in cases[:3]:
        for trial in range(20):
            X=[[Q(0) if trial==0 else Q(rng.randrange(-8,9),rng.randrange(1,10)) for _ in range(n+1)] for _ in range(2)]
            exact=min((residual(*cost(n,B,H,d,t),X),t) for t in permutations(range(n),3))
            assert price(B,H,d,X)==exact
            count+=1
    checks['signed_and_tied_pricing_queries_vs_exhaustive']=count
    A=[Q(1,3),-Q(7,10),Q(4,9)]; b=Q(5,17)
    box=[(Q(-2),Q(3)),(Q(0),Q(10)),(Q(-4),Q(-1))]
    rr,rb,E=export(A,b,box)
    # Max linear coefficient error occurs at a box corner; verify the allowance exactly.
    assert E==max(sum((a-Q(v))*x for a,v,x in zip(A,rr,pt)) for pt in product(*box))
    assert Q(rb)<=b-E
    try:
        export([Q(1,3)],Q(0),[(None,Q(1))])
        raise AssertionError('unbounded rounding was accepted')
    except ValueError:
        pass
    checks['directed_export_support_and_unbounded_refusal']='PASS'
    # These probes preserve interpreter settings and print only bounded metadata.
    assert sys.get_int_max_str_digits()==4300
    assert Q('1e1000').numerator.bit_length()==3322
    large=Q('1e5000')
    assert large.numerator.bit_length()==16610
    failures=0
    for fn in [lambda: str(large),lambda: Q(('1'+'0'*4301)+'/'+('3'+'0'*4301))]:
        try:
            fn()
            raise AssertionError('expected decimal conversion limit')
        except ValueError:
            failures+=1
    assert Q(10**4301,3*10**4301)==Q(1,3)
    checks['expected_input_output_representation_refusals']=failures
    # Check copied acceptance anchors, including mandatory clarification, without running old programs.
    prefix=ROOT/'inputs/notes/research-20261026-joint-convexification'
    receipt=json.loads((prefix/'parent-checks/pool-scaled-native-cut-pricing-acceptance/acceptance.json').read_text())
    verified=0
    for pin in receipt['anchors']:
        p=prefix/pin['path']
        if p.exists():
            assert hashlib.sha256(p.read_bytes()).hexdigest()==pin['sha256']
            verified+=1
    assert verified>=5
    checks['captured_acceptance_anchors_verified']=verified
    print(json.dumps(dict(status='PASS',checks=checks,solver_calls=0,frozen_scientific_programs_executed=0),indent=2))

if __name__=='__main__':
    main()
