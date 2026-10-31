#!/usr/bin/env python3
"""New bounded exact DC02 diagnostics. Stdlib only; never imports frozen code.
Exhaustive active sets/state tuples are small-fixture evidence, not a production QP/SFM.
"""
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from pathlib import Path
from hashlib import sha256
import json
R=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/ordered-scalar-guard-network')
counts={}
def count(k): counts[k]=counts.get(k,0)+1
def dot(a,b): return sum((x*y for x,y in zip(a,b)),Q(0))
def solve(a,b):
    """Square nonsingular exact solve. Singular candidates are skipped, never declared infeasible."""
    n=len(b);v=[list(map(Q,row))+[Q(t)] for row,t in zip(a,b)]
    for j in range(n):
        k=next((k for k in range(j,n) if v[k][j]),None)
        if k is None:return None
        v[j],v[k]=v[k],v[j];d=v[j][j];v[j]=[t/d for t in v[j]]
        for k in range(n):
            if k!=j:
                d=v[k][j];v[k]=[s-d*t for s,t in zip(v[k],v[j])]
    return tuple(row[-1] for row in v)
def psd(h):
    """Exact Schur complement test, including zero pivots."""
    h=[list(map(Q,row)) for row in h]
    if any(h[i][j]!=h[j][i] for i in range(len(h)) for j in range(len(h))):return False
    while h:
        if h[0][0]<0:return False
        if not h[0][0]:
            if any(h[0][j] for j in range(1,len(h))):return False
            h=[row[1:] for row in h[1:]]
        else:
            p=h[0][0];h=[[h[i][j]-h[i][0]*h[0][j]/p for j in range(1,len(h))] for i in range(1,len(h))]
    return True
def value(m,x,g=None,c=None):
    g=m['g'] if g is None else g;c=m['c'] if c is None else c
    return Q(c)+dot(g,x)+sum((x[i]*m['H'][i][j]*x[j]/2 for i in range(len(x)) for j in range(len(x))),Q(0))
def rows_for(bounds,arcs):
    n=len(bounds);rows=[];rhs=[]
    for i,(lo,hi) in enumerate(bounds):
        for sign,t in [(-1,-lo),(1,hi)]:
            a=[Q(0)]*n;a[i]=Q(sign);rows.append(a);rhs.append(Q(t))
    for j,i,d in arcs:
        a=[Q(0)]*n;a[i]+=1;a[j]-=1;rows.append(a);rhs.append(Q(d))
    return rows,rhs
def qp(m,bounds,g,c):
    n=len(bounds);a,b=rows_for(bounds,m['arcs'])
    for k in range(n+1):
        for active in combinations(range(len(a)),k):
            mat=[list(m['H'][i])+[a[t][i] for t in active] for i in range(n)]
            mat += [list(a[t])+[Q(0)]*k for t in active]
            z=solve(mat,[-Q(t) for t in g]+[b[t] for t in active])
            if z is None:continue
            x=z[:n];mu=[Q(0)]*len(a)
            for t,v in zip(active,z[n:]):mu[t]=v
            if any(v<0 for v in mu) or any(dot(row,x)>t for row,t in zip(a,b)):continue
            cert=dict(x=x,mu=mu,value=value(m,x,g,c))
            assert kkt(m,bounds,g,c,cert);count('QP_KKT_witnesses');return cert
    return None
def kkt(m,bounds,g,c,cert):
    n=len(bounds);x=cert['x'];mu=cert['mu']
    if len(x)!=n or len(m['H'])!=n or len(g)!=n or any(len(row)!=n for row in m['H']):return False
    if not psd(m['H']):return False
    a,b=rows_for(bounds,m['arcs'])
    return (len(mu)==len(a) and all(t>=0 for t in mu)
      and all(dot(row,x)<=t and mu[k]*(dot(row,x)-t)==0 for k,(row,t) in enumerate(zip(a,b)))
      and all(dot(m['H'][i],x)+g[i]+sum(mu[k]*row[i] for k,row in enumerate(a))==0 for i in range(n))
      and cert['value']==value(m,x,g,c))
def interval(bounds,label):
    lo,hi=map(Q,bounds)
    for a,b in label['guard']:
        a,b=Q(a),Q(b)
        if not a:
            if b>0:return None
        elif a>0:hi=min(hi,-b/a)
        else:lo=max(lo,-b/a)
    return (lo,hi) if lo<=hi else None
