"""DC10 exact bounded reference checker; stdlib only; never a solver adapter."""
from fractions import Fraction as Q
from math import isqrt
from collections import deque
import json
from pathlib import Path

def sqrtbox(q, bits):
    assert q >= 0 and 0 <= bits <= 256
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    if a*a == q.numerator and b*b == q.denominator:
        return (Q(a,b),)*2
    s = 1 << bits
    k = isqrt((q.numerator*s*s)//q.denominator)
    lo, hi = Q(k,s), Q(k+1,s)
    assert lo*lo <= q <= hi*hi
    return lo,hi

def gasbox(d,beta,bits):
    lo,hi=sqrtbox(abs(d)/beta,bits)
    return (lo,hi) if d>=0 else (-hi,-lo)

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def intersect(a,b): return max(a[0],b[0]),min(a[1],b[1])
def empty(a): return a[0]>a[1]

def validate(f):
    n=f['n']; assert type(n) is int and 1<=n<=20
    for mapping in (f['ports'],f['injections']):
        assert type(mapping) is dict
        assert all(type(k) is str and k==str(int(k)) for k in mapping)
    B={int(k):Q(v) for k,v in f['ports'].items()}
    assert B and all(0<=v<n for v in B)
    R=set(range(n))-B.keys()
    assert set(map(int,f['injections']))==R
    b={int(k):Q(v) for k,v in f['injections'].items()}
    pb=[tuple(map(Q,p)) for p in f['potential_boxes']]
    assert len(pb)==n and all(l<=u for l,u in pb)
    E=[];adj=[[] for _ in range(n)]
    assert len(f['edges'])<=40
    for j,e in enumerate(f['edges']):
        t,h,beta,l,u=e;assert type(t) is int and type(h) is int
        beta=Q(beta);l=Q(l);u=Q(u)
        assert 0<=t<n and 0<=h<n and t!=h and beta>0 and l<=u
        E.append((t,h,beta,l,u));adj[t].append((h,j));adj[h].append((t,j))
    # A connected graph with an actual Dirichlet root; all other roots remain fixed.
    seen={next(iter(B))};todo=list(seen)
    for v in todo:
        for w,_ in adj[v]:
            if w not in seen:seen.add(w);todo.append(w)
    assert len(seen)==n
    return n,B,R,b,pb,E,adj

def residual(phi,R,b,E,bits):
    # Equal rational radicands cancel BEFORE interval evaluation.
    terms={v:{} for v in R}
    for t,h,beta,_,_ in E:
        d=phi[t]-phi[h];q=abs(d)/beta;s=1 if d>0 else -1 if d<0 else 0
        for v,c in [(t,s),(h,-s)]:
            if v in R and c:terms[v][q]=terms[v].get(q,0)+c
    ans={}
    for v in R:
        a=(-b[v],-b[v])
        for q,c in terms[v].items():
            z=sqrtbox(q,bits)
            a=add(a,(c*z[0],c*z[1]) if c>=0 else (c*z[1],c*z[0]))
        ans[v]=a
    return ans

def outputs(p,B,E,bits):
    flows=[];ports={v:(Q(0),Q(0)) for v in B}
    for t,h,beta,_,_ in E:
        f=(gasbox(p[t][0]-p[h][1],beta,bits)[0],gasbox(p[t][1]-p[h][0],beta,bits)[1])
        flows.append(f)
        if t in B:ports[t]=add(ports[t],f)
        if h in B:ports[h]=add(ports[h],neg(f))
    return flows,ports

def check(f):
    n,B,R,b,pb,E,adj=validate(f);bits=f.get('bits',24)
    assert type(bits) is int and 0<=bits<=256
    for v in B:
        if not pb[v][0]<=B[v]<=pb[v][1]:return dict(status='PRUNE',reason='fixed port outside original box')
    mode=f['mode']
    if mode=='comparison':
        l=list(map(Q,f['lower']));u=list(map(Q,f['upper']))
        assert len(l)==len(u)==n and all(a<=c for a,c in zip(l,u))
        assert all(l[v]==u[v]==B[v] for v in B)
        rl=residual(l,R,b,E,bits);ru=residual(u,R,b,E,bits)
        if any(rl[v][1]>0 or ru[v][0]<0 for v in R):
            return dict(status='REFUSE',reason='comparison signs not certified',lower_residual=rl,upper_residual=ru)
        p=list(zip(l,u));extra=dict(lower_residual=rl,upper_residual=ru,unconditional=True)
    elif mode=='residual':
        phi=list(map(Q,f['candidate']));assert len(phi)==n and all(phi[v]==B[v] for v in B)
        r=residual(phi,R,b,E,bits);eps=sum((max(abs(a),abs(c)) for a,c in r.values()),Q(0))
        weights=[]
        for t,h,beta,_,_ in E:
            D=max(abs(pb[t][0]-pb[h][1]),abs(pb[t][1]-pb[h][0]),abs(phi[t]-phi[h]))
            M=max(Q(1),sqrtbox(D/beta,bits)[1])
            weights.append(2*beta*M)
        # Multi-source BFS forest, one actual fixed root per tree.
        dist={v:Q(0) for v in B};q=deque(sorted(B))
        while q:
            v=q.popleft()
            for w,j in adj[v]:
                if w not in dist:dist[w]=dist[v]+weights[j];q.append(w)
        K=max(dist.values());H=K*eps
        p=[(B[v],B[v]) if v in B else (phi[v]-H,phi[v]+H) for v in range(n)]
        extra=dict(residual=r,eps=eps,weights=weights,forest_distance=dist,K=K,H=H,unconditional=False)
    else: raise AssertionError('unknown certificate mode')
    raw=p[:]
    clipped=[intersect(a,c) for a,c in zip(p,pb)]
    if any(map(empty,clipped)):return dict(status='PRUNE',reason='potential interval disjoint',raw_potentials=raw,**extra)
    if mode=='residual':p=clipped
    flows,ports=outputs(p,B,E,bits)
    for j,(z,(_,_,_,l,u)) in enumerate(zip(flows,E)):
        if empty(intersect(z,(l,u))):
            return dict(status='PRUNE',reason='flow interval disjoint',edge=j,potentials=p,flows=flows,port_outputs=ports,**extra)
    # Conditional residual intervals NEVER supply a feasible-state declaration.
    contained=all(a>=l and c<=u for (a,c),(l,u) in zip(raw,pb)) and all(z[0]>=e[3] and z[1]<=e[4] for z,e in zip(flows,E))
    status='ENCLOSED_PASSIVE_STATE' if mode=='comparison' and contained else 'UNRESOLVED'
    return dict(status=status,potentials=p,flows=flows,port_outputs=ports,rational_incumbent=False,**extra)

def encode(o):
    if isinstance(o,Q):return str(o)
    if isinstance(o,dict):return {str(k):encode(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [encode(v) for v in o]
    return o

def main():
    p=Path(__file__).resolve().parent;fs=json.loads((p/'fixtures.json').read_text());ans=[]
    for f in fs:
        try:result=check(f)
        except (AssertionError,ValueError,KeyError,ZeroDivisionError) as e:
            result=dict(status='REFUSE',reason='input outside bounded checker contract',exception=type(e).__name__)
        assert result['status']==f['expected'],(f['id'],result)
        ans.append(dict(id=f['id'],result=encode(result)))
    # Independent scalar identities and endpoint proof obligations, not random numerics.
    vals=[Q(a,3) for a in range(-9,10)]
    count=0
    for a in vals:
        for c in vals:
            assert (a*abs(a)-c*abs(c))*(a-c)>=abs(a-c)**3/2
            count+=1
    # Directed floor-sqrt check at finite precision over small rational radicands.
    roots=0
    for a in range(41):
        for b in range(1,20):
            for bits in (0,4,16):
                l,u=sqrtbox(Q(a,b),bits);assert l*l<=Q(a,b)<=u*u;roots+=1
    data=dict(status='PASS',fixtures=ans,cubic_pairs=count,sqrt_enclosures=roots,limits=dict(vertices=20,edges=40,bits=256),native_execution=False)
    (p/'results/checker.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',fixtures=len(ans),cubic_pairs=count,sqrt_enclosures=roots)))
if __name__=='__main__':main()
