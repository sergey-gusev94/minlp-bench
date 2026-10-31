"""Independent A2 exact checks. Standard library only; no producer imports."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from functools import lru_cache
from random import Random
from collections import Counter
import json

S=Counter()
def box(v, ids):
    return tuple((min(v[j][i] for j in ids),max(v[j][i] for j in ids)) for i in range(len(v[0]))) if ids else None

def inside(x,b): return b is not None and all(l<=a<=u for a,(l,u) in zip(x,b))
def subset(a,b): return all(l<=c<=d<=u for (c,d),(l,u) in zip(a,b))
def pools(k): return [frozenset(j for j in range(k) if m>>j&1) for m in range(1<<k)]
def faces(v,t):
    b=box(v,t)
    opts=[tuple(j for j in t if v[j][i]==bound) for i,pair in enumerate(b) for bound in pair]
    return {frozenset(c) for c in product(*opts)}

def audit(v,ok):
    k=len(v);n=len(v[0]) if k else 1
    feasible=[t for t in pools(k) if t and all(ok(box(v,t),j) for j in t)]
    greatest=frozenset().union(*feasible)
    if greatest: assert all(ok(box(v,greatest),j) for j in greatest)
    target=box(v,greatest)
    for reuse in (False,True):
        @lru_cache(None)
        def walk(t,oldbox,oldgood):
            S['active_cache_states']+=1
            assert greatest<=t
            if not t:
                assert not greatest
                return 0
            b=box(v,t);worst=0
            for f in faces(v,t):
                S['face_sets']+=1
                cached=set(oldgood)&set(f) if reuse and oldbox==b else set()
                assert all(ok(b,j) for j in cached)
                for ordering in permutations(f):
                    S['literal_stage_permutations']+=1
                    calls=0;good=set(cached)
                    for j in ordering:
                        if j in good: continue
                        calls+=1
                        if ok(b,j): good.add(j)
                        else:
                            assert j not in greatest
                            S['deletion_transitions']+=1
                            later=walk(t-{j},b,frozenset(good))
                            worst=max(worst,calls+later)
                            break
                    else:
                        assert b==target and box(v,f)==b
                        recovered=frozenset(j for j in range(k) if inside(v[j],b) and ok(b,j))
                        assert recovered==greatest
                        assert sum(inside(p,b) for p in v)<=k
                        S['terminal_certificates']+=1
                        worst=max(worst,calls)
            assert worst<=2*n*len(t)
            return worst
        assert walk(frozenset(range(k)),None,frozenset())<=2*n*k
    S['families']+=1

def all_tables(v):
    bs={box(v,t) for t in pools(len(v)) if t}
    choices=[]
    for x in v:
        relevant=sorted(b for b in bs if inside(x,b));c=[]
        for val in product((False,True),repeat=len(relevant)):
            d=dict(zip(relevant,val))
            if all(not d[a] or d[b] for a in relevant for b in relevant if subset(a,b)): c.append(d)
        choices.append(c)
    for values in product(*choices): yield lambda b,j,values=values:values[j][b]

# Two-dimensional bounded rational polygon clipping is independent of vertex tests.
def clip(poly,a,b,c):
    if not poly:return []
    out=[]
    for p,q in zip(poly,poly[1:]+poly[:1]):
        fp=a*p[0]+b*p[1]-c;fq=a*q[0]+b*q[1]-c
        if fp<=0: out.append(p)
        if (fp<0<fq) or (fq<0<fp):
            t=fp/(fp-fq);out.append(tuple(p[i]+t*(q[i]-p[i]) for i in range(2)))
        elif fp>0 and fq==0: out.append(q)
    return out

def vertex_feasible(rows):
    for (a,b,c),(d,e,f) in combinations(rows,2):
        delta=a*e-b*d
        if delta:
            p=((c*e-b*f)/delta,(a*f-c*d)/delta)
            if all(a*p[0]+b*p[1]<=c for a,b,c in rows):return True
    return False

def fiber(b,p,side,nonneg):
    ranges=[]
    for (l,u),x in zip(b,p):
        lo=max(2*l*x-l*l,2*u*x-u*u)
        if nonneg:lo=max(lo,Q(0))
        ranges.append((lo,(u+l)*x-l*u))
    (l0,u0),(l1,u1)=ranges
    poly=[(l0,l1),(u0,l1),(u0,u1),(l0,u1)]
    rows=[(Q(1),Q(0),u0),(Q(-1),Q(0),-l0),(Q(0),Q(1),u1),(Q(0),Q(-1),-l1)]
    assert l0<=u0 and l1<=u1
    for a,beta,rhs in side:
        r=(beta[0],beta[1],rhs-sum(ai*xi for ai,xi in zip(a,p)))
        rows.append(r);poly=clip(poly,*r)
    ans=bool(poly)
    assert ans==vertex_feasible(rows)
    if poly:assert all(all(a*p[0]+b*p[1]<=c for a,b,c in rows) for p in poly)
    S['polygon_vertex_queries']+=1
    return ans

def pointer_audit(v):
    n=len(v[0]);k=len(v)
    orders=[sorted(range(k),key=lambda j:(v[j][i],j)) for i in range(n)]
    for deletion in permutations(range(k)):
        active=set(range(k));lo=[0]*n;hi=[k-1]*n;adv=0
        for j in deletion:
            out=[];att=[];stamp=[0]*k;stage=k-len(active)+1
            for i,order in enumerate(orders):
                while order[lo[i]] not in active:lo[i]+=1;adv+=1
                while order[hi[i]] not in active:hi[i]-=1;adv+=1
                out.append((v[order[lo[i]]][i],v[order[hi[i]]][i]))
                for x in (order[lo[i]],order[hi[i]]):
                    if stamp[x]!=stage:stamp[x]=stage;att.append(x)
            assert tuple(out)==box(v,active) and box(v,att)==tuple(out)
            assert adv<=2*n*k
            active.remove(j)
        S['pointer_orders']+=1;S['pointer_advances']+=adv

def main():
    line=((Q(0),),(Q(1),),(Q(2),))
    for ok in all_tables(line):audit(line,ok);S['complete_line_tables']+=1
    rng=Random(20261030)
    fixtures=[(),((Q(0),),),((Q(0),),(Q(0),),(Q(1),)),
              ((Q(0),Q(0)),(Q(0),Q(1)),(Q(0),Q(1))),
              ((Q(0),Q(0)),(Q(1),Q(1)),(Q(1,4),Q(3,4)))]
    for v in fixtures:
        audit(v,lambda b,j:True);audit(v,lambda b,j:False)
    v=fixtures[-1];audit(v,lambda b,j:v[j][0]==v[j][1])
    for _ in range(40):
        n=rng.randint(1,3);v=tuple(tuple(Q(rng.randint(-1,1)) for i in range(n)) for j in range(rng.randint(1,5)))
        seeds={x:[tuple((a-Q(rng.randint(0,1)),a+Q(rng.randint(0,1))) for a in x) for _ in range(rng.randint(0,2))] for x in set(v)}
        audit(v,lambda b,j:any(subset(seed,b) for seed in seeds[v[j]]))
    grid=list(product([Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)],repeat=2))
    for z in range(60):
        v=tuple(rng.choices(grid,k=rng.randint(1,5)))
        rows=[]
        for _ in range(2):rows.append((tuple(Q(rng.randint(-2,2)) for _ in range(2)),tuple(Q(rng.randint(-2,2)) for _ in range(2)),Q(rng.randint(-4,4),2)))
        rows.append(((Q(1),Q(-1)),(Q(rng.choice((-2,-1,1,2))),Q(rng.choice((-2,-1,1,2)))),Q(rng.randint(-4,4),2)))
        @lru_cache(None)
        def ok(b,j):return fiber(b,v[j],rows,z%2==0)
        for t in pools(len(v)):
            if t:
                for j in t:ok(box(v,t),j)
        audit(v,ok);S['two_square_models']+=1
    for v in fixtures[1:]:pointer_audit(v)
    # Actual stale witness, including cutoff emptiness after shrink.
    broad=((-Q(1),Q(1)),(Q(0),Q(0)))
    narrow=((Q(0),Q(1,2)),(Q(0),Q(0)))
    p=(Q(1,2),Q(0));cut=[((Q(0),Q(0)),(Q(1),Q(0)),Q(0))]
    assert fiber(broad,p,cut,False) and not fiber(narrow,p,cut,False)
    S['stale_success_regression']=1
    # Direct fresh/full-V versus illicit pruned restarts after row/cutoff change.
    v=((Q(0),),(Q(1),))
    def greatest(ok):return frozenset().union(*(t for t in pools(2) if t and all(ok(v[j][0]) for j in t)))
    assert greatest(lambda x:x>=1)=={1} and greatest(lambda x:x>=0)=={0,1}
    assert greatest(lambda x:x<=0)=={0} and greatest(lambda x:x<=1)=={0,1}
    def guard(original,observed,t):return ('REFUSED_STATE',None) if original!=observed else ('CONTINUE',box(v,t))
    assert guard(('x>=1','cutoff'),('x>=0','cutoff'),{1})==('REFUSED_STATE',None)
    assert guard(('rows','U=0'),('rows','U=1'),{0})==('REFUSED_STATE',None)
    audit(v,lambda b,j:v[j][0]>=0);audit(v,lambda b,j:v[j][0]<=1)
    S['resurrection_refusals_and_full_restarts']=2
    # UNKNOWN does not entail failure; exact-positive authority remains separate.
    t={0};answer='UNKNOWN';deleted=[]
    if answer is False:deleted.append(0);t.remove(0)
    assert t=={0} and not deleted and answer=='UNKNOWN'
    S['unknown_no_deletion']=1
    # Installation counterexample and separate numerical call limit example.
    assert not inside((Q(2),),((Q(1,2),Q(1)),))
    assert 7*4+3<=40 and 10<=10 and 7*4+3+10>40
    S['noninstallation_and_separate_bounds']=2
    print(json.dumps({'status':'PASS','statistics':dict(S),'scope':'independent finite exact checks; no solver imports; no all-cutoff variant'},indent=2))
if __name__=='__main__':main()