def compile_menu(m,merge=False,dominance=False):
    out=[]
    for i,bounds in enumerate(m['bounds']):
        cs=[(j,c) for j,c in enumerate(m['menus']) if c['coordinate']==i];points=set(map(Q,bounds));avail={}
        for j,c in cs:
            ints=[interval(bounds,z) for z in c['labels']];keep=list(range(len(ints)))
            if dominance:
                # Acyclic tie policy: strict guard/cost dominance or lower original index.
                for a in range(len(ints)):
                    if ints[a] is None:continue
                    for b in range(len(ints)):
                        if b==a or ints[b] is None:continue
                        la,ua=ints[a];lb,ub=ints[b];za,zb=c['labels'][a],c['labels'][b]
                        if lb<=la<=ua<=ub and all(Q(zb['p'])*x+Q(zb['r'])<=Q(za['p'])*x+Q(za['r']) for x in [la,ua]):
                            # Make proof/reconstruction trivial: only remove in favor of earlier labels.
                            if b<a:keep.remove(a);count('dominated_labels');break
            avail[j]=(ints,keep)
            for a in keep:
                if ints[a] is not None:points.update(ints[a])
            for a,b in combinations(keep,2):
                za,zb=c['labels'][a],c['labels'][b];p=Q(za['p'])-Q(zb['p'])
                if p:
                    x=(Q(zb['r'])-Q(za['r']))/p
                    if bounds[0]<=x<=bounds[1]:points.add(x)
        points=sorted(points);strata=[]
        for k,x in enumerate(points):
            strata.append((x,x))
            if k+1<len(points):strata.append((x,points[k+1]))
        states=[]
        for lo,hi in strata:
            x=(lo+hi)/2;choices=[];p=r=Q(0)
            for j,c in cs:
                ints,keep=avail[j];valid=[a for a in keep if ints[a] is not None and ints[a][0]<=x<=ints[a][1]]
                if not valid:break
                a=min(valid,key=lambda a:(Q(c['labels'][a]['p'])*x+Q(c['labels'][a]['r']),a));choices.append((j,a))
                p+=Q(c['labels'][a]['p']);r+=Q(c['labels'][a]['r'])
            else:
                state=dict(lo=lo,hi=hi,choices=choices,p=p,r=r)
                if merge and states and states[-1]['hi']==lo and states[-1]['choices']==choices:
                    states[-1]['hi']=hi;count('merged_states')
                else:states.append(state)
        assert all(a['hi']<=b['lo'] for a,b in zip(states,states[1:]))
        for s in states:
            for j,a in s['choices']:
                ij=interval(bounds,m['menus'][j]['labels'][a]);assert ij[0]<=s['lo']<=s['hi']<=ij[1];count('closure_labels')
        out.append(states)
    return out
def distances(n,arcs):
    d=[[Q(0) if i==j else None for j in range(n)] for i in range(n)]
    for j,i,t in arcs:d[j][i]=Q(t) if d[j][i] is None else min(d[j][i],Q(t))
    for k in range(n):
        for j in range(n):
            for i in range(n):
                if d[j][k] is not None and d[k][i] is not None:
                    t=d[j][k]+d[k][i];d[j][i]=t if d[j][i] is None else min(d[j][i],t)
    return None if any(d[i][i]<0 for i in range(n)) else d
def compatible(states,s,d):return all(d[j][i] is None or states[i][s[i]]['lo']<=states[j][s[j]]['hi']+d[j][i] for j in range(len(s)) for i in range(len(s)))
def implications(states,d):
    out=[]
    for i,ss in enumerate(states):
        for j,tt in enumerate(states):
            if d[j][i] is None:continue
            for a,sa in enumerate(ss):
                b=next((b for b,sb in enumerate(tt) if sb['hi']>=sa['lo']-d[j][i]),len(tt))
                out.append((i,a,j,b))
    return out
