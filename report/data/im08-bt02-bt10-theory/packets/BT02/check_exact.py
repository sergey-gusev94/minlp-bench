"""Standalone BT02 exact contract checks. No solver or notes-code imports."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from functools import lru_cache
from random import Random
import json
from pathlib import Path

stats = {}
def count(name, n=1): stats[name] = stats.get(name, 0) + n

def hull(v, ids):
    ids = tuple(ids)
    if not ids: return None
    return tuple((min(v[j][i] for j in ids), max(v[j][i] for j in ids)) for i in range(len(v[0])))

def inside(p, box): return box is not None and all(l <= x <= u for x,(l,u) in zip(p,box))
def subbox(a,b): return all(bl <= al <= au <= bu for (al,au),(bl,bu) in zip(a,b))
def subsets(s):
    s=tuple(s)
    return (frozenset(t) for k in range(len(s)+1) for t in combinations(s,k))

def face_sets(v, ids):
    box=hull(v,ids)
    faces=[tuple(j for j in ids if v[j][i]==b) for i in range(len(box)) for b in box[i]]
    return {frozenset(t) for t in product(*faces)}

def expected(v, oracle):
    good=[]
    for s in subsets(range(len(v))):
        if s and all(oracle(hull(v,s),j) for j in s): good.append(s)
    greatest=frozenset().union(*good)
    if greatest: assert all(oracle(hull(v,greatest),j) for j in greatest)
    return greatest

def verify_all_orders(v, oracle):
    """All distinct face sets and every feasible first failed deletion.
    Histories reaching the same active set merge. Minimum/maximum calls include
    all possible within-stage orders, avoiding factorial order materialization.
    """
    n=len(v[0]) if v else 1; k=len(v); greatest=expected(v,oracle); target=hull(v,greatest)
    @lru_cache(None)
    def visit(ids):
        count('fixed_cutoff_states')
        assert greatest <= ids
        if not ids:
            assert not greatest
            return (0,0)
        box=hull(v,ids); low=[]; high=[]
        for w in face_sets(v,ids):
            count('face_sets')
            failed=[j for j in w if not oracle(box,j)]
            successes=len(w)-len(failed)
            if failed:
                for j in failed:
                    a,b=visit(ids-{j})
                    low.append(1+a); high.append(successes+1+b)
                    count('safe_deletion_edges')
            else:
                assert hull(v,w)==box==target
                recovered=frozenset(j for j,p in enumerate(v) if inside(p,box) and oracle(box,j))
                assert recovered==greatest
                recovery_calls=sum(inside(p,box) for p in v)
                assert recovery_calls<=k
                count('terminal_certificates'); count('recovery_calls',recovery_calls)
                low.append(len(w)); high.append(len(w))
        assert max(high)<=2*n*len(ids)
        return min(low),max(high)
    lo,hi=visit(frozenset(range(k)))
    assert hi<=2*n*k
    count('families')
    return lo,hi

def monotone_tables(v):
    boxes={hull(v,s) for s in subsets(range(len(v))) if s}
    choices=[]
    for p in v:
        b=sorted(t for t in boxes if inside(p,t)); valid=[]
        for bits in product((False,True),repeat=len(b)):
            d=dict(zip(b,bits))
            if all(not d[a] or d[c] for a in b for c in b if subbox(a,c)): valid.append(d)
        choices.append(valid)
    for row in product(*choices):
        yield lambda box,j,row=row: row[j][box]

def vertex(rows):
    """Enumerate every independent pair of tight inequalities, including degeneracy."""
    for (a,b,c),(d,e,f) in combinations(rows,2):
        det=a*e-b*d
        if det:
            w=((c*e-b*f)/det,(a*f-c*d)/det)
            if all(a*w[0]+b*w[1]<=c for a,b,c in rows): return w
    return None

def eliminate(rows):
    """Independent Fourier--Motzkin feasibility; no vertex enumeration."""
    pos=[r for r in rows if r[0]>0]; neg=[r for r in rows if r[0]<0]
    reduced=[(b,c) for a,b,c in rows if a==0]
    for a,b,c in pos:
        for d,e,f in neg: reduced.append((b/a-e/d,c/a-f/d))
    lower=[];upper=[]
    for b,c in reduced:
        if b==0 and c<0: return False
        if b>0: upper.append(c/b)
        if b<0: lower.append(c/b)
    return not lower or not upper or max(lower)<=min(upper)

def square_interval(l,u,x): return max(2*l*x-l*l,2*u*x-u*u,F(0)),(l+u)*x-l*u

def square_rows(box,p,side):
    rows=[]
    for i,((l,u),x) in enumerate(zip(box,p)):
        low,high=square_interval(l,u,x)
        unit=(F(1),F(0)) if i==0 else (F(0),F(1))
        rows.extend([(unit[0],unit[1],high),(-unit[0],-unit[1],-low)])
    # A*x+B*w<=d: arbitrary signs, with a genuinely dense affine cutoff last.
    rows += [(b[0],b[1],d-sum(a*x for a,x in zip(a,p))) for a,b,d in side]
    return rows

class Pointers:
    def __init__(self,v):
        self.v=v;self.active=set(range(len(v)));self.n=len(v[0]);self.k=len(v)
        self.order=[sorted(self.active,key=lambda j:(v[j][i],j)) for i in range(self.n)]
        self.lo=[0]*self.n; self.hi=[self.k-1]*self.n;self.advances=0
    def faces(self):
        if not self.active: return None,()
        box=[];w=[];marks=set()
        for i,order in enumerate(self.order):
            while order[self.lo[i]] not in self.active: self.lo[i]+=1;self.advances+=1
            while order[self.hi[i]] not in self.active: self.hi[i]-=1;self.advances+=1
            a,b=order[self.lo[i]],order[self.hi[i]]
            box.append((self.v[a][i],self.v[b][i]))
            for j in (a,b):
                if j not in marks: marks.add(j);w.append(j)
        assert self.advances<=2*self.n*self.k
        return tuple(box),tuple(w)

def execute(v,oracle,reuse=False,identity=('fixed-rows','cutoff'),current_identity=None):
    if not v: return 'EMPTY',None,0,[]
    ptr=Pointers(v);calls=0;oldbox=None;cache={};deleted=[]
    while ptr.active:
        if current_identity is not None and current_identity()!=identity:
            return 'REFUSED_STATE',None,calls,deleted
        box,w=ptr.faces()
        if not reuse or box!=oldbox: cache={}
        cache={j:z for j,z in cache.items() if j in w}
        oldbox=box
        for j in w:
            if j in cache: continue
            answer=oracle(box,j); calls+=1
            if current_identity is not None and current_identity()!=identity:
                return 'REFUSED_STATE',None,calls,deleted
            if answer=='UNKNOWN': return 'REFUSED',box,calls,deleted
            if not answer:
                ptr.active.remove(j);deleted.append(j);break
            cache[j]=(identity,box,j)
        else: return 'CERTIFIED',box,calls,deleted
    return 'EMPTY',None,calls,deleted

def reuse_allowed(old,new): return old==new

def main():
    for v in [((F(0),),(F(1),),(F(2),)),
              ((F(0),F(0)),(F(0),F(1)),(F(1),F(0)),(F(1),F(1)))]:
        total=0
        for oracle in monotone_tables(v): verify_all_orders(v,oracle);total+=1
        stats['monotone_tables_n'+str(len(v[0]))]=total
    rng=Random(821037)
    for _ in range(45):
        n=rng.randrange(1,4)
        v=tuple(tuple(F(rng.randrange(3)) for _ in range(n)) for _ in range(rng.randrange(1,6)))
        seeds={p:[tuple((x-F(rng.randrange(2)),x+F(rng.randrange(2))) for x in p) for _ in range(rng.randrange(3))] for p in set(v)}
        verify_all_orders(v,lambda box,j:any(subbox(s,box) for s in seeds[v[j]]))
    # Fixed affine interior exclusion, explicit duplicate IDs, zero width and singleton.
    fixtures=[(),((F(0),),),((F(0),),(F(0),),(F(1),)),
              ((F(0),F(0)),(F(0),F(1)),(F(0),F(1))),
              ((F(0),F(0)),(F(1),F(1)),(F(1,4),F(3,4)))]
    for v in fixtures:
        for value in (True,False):verify_all_orders(v,lambda box,j,value=value:value)
    v=fixtures[-1];verify_all_orders(v,lambda box,j:v[j][0]==v[j][1])
    assert execute(v,lambda box,j:v[j][0]==v[j][1])[1]==((F(0),F(1)),(F(0),F(1)))
    count('affine_interior_exclusion')
    # Actual rational square fibers; vertex answer and independent elimination agree
    # for every candidate subpool, including points that the discovery never queries.
    grid=list(product([F(-1),F(-1,2),F(0),F(1,2),F(1)],repeat=2))
    for _ in range(40):
        v=tuple(rng.sample(grid,rng.randrange(1,6)))
        side=[]
        for _ in range(2):
            side.append((tuple(F(rng.randrange(-2,3)) for _ in range(2)),tuple(F(rng.randrange(-2,3)) for _ in range(2)),F(rng.randrange(-4,5),2)))
        side.append(((F(1),F(-1)),(F(rng.choice([-2,-1,1,2])),F(rng.choice([-2,-1,1,2]))),F(rng.randrange(-4,5),2)))
        memo={}
        def oracle(box,j):
            if (box,j) not in memo:
                rows=square_rows(box,v[j],side); w=vertex(rows)
                assert (w is not None)==eliminate(rows)
                if w is not None: assert all(a*w[0]+b*w[1]<=c for a,b,c in rows)
                memo[box,j]=w is not None;count('vertex_elimination_comparisons')
            return memo[box,j]
        for s in subsets(range(len(v))):
            if s:
                for j in s:oracle(hull(v,s),j)
        verify_all_orders(v,oracle);count('two_square_families')
    # Every deletion ordering on tied/duplicate/zero-width pointer fixtures.
    for v in [fixtures[2],fixtures[3],fixtures[4],tuple(product((F(0),F(1)),repeat=2))]:
        for order in permutations(range(len(v))):
            ptr=Pointers(v)
            for j in order:
                box,w=ptr.faces();assert box==hull(v,ptr.active)
                assert hull(v,w)==box and len(w)<=2*ptr.n
                ptr.active.remove(j)
            assert ptr.faces()==(None,())
            count('pointer_deletion_orders');count('pointer_advances',ptr.advances)
    # The same successful lift can become invalid after a box change.
    assert square_interval(F(-1),F(1),F(1,2))[0]==0
    assert square_interval(F(0),F(1,2),F(1,2))[0]==F(1,4)
    count('stale_success_regression')
    # UNKNOWN at a truly feasible singleton cannot be deleted or become EMPTY.
    v=((F(0),),)
    status,box,calls,deleted=execute(v,lambda box,j:'UNKNOWN')
    assert status=='REFUSED' and not deleted and box==((F(0),F(0)),)
    count('unknown_refusal')
    # Limited reuse: failed tied faces leave box unchanged. Shared successes survive.
    v=((F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(1),F(1,2)))
    # j=3 fails at tied upper-x1; its deletion preserves every box coordinate.
    # The successful lower-x1 witness j=0 remains selected and can be reused.
    oracle=lambda box,j:sum(v[j])<=1
    plain=execute(v,oracle,False); reused=execute(v,oracle,True)
    assert plain[:2]==reused[:2] and reused[2]<plain[2]
    stats['identical_box_reuse_calls']={'restart':plain[2],'reuse':reused[2]}
    identity=('rows-v1','cutoff=1',((0,1),),'columns-v1')
    assert reuse_allowed(identity,identity)
    assert not reuse_allowed(identity,('rows-v2',)+identity[1:])
    assert not reuse_allowed(identity,identity[:1]+('cutoff=0',)+identity[2:])
    count('changed_state_refusals',2)
    # Full-state changes invalidate prior deletions, not only cached successes.
    # Old cutoff x<=0 deletes x=1. Identity changes on entry to the next stage.
    v=((F(0),),(F(1),));old_state=('rows-v1','cutoff=0')
    def observe_after_deletion():
        observe_after_deletion.reads += 1
        return old_state if observe_after_deletion.reads<=3 else ('rows-v1','cutoff=1')
    observe_after_deletion.reads=0
    result=execute(v,lambda box,j:v[j][0]<=0,True,old_state,observe_after_deletion)
    assert result[0]=='REFUSED_STATE' and result[1] is None and result[3]==[1]
    old_greatest=expected(v,lambda box,j:v[j][0]<=0)
    new_greatest=expected(v,lambda box,j:v[j][0]<=1)
    assert old_greatest=={0} and new_greatest=={0,1}
    assert hull(v,old_greatest)!=hull(v,new_greatest)
    assert execute(v,lambda box,j:v[j][0]<=1,True)[1]==hull(v,new_greatest)
    # Symmetric row relaxation: old x>=1 deleted 0; new x>=0 resurrects 0.
    old_row=expected(v,lambda box,j:v[j][0]>=1)
    new_row=expected(v,lambda box,j:v[j][0]>=0)
    assert old_row=={1} and new_row=={0,1}
    assert not reuse_allowed(('x>=1','cutoff'),('x>=0','cutoff'))
    assert execute(v,lambda box,j:v[j][0]>=0,True)[1]==hull(v,new_row)
    count('deleted_point_resurrection_refused',2)

    # Protection never authorizes installing the reservoir hull as the search domain.
    v=((F(1,2),),(F(1),));status,box,_,_=execute(v,lambda box,j:True)
    assert status=='CERTIFIED' and not inside((F(2),),box) # x=2 feasible in C=[0,2]
    count('invalid_installation_counterexample')
    # Separate discovery/recovery accounting: historical combined-bound regression.
    v=((F(0),F(0)),(F(1),F(0)),(F(0),F(1)))+tuple((F(1),F(j,8)) for j in range(1,8))
    # Three successful distinct faces then one failed tied face: 7*4+3 discovery.
    discovery=7*4+3;recovery=len(v)
    assert discovery<=2*2*len(v) and recovery<=len(v) and discovery+recovery>2*2*len(v)
    assert verify_all_orders(v,lambda box,j:sum(v[j])<=1)[1]==discovery
    stats['separate_call_bound_regression']={'discovery':discovery,'all_V_recovery':recovery,'2nk':40}
    print(json.dumps({'status':'PASS','arithmetic':'fractions.Fraction','statistics':stats,'scope':'finite exact standalone checks; no solver execution; no all-cutoff variant retained'},indent=2))

if __name__=='__main__': main()