def validate(m):
    """Closed fixture schema: an extra physical coupling is refused, never ignored."""
    if set(m)!={'id','bounds','H','g','c','arcs','menus'}:return False
    n=len(m['bounds'])
    if n==0 or len(m['H'])!=n or any(len(row)!=n for row in m['H']) or len(m['g'])!=n:return False
    if any(Q(lo)>Q(hi) for lo,hi in m['bounds']):return False
    if not psd(m['H']) or any(m['H'][i][j]>0 for i in range(n) for j in range(n) if i!=j):return False
    if any(not (0<=j<n and 0<=i<n) for j,i,t in m['arcs']):return False
    for menu in m['menus']:
        if set(menu)!={'coordinate','labels'} or not 0<=menu['coordinate']<n:return False
        for z in menu['labels']:
            if set(z)!={'guard','p','r'}:return False
            Q(z['p']);Q(z['r'])
            for a,b in z['guard']:Q(a);Q(b)
    return True
def test_model(m):
    assert validate(m)
    assert psd(m['H']);assert all(m['H'][i][j]<=0 for i in range(len(m['H'])) for j in range(len(m['H'])) if i!=j)
    d=distances(len(m['bounds']),m['arcs']);assert d is not None
    bests=[];summary=[]
    for reduce in [False,True]:
        states=compile_menu(m,reduce,reduce);imp=implications(states,d);values={};certs={}
        for s in product(*(range(len(ss)) for ss in states)):
            ok=compatible(states,s,d)
            assert ok==all(s[i]<a or s[j]>=b for i,a,j,b in imp);count('network_implication_equivalences')
            if not ok:continue
            ub=[states[i][s[i]]['hi'] for i in range(len(s))]
            witness=[min(ub[j]+d[j][i] for j in range(len(s)) if d[j][i] is not None) for i in range(len(s))]
            assert all(states[i][s[i]]['lo']<=witness[i]<=ub[i] for i in range(len(s)))
            assert all(witness[i]<=witness[j]+Q(t) for j,i,t in m['arcs']);count('network_witnesses')
            g=[Q(m['g'][i])+states[i][s[i]]['p'] for i in range(len(s))];c=Q(m['c'])+sum((states[i][s[i]]['r'] for i in range(len(s))),Q(0))
            bounds=[(states[i][s[i]]['lo'],states[i][s[i]]['hi']) for i in range(len(s))]
            cert=qp(m,bounds,g,c);assert cert is not None,('bounded witness search incomplete',m['id'],s)
            values[s]=cert['value'];certs[s]=cert
        for s,t in product(values,repeat=2):
            meet=tuple(map(min,s,t));join=tuple(map(max,s,t))
            assert meet in values and join in values
            assert values[s]+values[t]>=values[meet]+values[join];count('submodularity_inequalities')
        best=min(values.values()) if values else None;bests.append(best)
        summary.append(dict(reduced=reduce,states=[len(x) for x in states],feasible_tuples=len(values),best=best))
    # Independent original complete label enumeration, with original guard intersections.
    original=[]
    for labels in product(*(range(len(c['labels'])) for c in m['menus'])):
        bounds=[tuple(map(Q,b)) for b in m['bounds']];g=list(map(Q,m['g']));c=Q(m['c']);bad=False
        for j,a in enumerate(labels):
            menu=m['menus'][j];i=menu['coordinate'];z=menu['labels'][a];b=interval(bounds[i],z)
            if b is None:bad=True;break
            bounds[i]=b;g[i]+=Q(z['p']);c+=Q(z['r'])
        count('original_label_tuples')
        if bad or not all(bounds[i][0]<=bounds[j][1]+d[j][i] for j in range(len(bounds)) for i in range(len(bounds)) if d[j][i] is not None):continue
        q=qp(m,bounds,g,c);assert q is not None;original.append(q['value'])
    assert bests[0]==bests[1]==(min(original) if original else None);count('original_value_matches')
    return summary

def lattice_checks():
    # Two independent free thresholds: all ideals. V(empty)=V(full)=0; other values 1.
    f={frozenset():Q(0),frozenset([0]):Q(1),frozenset([1]):Q(1),frozenset([0,1]):Q(0)}
    weights=[]
    for order in permutations(range(2)):
        w=[Q(0)]*2;s=frozenset()
        for u in order:t=s|{u};w[u]=f[t]-f[s];s=t
        for s in f:assert sum(w[u] for u in s)<=f[s];count('greedy_lower_bounds')
        weights.append(w)
    w=[(a+b)/2 for a,b in zip(*weights)];assert w==[0,0]
    assert f[frozenset([0])]>min(f.values()) # arbitrary modular minimizer is not primal recovery
    for a,b in product([Q(0),Q(1,3),Q(1)],repeat=2):
        rho=[a,b];order=sorted(range(2),key=lambda u:-rho[u]);s=frozenset();last=Q(1);average=Q(0)
        for u in order:average+=(last-rho[u])*f[s];s=s|{u};last=rho[u]
        average+=last*f[s]
        assert average==max(dot(x,rho) for x in weights);count('coarea')
    # Nonzero exact closure flow: weights (-2,3), implication 0=>1; flow value 2.
    w=[Q(-2),Q(3)];M=1+sum(map(abs,w));arcs=[('s',0,Q(2)),(0,1,M),(1,'t',Q(3))];flow=[Q(2)]*3
    assert all(0<=v<=cap for (_,_,cap),v in zip(arcs,flow))
    assert all(sum(v for (a,b,c),v in zip(arcs,flow) if b==u)==sum(v for (a,b,c),v in zip(arcs,flow) if a==u) for u in [0,1])
    bound=sum(min(Q(0),t) for t in w)+flow[0];assert bound==0
    assert min(sum(w[u] for u in s) for s in [[],[1],[0,1]])==bound;count('flow_lower_bound')

def main():
    models=json.loads((R/'checker/models.json').read_text());res={m['id']:test_model(m) for m in models}
    lattice_checks()
    assert not psd([[0,1],[1,1]]) and psd([[0,0],[0,0]]) and not psd([[1,2],[2,1]])
    assert distances(2,[(0,1,-1),(1,0,0)]) is None;count('negative_cycle')
    # Pairwise ORIGINAL arc-box tests pass, but the length-two path contradicts.
    lo=[0,0,10];hi=[0,10,10];arcs=[(0,1,0),(1,2,0)]
    assert all(lo[i]<=hi[j]+d for j,i,d in arcs)
    assert lo[2]>hi[0]+distances(3,arcs)[0][2];count('arc_only_counterexample')
    # Convexity alone and nonlattice equality fail independently.
    v=lambda x:(x[0]+x[1]-1)**2
    assert v((1,0))+v((0,1))<v((0,0))+v((1,1));count('positive_cross_counterexample')
    assert sum((1,0))==sum((0,1))==1 and sum((0,0))!=1;count('nonlattice_coupling')
    # Negative guards and zero-row infeasible labels; empty menu; zero-width domain.
    assert interval((0,2),{'guard':[[0,1]]}) is None
    assert compile_menu(dict(bounds=[[0,0]],menus=[dict(coordinate=0,labels=[])]))==[[]]
    count('empty_and_infeasible_modes')
    # Reject corrupted exact QP evidence, including objective mismatch.
    m=models[0];cert=qp(m,[(Q(1),Q(2))]*2,[Q(-3),Q(-3)],Q(19,4));assert cert
    bad=dict(cert,value=cert['value']+1);assert not kkt(m,[(Q(1),Q(2))]*2,[Q(-3),Q(-3)],Q(19,4),bad);count('corrupt_KKT_refused')
    invalid=dict(models[0],coupling=[[1,1]])
    assert not validate(invalid);count('unowned_coupling_refused')
    invalid=dict(models[0],H=[[2,2],[2,2]])
    assert not validate(invalid);count('positive_cross_refused')
    invalid=dict(models[0],menus=[dict(coordinate=2,labels=[])])
    assert not validate(invalid);count('wrong_coordinate_refused')
    malformed=dict(H=[[Q(0)]],arcs=[])
    assert not kkt(malformed,[(Q(0),Q(1))],[Q(-1)],Q(0),dict(x=(),mu=(Q(0),Q(0)),value=Q(0)))
    count('malformed_KKT_dimension_refused')
    expected={'interior':'1/4','point':'-3/4','zero_width':'0'}
    for k,v in expected.items():assert str(res[k][0]['best'])==v
    result=dict(status='PASS',checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),models_sha256=sha256((R/'checker/models.json').read_bytes()).hexdigest(),counts=counts,models=res,limits='Bounded exhaustive diagnostics; no archive imports, native solver, general QP/SFM producer, timings or speed evidence.')
    (R/'reviews/B/replayed-final-results.json').write_text(json.dumps(result,indent=2,default=str)+'\n');print(json.dumps(result,indent=2,default=str))
if __name__=='__main__':main()
